# \[316\] HEPATOCYTE-EMT-REDUCED

 - Variables: 23
 - Inputs: 0
 - Regulations: 251
 - Publication: https://doi.org/10.1038/s41540-024-00422-9
 - Source: https://github.com/AlexisHdez999/epigeneticLandscapeAnalysis/blob/434d2f501c660d1c5ac46cf92819f879cdfc7d1c/reducedhEMTModelUsingBooleanAlgebra.bnet
 - Keywords: curated


### Source

This is the reduced hepatocyte epithelial-to-mesenchymal transition (hEMT) Boolean network from Hernández-Magaña et al., *npj Systems Biology and Applications* 10 (2024), 99. The paper's code-availability statement points to the authors' `epigeneticLandscapeAnalysis` repository. `source.bnet` is a byte-for-byte copy of `reducedhEMTModelUsingBooleanAlgebra.bnet` at commit `434d2f501c660d1c5ac46cf92819f879cdfc7d1c` (SHA-256 `46c362065b749b0ba70b26b1fe85b2de38aac2e8b3535b4db94376d44404ad3e`).

The file contains 23 update rules and no separate input nodes. No rules, identifiers, or regulations were changed or repaired. The complete, unreduced network is provided separately as model 315.

The authors' repository also contains `reducedhEMTModelUsingGinsim.bnet`, a GINsim-derived representation of the same reduction. Using a shared BDD variable set, all 23 update functions in the two reduced BNET files were checked for semantic equivalence with biodivine-aeon 1.4.3; every pair was equivalent. The more compact Boolean-algebra file was used for this entry.

### Verification

The source parses with biodivine-aeon 1.4.3 and constructs an asynchronous graph with 23 variables, 0 inputs, and 251 regulations. It passes the repository's unused-variable and effectively-input checks. The generated BNET has 8 fixed points under `FixedPoints.symbolic_vertices`, consistent with the eight attractors reported in the paper.


### Model citation

```
@article{bbm-316,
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

