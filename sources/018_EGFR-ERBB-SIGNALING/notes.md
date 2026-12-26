### Modifications

The following regulations were modified to ensure consistency of update functions with the regulatory graph:

 - Regulation `akt (S_81) -> gsk3 (S_56)` sign set to `unknown`.
 - Regulation `akt (S_81) -> bad (S_74)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `shp1d -> erbb11`

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes 15 nodes to their publication values; 15 update functions differ.
