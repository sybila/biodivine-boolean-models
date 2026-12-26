# \[324\] DENITRIFICATION-PSEUDOMONAS-AERUGINOSA

 - Variables: 25
 - Inputs: 3
 - Regulations: 100
 - Publication: https://doi.org/10.1371/journal.pone.0118235
 - Source: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118235
 - Keywords: curated, multi-valued


### Source and reconstruction

The paper specifies the denitrification network in Table 3, gives polynomial update functions in S1 Text, and gives modified transition tables for Dnr, NirQ, nar and NO2 in S2–S5 Tables. `source.multivalued.sbml` is a direct transition-table encoding of those published functions. The original XLS and text supplements are retained as `source.raw.*` files.

The model contains all 15 components listed in Table 3 plus the three free external inputs O2, PO4 and NO3. The paper's prose mentions 14 variables, but Table 3 contains 15 rows; all Table 3 rows are retained. Ternary components use levels 0 (low), 1 (medium) and 2 (high).

### Booleanization

`source.sbml` and `source.booleanized.sbml` use the Van Ham encoding from BioLQM: a ternary component with levels 0, 1, 2 is encoded as 00, 10, 11 in its two Boolean components (`_b1`, `_b2`). BioLQM's Booleanization prevents transitions into non-admissible encodings and makes non-admissible states gardens of Eden. The original multi-valued representation is retained in `source.multivalued.sbml`.

### Modifications

No biological update rules were changed. As in the paper, the current state of each ternary component is included in its transition table to prevent direct jumps between low (0) and high (2); these current-state dependencies are not intended as biological autoregulation. External inputs have no update rules.


### Model citation

```
@article{bbm-324,
  title={A network biology approach to denitrification in Pseudomonas aeruginosa},
  author={Arat, Seda and Bullerjahn, George S. and Laubenbacher, Reinhard},
  journal={PLoS One},
  volume={10},
  number={2},
  pages={e0118235},
  year={2015},
  publisher={Public Library of Science},
  doi={10.1371/journal.pone.0118235}
}

```

