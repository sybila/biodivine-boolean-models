# \[341\] THROMBIN-GENERATION-STORTELDER-1997

 - Variables: 11
 - Inputs: 1
 - Regulations: 12
 - Publication: https://www.narcis.nl/publication/RecordID/oai:cwi.nl:4725
 - Source: ['https://www.ebi.ac.uk/biomodels/BIOMD0000000358', 'https://archive.softwareheritage.org/api/1/revision/8492c9204a0b3d825fc30f665121bbb8a6dca627/']
 - Keywords: biomodels, sbml2bn, automatically-generated


### Source and conversion

The quantitative input is BioModels `BIOMD0000000358` (Stortelder et al., 1997), a model of thrombin generation in blood coagulation. It was converted with the archived CNA2021 SBML2BN pipeline at revision `8492c9204a0b3d825fc30f665121bbb8a6dca627`, using the compatibility adjustments in `tools/sbml2bn/`.

The simulation used 15 time units from the upstream curation table. For tractability, 100 evenly spaced points were retained from the 1,234-point COPASI trajectory. Binarization was component-wise midrange; synthesis used the MAE objective and produced one candidate network. Coverage on the sampled trajectory was 0.8.

### Modifications

The converted network has 12 weakly connected variables and no direct self-dependence. `sbmlspecies_RVV` is an exogenous Russell's viper venom activator; its constant update function is represented as a free input by the standard BBM input normalization rather than as a claim that the activator is permanently present. The original quantitative SBML is retained as `source.quantitative.sbml`; `source.bnet` is the Boolean conversion.

This is an automatically generated candidate, not a biologically validated model. The conversion settings, input normalization, and lack of domain validation are intentional parts of its provenance and should be considered when using it for benchmarking.


### Model citation

```
@techreport{bbm-341,
  title={Mathematical modelling in blood coagulation: simulation and parameter estimation},
  author={Stortelder, W. J. H. and Hemker, P. W. and Hemker, H. C.},
  institution={CWI, Modelling, Analysis and Simulation},
  number={R 9720},
  pages={1--11},
  year={1997}
}

```

