### Source and conversion

The quantitative input is BioModels `BIOMD0000000001` (Edelstein et al., 1996), a model of a nicotinic excitatory post-synaptic potential. It was converted with the archived CNA2021 SBML2BN pipeline at revision `8492c9204a0b3d825fc30f665121bbb8a6dca627`, using the compatibility adjustments in `tools/sbml2bn/`.

The simulation used 10,000 time units from the upstream curation table. For tractability, 100 evenly spaced points were retained from the 720-point COPASI trajectory. Binarization was component-wise midrange; synthesis used the MAE objective and produced one candidate network. Coverage on the sampled trajectory was approximately 0.727.

### Modifications

The converted network has 12 weakly connected variables, no constant update functions, and no direct self-dependence. No nodes were removed. The original quantitative SBML is retained as `source.quantitative.sbml`; `source.bnet` is the Boolean conversion.

This is an automatically generated candidate, not a biologically validated model. The conversion settings, sampling, and lack of domain validation are intentional parts of its provenance and should be considered when using it for benchmarking.
