# \[210\] DRUG-SYNERGY-PREDICTION

 - Variables: 144
 - Inputs: 0
 - Regulations: 367
 - Publication: https://doi.org/10.3389/fphys.2020.00862
 - Source: https://github.com/druglogics/cascade/blob/ec6ccfb81bb72592b98fba4979a10599a4b65752/cascade_2.0.sif
 - Keywords: curated


### Modifications

The model update functions are automatically constructed from the `.sif` regulatory network. This process is described in the original paper and implemented in `sif_to_aeon.py`.

This model is an extension of model no. 148.

### Related publications

Flobak et al. (2023), *Fine tuning a logical model of cancer cells to predict drug synergies: combining manual curation and automated parameterization*, https://doi.org/10.3389/fsysb.2023.1252961, analyzes the CASCADE 2.0 topology represented by this model. The paper studies ensembles of calibrated models rather than defining a new canonical Boolean network.

### Model citation

```
@article{bbm-210,
  title={Strategies to enhance logic modeling-based cell line-specific drug synergy prediction},
  author={Niederdorfer, Barbara and Tour{\'e}, Vasundra and Vazquez, Miguel and Thommesen, Liv and Kuiper, Martin and L{\ae}greid, Astrid and Flobak, {\AA}smund},
  journal={Frontiers in Physiology},
  pages={862},
  year={2020},
  publisher={Frontiers}
}

```

