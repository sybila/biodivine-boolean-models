### Source

The model is the PsoriaSys model deposited with the official 2024 iScience article. The unmodified files from the article's [Zenodo archive](https://doi.org/10.5281/zenodo.10351225) are retained as `source.raw.sbml`, `source.raw.bnd`, and `source.raw.cfg`. The article also deposits the model as BioModels **MODEL2308300001**. The BioModels archive represents the same Boolean network: its BND and CFG files are byte-identical to the Zenodo files, and its SBML differs only in model annotations. Thus, there is no substantial difference between the published and archived model versions.

### Modifications

The identity update of `Trigger` was removed to make it a canonical free input. No other logical update rules were changed. The MaBoSS/UPMaBoSS activation and inactivation rates are simulation parameters rather than Boolean update rules; they are preserved in the raw files but are not separately simulated by the dataset.
