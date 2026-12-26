### Modifications

The following changes have been made to make sure the regulatory graph is consistent with the network's update functions:

 - Regulation `IRF3_IRF7nucleus (S_289) -> IFNB1gene (S_185)` marked as non-essential.
 - Regulation `RELAp65_NFBK1p50nucleus (S_200) -> IFNB1gene (S_185)` marked as non-essential.
 - Regulation `ATF2 (S_170) -> IFNB1gene (S_185)` marked as non-essential.
 - Regulation `CBP (S_161) -> IFNB1gene (S_185)` marked as non-essential.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `External_Activator=1`, removes that merged source node, and changes 83 update functions (321 to 320 nodes).