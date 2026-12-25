### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `Gap (S_4) -> Ras (S_23)` marked as non-essential.
 - Regulation `Sty (S_9) -> Ras (S_23)` marked as non-essential.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Gap -> Ras`
 - `Sty -> Ras`
