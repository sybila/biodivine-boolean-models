### Modifications

The variables `BAX (S_25)` and `Nfkb (S_8)` were removed, as they have no relationship with the rest of the regulatory graph.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. The upstream correction deletes isolated `Nfkb` and `BAX`; the distributed model already incorporates both deletions, so there is no semantic difference.