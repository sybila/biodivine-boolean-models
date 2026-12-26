### Modifications

Removed `Bx42`, `p300` and `Su_H` because they are not connected to the rest of the network.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.zginml` against `source.booleanized.sbml` and `source.sbml` found 3 inactive declared edges: `Bx42 -> E_Spl`; `Su_H -> E_Spl`; `p300 -> E_Spl`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.