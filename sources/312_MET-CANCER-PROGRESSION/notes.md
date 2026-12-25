### Source

The model was retrieved from the authors' [met_model repository](https://github.com/sysbio-curie/met_model), at commit `41ad63797dc9351455d57b3e917707931ec8f9d5`. The unmodified qualitative SBML file `Orozco_Ruiz_MET_SR_2026.sbml` is included as `source.sbml`. The authors' README also identifies the model as BioModels `MODEL2603200001`. The associated publication is Orozco-Ruiz et al., *Scientific Reports* 16, article 15032 (2026), DOI `10.1038/s41598-026-44905-7`.

### Modifications

The model is provided without modifications. `sync.py` reads the SBML and exports it in the dataset's standard formats. The resulting network has 47 regulated variables, 3 free inputs (`BMP`, `GF`, and `TGFB`), and 118 regulations.
