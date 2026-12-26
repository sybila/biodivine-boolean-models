### Source and reconstruction

The paper specifies the denitrification network in Table 3, gives polynomial update functions in S1 Text, and gives modified transition tables for Dnr, NirQ, nar and NO2 in S2–S5 Tables. `source.multivalued.sbml` is a direct transition-table encoding of those published functions. The original XLS and text supplements are retained as `source.raw.*` files.

The model contains all 15 components listed in Table 3 plus the three free external inputs O2, PO4 and NO3. The paper's prose mentions 14 variables, but Table 3 contains 15 rows; all Table 3 rows are retained. Ternary components use levels 0 (low), 1 (medium) and 2 (high).

### Booleanization

`source.sbml` and `source.booleanized.sbml` use the Van Ham encoding from BioLQM: a ternary component with levels 0, 1, 2 is encoded as 00, 10, 11 in its two Boolean components (`_b1`, `_b2`). BioLQM's Booleanization prevents transitions into non-admissible encodings and makes non-admissible states gardens of Eden. The original multi-valued representation is retained in `source.multivalued.sbml`.

### Modifications

No biological update rules were changed. As in the paper, the current state of each ternary component is included in its transition table to prevent direct jumps between low (0) and high (2); these current-state dependencies are not intended as biological autoregulation. External inputs have no update rules.
