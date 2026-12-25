### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `CYCA2_3 (S_11) -> KRP1 (S_10)` sign set to `unknown`.
 - Regulation `SCF (S_12) -> KRP1 (S_10)` sign set to `unknown`.
 - Regulation `KRP1 (S_10) -> E2Fc (S_13)` sign set to `unknown`.
 - Regulation `CYCD3_1 (S_6) -> E2Fc (S_13)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `CDKB1_1 -> E2Fa`
 - `CYCA2_3 -> E2Fa`
 - `CYCD3_1 -> E2Fe`
 - `E2Fa -> E2Fa`
 - `E2Fb -> E2Fe`
 - `E2Fc -> E2Fe`
 - `KRP1 -> E2Fe`
 - `MYB77 -> E2Fe`
 - `RBR -> E2Fe`
