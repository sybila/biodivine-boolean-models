### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `Acidosis`, `Androgen`, `Carcinogen`, `EGF`, `FGF`, `Hypoxia`, `Nutrients`, `SPOP`, `TGFb`, `TNFalpha`, `fused_event`.

### Declared and effective regulators

The symbolic audit of the original `source.raw.zginml` found 28 inactive declared edges: `AR_ERG -> EMT`; `ATM -> E2F1`; `ATR -> E2F1`; `BMP2 -> SHH`; `Carcinogen -> p53`; `Caspase3 -> BAD`; `EGFR -> EGFR`; `EP300 -> BRCA1`; `ERK -> EGFR`; `ETS1 -> BCL2`; `EZH2 -> Invasion`; `FGFR3 -> PTEN`; `FGFR3 -> RAS`; `FOXA1 -> E2F1`; `GLI -> WNT`; `HIF1 -> TGFBR`; `MEK1_2 -> IDH1`; `NKX3_1 -> AR_ERG`; `PDK1 -> AKT`; `PKC -> EGFR`; `PTEN -> PIP3`; `ROS -> DNA_Damage`; `RUNX2 -> FGFR3`; `Rheb -> mTORC1`; `SHH -> AKT`; `Slug -> RUNX2`; `TGFBR -> RAS`; `beta_catenin -> EMT`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization. The separate `source.ginml` file has 431 declared edges and no inactive edges under the same audit.
