### Modifications

The identity update function of the following variable is erased, since it is effectively an input: `TLR5`.

### Declared and effective regulators

The symbolic audit of `source.raw.zginml` found 9 inactive declared edges: `AP1 -> AP1`; `Akt -> MAP2K3`; `CREB1 -> PICytokines`; `DUSP -> ERK`; `DUSP -> JNK`; `DUSP -> P38a`; `NFkB -> NFKBIA`; `NFkB -> NFkB`; `TNFAIP3 -> IKBKB`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.
