### Modifications

The model is provided without modifications.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.zginml` against `source.booleanized.sbml` and `source.sbml` found 9 inactive declared edges: `AKT -> MEK1`; `AP1 -> AP1`; `CEBPa -> CEBPa`; `CEBPb -> CEBPb`; `DUSP6 -> ERK`; `ERK -> MEK1`; `JAK2 -> CSF2R`; `SOCS -> STAT3`; `STAT6 -> NFKB1_RelA`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.