### Modifications

The model is provided without modifications.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.zginml` against `source.booleanized.sbml` and `source.sbml` found 4 inactive declared edges: `Gt -> Kni`; `Hb -> Gt`; `Hb -> Kni`; `Kr -> Hb`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.