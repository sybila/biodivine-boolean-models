### Modifications

Several variables were removed because they are no longer used after minimization of update functions by GINsim: `IGF1`, `Retinol`, `bFGF`.

### Declared and effective regulators

The exact audit of the original GINML update rules found 4 inactive declared interactions: `IGF1 -> PI3K` (`IGF1:PI3K`); `PRDM14 -> ETV5` (`PRDM14:ETV5`); `Retinol -> PI3K` (`Retinol:PI3K`); `bFGF -> PI3K` (`bFGF:PI3K`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.