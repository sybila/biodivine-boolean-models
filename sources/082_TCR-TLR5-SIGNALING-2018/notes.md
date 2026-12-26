### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `CD28`, `TCR`, `TCR5`.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 18 inactive declared edges: `AP1 -> AP1`; `Akt -> MAP2K3`; `CCBLp -> ZAP70`; `CD28 -> LCK`; `CD28p -> ZAP70`; `CD6p -> VAV1`; `CREB1 -> PICytokines`; `CSK -> LCKr`; `DGKZ -> DAG`; `DUSP -> ERK`; `GSK3b -> CREB1`; `GSK3b -> NFAT`; `NFkB -> NFKBIA`; `NFkB -> NFkB`; `PTPN22 -> LCK`; `PTPN22 -> VAV1`; `PTPN22 -> ZAP70`; `PTPN6 -> LCK`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.
