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


class RuleConflict(Exception):
    """An assignment with overlapping, different GINML output levels."""

    def __init__(self, target, levels, mask, outputs):
        self.target = target
        self.levels = levels
        self.mask = mask
        self.outputs = tuple(sorted(set(outputs)))
        super().__init__(self.__str__())

    def __str__(self):
        return f"{self.target}: outputs {self.outputs} at {self.levels}, interaction mask {self.mask}"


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
            return ("interaction", name, int(level))
        if "#" in token:
            name, level = token.rsplit("#", 1)
            return ("interaction", name, int(level))
        # A bare multivalued operand means that at least one interaction from
        # that regulator to this target is active.  The target-specific ranges
        # are supplied when the expression is evaluated.
        return ("bare", token)

    result = parse_or()
    if position != len(tokens):
        raise ValueError(f"extra tokens in {text!r}")
    return result


def _eval_ginsim_expression(
    node, active_mask, source_masks, interaction_masks, level_specific_masks, levels
):
    op = node[0]
    if op == "const":
        return node[1]
    if op == "or":
        return _eval_ginsim_expression(
            node[1], active_mask, source_masks, interaction_masks, level_specific_masks, levels
        ) or _eval_ginsim_expression(
            node[2], active_mask, source_masks, interaction_masks, level_specific_masks, levels
        )
    if op == "and":
        return _eval_ginsim_expression(
            node[1], active_mask, source_masks, interaction_masks, level_specific_masks, levels
        ) and _eval_ginsim_expression(
            node[2], active_mask, source_masks, interaction_masks, level_specific_masks, levels
        )
    if op == "not":
        return not _eval_ginsim_expression(
            node[1], active_mask, source_masks, interaction_masks, level_specific_masks, levels
        )
    if op == "interaction":
        name, level = node[1], node[2]
        key = (name, level)
        # Level-specific interactions can be toggled counterfactually.  For
        # other interactions, the operand also requires the corresponding
        # regulator level, which preserves the raw GINML expression semantics.
        if active_mask & level_specific_masks.get(key, 0):
            return True
        return levels[name] == level and bool(active_mask & interaction_masks.get(key, 0))
    if op == "bare":
        return bool(active_mask & source_masks.get(node[1], 0))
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
        self.source_masks = {}
        self.interaction_masks = {}
        self.level_specific_masks = {}
        for i, edge in enumerate(self.edges):
            source = edge.get("from")
            maximum_text = edge.get("maxvalue")
            minimum = int(edge.get("minvalue", "1"))
            maximum = (
                levels[source]
                if maximum_text is None or maximum_text in {"-1", "max"}
                else int(maximum_text)
            )
            self.edge_data.append((self.source_index[source], minimum, maximum))
            self.source_masks[source] = self.source_masks.get(source, 0) | (1 << i)
            level_specific = bool(edge.get("original_id")) or bool(re.search(r":\d+$", edge.get("id", "")))
            for level in range(minimum, maximum + 1):
                key = (source, level)
                self.interaction_masks[key] = self.interaction_masks.get(key, 0) | (1 << i)
                if level_specific:
                    self.level_specific_masks[key] = self.level_specific_masks.get(key, 0) | (1 << i)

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
            self.parameter_outputs.setdefault(mask, set()).add(value)
        self.basevalue = int(node.get("basevalue", "0"))
        self.expressions = [
            (int(value.attrib["val"]), _parse_ginsim_expression(expression.attrib["str"]))
            for value in node.findall("value")
            for expression in value.findall("exp")
        ]

    def evaluate(self, values, active_mask=None):
        levels = dict(zip(self.variables, values))
        if active_mask is None:
            active_mask = 0
            for i, (source_index, minimum, maximum) in enumerate(self.edge_data):
                if minimum <= values[source_index] <= maximum:
                    active_mask |= 1 << i
        if self.identity:
            return levels[self.target], active_mask

        outputs = []
        if active_mask == 0 and self.basevalue != 0:
            outputs.append(self.basevalue)
        outputs.extend(self.parameter_outputs.get(active_mask, set()))
        for value, expression in self.expressions:
            if _eval_ginsim_expression(
                expression,
                active_mask,
                self.source_masks,
                self.interaction_masks,
                self.level_specific_masks,
                levels,
            ):
                outputs.append(value)
        if len(set(outputs)) > 1:
            raise RuleConflict(self.target, levels, active_mask, outputs)
        return (outputs[0] if outputs else 0), active_mask

    def assignments(self):
        ranges = [range(self.levels[name] + 1) for name in self.variables]
        yield from itertools.product(*ranges)

    def inactive_edge_ids(self):
        """Evaluate counterfactual interaction masks and report actual conflicts."""
        valid_records = []
        conflicts = []
        for values in self.assignments():
            try:
                output, mask = self.evaluate(values)
            except RuleConflict as error:
                # Only conflicts in physically reachable assignments are model
                # errors.  Counterfactual conflicts are handled below without
                # being misreported as reachable GINML errors.
                conflicts.append(error)
                continue
            valid_records.append((values, mask, output))

        inactive = set()
        undetermined = set()
        for i, edge in enumerate(self.edges):
            effective = False
            for values, mask, output in valid_records:
                counter_mask = mask ^ (1 << i)
                try:
                    counter_output, _ = self.evaluate(values, counter_mask)
                except RuleConflict:
                    # An unreachable counterfactual mask can be inconsistent;
                    # it cannot provide an effectiveness witness.
                    continue
                if counter_output != output:
                    effective = True
                    break
            if not effective:
                if conflicts:
                    # Missing a nonconflicting witness is not proof of
                    # inactivity when relevant assignments are conflicts.
                    undetermined.add(edge.get("id"))
                else:
                    inactive.add(edge.get("id"))
        return inactive, undetermined, conflicts


def audit_multivalued(path):
    """Audit original multivalued rules and return inactive edges and conflicts.

    Every target is evaluated over its regulator levels.  For each reachable
    assignment, every interaction is toggled in a counterfactual mask while
    other regulator levels and interaction states are held fixed.  Conflicting
    outputs in reachable assignments are returned separately and are not used
    as effectiveness witnesses; no maximum-level conflict resolution is done.
    Edges without a nonconflicting witness in a conflict-bearing target are
    returned as undetermined rather than inactive.
    """
    graph = read_graph(path)
    nodes = graph.findall("node")
    levels = {node.get("id"): int(node.get("maxvalue", "1")) for node in nodes}
    incoming = {name: [] for name in levels}
    for edge in _expanded_ginsim_edges(graph):
        incoming[edge.get("to")].append(edge)

    inactive = set()
    undetermined = set()
    conflicts = {}
    for node in nodes:
        target = node.get("id")
        rule = _MultivaluedTargetRule(node, incoming[target], levels)
        inactive_ids, undetermined_ids, target_conflicts = rule.inactive_edge_ids()
        for conflict in target_conflicts:
            key = (conflict.target, tuple(sorted(conflict.levels.items())), conflict.mask, conflict.outputs)
            conflicts[key] = conflict
        for edge_id in inactive_ids:
            edge = next(edge for edge in incoming[target] if edge.get("id") == edge_id)
            inactive.add((edge.get("from"), target, edge_id))
        for edge_id in undetermined_ids:
            edge = next(edge for edge in incoming[target] if edge.get("id") == edge_id)
            undetermined.add((edge.get("from"), target, edge_id))
    return inactive, undetermined, list(conflicts.values())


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
            inactive, undetermined, conflicts = audit_multivalued(args.model)
            for source, target, edge_id in sorted(inactive):
                print(f"{source} -> {target} ({edge_id}): inactive")
            for source, target, edge_id in sorted(undetermined):
                print(f"UNDETERMINED: {source} -> {target} ({edge_id})")
            for conflict in conflicts:
                print(f"CONFLICT: {conflict}", file=sys.stderr)
            total = len(graph.findall("edge"))
            print(
                f"{len(graph.findall('node'))} nodes, {total} declared edges, "
                f"{len(inactive)} inactive interactions, {len(undetermined)} undetermined interactions, "
                f"{len(conflicts)} rule conflicts (original GINML)"
            )
            return 2 if conflicts or undetermined else 0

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
