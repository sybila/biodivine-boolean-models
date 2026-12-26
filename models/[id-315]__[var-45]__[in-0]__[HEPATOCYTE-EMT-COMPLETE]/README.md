# \[315\] HEPATOCYTE-EMT-COMPLETE

 - Variables: 45
 - Inputs: 0
 - Regulations: 262
 - Publication: https://doi.org/10.1038/s41540-024-00422-9
 - Source: https://github.com/AlexisHdez999/epigeneticLandscapeAnalysis/blob/434d2f501c660d1c5ac46cf92819f879cdfc7d1c/CompletehEMTmodel.bnet
 - Keywords: curated


### Source

This is the complete, unreduced hepatocyte epithelial-to-mesenchymal transition (hEMT) Boolean network from Hernández-Magaña et al., *npj Systems Biology and Applications* 10 (2024), 99. The paper's code-availability statement points to the authors' `epigeneticLandscapeAnalysis` repository. `source.bnet` is a byte-for-byte copy of `CompletehEMTmodel.bnet` at commit `434d2f501c660d1c5ac46cf92819f879cdfc7d1c` (SHA-256 `81de1b589201b4c9505b9e217dc585dc2561af8b25873426f241963f387ea823`).

The file contains 45 update rules and no separate input nodes. No rules, identifiers, or regulations were changed or repaired. The reduced version of this network is provided separately as model 316.

### Verification

The source parses with biodivine-aeon 1.4.3 and constructs an asynchronous graph with 45 variables, 0 inputs, and 262 regulations. It passes the repository's unused-variable and effectively-input checks. The generated BNET has 8 fixed points under `FixedPoints.symbolic_vertices`, consistent with the eight attractors reported in the paper.


### Model citation

```
@article{bbm-315,
  title={A Boolean model explains phenotypic plasticity changes underlying hepatic cancer stem cells emergence},
  author={Hern{\'a}ndez-Maga{\~n}a, Alexis and Bensussen, Antonio and Mart{\'i}nez-Garc{\'i}a, Juan Carlos and {\'A}lvarez-Buylla, Elena R.},
  journal={npj Systems Biology and Applications},
  volume={10},
  number={1},
  pages={99},
  year={2024},
  publisher={Nature Publishing Group},
  doi={10.1038/s41540-024-00422-9}
}

```

