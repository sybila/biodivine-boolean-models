"""Audit declared regulators in Boolean GINsim models before export."""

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
