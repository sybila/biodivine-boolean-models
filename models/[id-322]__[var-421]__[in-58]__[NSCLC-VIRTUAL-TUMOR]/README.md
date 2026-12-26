# \[322\] NSCLC-VIRTUAL-TUMOR

 - Variables: 421
 - Inputs: 58
 - Regulations: 3167
 - Publication: https://doi.org/10.1158/0008-5472.CAN-25-2476
 - Source: https://doi.org/10.1158/0008-5472.33776086
 - Keywords: biomodelanalyzer, curated, multi-valued, repaired


### Source

The model was obtained from Supplementary Data S4 of the published article *Virtual Tumors Enable Prediction of Personalized Therapeutic Combinations for Non-Small Cell Lung Cancer* (Cancer Research 86(18), 4705–4722, 2026), DOI `10.1158/0008-5472.CAN-25-2476`. The dataset DOI is `10.1158/0008-5472.33776086`; its Figshare description identifies the file as the in silico NSCLC model for import into BioModelAnalyzer. The original bioRxiv preprint is DOI `10.1101/2025.01.07.631497`.

The source is a multi-valued BioModelAnalyzer model. The repository's AEON import performs the Booleanization used for the generated model files.

### Modifications

The unmodified downloaded JSON is retained as `source.raw.bma.json`. For compatibility with AEON's BMA JSON parser, `Model.Name` was changed from a one-element array to a string, and the visualization-only `Layout` and `ltl` fields were omitted from `source.bma.json`.

The constant `p27_amp` node (ID 1059) and its regulatory edge to `p27` were removed. Its update function is the constant `1`, and no update function references it; retaining it otherwise produces an unused variable after Booleanization. No other update functions or regulatory relationships were changed.


### Model citation

```
@article{bbm-322,
  title={Virtual Tumors Enable Prediction of Personalized Therapeutic Combinations for Non-Small Cell Lung Cancer},
  author={Clarke, Matthew A. and Barker, Charlie George and Nicholls, Ashley and Handler, Matt P. and Pickard, Lisa and Shah, Amna Z. and others},
  journal={Cancer Research},
  volume={86},
  number={18},
  pages={4705--4722},
  year={2026},
  publisher={American Association for Cancer Research},
  doi={10.1158/0008-5472.CAN-25-2476}
}

```

