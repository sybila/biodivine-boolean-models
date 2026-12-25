# \[010\] CARDIAC-DEVELOPMENT

 - Variables: 13
 - Inputs: 2
 - Regulations: 37
 - Publication: https://doi.org/10.1371/journal.pone.0046798
 - Source: https://research.cellcollective.org/?dashboard=true#module/2136:1/cardiac-development/1
 - Keywords: cell-collective, curated, repaired


### Modifications

To ensure inputs are represented canonically in all models, identity regulation function was removed from the constant variable `exogen_CanWnt_I (S_13)`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Mesp1 -> Tbx5`
 - `Tbx5 -> Tbx5`


### Model citation

```
@article{bbm-010,
  title={A boolean model of the cardiac gene regulatory network determining first and second heart field identity},
  author={Herrmann, Franziska and Gro{\ss}, Alexander and Zhou, Dao and Kestler, Hans A and K{\"u}hl, Michael},
  journal={PloS one},
  volume={7},
  number={10},
  pages={e46798},
  year={2012},
  publisher={Public Library of Science}
}
```

