# \[052\] SEPTATION-INITIATION-NETWORK

 - Variables: 23
 - Inputs: 8
 - Regulations: 50
 - Publication: https://doi.org/10.1371/journal.pone.0134214
 - Source: https://research.cellcollective.org/?dashboard=true#module/4705:1/septation-initiation-network/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `dma1 (S_11) -> plo1 (S_13)` sign set to `unknown`.
 - Regulation `ppc89 (S_19) -> SIP (S_17)` sign set to `unknown`.
 - Regulation `plo1 (S_13) -> byr4 (S_21)` sign set to `unknwon`.
 - Regulation `cdc11 (S_29) -> sid2 (S_28)` marked as non-essential.
 - Regulation `SIP (S_17) -> sid2 (S_28)` marked as non-essential.
 - Regulation `flp1 (S_8) -> cdc11 (S_29)` marked as non-essential.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It applies the publication constants and CDK constraints, removes `cdk_0`, and changes `sid2_mob1`; nine update functions differ (31 to 30 nodes).


### Model citation

```
@article{bbm-052,
  title={An extended, Boolean model of the Septation Initiation Network in S. pombe provides insights into its regulation},
  author={Chasapi, Anastasia and Wachowicz, Paulina and Niknejad, Anne and Collin, Philippe and Krapp, Andrea and Cano, Elena and Simanis, Viesturs and Xenarios, Ioannis},
  journal={PloS one},
  volume={10},
  number={8},
  pages={e0134214},
  year={2015},
  publisher={Public Library of Science San Francisco, CA USA}
}
```

