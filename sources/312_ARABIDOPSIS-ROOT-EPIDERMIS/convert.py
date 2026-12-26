#!/usr/bin/env python3
"""Build the Booleanized single-cell GRN from the multi-valued rule tables.

The tables in source.multivalued.json transcribe the authors' supplementary
single-cell truth tables, with the C driver retained as an executable reference.
This script deliberately does not try to simulate the paper's continuous,
stochastic, spatial diffusion algorithm.
"""

import itertools
import json
import sys
from functools import lru_cache
from pathlib import Path


# max_level is the largest expression level; input nodes have no update rule.
SPECS = [
    ("WER", 2, False),
    ("MYB23", 1, False),
    ("GL3_EGL3", 2, False),
    ("TTG1", 1, True),
    ("CPC", 2, False),
    ("TRY", 2, False),
    ("ETC1", 1, False),
    ("TTG2", 1, False),
    ("GL2", 1, False),
    ("ZFP5", 2, False),
    ("SCM", 1, False),
    ("JKD", 1, True),
    # The supplementary model treats these four hormones/regulators as
    # condition inputs, not as dynamically updated nodes.
    ("WRKY75", 2, True),
    ("ET", 2, True),
    ("AUX", 2, True),
    ("AC", 2, False),
    ("IC", 2, False),
    ("CK", 2, True),
]
SPEC = {name: (maximum, is_input) for name, maximum, is_input in SPECS}


def ac_rule(s):
    """The activator-complex if/else chain in metaGRNcode.c."""
    gl3 = s["GL3_EGL3"]
    wer = s["WER"]
    myb23 = s["MYB23"]
    ttg1 = s["TTG1"]
    ttg2 = s["TTG2"]
    ic = s["IC"]
    myb = wer + myb23
    ac = 0
    if gl3 == 0 or myb == 0:
        ac = 0
    elif gl3 == 1 and ttg1 == 0:
        ac = 0
    elif gl3 == 1 and ttg1 == 1 and myb == 1:
        ac = 0
    elif gl3 == 1 and ttg1 == 1 and myb == 2:
        if ttg2 == 0 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 0:
            ac = 1
    elif gl3 == 1 and ttg1 == 1 and myb == 3:
        if ttg2 == 0 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 1:
            ac = 1
    elif gl3 == 2 and ttg1 == 1 and myb == 1:
        if ttg2 == 0 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 1:
            ac = 1
    elif gl3 == 2 and ttg1 == 1 and myb == 2:
        if ttg2 == 0 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 0:
            ac = 1
        elif ttg2 == 1 and ic == 1:
            ac = 1
        elif ttg2 == 1 and ic == 2:
            ac = 1
    elif gl3 == 2 and ttg1 == 1 and myb == 3:
        if ttg2 == 0 and ic == 0:
            ac = 1
        elif ttg2 == 0 and ic == 1:
            ac = 1
        elif ttg2 == 0 and ic == 2:
            ac = 1
        elif ttg2 == 1 and ic == 0:
            ac = 2
        elif ttg2 == 1 and ic == 1:
            ac = 1
        elif ttg2 == 1 and ic == 2:
            ac = 1
    return ac


def ic_rule(s):
    """Inhibitor-complex truth table from the supplementary information."""
    cpc = s["CPC"]
    try_ = s["TRY"]
    etc1 = s["ETC1"]
    if cpc == 0:
        if try_ == 0:
            return 0
        if try_ == 1:
            return int(etc1 == 1)
        return 1 if etc1 == 0 else 2
    if cpc == 1:
        return 1 if try_ in (0, 1) else 2
    # CPC=2: the supplementary row G gives IC=1 for TRY=0 for both
    # ETC1 values; rows for TRY=1,2 give IC=2.
    return 1 if try_ == 0 else 2


def rule(name, s):
    """Local synchronous update rule, with AC/IC as explicit derived nodes."""
    if name == "WER":
        return 2 if s["SCM"] == 0 else 0
    if name == "MYB23":
        # The C driver suppresses this node for the first ten iterations.
        # That global-time delay is not representable without an extra timer;
        # the steady-state rule is AC > 0.
        return int(s["AC"] > 0)
    if name == "GL3_EGL3":
        ac = s["AC"]
        cpc = s["CPC"]
        if ac == 0:
            return 1 if cpc == 0 else 2
        if ac == 1:
            return 0 if cpc == 0 else 1
        return 0
    if name == "CPC":
        ac = s["AC"]
        aux = s["AUX"]
        wrky75 = s["WRKY75"]
        zfp5 = s["ZFP5"]
        if ac == 2 or (ac != 0 and (aux == 2 or (aux != 0 and (wrky75 == 0 or zfp5 == 2)))):
            return 2
        # Supplementary row D includes WRKY75=2 when ZFP5 is 0 or 1.
        # The C driver's additional `wrky75 < 2` restriction is intentionally
        # not used here; the level-2 cases above remain unchanged.
        if (ac == 0 and aux == 2) or (ac == 1 and aux == 1 and zfp5 < 2):
            return 1
        return 0
    if name == "TRY":
        ac = s["AC"]
        aux = s["AUX"]
        wrky75 = s["WRKY75"]
        # Supplementary TRY truth table.  In particular, AC=1 and AUX=2
        # gives TRY=2 regardless of WRKY75 (the C driver has a different
        # branch for WRKY75=1,2).
        if ac == 0 or aux == 0:
            return 0
        if ac == 2 or aux == 2:
            return 2
        if ac == 1 and aux == 1:
            if wrky75 == 0:
                return 2
            if wrky75 == 1:
                return 1
        return 0
    if name == "ETC1":
        ac = s["AC"]
        aux = s["AUX"]
        if ac == 0 and aux == 2:
            return 1
        if ac == 1 and aux >= 1:
            return 1
        if ac == 2:
            return 1
        return 0
    if name == "TTG2":
        return int(s["AC"] != 0)
    if name == "GL2":
        return int(s["AC"] != 0)
    if name == "ZFP5":
        if s["ET"] == 0:
            return s["CK"]
        if s["ET"] == 1:
            return 1 if s["CK"] == 0 else 2
        # The table specifies ET=2 with CK=1,2 -> 2.  Extend that row to
        # CK=0, which is not specified, rather than leaving an undefined C
        # branch in the Boolean model.
        return 2
    if name == "SCM":
        return int(s["JKD"] == 1 and s["IC"] > 0 and s["AC"] < 2)
    if name == "AC":
        return ac_rule(s)
    if name == "IC":
        return ic_rule(s)
    raise KeyError(name)


REGULATORS = {
    "WER": ["SCM"],
    "MYB23": ["AC"],
    "GL3_EGL3": ["AC", "CPC"],
    "CPC": ["AC", "AUX", "WRKY75", "ZFP5"],
    "TRY": ["AC", "AUX", "WRKY75"],
    "ETC1": ["AC", "AUX"],
    "TTG2": ["AC"],
    "GL2": ["AC"],
    "ZFP5": ["ET", "CK"],
    "SCM": ["JKD", "AC", "IC"],
    "AC": ["GL3_EGL3", "WER", "MYB23", "TTG1", "TTG2", "IC"],
    "IC": ["CPC", "TRY", "ETC1"],
}


def make_multivalued():
    variables = []
    updates = {}
    for name, maximum, is_input in SPECS:
        variables.append({"name": name, "max_level": maximum, "input": is_input})
        if is_input:
            continue
        regulators = REGULATORS[name]
        table = []
        for values in itertools.product(*(range(SPEC[r][0] + 1) for r in regulators)):
            state = dict(zip(regulators, values))
            table.append({"inputs": list(values), "value": rule(name, state)})
        updates[name] = {"regulators": regulators, "table": table}
    return {
        "description": "Single-cell GRN from the authors' supplementary truth tables; see notes.md for sources and abstractions.",
        "encoding": {
            "type": "threshold",
            "valid_bit_pairs": ["00", "10", "11"],
            "invalid_bit_pair": "01",
            "invalid_decoded_level": 0,
            "meaning": "_b1 means level >= 1 and _b2 means level = 2; binary nodes have one bit.",
        },
        "variables": variables,
        "updates": updates,
    }


def bit_names(name):
    maximum = SPEC[name][0]
    return [name] if maximum == 1 else [name + "_b1", name + "_b2"]


def decode(name, bits):
    maximum = SPEC[name][0]
    if maximum == 1:
        return bits[0]
    b1, b2 = bits
    if b1 == 0 and b2 == 1:
        return 0
    return b1 + b2


def encode_value(name, value):
    if SPEC[name][0] == 1:
        return [value]
    return [int(value >= 1), int(value >= 2)]


# Quine--McCluskey minimization keeps the generated BNET readable.  There are
# at most nine input bits for any one rule in this model.
def prime_implicants(onset, n):
    terms = {tuple(bits) for bits in onset}
    primes = set()
    while terms:
        combined = set()
        used = set()
        by_pattern = {}
        for term in terms:
            by_pattern.setdefault(tuple(x == -1 for x in term), []).append(term)
        for group in by_pattern.values():
            for i, left in enumerate(group):
                for right in group[i + 1:]:
                    differences = [j for j in range(n) if left[j] != right[j]]
                    if len(differences) == 1:
                        j = differences[0]
                        if left[j] != -1 and right[j] != -1:
                            merged = list(left)
                            merged[j] = -1
                            merged = tuple(merged)
                            combined.add(merged)
                            used.add(left)
                            used.add(right)
        primes.update(terms - used)
        terms = combined
    return primes


def covers(term, assignment):
    return all(x == -1 or x == y for x, y in zip(term, assignment))


def minimize(onset, n):
    onset = {tuple(bits) for bits in onset}
    if not onset:
        return "false"
    if len(onset) == 2 ** n:
        return "true"
    primes = prime_implicants(onset, n)
    coverage = {p: {a for a in onset if covers(p, a)} for p in sorted(primes)}

    @lru_cache(maxsize=None)
    def solve(uncovered, available):
        uncovered = frozenset(uncovered)
        available = frozenset(available)
        if not uncovered:
            return ()
        # Branch on the hardest remaining minterm.
        counts = {a: sum(a in coverage[p] for p in available) for a in uncovered}
        a = min(uncovered, key=lambda x: (counts[x], x))
        options = sorted(p for p in available if a in coverage[p])
        best = None
        for p in options:
            rest = solve(uncovered - coverage[p], available - {p})
            candidate = (p,) + rest
            if best is None or len(candidate) < len(best):
                best = candidate
        return best

    selected = sorted(solve(frozenset(onset), frozenset(primes)))
    terms = []
    for term in selected:
        literals = []
        for i, value in enumerate(term):
            if value == -1:
                continue
            # The caller supplies names through a closure below.
            literals.append((i, value))
        terms.append(tuple(literals))
    return terms


def expression(terms, names):
    if isinstance(terms, str):
        return terms
    rendered = []
    for term in terms:
        literals = []
        for i, value in term:
            literals.append(names[i] if value == 1 else "!" + names[i])
        rendered.append(" & ".join(literals) if literals else "true")
    return " | ".join("(" + term + ")" if " & " in term else term for term in rendered)


def make_bnet(model):
    lines = []
    for variable in model["variables"]:
        name = variable["name"]
        if variable["input"]:
            continue
        update = model["updates"][name]
        regulators = update["regulators"]
        regulator_bits = [bit for r in regulators for bit in bit_names(r)]
        lookup = {tuple(entry["inputs"]): entry["value"] for entry in update["table"]}
        for output_index, output_name in enumerate(bit_names(name)):
            onset = []
            for assignment in itertools.product((0, 1), repeat=len(regulator_bits)):
                state = {}
                offset = 0
                for regulator in regulators:
                    count = len(bit_names(regulator))
                    state[regulator] = decode(regulator, assignment[offset:offset + count])
                    offset += count
                value = lookup[tuple(state[r] for r in regulators)]
                output_bits = encode_value(name, value)
                if output_bits[output_index]:
                    onset.append(assignment)
            terms = minimize(onset, len(regulator_bits))
            lines.append(output_name + ", " + expression(terms, regulator_bits))
    return "\n".join(lines) + "\n"


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    output.mkdir(parents=True, exist_ok=True)
    model = make_multivalued()
    (output / "source.multivalued.json").write_text(json.dumps(model, indent=2) + "\n")
    (output / "source.bnet").write_text(make_bnet(model))
    print(f"Wrote {len(model['variables'])} multi-valued nodes and {len(model['updates'])} update rules to {output}")


if __name__ == "__main__":
    main()
