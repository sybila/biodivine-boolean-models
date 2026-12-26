# \[312\] ONKOGENE-ROLE-OF-FAM111B

 - Variables: 23
 - Inputs: 1
 - Regulations: 50
 - Publication: https://doi.org/10.1016/j.compbiolchem.2023.107926
 - Source: https://doi.org/10.1016/j.compbiolchem.2023.107926
 - Keywords: curated, repaired


### Source

The model was reconstructed from the machine-readable rule table in `source.raw.xlsx` (supplementary file S2). `source.raw.pdf` is supplementary file S1 and contains screenshots of the original GINsim 3.0.0b `.ginml` code.

### Modifications

- Identifiers were normalized to AEON-compatible names. In particular, `p21`/`CDKN1A (p21)` is represented by `CDKN1A`, `Caspase 3`/`Caspase3` by `Caspase`, `Sigma 14-3-3` by `Sigma14_3_3`, `CDK1-CycB` by `CDK1_CycB`, and `Cell cycle Arrest` by `Cell_cycle_Arrest`. The PDF uses the aliases `Damage`, `Cell_Proliferation`, and `G2_M_Cycle_Arrest`.
- The Excel rule `p53:1` was interpreted as `p53`, and the missing closing parentheses in the E2F1 rule were repaired using the parenthesization of the related models by the same authors.
- The Excel rule for `Sigma14_3_3` says `p53`, but its interaction row and the GINsim screenshot both use `p53_Low`; the curated rule therefore uses `p53_Low`.
- The textual Apoptosis rule was replaced by its explicitly shown regulation, `Caspase -> Apoptosis`.
- The GINsim parameters in the PDF were cross-checked against the Excel rules. After normalization, their update functions agree with the curated rules except for the Sigma14_3_3 discrepancy described above.
- `DNA_Damage` is an input node; the PDF marks the corresponding `Damage` node with an input self-regulation.


### Model citation

```
@article{bbm-312,
  title={A Boolean model of the oncogene role of FAM111B in lung adenocarcinoma},
  author={Gupta, Shantanu and Silveira, Daner A. and Hashimoto, Ronaldo F.},
  journal={Computational Biology and Chemistry},
  volume={106},
  pages={107926},
  year={2023},
  publisher={Elsevier}
}

```

