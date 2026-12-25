### Modifications

The model is provided without modifications. Its variable names and update functions are identical to `tests/ToyOndine/solution.bnet` in NORDic v2.4.1.

### Source and case study

The paper-cited NORDic v2.4.1 release contains this six-gene Boolean network for congenital central hypoventilation syndrome (CCHS), also known as Ondine syndrome. The network is used by the release's tests for network identification, simulation, drug simulation, drug repurposing, and prioritization of master regulators.

This is the complete network produced by NORDic's ToyOndine network-identification test fixture. The fixture includes the prior-knowledge network and perturbation experiments used to infer it.

### Breast-cancer follow-up

The larger breast-cancer application is not included. Its final network is not fully available in the repository's saved outputs, and reproduction would require the missing `data_BreastCancer/` and `Breast_Cancer/` inputs, DisGeNET/STRING/LINCS database credentials, and the NORDic/BoneSIS runtime dependencies. The saved notebook run generated 500 solutions over approximately 90 minutes. This case is recorded here as a possible follow-up rather than reproduced in this model.
