### Modifications

The model is provided without modifications.

### Declared and effective regulators

The exact audit of the original GINML update rules found 1 inactive declared interaction: `Cln3 -> BUD` (`Cln3:BUD`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

### Rule conflicts

The following reachable assignments have overlapping output levels. They are reported as conflicts and excluded from edge-toggle witnesses:
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 0, 'Cdc6': 1, 'Clb2': 0}, interaction mask 9
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 0, 'Cdc6': 1, 'Clb2': 1}, interaction mask 9
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 0, 'Cdc6': 1, 'Clb2': 2}, interaction mask 25
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 0, 'Cdc6': 1, 'Clb2': 3}, interaction mask 25
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 0, 'Clb2': 0}, interaction mask 5
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 0, 'Clb2': 1}, interaction mask 5
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 0, 'Clb2': 2}, interaction mask 21
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 0, 'Clb2': 3}, interaction mask 21
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 1, 'Clb2': 0}, interaction mask 13
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 1, 'Clb2': 1}, interaction mask 13
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 1, 'Clb2': 2}, interaction mask 29
- Swe1: outputs (1, 2) at {'MBF_SBF': 1, 'Hsl1': 0, 'Sic1': 1, 'Cdc6': 1, 'Clb2': 3}, interaction mask 29