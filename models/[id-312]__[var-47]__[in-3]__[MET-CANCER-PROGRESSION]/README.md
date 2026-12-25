# \[312\] MET-CANCER-PROGRESSION

 - Variables: 47
 - Inputs: 3
 - Regulations: 118
 - Publication: https://doi.org/10.1038/s41598-026-44905-7
 - Source: https://github.com/sysbio-curie/met_model/blob/41ad63797dc9351455d57b3e917707931ec8f9d5/Orozco_Ruiz_MET_SR_2026.sbml
 - Keywords: curated


### Source

The model was retrieved from the authors' [met_model repository](https://github.com/sysbio-curie/met_model), at commit `41ad63797dc9351455d57b3e917707931ec8f9d5`. The unmodified qualitative SBML file `Orozco_Ruiz_MET_SR_2026.sbml` is included as `source.sbml`. The authors' README also identifies the model as BioModels `MODEL2603200001`. The associated publication is Orozco-Ruiz et al., *Scientific Reports* 16, article 15032 (2026), DOI `10.1038/s41598-026-44905-7`.

### Modifications

The model is provided without modifications. `sync.py` reads the SBML and exports it in the dataset's standard formats. The resulting network has 47 regulated variables, 3 free inputs (`BMP`, `GF`, and `TGFB`), and 118 regulations.


### Model citation

```
@article{bbm-312,
  title={Mesenchymal to epithelial transition (MET) in cancer progression: insights from logical modeling},
  author={Orozco-Ruiz, Sophia and Ruscone, Marco and Barillot, Emmanuel and Destaing, Olivier and Calzone, Laurence},
  journal={Scientific Reports},
  volume={16},
  number={1},
  pages={15032},
  year={2026},
  publisher={Springer Nature},
  doi={10.1038/s41598-026-44905-7}
}

```

