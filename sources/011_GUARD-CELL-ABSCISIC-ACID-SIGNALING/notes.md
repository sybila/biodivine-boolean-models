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

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `ABH1`, `ERA1`, and `GCR1` to 1; three update functions differ.
