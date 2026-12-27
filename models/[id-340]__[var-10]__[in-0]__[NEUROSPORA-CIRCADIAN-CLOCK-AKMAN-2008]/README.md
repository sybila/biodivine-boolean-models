# \[340\] NEUROSPORA-CIRCADIAN-CLOCK-AKMAN-2008

 - Variables: 10
 - Inputs: 0
 - Regulations: 10
 - Publication: https://doi.org/10.1038/msb.2008.5
 - Source: ['https://www.ebi.ac.uk/biomodels/BIOMD0000000214', 'https://archive.softwareheritage.org/api/1/revision/8492c9204a0b3d825fc30f665121bbb8a6dca627/']
 - Keywords: biomodels, sbml2bn, automatically-generated


### Source and conversion

The quantitative input is BioModels `BIOMD0000000214` (Akman et al., 2008), a Neurospora crassa circadian-clock model. It was converted with the archived CNA2021 SBML2BN pipeline at revision `8492c9204a0b3d825fc30f665121bbb8a6dca627`, using the compatibility adjustments in `tools/sbml2bn/`.

The simulation used 70 time units from the upstream curation table. All 177 COPASI trajectory points were retained. Binarization was component-wise midrange; synthesis used the MAE objective and produced one candidate network.

### Modifications

The raw conversion contained 16 variables. Six nodes outside the largest weakly connected component were removed to comply with the BBM unused-component rule: `sbmlspecies_Frq_tot`, `sbmlspecies_PWL`, `sbmlspecies_MW`, `sbmlspecies_WC1_tot`, `sbmlspecies_lFrq_tot`, and `sbmlspecies_sFrq_tot`. The retained 10-variable network is weakly connected and has no constant update functions or direct self-negation. Coverage after this filtering was 1.0 (21 of 21 distinct observed transitions on the retained variables); the unfiltered model's coverage was approximately 0.816.

The original quantitative SBML is retained as `source.quantitative.sbml`; `source.bnet` is the filtered Boolean conversion. This is an automatically generated candidate, not a biologically validated model. The conversion settings, filtering, and lack of domain validation are intentional parts of its provenance and should be considered when using it for benchmarking.


### Model citation

```
@article{bbm-340,
  title={Isoform switching facilitates period control in the Neurospora crassa circadian clock},
  author={Akman, Ozgur E. and Locke, James C. W. and Tang, Sanyi and Carr{\'e}, Isabelle and Millar, Andrew J. and Rand, David A.},
  journal={Molecular Systems Biology},
  volume={4},
  pages={164},
  year={2008},
  doi={10.1038/msb.2008.5}
}

```

