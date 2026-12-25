# \[291\] NORDIC-CCHS

 - Variables: 6
 - Inputs: 0
 - Regulations: 26
 - Publication: https://doi.org/10.21105/joss.05532
 - Source: https://github.com/clreda/NORDic/blob/v2.4.1/tests/ToyOndine/solution.bnet
 - Keywords: nordic


### Modifications

The model is provided without modifications. Its variable names and update functions are identical to `tests/ToyOndine/solution.bnet` in NORDic v2.4.1.

### Source and case study

The paper-cited NORDic v2.4.1 release contains this six-gene Boolean network for congenital central hypoventilation syndrome (CCHS), also known as Ondine syndrome. The network is used by the release's tests for network identification, simulation, drug simulation, drug repurposing, and prioritization of master regulators.

This is the complete network produced by NORDic's ToyOndine network-identification test fixture. The fixture includes the prior-knowledge network and perturbation experiments used to infer it.

### Breast-cancer follow-up

The larger breast-cancer application is not included. Its final network is not fully available in the repository's saved outputs, and reproduction would require the missing `data_BreastCancer/` and `Breast_Cancer/` inputs, DisGeNET/STRING/LINCS database credentials, and the NORDic/BoneSIS runtime dependencies. The saved notebook run generated 500 solutions over approximately 90 minutes. This case is recorded here as a possible follow-up rather than reproduced in this model.


### Model citation

```
@article{bbm-291,
  title={NORDic: a Network-Oriented package for the Repurposing of Drugs},
  author={Réda, Clémence and Delahaye-Duriez, Andrée},
  journal={Journal of Open Source Software},
  volume={8},
  number={90},
  pages={5532},
  year={2023},
  publisher={The Open Journal},
  doi={10.21105/joss.05532},
  url={https://doi.org/10.21105/joss.05532}
}

```

