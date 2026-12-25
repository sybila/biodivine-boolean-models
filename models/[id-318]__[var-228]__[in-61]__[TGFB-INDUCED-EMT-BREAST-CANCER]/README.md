# \[318\] TGFB-INDUCED-EMT-BREAST-CANCER

 - Variables: 228
 - Inputs: 61
 - Regulations: 585
 - Publication: https://doi.org/10.1038/s41540-024-00378-w
 - Source: https://research.cellcollective.org/#b45902c2-3958-47e7-a1bb-2712dba8c453
 - Keywords: cell-collective, casq, curated, repaired


### Source

The model is the CaSQ-derived Boolean network analysed with CellCollective in Gottumukkala et al. (2024). The unmodified SBML supplied in GitHub issue #145 is included as `source.raw.sbml` (SHA-256 `ce5d66b4f93e787ac619571085812cfede1c5134eacab8e32c46866aea83cd62`). The authors' [repository](https://github.com/gsb-sai/Metastatic-Breast-Cancer) points to the corresponding CellCollective model at `https://research.cellcollective.org/#b45902c2-3958-47e7-a1bb-2712dba8c453`.

### Modifications

The raw SBML contains 289 variables, 61 inputs, and 585 regulations, but 44 regulatory constraints conflict with the supplied update functions. `repair.py` uses AEON's sufficient-local-graph inference to determine the required constraints and applies them to the original graph. No variables, update functions, or regulations were removed or added. In particular, non-effective regulations are retained but marked as non-essential.

The following 29 regulations were marked as non-essential because they have no effect on their target update functions:

 - `p63 -> Cyclin_G2`
 - `LAP2_complex -> p21`
 - `SMAD2_p53_complex -> p21`
 - `SMAD3_p53_complex -> p21`
 - `Ras -> p21`
 - `p63 -> SHARP1`
 - `miR_181a_rna -> BIM_1`
 - `14_3_303C3 -> p53`
 - `Ras -> p53`
 - `YAP1 -> 14_3_303C3`
 - `SMAD4_SMAD2__complex_Nucleus -> AP_1`
 - `RAK -> AP_1`
 - `SMAD4_SMAD3__complex_Nucleus -> AP_1`
 - `SMAD4_SMAD2__complex_Nucleus -> Gli`
 - `SMAD4_SMAD3__complex_Nucleus -> Gli`
 - `p53 -> MIC1`
 - `RISC_Complex_complex -> cell_cell_Juctions_complex`
 - `ROCK1 -> cell_cell_Juctions_complex`
 - `C_EBP -> cdkn2b_gene`
 - `UK_1_unknown -> miR_381_3p_rna`
 - `ER_a -> MTA_3_gene`
 - `p53 -> CLCA_2_4_gene`
 - `TGFB_TGFBRII_TGFBRI__complex_Membrane -> miR_584_rna`
 - `p53 -> miR_34_rna`
 - `C_EBP -> E_Cadherin_Nucleus`
 - `miR_34_rna -> E_Cadherin_Nucleus`
 - `TGFB_TGFBRII_TGFBRI__complex_Membrane -> C_EBP`
 - `ERK_1_2 -> SP1`
 - `GATA3_gene -> miR_455_3p_rna`

The following 15 regulation signs were corrected (`+` denotes activation, `-` inhibition, and `*` dual/non-monotonic regulation):

 - `cell_cell_Juctions_complex -> E_Cadherin_Membrane`: `+` to `*`.
 - `miR_23a_rna -> E_Cadherin_Membrane`: `+` to `*`.
 - `TWIST -> E_Cadherin_Membrane`: `+` to `*`.
 - `MMPs -> E_Cadherin_Membrane`: `+` to `*`.
 - `ANGPTL4 -> E_Cadherin_Membrane`: `+` to `*`.
 - `GSK_3B -> Destruction_Complex_complex`: `+` to `*`.
 - `AXIN -> Destruction_Complex_complex`: `+` to `*`.
 - `CD_44 -> b_Catenin_Nucleus`: `+` to `-`.
 - `Akt_phosphorylated -> b_Catenin_Nucleus`: `+` to `-`.
 - `TGFBRIII -> PTEN`: `+` to `-`.
 - `miR_200_rna -> ATB_miR_200_complex`: `+` to `*`.
 - `ATB_rna -> ATB_miR_200_complex`: `+` to `*`.
 - `TGFB_TGFBRII_complex_Membrane -> TGFBRI`: `+` to `*`.
 - `TGFBRI_FKBP12_complex -> TGFBRI`: `+` to `*`.
 - `HDAC3 -> RUNX___2`: `+` to `-`.


### Model citation

```
@article{bbm-318,
  title={Comprehensive molecular interaction map of TGF$\beta$ induced epithelial to mesenchymal transition in breast cancer},
  author={Gottumukkala, Sai Bhavani and Ganesan, Trivadi Sundaram and Palanisamy, Anbumathi},
  journal={npj Systems Biology and Applications},
  year={2024},
  volume={10},
  number={1},
  pages={53},
  doi={10.1038/s41540-024-00378-w}
}

```

