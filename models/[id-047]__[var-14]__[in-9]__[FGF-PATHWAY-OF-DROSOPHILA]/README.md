# \[047\] FGF-PATHWAY-OF-DROSOPHILA

 - Variables: 14
 - Inputs: 9
 - Regulations: 24
 - Publication: https://doi.org/10.1039/C3MB70187E
 - Source: ['https://research.cellcollective.org/?dashboard=true#module/3510:1/fgf-pathway-of-drosophila-signalling-pathways/1', 'http://ginsim.org/node/102']
 - Keywords: cell-collective, ginsim, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `Gap (S_4) -> Ras (S_23)` marked as non-essential.
 - Regulation `Sty (S_9) -> Ras (S_23)` marked as non-essential.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `Gap -> Ras`
 - `Sty -> Ras`


### Model citation

```
@article{bbm-047,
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

