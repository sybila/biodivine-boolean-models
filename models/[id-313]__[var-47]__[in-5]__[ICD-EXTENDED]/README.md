# \[313\] ICD-EXTENDED

 - Variables: 47
 - Inputs: 5
 - Regulations: 190
 - Publication: https://doi.org/10.3389/fphys.2020.590479
 - Source: https://github.com/sysbio-curie/ICD/tree/8b2764b61bdd4b452a036b2af21c4a219cb98289
 - Keywords: curated


### Source

The paper's authors deposit the extended UPMaBoSS model as `ICD_extend.bnd`, `ICD_extend.cfg`, and `ICD_extend.upp` in [sysbio-curie/ICD](https://github.com/sysbio-curie/ICD), commit `8b2764b61bdd4b452a036b2af21c4a219cb98289`. Unmodified copies are retained as `source.raw.bnd`, `source.raw.cfg`, and `source.raw.upp`. The deposited BND contains 52 nodes, although the article text describes 57 entities. This entry follows the executable deposited BND; no nodes were invented to reconcile that difference.

### Boolean conversion

`source.bnet` is a Boolean abstraction of the deposited model, not a byte-for-byte copy of the BND file. I used the MaBoSS logical-rule construction `(!X & U) | (X & !D)`, where `U` and `D` are the conditions under which `rate_up` and `rate_down` are nonzero. Static transition rates determine timing in UPMaBoSS and are not encoded in the Boolean network.

The UPP population updates were included as Boolean conditions. The receptor activation parameters map to their ligands as follows: `$u_LRP1` to `CALR_o`; `$u_P2X7R` and `$u_P2Y2R` to `ATP_o`; `$u_TLR4` to `HMGB1_o`; `$u_FPR1` to `ANXA1_o`; `$u_IFN1_rec` to `IFN1_o`; `$u_CXCR3` to `CXCL10_o`; `$u_CD28` to `CD80_o`; `$u_TCR_I` to `MHC_I_o`; and `$u_TCR_II` to `MHC_II_o`. The cytokine-receptor parameters similarly map to their corresponding `IL1B_o`, `IL2_o`, `IL4_o`, `IL6_o`, `IL12_o`, `IL17_o`, `IFNg_o`, and `TGFb_o` nodes. `$rate_perforin` maps to `Perforin_o`, and `$pop_Tumor` maps to `Tumor`. Nonzero rate coefficients make ligand presence the Boolean activation condition; population probabilities were thresholded to the corresponding node being active. Continuous population sizes, initial probability distributions, and population-level death/division kinetics are not represented.

`Tumor`, `ChemoT`, `DC`, `cd4`, and `cd8` are free inputs. In particular, the raw `ChemoT` degradation rate and the initial cell-population distribution are not encoded. Only the baseline `ICD_extend.upp` was used; the optional CD28-knockout and IL2-treatment UPP files describe perturbations rather than additional baseline models. The resulting network has 52 nodes: 47 update rules and 5 inputs.

### Verification

The converted BNET was parsed with biodivine-aeon 1.4.3, and its asynchronous graph was constructed successfully with 52 variables and 5 inputs. Its update functions were exhaustively compared with the MaBoSS-generated logical rules over 4,364 regulator valuations. The repository's `sync.py 313` export was also run successfully.


### Model citation

```
@article{bbm-313,
  title={Dynamical Boolean Modeling of Immunogenic Cell Death},
  author={Checcoli, Andrea and Pol, Jonathan G. and Naldi, Aurelien and Noel, Vincent and Barillot, Emmanuel and Kroemer, Guido and Thieffry, Denis and Calzone, Laurence and Stoll, Gautier},
  journal={Frontiers in Physiology},
  volume={11},
  pages={590479},
  year={2020},
  publisher={Frontiers Media SA},
  doi={10.3389/fphys.2020.590479}
}

```

