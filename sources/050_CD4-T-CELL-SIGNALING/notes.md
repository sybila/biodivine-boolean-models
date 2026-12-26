### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `RUNX3 (S_134) -> IL4 (S_75)` sign set to `unknown`.
 - Regulation `FOXP3 (S_158) -> IL17 (S_102)` sign set to `unknown`.
 - Regulation `RORGT (S_42) -> FOXP3 (S_158)` sign set to `unknown`.
 - Regulation `STAT6 (S_114) -> IL2 (S_176)` sign set to `unknown`.
 - Regulation `NFKB (S_164) -> IL2 (S_176)` sign set to `unknown`.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `CAV1_ACTIVATOR=0`; one update function differs.
