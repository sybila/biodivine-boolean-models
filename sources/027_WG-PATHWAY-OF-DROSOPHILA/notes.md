### Modifications

The following regulations were modified to ensure that the update functions align correspond to the regulatory graph:

 - Regulation `APC (S_17) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Proteasome (S_16) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Axin (S_5) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Slmb (S_19) -> Arm (S_8)` sign set to `unknown`.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 2 inactive declared edges: `Dally -> Wg` and `Dlp -> Wg`. `Wg` is a rule-less input, so these incoming edges cannot change its update function. More generally, inactive edges may be omitted by Boolean export or minimization.