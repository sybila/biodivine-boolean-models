### Modifications

The following regulations were modified to ensure that the update functions align correspond to the regulatory graph:

 - Regulation `CKI (S_17) -> Clb5 (S_16)` marked as non-essential.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 2 inactive declared edges: `CKI -> Clb5` and `SMBF -> CKI`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.