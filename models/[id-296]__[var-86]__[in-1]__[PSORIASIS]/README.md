# \[296\] PSORIASIS

 - Variables: 86
 - Inputs: 1
 - Regulations: 263
 - Publication: https://doi.org/10.1016/j.isci.2024.108859
 - Source: https://doi.org/10.5281/zenodo.10351225
 - Keywords: biomodels, curated


### Source

The model is the PsoriaSys model deposited with the official 2024 iScience article. The unmodified files from the article's [Zenodo archive](https://doi.org/10.5281/zenodo.10351225) are retained as `source.raw.sbml`, `source.raw.bnd`, and `source.raw.cfg`. The article also deposits the model as BioModels **MODEL2308300001**. The BioModels archive represents the same Boolean network: its BND and CFG files are byte-identical to the Zenodo files, and its SBML differs only in model annotations. Thus, there is no substantial difference between the published and archived model versions.

### Modifications

The identity update of `Trigger` was removed to make it a canonical free input. No other logical update rules were changed. The MaBoSS/UPMaBoSS activation and inactivation rates are simulation parameters rather than Boolean update rules; they are preserved in the raw files but are not separately simulated by the dataset.


### Model citation

```
@article{bbm-296,
  title={Dynamic Boolean modeling of molecular and cellular interactions in psoriasis predicts drug target candidates},
  author={Tsirvouli, Eirini and No{\"e}l, Vincent and Flobak, {\AA}smund and Calzone, Laurence and Kuiper, Martin},
  journal={iScience},
  volume={27},
  number={2},
  pages={108859},
  year={2024},
  publisher={Elsevier},
  doi={10.1016/j.isci.2024.108859}
}

```

