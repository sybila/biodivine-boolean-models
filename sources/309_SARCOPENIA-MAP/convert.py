#!/usr/bin/env python3
"""Convert the Sarcopenia Map JSON rules to the dataset's BNET format.

The source files are the unmodified files from sbi-rostock/AIR, directory
SarcopeniaMap.  The update-rule priority and initial-state inference mirror
SarcopeniaMap/fetchdata.js and SarcopeniaMap/Boolean.js.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ELEMENTS = json.loads((HERE / "source.elements.json").read_text())
RULES = json.loads((HERE / "source.boolean.json").read_text())

# These are the two disease inputs separated by fetchdata.js into dDO/dNOT.
DISEASES = {"s244", "s363"}
# Additional initial elements explicitly set by fetchdata.js.
ALWAYS_INITIAL = {"s28", "s4"}  # TMPRSS15 and endothelial integrity
# Elements explicitly removed from the initial set by fetchdata.js.
NOT_INITIAL = {"s224", "s7", "s11", "s5", "s60", "s43"}
# fetchdata.js marks these as storage nodes (glycogen and hepatic TAG).
KEEPSTATE = {
    key
    for key, element in ELEMENTS.items()
    if element["ids"].get("name") == "glycogen"
    or element["name"].lower() == "tag (liver)"
}


def initial_elements():
    """Reproduce the initial-element inference in fetchdata.js."""
    initial = set()
    for key, element in ELEMENTS.items():
        rule = RULES.get(key, {"DO": [], "NOT": []})
        disease_only_or_empty = not rule["DO"] or all(
            len(clause) == 1 and clause[0] in DISEASES
            for clause in rule["DO"]
        )
        if (
            disease_only_or_empty
            and rule["NOT"]
            and element["type"] != "FAMILY"
            and key not in DISEASES
        ):
            initial.add(key)

    # Elements needed as part of a multi-input AND rule are initially active
    # unless they are subunits of the target complex.
    for rule in RULES.values():
        for clause in rule["DO"]:
            if len(clause) > 1:
                for source in clause:
                    source_rule = RULES.get(source, {"DO": [], "NOT": []})
                    if (
                        not source_rule["DO"]
                        and ELEMENTS[source]["type"] != "FAMILY"
                        and source not in DISEASES
                    ):
                        initial.add(source)
    for key, rule in RULES.items():
        for clause in rule["DO"]:
            if len(clause) > 1:
                for source in clause:
                    if source in ELEMENTS[key]["subunits"]:
                        initial.discard(source)

    initial |= ALWAYS_INITIAL
    initial -= NOT_INITIAL
    return initial


def variable_names():
    """Make unique, BNET-safe names while retaining compartment information."""
    names = {}
    used = set()
    for key, element in ELEMENTS.items():
        base = re.sub(r"[^A-Za-z0-9_]+", "_", element["name"]).strip("_")
        base = re.sub(r"_+", "_", base)
        if not base or base[0].isdigit():
            base = "v_" + base
        name = base
        suffix = 2
        while name in used:
            name = f"{base}_{suffix}"
            suffix += 1
        names[key] = name
        used.add(name)
    return names


# A small Boolean expression tree used only to remove constant false/true
# branches.  This keeps the generated BNET readable without changing semantics.
def NOT(x):
    if isinstance(x, bool):
        return not x
    if isinstance(x, tuple) and x[0] == "not":
        return x[1]
    return ("not", x)


def AND(*args):
    flat = []
    for arg in args:
        if arg is False:
            return False
        if arg is True:
            continue
        if isinstance(arg, tuple) and arg[0] == "and":
            flat.extend(arg[1:])
        else:
            flat.append(arg)
    if not flat:
        return True
    if len(flat) == 1:
        return flat[0]
    # Remove duplicate operands and complementary pairs.
    result = []
    for arg in flat:
        if arg in result:
            continue
        if NOT(arg) in result:
            return False
        result.append(arg)
    return ("and", *result) if len(result) > 1 else result[0]


def OR(*args):
    flat = []
    for arg in args:
        if arg is True:
            return True
        if arg is False:
            continue
        if isinstance(arg, tuple) and arg[0] == "or":
            flat.extend(arg[1:])
        else:
            flat.append(arg)
    if not flat:
        return False
    if len(flat) == 1:
        return flat[0]
    result = []
    for arg in flat:
        if arg in result:
            continue
        if NOT(arg) in result:
            return True
        result.append(arg)
    return ("or", *result) if len(result) > 1 else result[0]


def render(x, parent_precedence=0):
    if x is True:
        return "true"
    if x is False:
        return "false"
    if isinstance(x, str):
        return x
    op = x[0]
    if op == "not":
        text = "!" + render(x[1], 3)
        precedence = 3
    else:
        precedence = 2 if op == "and" else 1
        separator = " & " if op == "and" else " | "
        text = separator.join(render(arg, precedence) for arg in x[1:])
    if precedence < parent_precedence:
        return "(" + text + ")"
    return text


def any_clause(clauses, names):
    expressions = []
    for clause in clauses:
        expressions.append(AND(*(names[source] for source in clause)))
    return OR(*expressions)


def convert():
    initial = initial_elements()
    names = variable_names()

    # A node with no incoming or outgoing rule is visualization-only in the
    # source application and is rejected by this repository's integrity check.
    connected = set()
    for target, rule in RULES.items():
        for sign in ("DO", "NOT"):
            for clause in rule[sign]:
                connected.add(target)
                connected.update(clause)
    removed = sorted(set(ELEMENTS) - connected, key=lambda key: int(key[1:]))

    lines = ["targets,factors"]
    functions = {}
    for key in ELEMENTS:
        if key in removed:
            continue
        rule = RULES.get(key, {"DO": [], "NOT": []})
        if not rule["DO"] and not rule["NOT"]:
            # A rule-less node occurs as a factor and is therefore declared as
            # a canonical free input by the BNET parser.
            continue

        # fetchdata.js moves clauses containing either disease to dDO/dNOT.
        ddo = [clause for clause in rule["DO"] if any(d in clause for d in DISEASES)]
        dnot = [clause for clause in rule["NOT"] if any(d in clause for d in DISEASES)]
        do = [clause for clause in rule["DO"] if not any(d in clause for d in DISEASES)]
        not_ = [clause for clause in rule["NOT"] if not any(d in clause for d in DISEASES)]

        # Boolean.js evaluates dNOT, dDO, NOT, DO, then the fallback in that
        # order.  Thus: !dNOT & (dDO | (!NOT & (DO | fallback))).
        a = any_clause(dnot, names)
        b = any_clause(ddo, names)
        c = any_clause(not_, names)
        d = any_clause(do, names)
        # A storage node retains its current Boolean state when no rule fires;
        # its integer storage levels are not directly representable in BNET.
        fallback = names[key] if key in KEEPSTATE else (key in initial)
        function = AND(NOT(a), OR(b, AND(NOT(c), OR(d, fallback))))
        functions[key] = function
        # Constant functions are canonical inputs.  Omitting the target line
        # also prevents AEON from manufacturing a spurious self-regulation.
        if not isinstance(function, bool):
            lines.append(f"{names[key]},{render(function)}")

    # Constant folding can make a rule-less input redundant (in this model,
    # probiotics).  Do not emit such an input as an isolated BNET variable.
    referenced_names = set()

    def collect_names(expression):
        if isinstance(expression, str):
            referenced_names.add(expression)
        elif isinstance(expression, tuple):
            for part in expression[1:]:
                collect_names(part)

    for function in functions.values():
        collect_names(function)
    represented = {
        key for key, function in functions.items() if not isinstance(function, bool)
    } | {
        key
        for key in ELEMENTS
        if key not in removed and names[key] in referenced_names
    }
    removed = sorted(set(ELEMENTS) - represented, key=lambda key: int(key[1:]))
    represented_names = {names[key] for key in represented}
    lines = [lines[0]] + [
        line for line in lines[1:] if line.split(",", 1)[0] in represented_names
    ]
    functions = {key: value for key, value in functions.items() if key in represented}

    return "\n".join(lines) + "\n", names, initial, functions, removed


if __name__ == "__main__":
    text, names, initial, functions, removed = convert()
    # BNET parsing infers regulatory constraints before sync.py's integrity
    # check.  Infer the valid graph here as well, removing regulations that
    # have become non-effective through Boolean simplification.
    from biodivine_aeon import BooleanNetwork

    text = BooleanNetwork.from_bnet(text).infer_valid_graph().to_bnet()
    (HERE / "source.bnet").write_text(text)
    print(f"Wrote {len(functions)} update rules; {len(removed)} elements omitted (disconnected or redundant).")
    print(f"Initial elements inferred: {len(initial)}; storage nodes: {sorted(KEEPSTATE)}")
