### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `AZD5363 (S_34) -> TSC_1_2 (S_2)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `NKX3_1 -> AKT`
 - `PDPK1 -> AKT`
 - `PTEN -> AKT`
