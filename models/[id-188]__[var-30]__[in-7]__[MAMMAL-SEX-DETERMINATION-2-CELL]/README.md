# \[188\] MAMMAL-SEX-DETERMINATION-2-CELL

 - Variables: 30
 - Inputs: 7
 - Regulations: 132
 - Publication: http://dx.doi.org/10.1186/s12918-016-0282-3
 - Source: http://ginsim.org/model/sex_determination_mammals
 - Keywords: ginsim, curated, multi-valued


### Modifications

The model is provided without modifications.

### Rule conflicts

The following reachable assignments have overlapping output levels. They are reported as conflicts and excluded from edge-toggle witnesses:
- Sox9_p: outputs (1, 2) at {'Foxl2_p': 0, 'Sf1_p': 1, 'b-cat_p': 0, 'Sry_p': 0, 'Sox9_p': 2}, interaction mask 34
- Sox9_p: outputs (1, 2) at {'Foxl2_p': 0, 'Sf1_p': 2, 'b-cat_p': 0, 'Sry_p': 0, 'Sox9_p': 2}, interaction mask 34
- Sox9_c: outputs (1, 2) at {'Foxl2_c': 0, 'Sox9_c': 2, 'b-cat_c': 0, 'Sry_c': 0, 'Sf1_c': 1}, interaction mask 34
- Sox9_c: outputs (1, 2) at {'Foxl2_c': 0, 'Sox9_c': 2, 'b-cat_c': 0, 'Sry_c': 0, 'Sf1_c': 2}, interaction mask 34

### Model citation

```
@article{bbm-188,
  title={Primary sex determination of placental mammals: a modelling study uncovers dynamical developmental constraints in the formation of Sertoli and granulosa cells},
  author={S{\'a}nchez, Lucas and Chaouiya, Claudine},
  journal={BMC systems biology},
  volume={10},
  number={1},
  pages={1--11},
  year={2016},
  publisher={BioMed Central}
}

```

