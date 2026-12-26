### Modifications

The model is provided without modifications.

### Undetermined interactions

`ITG_AB -> FA` (`ITG_AB:FA`) is undetermined because its relevant assignments are rule conflicts and no nonconflicting witness proves inactivity. It is not classified as an inactive original edge.

### Rule conflicts

The following reachable assignments have overlapping output levels. They are reported as conflicts and excluded from edge-toggle witnesses:
- FA: outputs (1, 2) at {'FAK_SRC': 1, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 1, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7
- FA: outputs (1, 2) at {'FAK_SRC': 2, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 2, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7