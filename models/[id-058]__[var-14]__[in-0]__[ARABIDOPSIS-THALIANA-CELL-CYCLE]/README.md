# \[058\] ARABIDOPSIS-THALIANA-CELL-CYCLE

 - Variables: 14
 - Inputs: 0
 - Regulations: 66
 - Publication: https://doi.org/10.1371/journal.pcbi.1004486
 - Source: https://research.cellcollective.org/?dashboard=true#module/4837:1/arabidopsis-thaliana-cell-cycle/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `CYCA2_3 (S_11) -> KRP1 (S_10)` sign set to `unknown`.
 - Regulation `SCF (S_12) -> KRP1 (S_10)` sign set to `unknown`.
 - Regulation `KRP1 (S_10) -> E2Fc (S_13)` sign set to `unknown`.
 - Regulation `CYCD3_1 (S_6) -> E2Fc (S_13)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `CDKB1_1 -> E2Fa`
 - `CYCA2_3 -> E2Fa`
 - `CYCD3_1 -> E2Fe`
 - `E2Fa -> E2Fa`
 - `E2Fb -> E2Fe`
 - `E2Fc -> E2Fe`
 - `KRP1 -> E2Fe`
 - `MYB77 -> E2Fe`
 - `RBR -> E2Fe`


### Model citation

```
@article{bbm-058,
  title={A dynamic gene regulatory network model that recovers the cyclic behavior of Arabidopsis thaliana cell cycle},
  author={Ortiz-Guti{\'e}rrez, Elizabeth and Garc{\'\i}a-Cruz, Karla and Azpeitia, Eugenio and Castillo, Aaron and S{\'a}nchez, Mar{\'\i}a de la Paz and {\'A}lvarez-Buylla, Elena R},
  journal={PLoS computational biology},
  volume={11},
  number={9},
  pages={e1004486},
  year={2015},
  publisher={Public Library of Science San Francisco, CA USA}
}
```

