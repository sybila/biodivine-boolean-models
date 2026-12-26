# \[050\] CD4-T-CELL-SIGNALING

 - Variables: 154
 - Inputs: 34
 - Regulations: 351
 - Publication: https://doi.org/10.3389/fimmu.2014.00599
 - Source: https://research.cellcollective.org/?dashboard=true#module/3521:1/cd4-t-cell-signaling/1
 - Keywords: cell-collective, grn-principles, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions: 

 - Regulation `RUNX3 (S_134) -> IL4 (S_75)` sign set to `unknown`.
 - Regulation `FOXP3 (S_158) -> IL17 (S_102)` sign set to `unknown`.
 - Regulation `RORGT (S_42) -> FOXP3 (S_158)` sign set to `unknown`.
 - Regulation `STAT6 (S_114) -> IL2 (S_176)` sign set to `unknown`.
 - Regulation `NFKB (S_164) -> IL2 (S_176)` sign set to `unknown`.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `CAV1_ACTIVATOR=0`; one update function differs.


### Model citation

```
@article{bbm-050,
  title={Design, assessment, and in vivo evaluation of a computational model illustrating the role of CAV1 in CD4+ T-lymphocytes},
  author={Conroy, Brittany D and Herek, Tyler A and Shew, Timothy D and Latner, Matthew and Larson, Joshua J and Allen, Laura and Davis, Paul H and Helikar, Tom{\'a}{\v{s}} and Cutucache, Christine E},
  journal={Frontiers in immunology},
  volume={5},
  pages={599},
  year={2014},
  publisher={Frontiers}
}
```

