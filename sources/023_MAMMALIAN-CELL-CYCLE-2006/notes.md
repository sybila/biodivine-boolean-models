### Modifications

To ensure network inputs are canonically represented, the auto-regulated identity update function of `CycD (S_5)` has been removed.

Additionally, the following regulations were modified to ensure consistency of update functions with the regulatory graph:

 - Regulation `UbcH10 (S_10) -> CycA (S_7)` sign set to `unknown`.
 - Regulation `CycE (S_2) -> p27 (S_9)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Cdh1 -> UbcH10`

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 4 inactive declared edges: `CycA -> CycE`; `CycE -> CycE`; `cdh1 -> Cdc20`; `p27 -> CycE`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.
