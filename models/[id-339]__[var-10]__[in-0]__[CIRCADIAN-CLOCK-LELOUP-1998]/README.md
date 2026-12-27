# \[339\] CIRCADIAN-CLOCK-LELOUP-1998

 - Variables: 10
 - Inputs: 0
 - Regulations: 12
 - Publication: https://doi.org/10.1177/074873098128999934
 - Source: ['https://www.ebi.ac.uk/biomodels/BIOMD0000000171', 'https://archive.softwareheritage.org/api/1/revision/8492c9204a0b3d825fc30f665121bbb8a6dca627/']
 - Keywords: biomodels, sbml2bn, automatically-generated


### Source and conversion

The quantitative input is BioModels `BIOMD0000000171` (Leloup and Goldbeter, 1998), whose SBML notes dedicate it to the public domain under CC0. It was converted with the archived CNA2021 SBML2BN pipeline at revision `8492c9204a0b3d825fc30f665121bbb8a6dca627`, using the compatibility adjustments in `tools/sbml2bn/`.

The simulation used 105 time units from the upstream curation table. For tractability, 200 evenly spaced points were retained from the 2,320-point COPASI trajectory. Binarization was component-wise midrange; synthesis used the MAE objective and produced one candidate network. Coverage on the sampled trajectory was approximately 0.704 before filtering and 0.739 (17 of 23 distinct transitions) after removing the isolated nodes.

### Modifications

The raw conversion contained 12 variables. Two isolated constant nodes, `sbmlspecies_Pt` and `sbmlspecies_Tt`, were removed to comply with the BBM unused-component rule. The remaining 10-variable network is weakly connected and has no constant update functions or direct self-negation. The original quantitative SBML is retained as `source.quantitative.sbml`; `source.bnet` is the filtered Boolean conversion.

This is an automatically generated candidate, not a biologically validated model. The conversion settings, sampling, filtering, and lack of domain validation are intentional parts of its provenance and should be considered when using it for benchmarking.


### Model citation

```
@article{bbm-339,
  title={A model for circadian rhythms in Drosophila incorporating the formation of a complex between the PER and TIM proteins},
  author={Leloup, Jean-Christophe and Goldbeter, Albert},
  journal={Journal of Biological Rhythms},
  volume={13},
  number={1},
  pages={70--87},
  year={1998},
  doi={10.1177/074873098128999934}
}

```

