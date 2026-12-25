### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `sporulation (S_6) -> glucose___PTS (S_40)` marked as non-essential.
 - Regulation `sigA (S_29) -> spo0A_p (S_60)` marked as non-essential.
 - Regulation `spoIIE (S_49) -> spoIIAB (S_63)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `cell_membrane -> glucose___PTS`
 - `spoIIE -> sigF`
