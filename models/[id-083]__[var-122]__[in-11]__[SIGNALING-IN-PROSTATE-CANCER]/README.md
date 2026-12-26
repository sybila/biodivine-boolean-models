# \[083\] SIGNALING-IN-PROSTATE-CANCER

 - Variables: 122
 - Inputs: 11
 - Regulations: 420
 - Publication: https://doi.org/10.7554/eLife.72626
 - Source: http://ginsim.org/node/252
 - Keywords: ginsim, curated, repaired


### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `Acidosis`, `Androgen`, `Carcinogen`, `EGF`, `FGF`, `Hypoxia`, `Nutrients`, `SPOP`, `TGFb`, `TNFalpha`, `fused_event`.

### Declared and effective regulators

The symbolic audit of the original `source.raw.zginml` found 28 inactive declared edges: `AR_ERG -> EMT`; `ATM -> E2F1`; `ATR -> E2F1`; `BMP2 -> SHH`; `Carcinogen -> p53`; `Caspase3 -> BAD`; `EGFR -> EGFR`; `EP300 -> BRCA1`; `ERK -> EGFR`; `ETS1 -> BCL2`; `EZH2 -> Invasion`; `FGFR3 -> PTEN`; `FGFR3 -> RAS`; `FOXA1 -> E2F1`; `GLI -> WNT`; `HIF1 -> TGFBR`; `MEK1_2 -> IDH1`; `NKX3_1 -> AR_ERG`; `PDK1 -> AKT`; `PKC -> EGFR`; `PTEN -> PIP3`; `ROS -> DNA_Damage`; `RUNX2 -> FGFR3`; `Rheb -> mTORC1`; `SHH -> AKT`; `Slug -> RUNX2`; `TGFBR -> RAS`; `beta_catenin -> EMT`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization. The separate `source.ginml` file has 431 declared edges and no inactive edges under the same audit.


### Model citation

```
@article{bbm-083,
  title={Patient-specific Boolean models of signalling networks guide personalised treatments},
  author={Montagud, Arnau and B{\'e}al, Jonas and Tobalina, Luis and Traynard, Pauline and Subramanian, Vigneshwari and Szalai, Bence and Alf{\"o}ldi, R{\'o}bert and Pusk{\'a}s, L{\'a}szl{\'o} and Valencia, Alfonso and Barillot, Emmanuel and others},
  journal={Elife},
  volume={11},
  pages={e72626},
  year={2022},
  publisher={eLife Sciences Publications Limited}
}

```

