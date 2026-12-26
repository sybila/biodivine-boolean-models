"""Audit declared regulators in GINsim models before export."""

import argparse
import itertools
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
    """Load the native Boolean GINML representation.

    Multivalued files are handled separately by ``audit_multivalued`` using
    their original update rules.
    """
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


def _parse_ginsim_expression(text):
    """Parse the Boolean expression syntax used by GINML value elements."""
    tokens = re.findall(r"[^\s!&|()]+|[!&|()]", text)
    if not tokens:
        # GINsim uses an empty expression for a constant-true rule.
        return ("const", True)
    position = 0

    def parse_or():
        nonlocal position
        node = parse_and()
        while position < len(tokens) and tokens[position] == "|":
            position += 1
            node = ("or", node, parse_and())
        return node

    def parse_and():
        nonlocal position
        node = parse_unary()
        while position < len(tokens) and tokens[position] == "&":
            position += 1
            node = ("and", node, parse_unary())
        return node

    def parse_unary():
        nonlocal position
        if position < len(tokens) and tokens[position] == "!":
            position += 1
            return ("not", parse_unary())
        return parse_primary()

    def parse_primary():
        nonlocal position
        if position >= len(tokens):
            raise ValueError("unexpected end of expression")
        token = tokens[position]
        position += 1
        if token == "(":
            node = parse_or()
            if position >= len(tokens) or tokens[position] != ")":
                raise ValueError("missing closing parenthesis")
            position += 1
            return node
        if token in {"!", "&", "|", ")"}:
            raise ValueError(f"unexpected token {token}")
        if ":" in token:
            name, level = token.rsplit(":", 1)
            return ("eq", name, int(level))
        if "#" in token:
            name, level = token.rsplit("#", 1)
            return ("eq", name, int(level))
        # A bare multivalued operand means that at least one interaction from
        # that regulator to this target is active.  The target-specific ranges
        # are supplied when the expression is evaluated.
        return ("bare", token)

    result = parse_or()
    if position != len(tokens):
        raise ValueError(f"extra tokens in {text!r}")
    return result


def _eval_ginsim_expression(node, levels, bare_ranges):
    op = node[0]
    if op == "const":
        return node[1]
    if op == "or":
        return _eval_ginsim_expression(node[1], levels, bare_ranges) or _eval_ginsim_expression(
            node[2], levels, bare_ranges
        )
    if op == "and":
        return _eval_ginsim_expression(node[1], levels, bare_ranges) and _eval_ginsim_expression(
            node[2], levels, bare_ranges
        )
    if op == "not":
        return not _eval_ginsim_expression(node[1], levels, bare_ranges)
    if op == "eq":
        return levels[node[1]] == node[2]
    if op == "bare":
        return any(minimum <= levels[node[1]] <= maximum for minimum, maximum in bare_ranges[node[1]])
    raise ValueError(f"unknown expression operator {op}")


def _expanded_ginsim_edges(graph):
    """Expand level-specific ``effects`` edges into their declared interactions."""
    for edge in graph.findall("edge"):
        if "effects" not in edge.attrib:
            yield edge
            continue
        effects = re.findall(r"(\d+):([A-Za-z]+)", edge.get("effects", ""))
        if not effects:
            yield edge
            continue
        for level, sign in effects:
            expanded = dict(edge.attrib)
            expanded["id"] = f"{edge.get('id')}:{level}"
            expanded["original_id"] = edge.get("id")
            expanded["minvalue"] = level
            expanded["maxvalue"] = level
            expanded["sign"] = sign
            yield expanded


class _MultivaluedTargetRule:
    """The exact update rule of one multivalued GINML target."""

    def __init__(self, node, edges, levels):
        self.node = node
        self.target = node.attrib["id"]
        self.levels = levels
        self.identity = (
            node.get("input", "").lower() in {"true", "1"}
            and node.get("basevalue") is None
            and not node.findall("parameter")
            and not node.findall("value")
        )
        self.edges = list(edges)
        sources = list(dict.fromkeys(edge.get("from") for edge in self.edges))
        if self.identity and self.target not in sources:
            sources.append(self.target)
        self.variables = sources
        self.source_index = {name: i for i, name in enumerate(sources)}
        self.edge_indices = {edge.get("id"): i for i, edge in enumerate(self.edges)}
        if len(self.edge_indices) != len(self.edges):
            raise ValueError(f"{self.target}: duplicate edge IDs")
        self.edge_aliases = {}
        for i, edge in enumerate(self.edges):
            original_id = edge.get("original_id")
            if original_id and original_id not in self.edge_indices:
                self.edge_aliases.setdefault(original_id, []).append(i)

        self.edge_data = []
        self.bare_ranges = {}
        for edge in self.edges:
            source = edge.get("from")
            maximum_text = edge.get("maxvalue")
            minimum = int(edge.get("minvalue", "1"))
            maximum = (
                levels[source]
                if maximum_text is None or maximum_text in {"-1", "max"}
                else int(maximum_text)
            )
            self.edge_data.append((self.source_index[source], minimum, maximum))
            self.bare_ranges.setdefault(source, []).append((minimum, maximum))

        self.parameter_outputs = {}
        for parameter in node.findall("parameter"):
            mask = 0
            for edge_id in parameter.get("idActiveInteractions", "").split():
                if edge_id in self.edge_indices:
                    mask |= 1 << self.edge_indices[edge_id]
                elif edge_id in self.edge_aliases:
                    for index in self.edge_aliases[edge_id]:
                        mask |= 1 << index
                else:
                    raise ValueError(f"{self.target}: unknown parameter edge {edge_id}")
            value = int(parameter.attrib["val"])
            # Overlapping rules are resolved in favour of the highest level.
            self.parameter_outputs[mask] = max(value, self.parameter_outputs.get(mask, 0))
        self.basevalue = int(node.get("basevalue", "0"))
        self.expressions = [
            (int(value.attrib["val"]), _parse_ginsim_expression(expression.attrib["str"]))
            for value in node.findall("value")
            for expression in value.findall("exp")
        ]

    def evaluate(self, values):
        levels = dict(zip(self.variables, values))
        mask = 0
        for i, (source_index, minimum, maximum) in enumerate(self.edge_data):
            level = values[source_index]
            if minimum <= level <= maximum:
                mask |= 1 << i
        if self.identity:
            return levels[self.target], mask

        outputs = []
        if mask == 0 and self.basevalue != 0:
            outputs.append(self.basevalue)
        if mask in self.parameter_outputs:
            outputs.append(self.parameter_outputs[mask])
        for value, expression in self.expressions:
            if _eval_ginsim_expression(expression, levels, self.bare_ranges):
                outputs.append(value)
        return max(outputs, default=0), mask

    def records(self):
        ranges = [range(self.levels[name] + 1) for name in self.variables]
        for values in itertools.product(*ranges):
            output, mask = self.evaluate(values)
            yield values, mask, output

    def inactive_edge_ids(self):
        """Find edges with no output-changing toggle in the raw truth table."""
        records = list(self.records())
        inactive = set()
        for i, edge in enumerate(self.edges):
            source_index = self.edge_data[i][0]
            seen = {}
            effective = False
            for values, mask, output in records:
                other_values = values[:source_index] + values[source_index + 1:]
                other_mask = mask & ~(1 << i)
                active = (mask >> i) & 1
                key = (other_values, other_mask, active)
                opposite = (other_values, other_mask, 1 - active)
                if opposite in seen and any(previous != output for previous in seen[opposite]):
                    effective = True
                    break
                seen.setdefault(key, set()).add(output)
            if not effective:
                inactive.add(edge.get("id"))
        return inactive


def audit_multivalued(path):
    """Audit declared interactions using the original multivalued GINML rules.

    Every target is evaluated exhaustively over its regulator levels.  An edge
    is effective only when toggling it, with other regulator levels and other
    interaction states held fixed, can change the target's output level.
    """
    graph = read_graph(path)
    nodes = graph.findall("node")
    levels = {node.get("id"): int(node.get("maxvalue", "1")) for node in nodes}
    incoming = {name: [] for name in levels}
    for edge in _expanded_ginsim_edges(graph):
        incoming[edge.get("to")].append(edge)

    inactive = set()
    for node in nodes:
        target = node.get("id")
        rule = _MultivaluedTargetRule(node, incoming[target], levels)
        for edge_id in rule.inactive_edge_ids():
            edge = next(edge for edge in incoming[target] if edge.get("id") == edge_id)
            inactive.add((edge.get("from"), target, edge_id))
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
            inactive = audit_multivalued(args.model)
            for source, target, edge_id in sorted(inactive):
                print(f"{source} -> {target} ({edge_id}): inactive")
            total = len(graph.findall("edge"))
            print(f"{len(graph.findall('node'))} nodes, {total} declared edges, {len(inactive)} inactive interactions (original GINML)")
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
