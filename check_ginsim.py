"""Audit declared regulators in GINsim models before export."""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from biodivine_aeon import BddVariableSet, BooleanNetwork


def read_graph(path):
    if path.suffix == ".zginml":
        with ZipFile(path) as archive:
            members = [name for name in archive.namelist() if name.endswith(".ginml")]
            if len(members) != 1:
                raise ValueError("expected exactly one GINML file in the archive")
            root = ET.fromstring(archive.read(members[0]))
    else:
        root = ET.parse(path).getroot()

    graph = root.find("graph")
    if root.tag != "gxl" or graph is None or graph.get("class") != "regulatory":
        raise ValueError("expected a GINML regulatory graph")
    return graph


def rule_bdd(node, edges, context, aliases):
    target = node.attrib["id"]
    # An input without an explicit update rule remains a free input.  GINML
    # can nevertheless declare incoming edges for it; those edges do not affect
    # its update function and must be audited like any other declared edge.
    # Conversely, an explicit rule on an input (for example ``Nemo`` in model
    # 027) still has to be parsed rather than discarded.
    if (
        node.get("input", "").lower() in {"true", "1"}
        and node.get("basevalue") is None
        and not node.findall("parameter")
        and not node.findall("value")
    ):
        return context.mk_literal(aliases[target], True)

    # A parameter names the exact set of active interactions. Every other
    # incoming edge is inactive, even if the graph labels it inhibitory.
    clauses = [[], []]
    if node.get("basevalue", "0") != "0":
        if node.get("basevalue") != "1":
            raise ValueError(f"{target}: expected a Boolean basal value")
        clauses[1].append({aliases[source]: False for source in edges.values()})
    for parameter in node.findall("parameter"):
        active = set(parameter.get("idActiveInteractions", "").split())
        if active - edges.keys():
            raise ValueError(f"{target}: unknown parameter edges {sorted(active - edges.keys())}")
        clauses[boolean_level(parameter, target)].append(
            {aliases[source]: edge in active for edge, source in edges.items()}
        )

    outputs = [context.mk_dnf(cases) for cases in clauses]
    # In a Boolean model these three GINsim spellings all select the
    # single interaction from the named regulator at level 1.
    operands = {
        spelling: aliases[name]
        for name in edges.values()
        for spelling in (name, f"{name}:1", f"{name}#1")
    }
    for value in node.findall("value"):
        level = boolean_level(value, target)
        for expression in value.findall("exp"):
            tokens = re.findall(r"[^\s!&|()]+|[!&|()]", expression.attrib["str"])
            try:
                formula = " ".join(token if token in "!&|()" else operands[token] for token in tokens)
            except KeyError as error:
                raise ValueError(f"{target}: unknown expression operand {error.args[0]!r}") from error
            outputs[level] = outputs[level].l_or(context.eval_expression(formula))
    if not outputs[0].l_and(outputs[1]).is_false():
        raise ValueError(f"{target}: overlapping rules assign different output levels")
    return outputs[1]


def boolean_level(element, target):
    level = element.attrib["val"]
    if level not in {"0", "1"}:
        raise ValueError(f"{target}: expected a Boolean output level, got {level!r}")
    return int(level)


def load_model(path):
    graph = read_graph(path)
    nodes = graph.findall("node")
    names = [node.attrib["id"] for node in nodes]
    if not names or len(set(names)) != len(names):
        raise ValueError("expected a nonempty graph with unique node IDs")
    if any(node.get("maxvalue", "1") != "1" for node in nodes):
        raise ValueError("multivalued GINML is outside the Boolean checker's scope")

    # Use internal names so GINML identifiers cannot be interpreted as BDD syntax.
    prefix = "x"
    while any(name.startswith(prefix) for name in names):
        prefix += "x"
    aliases = {name: f"{prefix}{i}" for i, name in enumerate(names)}
    context = BddVariableSet(list(aliases.values()))
    incoming = {name: {} for name in names}
    for edge in graph.findall("edge"):
        source, target = edge.attrib["from"], edge.attrib["to"]
        edge_id = edge.attrib["id"]
        if edge.get("minvalue", "1") != "1" or edge.get("maxvalue", "-1") not in {"1", "-1", "max"}:
            raise ValueError(f"{edge_id}: unsupported Boolean interaction range")
        if source not in aliases or target not in aliases:
            raise ValueError(f"{edge_id}: unknown source or target")
        if "effects" in edge.attrib or edge_id in incoming[target] or source in incoming[target].values():
            raise ValueError(f"{edge_id}: expected a single interaction per source and target")
        incoming[target][edge_id] = source

    rules = {
        node.attrib["id"]: rule_bdd(node, incoming[node.attrib["id"]], context, aliases)
        for node in nodes
    }
    declared = {target: {aliases[source] for source in edges.values()} for target, edges in incoming.items()}
    return context, aliases, declared, rules


def _boolean_variable_mapping(nodes, network):
    """Map GINML node IDs to variables in a Booleanized SBML network.

    BioLQM/GINsim exports use ``_b1``, ``_b2``, ... for the components of a
    multivalued node.  Some exports also normalize punctuation in identifiers
    and spell an ``_out`` suffix as ``_output``.  Try the exact spelling first,
    then those export conventions, rather than silently dropping an edge when
    a name does not match literally.
    """
    names = set(network.variable_names())
    mapping = {}
    missing = set()
    for node in nodes:
        name = node.attrib["id"]
        maxvalue = int(node.get("maxvalue", "1"))
        if maxvalue < 1:
            raise ValueError(f"{name}: expected a positive maximum level")

        bases = [name]
        normalized = re.sub(r"[^A-Za-z0-9_]", "_", name)
        if normalized not in bases:
            bases.append(normalized)
        if name.endswith("_out"):
            output_name = f"{name[:-4]}_output"
            if output_name not in bases:
                bases.append(output_name)

        if maxvalue == 1:
            for candidate in bases:
                if candidate in names:
                    mapping[name] = [candidate]
                    break
            else:
                missing.add(name)
            continue

        for base in bases:
            bits = [f"{base}_b{i}" for i in range(1, maxvalue + 1)]
            if all(bit in names for bit in bits):
                mapping[name] = bits
                break
        else:
            missing.add(name)
    return mapping, missing


def _audit_booleanized_export(path, export_path, allow_missing=False):
    """Return inactive GINML node pairs for one Boolean SBML export.

    The returned mapping is used by the caller to distinguish variables that
    were removed by a later export from names it simply cannot understand.
    """
    graph = read_graph(path)
    nodes = graph.findall("node")
    network = BooleanNetwork.from_sbml(export_path.read_text())
    mapping, missing = _boolean_variable_mapping(nodes, network)
    if missing and not allow_missing:
        raise ValueError(
            f"{export_path}: cannot map GINML nodes to Boolean variables: {', '.join(sorted(missing))}"
        )

    by_name = {network.get_variable_name(variable): variable for variable in network.variables()}
    inactive = set()
    for edge in graph.findall("edge"):
        source, target = edge.attrib["from"], edge.attrib["to"]
        if source in missing or target in missing:
            if allow_missing:
                # The variable is absent from this later Boolean export, so the
                # declared interaction cannot survive into that model.
                inactive.add((source, target))
            continue

        effective = False
        for target_name in mapping[target]:
            target_variable = by_name[target_name]
            function = network.get_update_function(target_variable)
            if function is None:
                continue
            support = set(function.support_variables())
            for source_name in mapping[source]:
                source_variable = by_name.get(source_name)
                if source_variable in support:
                    effective = True
                    break
            if effective:
                break
        if not effective:
            inactive.add((source, target))
    return inactive, mapping, missing


def audit_booleanized_exports(path):
    """Audit a (possibly multivalued) GINML file using its Boolean exports.

    ``source.booleanized.sbml`` is the direct Booleanization reference when it
    is available.  ``source.sbml`` is also audited because sync.py uses it and
    subsequent input normalization can remove additional regulations.  The
    result is the union of confirmed inactive GINML source/target pairs.
    """
    booleanized_path = path.parent / "source.booleanized.sbml"
    source_path = path.parent / "source.sbml"
    if not booleanized_path.exists() and not source_path.exists():
        raise ValueError("expected source.booleanized.sbml or source.sbml next to the GINML file")

    inactive = set()
    booleanized_mapping = None
    if booleanized_path.exists():
        booleanized_inactive, booleanized_mapping, _ = _audit_booleanized_export(
            path, booleanized_path, allow_missing=False
        )
        inactive.update(booleanized_inactive)

    if source_path.exists():
        if booleanized_mapping is None:
            source_inactive, _, _ = _audit_booleanized_export(path, source_path, allow_missing=False)
        else:
            source_inactive, _, missing = _audit_booleanized_export(path, source_path, allow_missing=True)
            unknown = missing - booleanized_mapping.keys()
            if unknown:
                raise ValueError(
                    f"{source_path}: cannot map GINML nodes to Boolean variables: {', '.join(sorted(unknown))}"
                )
        inactive.update(source_inactive)
    return inactive


def audit(context, aliases, declared, rules, witnesses=False):
    names = {alias: name for name, alias in aliases.items()}
    inactive = set()
    for target, rule in sorted(rules.items()):
        support = {context.get_variable_name(var) for var in rule.support_set()}
        for alias in sorted(declared[target], key=names.get):
            source = names[alias]
            if alias not in support:
                inactive.add((source, target))
            elif witnesses:
                low = rule.r_restrict({alias: False})
                high = rule.r_restrict({alias: True})
                state = low.l_xor(high).witness()
                others = ", ".join(
                    f"{names[var]}={int(state[var])}" for var in sorted(declared[target] - {alias}, key=names.get)
                )
                print(f"{source} -> {target}: {int(low(state))} -> {int(high(state))}; {others or 'no other regulators'}")
    return inactive


def compare_sbml(path, context, aliases, declared, rules):
    export = BooleanNetwork.from_sbml(path.read_text())
    if set(export.variable_names()) != aliases.keys():
        raise ValueError("GINML and SBML have different node IDs")
    for name, alias in aliases.items():
        export.set_variable_name(name, alias)
    different = []
    for name, rule in sorted(rules.items()):
        update = export.get_update_function(aliases[name])
        if update is None:
            identity = context.mk_literal(aliases[name], True)
            # An SBML input may lack an explicit update rule.  This also applies
            # when GINML declares incoming edges to a rule-less input: those
            # edges are inactive, so they do not make the export different.
            if not declared[name] or rule.l_xor(identity).is_false():
                exported_rule = identity
            else:
                different.append(name)
                continue
        else:
            expression = update.as_expression()
            if expression is None:
                raise ValueError(f"{name}: expected an explicit SBML update")
            exported_rule = context.eval_expression(expression)
        if not rule.l_xor(exported_rule).is_false():
            different.append(name)
    return different


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, help="original .ginml or .zginml file")
    parser.add_argument("--witnesses", action="store_true", help="show how each effective regulator changes its output")
    parser.add_argument("--sbml", type=Path, help="compare with an SBML-qual export using the same node IDs")
    args = parser.parse_args()
    try:
        graph = read_graph(args.model)
        if any(node.get("maxvalue", "1") != "1" for node in graph.findall("node")):
            if args.witnesses or args.sbml:
                raise ValueError("witnesses and explicit SBML comparison are only available for Boolean GINML")
            inactive = audit_booleanized_exports(args.model)
            for source, target in sorted(inactive):
                print(f"{source} -> {target}: inactive")
            total = len(graph.findall("edge"))
            print(f"{len(graph.findall('node'))} nodes, {total} declared edges, {len(inactive)} inactive (Booleanized exports)")
            return 0

        context, aliases, declared, rules = load_model(args.model)
        inactive = audit(context, aliases, declared, rules, args.witnesses)
        for source, target in sorted(inactive):
            print(f"{source} -> {target}: inactive")
        total = sum(map(len, declared.values()))
        print(f"{len(rules)} nodes, {total} declared edges, {len(inactive)} inactive")
        if args.sbml:
            different = compare_sbml(args.sbml, context, aliases, declared, rules)
            if different:
                print(f"SBML update rules differ for: {', '.join(different)}", file=sys.stderr)
                return 1
            print("SBML update rules are equivalent.")
    except (OSError, BadZipFile, ET.ParseError, KeyError, ValueError, RuntimeError) as error:
        parser.exit(2, f"{args.model}: {error}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
