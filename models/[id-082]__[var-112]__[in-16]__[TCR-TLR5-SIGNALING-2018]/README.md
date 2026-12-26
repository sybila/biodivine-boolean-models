# \[082\] TCR-TLR5-SIGNALING-2018

 - Variables: 112
 - Inputs: 16
 - Regulations: 257
 - Publication: https://doi.org/10.1126/scisignal.aar3641
 - Source: ['http://ginsim.org/node/225', 'https://www.ebi.ac.uk/biomodels/MODEL1903260003']
 - Keywords: ginsim, biomodels, curated, repaired


### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `CD28`, `TCR`, `TCR5`.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 18 inactive declared edges: `AP1 -> AP1`; `Akt -> MAP2K3`; `CCBLp -> ZAP70`; `CD28 -> LCK`; `CD28p -> ZAP70`; `CD6p -> VAV1`; `CREB1 -> PICytokines`; `CSK -> LCKr`; `DGKZ -> DAG`; `DUSP -> ERK`; `GSK3b -> CREB1`; `GSK3b -> NFAT`; `NFkB -> NFKBIA`; `NFkB -> NFkB`; `PTPN22 -> LCK`; `PTPN22 -> VAV1`; `PTPN22 -> ZAP70`; `PTPN6 -> LCK`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.


### Model citation

```
@article{bbm-082,
  title={Cooperation between T cell receptor and Toll-like receptor 5 signaling for CD4+ T cell activation},
  author={Rodr{\'\i}guez-Jorge, Otoniel and Kempis-Calanis, Linda A and Abou-Jaoud{\'e}, Wassim and Guti{\'e}rrez-Reyna, Darely Y and Hernandez, C{\'e}line and Ramirez-Pliego, Oscar and Thomas-Chollier, Morgane and Spicuglia, Salvatore and Santana, Maria A and Thieffry, Denis},
  journal={Science signaling},
  volume={12},
  number={577},
  pages={eaar3641},
  year={2019},
  publisher={American Association for the Advancement of Science}
}

```

