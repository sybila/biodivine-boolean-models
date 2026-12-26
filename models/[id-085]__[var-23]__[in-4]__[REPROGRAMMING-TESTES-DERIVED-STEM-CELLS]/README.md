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

The Booleanization-aware audit of `source.raw.zginml` against `source.booleanized.sbml` and `source.sbml` found 4 inactive declared edges: `IGF1 -> PI3K`; `PRDM14 -> ETV5`; `Retinol -> PI3K`; `bFGF -> PI3K`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.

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

