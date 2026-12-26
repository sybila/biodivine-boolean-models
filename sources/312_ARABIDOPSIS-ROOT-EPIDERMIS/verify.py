#!/usr/bin/env python3
"""Regression checks for the published CPC truth-table rows.

Run from any directory with ``python3 verify.py``.  The checks cover both
JSON table entries and the generated Boolean expressions.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
model = json.loads((ROOT / "source.multivalued.json").read_text())
specs = {v["name"]: v for v in model["variables"]}


def bits(name):
    if specs[name]["max_level"] == 1:
        return [name]
    return [name + "_b1", name + "_b2"]


def encode(name, value):
    if specs[name]["max_level"] == 1:
        return [value]
    return [int(value >= 1), int(value >= 2)]


def table_value(name, **state):
    update = model["updates"][name]
    values = [state[r] for r in update["regulators"]]
    for entry in update["table"]:
        if entry["inputs"] == values:
            return entry["value"]
    raise AssertionError((name, state))


# Parse the generated BNET independently of the converter.
expressions = {}
for line in (ROOT / "source.bnet").read_text().splitlines():
    target, expression = line.split(",", 1)
    expression = expression.replace("!", " not ").replace("&", " and ").replace("|", " or ")
    expression = re.sub(r"\btrue\b", "True", expression)
    expression = re.sub(r"\bfalse\b", "False", expression).strip()
    expressions[target] = compile(expression, "<bnet>", "eval")


def bnet_value(name, **state):
    update = model["updates"][name]
    environment = {}
    for regulator in update["regulators"]:
        for bit, value in zip(bits(regulator), encode(regulator, state[regulator])):
            environment[bit] = value
    output_bits = []
    for bit in bits(name):
        output_bits.append(int(bool(eval(expressions[bit], {"__builtins__": {}}, environment))))
    if specs[name]["max_level"] == 1:
        return output_bits[0]
    b1, b2 = output_bits
    assert (b1, b2) in ((0, 0), (1, 0), (1, 1)), output_bits
    return b1 + b2


# Required counterexamples from CPC row D: AC=1, AUX=1, WRKY75=2,
# ZFP5=0 or 1 must all produce CPC=1.
for zfp5 in (0, 1):
    state = dict(AC=1, AUX=1, WRKY75=2, ZFP5=zfp5)
    assert table_value("CPC", **state) == 1, (state, table_value("CPC", **state))
    assert bnet_value("CPC", **state) == 1, (state, bnet_value("CPC", **state))
    print("CPC row D regression passed:", state)

# Preserve the row's level-2 cases as well: WRKY75=0 or ZFP5=2.
for wrky75, zfp5 in ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2)):
    state = dict(AC=1, AUX=1, WRKY75=wrky75, ZFP5=zfp5)
    assert table_value("CPC", **state) == 2, (state, table_value("CPC", **state))
    assert bnet_value("CPC", **state) == 2, (state, bnet_value("CPC", **state))
print("CPC level-2 preservation checks passed")
