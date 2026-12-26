# \[085\] REPROGRAMMING-TESTES-DERIVED-STEM-CELLS

 - Variables: 23
 - Inputs: 4
 - Regulations: 49
 - Publication: https://doi.org/10.1016/j.cmpb.2020.105473
 - Source: https://doi.org/10.1016/j.cmpb.2020.105473
 - Keywords: curated, multi-valued, repaired


### Modifications

Several variables were removed because they are no longer used after minimization of update functions by GINsim: `IGF1`, `Retinol`, `bFGF`.

### Declared and effective regulators

The exact audit of the original GINML update rules found 4 inactive declared interactions: `IGF1 -> PI3K` (`IGF1:PI3K`); `PRDM14 -> ETV5` (`PRDM14:ETV5`); `Retinol -> PI3K` (`Retinol:PI3K`); `bFGF -> PI3K` (`bFGF:PI3K`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

### Model citation

```
@article{bbm-085,
  title={A Boolean Logical model for Reprogramming of Testes-derived male Germline Stem Cells into Germline pluripotent stem cells},
  author={Guttula, Praveen Kumar and Monteiro, Pedro T and Gupta, Mukesh Kumar},
  journal={Computer Methods and Programs in Biomedicine},
  volume={192},
  pages={105473},
  year={2020},
  publisher={Elsevier}
}
```

