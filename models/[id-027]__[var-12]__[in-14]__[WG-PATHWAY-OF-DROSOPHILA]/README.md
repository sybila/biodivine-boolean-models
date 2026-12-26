# \[027\] WG-PATHWAY-OF-DROSOPHILA

 - Variables: 12
 - Inputs: 14
 - Regulations: 29
 - Publication: https://doi.org/10.1039/C3MB70187E
 - Source: ['https://research.cellcollective.org/?dashboard=true#module/2663:1/wg-pathway-of-drosophila-signalling-pathways/1', 'http://ginsim.org/node/97']
 - Keywords: cell-collective, ginsim, curated, repaired


### Modifications

The following regulations were modified to ensure that the update functions align correspond to the regulatory graph:

 - Regulation `APC (S_17) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Proteasome (S_16) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Axin (S_5) -> Arm (S_8)` sign set to `unknown`.
 - Regulation `Slmb (S_19) -> Arm (S_8)` sign set to `unknown`.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 2 inactive declared edges: `Dally -> Wg` and `Dlp -> Wg`. `Wg` is a rule-less input, so these incoming edges cannot change its update function. More generally, inactive edges may be omitted by Boolean export or minimization.

### Model citation

```
@article{bbm-027,
  title={Logical modelling of Drosophila signalling pathways},
  author={Mbodj, Abibatou and Junion, Guillaume and Brun, Christine and Furlong, Eileen EM and Thieffry, Denis},
  journal={Molecular BioSystems},
  volume={9},
  number={9},
  pages={2248--2258},
  year={2013},
  publisher={Royal Society of Chemistry}
}
```

