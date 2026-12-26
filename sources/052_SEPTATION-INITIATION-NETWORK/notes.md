### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `dma1 (S_11) -> plo1 (S_13)` sign set to `unknown`.
 - Regulation `ppc89 (S_19) -> SIP (S_17)` sign set to `unknown`.
 - Regulation `plo1 (S_13) -> byr4 (S_21)` sign set to `unknwon`.
 - Regulation `cdc11 (S_29) -> sid2 (S_28)` marked as non-essential.
 - Regulation `SIP (S_17) -> sid2 (S_28)` marked as non-essential.
 - Regulation `flp1 (S_8) -> cdc11 (S_29)` marked as non-essential.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It applies the publication constants and CDK constraints, removes `cdk_0`, and changes `sid2_mob1`; nine update functions differ (31 to 30 nodes).
