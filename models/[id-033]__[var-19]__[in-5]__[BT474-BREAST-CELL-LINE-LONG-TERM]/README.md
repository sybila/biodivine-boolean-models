# \[033\] BT474-BREAST-CELL-LINE-LONG-TERM

 - Variables: 19
 - Inputs: 5
 - Regulations: 68
 - Publication: https://doi.org/10.1186/1752-0509-8-75
 - Source: https://research.cellcollective.org/?dashboard=true#module/2697:1/bt474-breast-cell-line-longterm-erbb-network/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The variable `BAX (S_19)` was removed, as it has no relationship with the rest of the regulatory graph. Additionally, identity update function `Nfkb (S_13)` was removed to make it a canonical network input.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. The upstream correction deletes isolated `BAX`; the distributed model already has the same update functions after its existing repair, so there is no semantic difference.

### Model citation

```
@article{bbm-033,
  title={Boolean {ErbB} network reconstructions and perturbation simulations reveal individual drug response in different breast cancer cell lines},
  author={der Heyde, Silvia Von and Bender, Christian and Henjes, Frauke and Sonntag, Johanna and Korf, Ulrike and Beissbarth, Tim},
  journal={BMC systems biology},
  volume={8},
  number={1},
  pages={1--22},
  year={2014},
  publisher={Springer}
}
```

