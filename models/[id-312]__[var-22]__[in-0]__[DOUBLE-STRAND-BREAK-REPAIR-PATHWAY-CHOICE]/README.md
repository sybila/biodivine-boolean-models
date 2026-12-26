# \[312\] DOUBLE-STRAND-BREAK-REPAIR-PATHWAY-CHOICE

 - Variables: 22
 - Inputs: 0
 - Regulations: 157
 - Publication: https://doi.org/10.1016/j.jtbi.2023.111608
 - Source: https://ars.els-cdn.com/content/image/1-s2.0-S0022519323002059-mmc1.docx
 - Keywords: curated, repaired


### Source

The model was reconstructed from Supplementary Table S1 of Ayala-Zambrano et al. (2023), *A Boolean network model of the double-strand break repair pathway choice*. `source.raw.docx` is the unmodified published supplementary file (`1-s2.0-S0022519323002059-mmc1.docx`, SHA-256 `e9e8ae201480c4f12aee04b812c1cbd8b893092787394bbe53e595cb5ee6fee8`). The table provides 22 update rules and their regulatory rationales; Tables S2 and S3 provide interaction and regulator counts used to check the reconstruction.

### Modifications and source discrepancies

The published supplementary rules contain several typographical errors. The following repairs were made, using the accompanying rationale and the regulator counts in Tables S2/S3:

- `gH2AX` in the `H2AK15_H4K20` and `PARP1` rules was interpreted as `yH2AX`, consistently with the surrounding rules and rationales.
- `DYNLL1_53BP1` in the `H2AK15_H4K20` rule was interpreted as `53BP1`, consistently with its rationale and the reported regulator count.
- Missing closing parentheses in the `MRN_CtIP` and `RAD51` rules were restored. The two `53BP1`-dependent inhibitory terms of `MRN_CtIP` were written as `(53BP1 & SHLD)` and `(53BP1 & NHEJCore)`, matching the two separate rationales in Table S1.
- Identifier spelling was normalized for BNET compatibility: `NHEJ Core`/`NHEJCore` to `NHEJCore`, `c-NHEJ`/`cNHEJ` to `c_NHEJ`, `BRCA1/FANCS` to `BRCA1_FANCS`, `MRN-CtIP` to `MRN_CtIP`, and `S-RES`/`L-RES` to `sRES`/`lRES`.

After these repairs, the source has 22 variables and 157 distinct regulations, matching the total number of regulators in Supplementary Table S3. Counting repeated regulators in the individual terms gives 161 interactions, matching Supplementary Table S2 (the differences are the repeated `sRES` terms in `SHLD` and `POLQ`, and the two `53BP1` terms in `MRN_CtIP`).

`DSB` retains its published self-regulated update rule; it is not removed as an input. Condition-specific perturbations such as fixing `DSB=1`, DSB pulses, and single-node knockouts are simulation conditions rather than additional network variables and are not encoded in `source.bnet`.

### Verification

The BNET was parsed with biodivine-aeon and checked as an asynchronous graph. The generated files were produced with `sync.py 312`; the source regulator counts were cross-checked against Supplementary Tables S2 and S3. A synchronous update check starting with only `DSB` active reached the HR-only fixed point; holding `DSB` active reached the DSB+HR fixed point, consistent with Supplementary Figures S1 and S2.


### Model citation

```
@article{bbm-312,
  title={A Boolean network model of the double-strand break repair pathway choice},
  author={Ayala-Zambrano, Cecilia and Yuste, Mariana and Frias, Sara and Garcia-de-Teresa, Benilde and Mendoza, Luis and Azpeitia, Eugenio and Rodríguez, Alfredo and Torres, Leda},
  journal={Journal of Theoretical Biology},
  year={2023},
  volume={573},
  pages={111608},
  doi={10.1016/j.jtbi.2023.111608}
}

```

