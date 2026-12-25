# \[071\] CASTRATION-RESISTANT-PROSTATE-CANCER

 - Variables: 28
 - Inputs: 14
 - Regulations: 51
 - Publication: https://doi.org/10.1186/s12859-017-1522-2
 - Source: https://research.cellcollective.org/?dashboard=true#module/8048:1/treatment-of-castrationresistant-prostate-cancer/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `AZD5363 (S_34) -> TSC_1_2 (S_2)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `NKX3_1 -> AKT`
 - `PDPK1 -> AKT`
 - `PTEN -> AKT`


### Model citation

```
@article{bbm-071,
  title={Towards targeted combinatorial therapy design for the treatment of castration-resistant prostate cancer},
  author={Arshad, Osama Ali and Datta, Aniruddha},
  journal={BMC bioinformatics},
  volume={18},
  number={4},
  pages={5--15},
  year={2017},
  publisher={BioMed Central}
}

```

