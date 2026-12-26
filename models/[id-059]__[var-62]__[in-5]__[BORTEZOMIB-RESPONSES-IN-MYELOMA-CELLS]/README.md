# \[059\] BORTEZOMIB-RESPONSES-IN-MYELOMA-CELLS

 - Variables: 62
 - Inputs: 5
 - Regulations: 131
 - Publication: https://doi.org/10.1124/jpet.115.224766
 - Source: https://research.cellcollective.org/?dashboard=true#module/4850:1/-bortezomib-responses-in-u266-human-myeloma-cells/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `CDK2 (S_41) -> pRB (S_8)` marked as non-essential.
 - Regulation `Prot (S_23) -> pNFKB (S_48)` marked as non-essential.
 - Regulation `Prot (S_23) -> p53 (S_51)` sign set to `unknown`.
 - Regulation `IKK (S_20) -> pSTAT3 (S_66)` marked as non-essential.
 - Regulation `JNK (S_31) -> pSTAT3 (S_66)` marked as non-essential.

### Alternative corrected CellCollective source

`source.corrected.bnet` is from the [corrected collection](https://github.com/kyuhyongpark/cubewalkers-analysis/tree/ffe6358563578f009ca38303bd38ac7cc89e3011/models/corrected_models), not the active default. It fixes `TNFA`, `TNFAR`, and `X` to 1 and `SHP1` to 0; four update functions differ.

### Model citation

```
@article{bbm-059,
  title={Logic-based and cellular pharmacodynamic modeling of bortezomib responses in U266 human myeloma cells},
  author={Chudasama, Vaishali L and Ovacik, Meric A and Abernethy, Darrell R and Mager, Donald E},
  journal={Journal of Pharmacology and Experimental Therapeutics},
  volume={354},
  number={3},
  pages={448--458},
  year={2015},
  publisher={ASPET}
}
```

