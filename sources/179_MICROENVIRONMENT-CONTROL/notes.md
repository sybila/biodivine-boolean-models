### Modifications

The model is provided without modifications.

### Declared and effective regulators

The exact audit of the original GINML update rules found 1 inactive declared interaction: `ITG_AB -> FA` (`ITG_AB:FA`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

### Rule conflicts

The following reachable assignments have overlapping output levels. They are reported as conflicts and excluded from edge-toggle witnesses:
- FA: outputs (1, 2) at {'FAK_SRC': 1, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 1, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7
- FA: outputs (1, 2) at {'FAK_SRC': 2, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 2, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7