### Source

The model is the reduced macrophage regulatory network published by Ordaz-Arias et al. (2022).

The original reduced network is distributed as `model/MP_reduced_network.csv` in the authors' repository. The publication describes the resulting network as having 29 nodes and 52 interactions (excluding self-regulations and the identity functions of environmental inputs). `source.raw.network.csv` retains the original CSV unchanged.

### Modifications

The 19 non-input update rules were converted to `source.bnet` without logical changes. The ten identity functions for the environmental inputs (`IFNG_e`, `GMCSF_e`, `IL1B_e`, `IC_e`, `LPS_e`, `NECA_e`, `EGFR_e`, `IL4_e`, `IL6_e`, and `IL10_e`) were omitted so that these inputs remain free, following the dataset convention. No other modifications were made.
