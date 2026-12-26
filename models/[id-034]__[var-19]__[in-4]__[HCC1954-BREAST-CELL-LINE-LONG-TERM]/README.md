# \[034\] HCC1954-BREAST-CELL-LINE-LONG-TERM

 - Variables: 19
 - Inputs: 4
 - Regulations: 68
 - Publication: https://doi.org/10.1186/1752-0509-8-75
 - Source: https://research.cellcollective.org/?dashboard=true#module/2698:1/hcc1954-breast-cell-line-longterm-erbb-network/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The variables `BAX (S_25)` and `Nfkb (S_8)` were removed, as they have no relationship with the rest of the regulatory graph.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. The upstream correction deletes isolated `Nfkb` and `BAX`; the distributed model already incorporates both deletions, so there is no semantic difference.

### Model citation

```
@article{bbm-034,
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

