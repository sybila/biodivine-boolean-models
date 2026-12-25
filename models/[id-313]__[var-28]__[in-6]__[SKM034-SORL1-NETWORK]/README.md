# \[313\] SKM034-SORL1-NETWORK

 - Variables: 28
 - Inputs: 6
 - Regulations: 92
 - Publication: https://doi.org/10.3390/cimb48020126
 - Source: https://www.mdpi.com/article/10.3390/cimb48020126/s1
 - Keywords: cellnetanalyzer, curated


### Source

The SKM034 model is the 34-node SORL1 interaction network reported by Montalbo et al. (2026). The article and its Supplementary File S1 describe 92 curated activation/inhibition interactions but do not provide a standalone executable Boolean update-function file or a CellNetAnalyzer project archive. `source.raw.interactions.csv` transcribes all interaction records and their PubMed evidence from Supplementary Tables S1A (44 primary-layer interactions) and S1B (48 second-layer interactions). `source.raw.supplementary.pdf` is the original, unmodified supplementary file.

### Boolean conversion

The 2026 article does not explicitly state how converging interactions are combined. The conversion therefore follows the convention explicitly documented for the same CellNetAnalyzer modelling workflow by Bakker et al. (2017), DOI `10.1371/journal.pcbi.1005825`: converging interactions use OR logic by default, activation is represented by a positive literal, and inhibition is represented by a NOT literal. Each target rule in `source.aeon` is the OR of one literal per incoming interaction, and the regulation declarations retain the published activation/inhibition signs. No AND interactions, self-regulation, or additional edges were introduced.

The resulting network has 34 nodes: 28 regulated variables and six free inputs (`ADRA2A`, `GGA1`, `HSPA12A`, `PACS1`, `PLD3`, and `SNX27`), which are omitted from the update rules. All 92 directed signed interactions are preserved. This is a reconstruction from the published signed interaction tables using the authors' documented CellNetAnalyzer convention, rather than an original update-function export.

### Checks

The interaction table contains 92 unique directed signed edges and no duplicates. It reproduces the node degrees reported in the article: SORL1 has 44 edges, APP 12, BACE1 10, ERBB2 8, and IL6 8.


### Model citation

```
@article{bbm-313,
  title={Computational Modelling and Clinical Validation of an Alzheimer’s-Related Network in Brain Cancer: The SKM034 Model},
  author={Montalbo, Kristy and Stasik, Izabela and Smith, Christopher George Severin and Bakker, Emyr Yosef},
  journal={Current Issues in Molecular Biology},
  year={2026},
  volume={48},
  number={2},
  pages={126},
  publisher={MDPI AG},
  doi={10.3390/cimb48020126},
  url={https://doi.org/10.3390/cimb48020126}
}

```

