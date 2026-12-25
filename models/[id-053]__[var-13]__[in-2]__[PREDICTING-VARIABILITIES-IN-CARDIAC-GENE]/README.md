# \[053\] PREDICTING-VARIABILITIES-IN-CARDIAC-GENE

 - Variables: 13
 - Inputs: 2
 - Regulations: 37
 - Publication: https://doi.org/10.1371/journal.pone.0131832
 - Source: https://research.cellcollective.org/?dashboard=true#module/4706:1/predicting-variabilities-in-cardiac-gene/1
 - Keywords: cell-collective, curated, repaired


### Modifications

Removed identity update function of `exogen_CanWnt_I (S_2)` which is effectively an input.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Mesp1_ -> Tbx5`
 - `Tbx5 -> Tbx5`


### Model citation

```
@article{bbm-053,
  title={Predicting variabilities in cardiac gene expression with a boolean network incorporating uncertainty},
  author={Grieb, Melanie and Burkovski, Andre and Str{\"a}ng, J Eric and Kraus, Johann M and Gro{\ss}, Alexander and Palm, G{\"u}nther and K{\"u}hl, Michael and Kestler, Hans A},
  journal={PLoS One},
  volume={10},
  number={7},
  pages={e0131832},
  year={2015},
  publisher={Public Library of Science San Francisco, CA USA}
}
```

