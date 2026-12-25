# \[011\] GUARD-CELL-ABSCISIC-ACID-SIGNALING

 - Variables: 40
 - Inputs: 4
 - Regulations: 78
 - Publication: https://doi.org/10.1371/journal.pbio.0040312
 - Source: https://research.cellcollective.org/?dashboard=true#module/2161:1/guard-cell-abscisic-acid-signaling/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The following changes have been made to make sure the regulatory graph is consistent with the network's update functions:

 - Regulation `NO (S_23) -> KOUT (S_11)` sign set to `unknown`.
 - Regulation `pH (S_31) -> KAP (S_35)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `ABH1 -> CaIM`
 - `AnionEM -> Depolar`
 - `Ca2_c -> Depolar`
 - `ERA1 -> CaIM`
 - `HTPase -> Depolar`
 - `KEV -> Depolar`
 - `KOUT -> Depolar`


### Model citation

```
@article{bbm-011,
  title={Predicting essential components of signal transduction networks: a dynamic model of guard cell abscisic acid signaling},
  author={Li, Song and Assmann, Sarah M and Albert, R{\'e}ka},
  journal={PLoS Biol},
  volume={4},
  number={10},
  pages={e312},
  year={2006},
  publisher={Public Library of Science}
}
```

