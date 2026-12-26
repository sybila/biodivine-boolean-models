### Modifications

The model is given without modifications.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `AceticAcid -> Apoptosis`
 - `BIR1 -> Apoptosis`
 - `DNA_Frag -> Apoptosis`
 - `FVY10 -> Apoptosis`
 - `H2O2 -> Apoptosis`
 - `POR1_2 -> Apoptosis`
 - `PTP2 -> HOG1`
 - `PTP2 -> SLT2`
 - `PTP3 -> HOG1`
 - `ROS_CYT -> Apoptosis`
 - `SDP1 -> SLT2`
 - `SNO1 -> Apoptosis`
 - `Stress -> SLT2`
 - `YCA1 -> Apoptosis`

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `HK=1`, removes `HK`, and changes 16 update functions (73 to 72 nodes).
