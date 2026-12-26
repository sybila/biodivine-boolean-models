### Modifications

The variable `BAX (S_19)` was removed, as it has no relationship with the rest of the regulatory graph. Additionally, identity update function `Nfkb (S_13)` was removed to make it a canonical network input.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. The upstream correction deletes isolated `BAX`; the distributed model already has the same update functions after its existing repair, so there is no semantic difference.