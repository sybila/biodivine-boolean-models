# \[039\] HIV-1-INTERACTIONS-WITH-T-CELL-SIGNALING

 - Variables: 124
 - Inputs: 14
 - Regulations: 368
 - Publication: https://doi.org/10.1093/bioinformatics/btu787
 - Source: https://research.cellcollective.org/?dashboard=true#module/2738:1/hiv1-interactions-with-t-cell-signalling-pathway/1
 - Keywords: cell-collective, grn-principles, curated, repaired


### Modifications

The following regulations were modified to ensure the update functions are consistent with the regulatory graph:

 - Regulation `API (S_110) -> DNA (S_7)` marked as non-essential.
 - Regulation `FOXO3 (S_130) -> DNA (S_7)` marked as non-essential.
 - Regulation `vpr (S_104) -> DNA (S_7)` marked as non-essential.
 - Regulation `PI3K (S_77) -> BAD (S_14)` marked as non-essential.
 - Regulation `PAK (S_89) -> BAD (S_14)` marked as non-essential.
 - Regulation `nef (S_43) -> BAD (S_14)` marked as non-essential.
 - Regulation `AKT (S_36) -> BAD (S_14)` marked as non-essential.
 - Regulation `MAPK14_p38 (S_8) -> PXN (S_54)` marked as non-essential.
 - Regulation `ITK (S_19) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `CBL (S_41) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `LCP2_SLP76 (S_116) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `VAV1 (S_122) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `ZAP70 (S_37) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `Rik (S_46) -> PLCy1 (S_65)` marked as non-essential.
 - Regulation `BCAR1 (S_107) -> MAP4K1_Hpk1 (S_131)` marked as non-essential.
 - Regulation `PXN (S_54) -> MAP4K1_Hpk1 (S_131)` marked as non-essential.
 - Regulation `PTK2B_Pyk2 (S_115) -> MAP4K1_Hpk1 (S_131)` marked as non-essential.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `PAK -> BAD`
 - `gp120 -> LCK`
 - `gp160 -> CD4`

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes 12 nodes to their publication values; 12 update functions differ.


### Model citation

```
@article{bbm-039,
  title={A logical model of HIV-1 interactions with the T-cell activation signalling pathway},
  author={Oyeyemi, Oyebode J and Davies, Oluwafemi and Robertson, David L and Schwartz, Jean-Marc},
  journal={Bioinformatics},
  volume={31},
  number={7},
  pages={1075--1083},
  year={2015},
  publisher={Oxford University Press}
}
```

