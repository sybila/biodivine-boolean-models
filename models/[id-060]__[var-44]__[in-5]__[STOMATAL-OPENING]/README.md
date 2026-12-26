# \[060\] STOMATAL-OPENING

 - Variables: 44
 - Inputs: 5
 - Regulations: 167
 - Publication: https://doi.org/10.1186/s12918-016-0327-7
 - Source: https://research.cellcollective.org/?dashboard=true#module/4932:1/stomatal-opening-model/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `FFA (S_10) -> Kout (S_5)` sign set to `unknown`.
 - Regulation `Kv (S_1) -> SO_2 (S_33)` sign set to `unknown`.
 - Regulation `PLD (S_39) -> PP1cc_3 (S_34)` sign set to `unknown`.
 - Regulation `PLD_high (S_47) -> PP1cc_3 (S_34)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `ABA -> AnionCh`
 - `ABA -> Kin`
 - `ABI1 -> AnionCh`
 - `AnionCh -> Kc`
 - `AnionCh -> PMV_neg`
 - `AnionCh -> PMV_pos_`
 - `BL -> PP1cc_2`
 - `CO2_high -> Ci`
 - `Cac_high -> AnionCh`
 - `Cac_high -> PMV_neg`
 - `Cac_high -> PMV_pos_`
 - `Ci -> AnionCh`
 - `Ci -> Kin`
 - `Ci -> PK_1`
 - `Ci_sup -> AnionCh`
 - `Ci_sup -> Kin`
 - `Ci_sup -> PK_1`
 - `FFA -> HATPase_1`
 - `FFA -> HATPase_2`
 - `FFA -> HATPase_3`
 - `FFA -> Kin`
 - `HATPase_1 -> PMV_neg`
 - `HATPase_1 -> PMV_pos_`
 - `HATPase_2 -> PMV_neg`
 - `HATPase_2 -> PMV_pos_`
 - `HATPase_3 -> PMV_neg`
 - `HATPase_3 -> PMV_pos_`
 - `KEV -> PMV_pos_`
 - `PK_1 -> HATPase_1`
 - `PK_2 -> HATPase_1`
 - `PK_3 -> HATPase_1`
 - `PLA2 -> HATPase_3`
 - `PLD -> PP1cc_2`
 - `PMV_pos_ -> PMV_neg`
 - `phot1_complex -> AnionCh`
 - `phot1_complex -> PP1cc_2`

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It encodes the `CO2_high`/`CO2` constraint in four update functions; four update functions differ.


### Model citation

```
@article{bbm-060,
  title={Analysis of a dynamic model of guard cell signaling reveals the stability of signal propagation},
  author={Gan, Xiao and Albert, R{\'e}ka},
  journal={BMC systems biology},
  volume={10},
  number={1},
  pages={1--14},
  year={2016},
  publisher={Springer}
}
```

