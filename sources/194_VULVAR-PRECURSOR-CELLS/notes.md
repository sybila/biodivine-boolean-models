### Modifications

Constant update functions removed from variables that are effectively inputs: `AAPX1`, `ADSL1`, `ALAG2`, `ALIN3_b1`. Variable `GAP1` was removed because it is not connected to the rest of the network.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.ginml` against `source.booleanized.sbml` and `source.sbml` found 4 inactive declared edges: `AAPX1 -> AAPX1`; `ADSL1 -> ADSL1`; `ALAG2 -> ALAG2`; `GAP1 -> LET60`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.