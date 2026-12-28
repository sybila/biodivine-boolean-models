# \[341\] EBOLA-IMMUNITY

 - Variables: 61
 - Inputs: 3
 - Regulations: 174
 - Publication: https://doi.org/10.64898/2026.12.12.773482
 - Source: https://www.biorxiv.org/content/10.64898/2026.12.12.773482v1.supplementary-material
 - Keywords: curated


### Source

The basal 64-node Boolean model was transcribed from Table S4 ("Complete Boolean rules") of the Supplementary Information to Mondal et al., *Structural and stochastic characterization of Boolean network dynamics in a model of Ebola immunity* (bioRxiv 2026), DOI `10.64898/2026.12.12.773482`. The [Supplementary Material](https://www.biorxiv.org/content/10.64898/2026.12.12.773482v1.supplementary-material) explicitly provides the complete rules used for the reported simulations; no separate machine-readable model repository is cited. Table S3 supplies the biological meanings of the node identifiers.

The paper's Data and code availability statement says that the Boolean rules, perturbation definitions, and simulation settings are in the SI, while the computational code is available from the corresponding author on reasonable request. This entry contains only the basal logical model, not the condition-specific clamps or stochastic transition rates.

### Modifications

The rules were transcribed without logical changes; `&`, `|`, and `!` were converted to BNET syntax. The three fixed source nodes (`BystanderCells`, `ImmcDCs`, and `virions`) are retained as constant `1` rules in `source.bnet`, as elsewhere in BBM synchronization represents variables without incoming regulations as free inputs in the generated models.

Table S3 and Table S4 use different row numbers for the last six nodes. The transcription follows the persistent **model identifiers** in the rules, not the row numbers: `perforin`, `type1_IFNs`, `virions`, `vp24`, `vp35`, and `pathogen_level`. In particular, `pathogen_level` is rule 64 in Table S4 even though Table S3 lists it as node 59.

### Verification

All 64 rules were compared with the text extracted from the SI PDF and match exactly modulo whitespace. The transcribed network has 64 variables and 174 unique directed dependencies, matching the counts reported in the main text. Its in-/out-degree table matches Table S2. biodivine-aeon 1.4.3 finds two basal fixed points, one with `pathogen_level` ON and one OFF, matching the paper's structural result. The BNET was parsed successfully and exported with `python3 sync.py 341`.


### Model citation

```
@article{bbm-341,
  title={Structural and stochastic characterization of Boolean network dynamics in a model of Ebola immunity},
  author={Mondal, Anindya and Aman, Aniket and Viswanathan, Ganesh A. and Agrawal, Deepak K.},
  journal={bioRxiv},
  year={2026},
  month={dec},
  doi={10.64898/2026.12.12.773482}
}

```

