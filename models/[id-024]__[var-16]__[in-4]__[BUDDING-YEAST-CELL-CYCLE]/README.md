# \[024\] BUDDING-YEAST-CELL-CYCLE

 - Variables: 16
 - Inputs: 4
 - Regulations: 42
 - Publication: https://doi.org/10.1371/journal.pone.0045780
 - Source: https://research.cellcollective.org/?dashboard=true#module/2404:1/budding-yeast-cell-cycle/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The following regulations were modified to ensure consistency of update functions with the regulatory graph:

 - Regulation `Cdc14 (S_12) -> Sic1 (S_3)` sign set to `unknown`.
 - Regulation `Start (S_9) -> Whi5 (S_14)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Cdc20 -> Clb2`
 - `Cdh1 -> Clb2`


### Model citation

```
@article{bbm-024,
  title={Ergodic Sets as Cell Phenotype of Budding Yeast Cell Cycle},
  author={Robert G. Todd and Tom{\'a}{\vs} Helikar},
  journal={PLoS ONE},
  year={2012},
  volume={7},
  url={https://api.semanticscholar.org/CorpusID:17537524}
}
```

