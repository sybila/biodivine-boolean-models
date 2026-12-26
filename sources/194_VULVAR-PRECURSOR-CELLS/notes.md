### Modifications

Constant update functions removed from variables that are effectively inputs: `AAPX1`, `ADSL1`, `ALAG2`, `ALIN3_b1`. Variable `GAP1` was removed because it is not connected to the rest of the network.

### Declared and effective regulators

The exact audit of the original GINML update rules found 1 inactive declared interaction: `GAP1 -> LET60` (`GAP1:LET60`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

The self-regulations `AAPX1 -> AAPX1`, `ADSL1 -> ADSL1`, and `ALAG2 -> ALAG2` are effective identity updates in the original GINML model. They become inputs only during later `source.sbml` normalization and are not classified as inactive original edges.