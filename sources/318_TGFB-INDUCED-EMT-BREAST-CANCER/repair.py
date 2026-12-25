#!/usr/bin/env python3
"""Make the supplied SBML's regulatory constraints consistent with its rules.

The update functions, variables, and regulations are preserved. Regulations that AEON
finds to be non-essential are retained but marked as such, rather than removed.
"""

from copy import copy
from pathlib import Path

from biodivine_aeon import AsynchronousGraph, BooleanNetwork


HERE = Path(__file__).resolve().parent
raw = BooleanNetwork.from_sbml((HERE / "source.raw.sbml").read_text())
inferred = raw.infer_valid_graph()


def regulation_key(model, regulation):
    return (
        model.get_variable_name(regulation["source"]),
        model.get_variable_name(regulation["target"]),
    )


inferred_constraints = {
    regulation_key(inferred, regulation): (
        regulation["sign"],
        regulation["essential"],
    )
    for regulation in inferred.regulations()
}

model = copy(raw)
for regulation in list(model.regulations()):
    key = regulation_key(model, regulation)
    old_constraints = (regulation["sign"], regulation["essential"])
    if key in inferred_constraints:
        new_constraints = inferred_constraints[key]
    else:
        # Keep non-effective regulations in the graph, but make them non-essential.
        new_constraints = (regulation["sign"], False)

    if new_constraints != old_constraints:
        regulation["sign"], regulation["essential"] = new_constraints
        model.ensure_regulation(regulation)

errors = model.check_regulation_constraints()
if errors:
    raise RuntimeError("Inconsistent regulatory constraints: " + "\n".join(errors))
AsynchronousGraph(model)

(HERE / "source.sbml").write_text(model.to_sbml())
print(
    f"Wrote source.sbml with {model.variable_count()} variables and "
    f"{len(model.regulations())} regulations."
)
