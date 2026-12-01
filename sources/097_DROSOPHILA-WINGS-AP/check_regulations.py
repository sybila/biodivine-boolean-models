"""Check the parameter tables of the two-cell GINsim model against its exports."""

from itertools import product
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from biodivine_aeon import BooleanNetwork


SOURCE = Path(__file__).resolve().parent
EXPORT = SOURCE.parents[1] / "models" / "[id-097]__[var-8]__[in-2]__[DROSOPHILA-WINGS-AP]"


def read_ginml():
    with ZipFile(SOURCE / "source.raw.zginml") as archive:
        graph = ET.fromstring(archive.read("GINsim-data/regulatoryGraph.ginml")).find("graph")

    # In this Boolean GINML file a parameter specifies the *exact* set of
    # active incoming edges. Even an inhibitory edge is active at source level 1.
    rules = {}
    for node in graph.findall("node"):
        target = node.attrib["id"]
        assert node.attrib["maxvalue"] == "1" and node.find("value") is None
        edges = {}
        for edge in graph.findall(f"edge[@to='{target}']"):
            assert edge.attrib["minvalue"] == "1"
            edges[edge.attrib["id"]] = edge.attrib["from"]
        table = {}
        for row in node.findall("parameter"):
            active = frozenset(edges[i] for i in row.get("idActiveInteractions", "").split())
            assert active not in table and row.attrib["val"] in {"0", "1"}
            table[active] = int(row.attrib["val"])
        # The GINML basal value applies when no interaction is active.
        table.setdefault(frozenset(), int(node.attrib["basevalue"]))
        rules[target] = (set(edges.values()), table)
    return rules


def report_effective_regulators(target, regulators, table):
    effective = set()
    for regulator in sorted(regulators):
        others = sorted(regulators - {regulator})
        for bits in product((0, 1), repeat=len(others)):
            active = frozenset(name for name, bit in zip(others, bits) if bit)
            low = table.get(active, 0)
            high = table.get(active | {regulator}, 0)
            if low != high:
                effective.add(regulator)
                context = ", ".join(sorted(active)) or "(none)"
                print(f"{regulator} -> {target}: {low} -> {high}; other regulators on: {context}")
                break
        else:
            print(f"{regulator} -> {target}: no effect in {2 ** len(others)} paired comparisons")
    return effective


def check():
    rules = read_ginml()
    sbml = BooleanNetwork.from_sbml((SOURCE / "source.sbml").read_text())
    bnet = BooleanNetwork.from_bnet((EXPORT / "model.bnet").read_text())
    names = sorted(rules)
    assert len(names) == 10
    assert sum(len(regulators) for regulators, _ in rules.values()) == 16
    assert set(sbml.variable_names()) == set(names)
    assert set(bnet.variable_names()) == {"v_" + name for name in names}

    inactive = set()
    for target in names:
        regulators, table = rules[target]
        effective = report_effective_regulators(target, regulators, table)
        inactive.update((regulator, target) for regulator in regulators - effective)

        # Compare the written SBML regulatory graph as well as the rule outputs.
        assert {sbml.get_variable_name(v) for v in sbml.predecessors(target)} == effective, target
        sbml_rule = sbml.get_update_function(target).as_expression()
        bnet_rule = bnet.get_update_function("v_" + target)
        if target in {"Ap", "Ap2"}:
            assert not regulators and bnet_rule is None, target  # BBM exposes these as free inputs.
            assert table[frozenset()] == int(target == "Ap"), target
        else:
            bnet_rule = bnet_rule.as_expression()

        for bits in product((0, 1), repeat=len(names)):
            state = dict(zip(names, bits))
            active = frozenset(r for r in regulators if state[r])
            expected = table.get(active, 0)
            assert sbml_rule(state) == expected, (target, state, "SBML")
            if bnet_rule is not None:
                prefixed = {"v_" + name: bit for name, bit in state.items()}
                assert bnet_rule(prefixed) == expected, (target, state, "BBM BNET")

    assert inactive == {("N", "Ser"), ("N2", "Ser2")}, inactive
    print(f"All update comparisons passed over {2 ** len(names)} states.")


if __name__ == "__main__":
    check()
