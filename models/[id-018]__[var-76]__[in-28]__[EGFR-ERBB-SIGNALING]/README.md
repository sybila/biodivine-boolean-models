# \[018\] EGFR-ERBB-SIGNALING

 - Variables: 76
 - Inputs: 28
 - Regulations: 226
 - Publication: https://doi.org/10.1371/journal.pcbi.1000438
 - Source: https://research.cellcollective.org/?dashboard=true#module/2309:1/egfr--erbb-signaling/1
 - Keywords: cell-collective, curated


### Modifications

The following regulations were modified to ensure consistency of update functions with the regulatory graph:

 - Regulation `akt (S_81) -> gsk3 (S_56)` sign set to `unknown`.
 - Regulation `akt (S_81) -> bad (S_74)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `shp1d -> erbb11`

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes 15 nodes to their publication values; 15 update functions differ.


### Model citation

```
@article{bbm-018,
  title={The logic of {EGFR/ErbB} signaling: theoretical properties and analysis of high-throughput data},
  author={Samaga, Regina and Saez-Rodriguez, Julio and Alexopoulos, Leonidas G and Sorger, Peter K and Klamt, Steffen},
  journal={PLoS computational biology},
  volume={5},
  number={8},
  pages={e1000438},
  year={2009},
  publisher={Public Library of Science San Francisco, USA}
}
```

