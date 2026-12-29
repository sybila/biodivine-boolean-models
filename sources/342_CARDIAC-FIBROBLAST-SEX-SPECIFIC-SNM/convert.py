#!/usr/bin/env python3
"""Convert Supplementary Table S1 from Netflux rules to BNET.

The source workbook is the unmodified supplementary file from Watts et al.
(2023), DOI 10.1038/s41598-023-44440-9. Requires openpyxl and biodivine-aeon.
"""

from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
WORKBOOK = HERE / "source.netflux.xlsx"
OUTPUT = HERE / "source.bnet"


def convert():
    sheet = load_workbook(WORKBOOK, data_only=True, read_only=True).worksheets[0]
    rows = list(sheet.iter_rows(values_only=True))
    species_start = next(
        i for i, row in enumerate(rows) if str(row[0]).strip() == "Species"
    )
    reactions_start = next(
        i for i, row in enumerate(rows) if str(row[0]).strip() == "Reactions"
    )

    # The row after each section title contains column names. Species IDs are
    # in column B; reaction IDs and rules are in columns B and C.
    species = [
        str(row[1]).strip()
        for row in rows[species_start + 2 : reactions_start]
        if row[1] is not None
    ]
    assert len(species) == len(set(species)) == 132
    known_species = set(species)

    rules_by_target = defaultdict(list)
    input_species = set()
    used_species = set()
    reaction_count = 0
    for row in rows[reactions_start + 2 :]:
        if row[1] is None:
            continue
        reaction_count += 1
        rule = str(row[2]).strip()
        lhs, target = (part.strip() for part in rule.split("=>"))
        assert target in known_species, (row[1], target)

        reactants = []
        if lhs:
            # Netflux recognizes all reactants in a rule and combines them
            # with AND. Both '&' and the isolated '+' in r165 separate two
            # reactants; '+' has no independent OR semantics in Netflux.
            for token in lhs.replace("+", "&").split("&"):
                token = token.strip()
                negative = token.startswith("!")
                name = token[1:].strip() if negative else token
                assert name in known_species, (row[1], name)
                reactants.append((name, negative))
                used_species.add(name)

        used_species.add(target)
        if reactants:
            rules_by_target[target].append(reactants)
        else:
            # A reactant-free rule is an external input in Netflux. BBM's
            # canonical representation makes these nodes free inputs.
            input_species.add(target)

    assert reaction_count == 202
    assert len(input_species) == 11
    assert set(rules_by_target) | input_species == known_species
    assert used_species == known_species

    lines = ["targets,factors"]
    for target in species:
        if target in input_species:
            continue
        expressions = []
        for reactants in rules_by_target[target]:
            terms = [
                ("!" if negative else "") + name
                for name, negative in reactants
            ]
            expression = " & ".join(terms)
            if len(terms) > 1:
                expression = "(" + expression + ")"
            expressions.append(expression)
        expression = " | ".join(expressions)
        lines.append(f"{target},{expression}")

    return "\n".join(lines) + "\n", len(rules_by_target), len(input_species)


if __name__ == "__main__":
    from biodivine_aeon import BooleanNetwork

    text, regulated_count, input_count = convert()
    text = BooleanNetwork.from_bnet(text).infer_valid_graph().to_bnet()
    OUTPUT.write_text(text)
    print(
        f"Wrote {regulated_count} update rules and {input_count} free inputs "
        f"({regulated_count + input_count} species total) to {OUTPUT.name}."
    )
