### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `Param_HealthyState10 (S_136) -> Param_HealthyState11 (S_100)` sign set to `unknown`.
 - Regulation `Cell_Treg_PF (S_77) -> Cell_NK_PF (S_113)` sign set to `unknown`.
 - Regulation `IL13 (S_65) -> Cell_Macrophage_Helminth (S_125)` marked as non-essential.
 - Regulation `IL4 (S_59) -> Cell_Macrophage_Helminth (S_125)` marked as non-essential.
 - Regulation `O2 (S_151) -> Merozoites_PF (S_132)` marked as non-essential.
 - Regulation `Cell_B_PF (S_138) -> Merozoites_PF (S_132)` sign set to `unknown`.
 - Regulation `NO (S_82) -> Merozoites_PF (S_132)` marked as non-essential.
 - Regulation `Cell_Th1_PF (S_133) -> Cell_Th1_PF (S_133)` sign set to `unknown`.
 - Regulation `Cell_CD4_Naive (S_49) -> PV_HIV (S_153)` sign set to `unknown`.
 - Regulation `Cell_CD8_Mtb (S_160) -> Rep_Mtb (S_154)` sign set to `unknown`.
 - Regulation `Cell_Th1_Mtb (S_105) -> Rep_Mtb (S_154)` sign set to `unknown`.
 - Regulation `Cell_CD8_Naive (S_155) -> Cell_CD8_Naive (S_155)` marked as non-essential.
 - Regulation `Cell_CD4_Naive (S_49) -> Cell_CD8_Mtb (S_160)` marked as non-essential.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Cell_CD8_Naive -> Cell_CD8_Naive`
 - `Cell_Macrophage_PF -> Merozoites_PF`
 - `Merozoites_PF -> Cell_Erythrocyte_PF`
