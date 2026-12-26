### Modifications

Several variables were removed because they are no longer used after minimization of update functions by GINsim: `IGF1`, `Retinol`, `bFGF`.

### Declared and effective regulators

The Booleanization-aware audit of `source.raw.zginml` against `source.booleanized.sbml` and `source.sbml` found 4 inactive declared edges: `IGF1 -> PI3K`; `PRDM14 -> ETV5`; `Retinol -> PI3K`; `bFGF -> PI3K`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.