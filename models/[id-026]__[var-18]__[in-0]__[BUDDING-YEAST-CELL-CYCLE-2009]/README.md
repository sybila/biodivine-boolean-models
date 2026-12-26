# \[026\] BUDDING-YEAST-CELL-CYCLE-2009

 - Variables: 18
 - Inputs: 0
 - Regulations: 59
 - Publication: https://doi.org/10.1016/j.jtbi.2008.12.028
 - Source: ['https://research.cellcollective.org/?dashboard=true#module/2423:1/budding-yeast-cell-cycle-2009/1', 'http://ginsim.org/node/35']
 - Keywords: cell-collective, ginsim, curated, repaired


### Modifications

The following regulations were modified to ensure that the update functions align correspond to the regulatory graph:

 - Regulation `CKI (S_17) -> Clb5 (S_16)` marked as non-essential.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 2 inactive declared edges: `CKI -> Clb5` and `SMBF -> CKI`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.

### Model citation

```
@article{bbm-026,
  title={Logical analysis of the budding yeast cell cycle},
  author={Irons, David J},
  journal={Journal of theoretical biology},
  volume={257},
  number={4},
  pages={543--559},
  year={2009},
  publisher={Elsevier}
}
```

