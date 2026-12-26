# \[081\] TLR5-SIGNALING-2018

 - Variables: 40
 - Inputs: 2
 - Regulations: 68
 - Publication: https://doi.org/10.1126/scisignal.aar3641
 - Source: http://ginsim.org/node/225
 - Keywords: ginsim, curated, repaired


### Modifications

The identity update function of the following variable is erased, since it is effectively an input: `TLR5`.

### Declared and effective regulators

The symbolic audit of `source.raw.zginml` found 9 inactive declared edges: `AP1 -> AP1`; `Akt -> MAP2K3`; `CREB1 -> PICytokines`; `DUSP -> ERK`; `DUSP -> JNK`; `DUSP -> P38a`; `NFkB -> NFKBIA`; `NFkB -> NFkB`; `TNFAIP3 -> IKBKB`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.


### Model citation

```
@article{bbm-081,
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

