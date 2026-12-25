# \[272\] FLT3-ITD-AML-SIGNALING

 - Variables: 25
 - Inputs: 5
 - Regulations: 85
 - Publication: https://doi.org/10.7554/eLife.90532.2
 - Source: https://github.com/IlyaLab/LogicModelMerger/blob/main/Models/Latini2023_JMD_updated.sbml
 - Keywords: curated, repaired


### Modifications

The model is taken from a different paper (https://github.com/IlyaLab/LogicModelMerger/tree/main) where it was translated to SBML. The original model files are also
available (https://github.com/SaccoPerfettoLab/FLT3-ITD_driven_AML_Boolean_models/tree/main), but are only listed in some R-specific format, so taking the SBML
was much easier. Also note that there are many versions of the model, as this is intended as patient-specific model. As such, this is only one possible version
among all presented models.

Also, the .sbml model contained some syntax errors in update functions of model inputs `PTPN1`, `KIT`, `TNF`, `IGF1R`, `PDPK1`. These have been updated such that
the input variable simply has no transition object.

Furthermore, dual regulations have been declared as two regulations (`MAP2K1 -> FLT3`, `PIK3CA -> MAP2K1`, `TSC2 -> PTEN`). These were initially changed to `dual`, as per SBML spec, but were changed back to `unknown` during the AEON v2 migration because the update functions do not satisfy the dual constraint (see below).

Update functions of `RPS6`, `RPS6KA1`, `PTPN11`, `KRAS` and `RPS6KB1` contained doubly-nested `<apply>` which has been removed.

Finally, the following regulations were marked as non-essential:
 - TNF has no effect in FLT3.
 - MAPK8 has no effect in FLT3.
 - MAP2K1 has no effect in FLT3.
 - STAT3 has no effect in FLT3.
 - IGF1R has no effect in FLT3.
 - MAP2K1 has no effect in MAPK1.
 - FLT3 has no effect in MAPK14.
 - PIK3CA has no effect in MAP2K1.
 - MTOR has no effect in MAP2K1.
 - RPS6KB1 has no effect in MAP2K1.
 - IGF1R has no effect in IRS1.
 - PTPN1 has no effect in IRS1.
 - CBL has no effect in INSR.
 - KIT has no effect in GRB2.
 - GSK3B has no effect in PTEN.
 - CREB1 has no effect in PTEN.
 - TSC2 has no effect in PTEN.
 - RPS6KB1 has no effect in PTEN.
 - RPS6 has no effect in PTEN.
 - GSK3B has no effect in TSC2.
 - GSK3B has no effect in CREB1.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `MAP2K1 -> FLT3`
 - `PIK3CA -> MAP2K1`
 - `TSC2 -> PTEN`


### Model citation

```
@article{bbm-272,
  title={Unveiling the signaling network of FLT3-ITD AML improves drug sensitivity prediction},
  author={Latini, Sara and Venafra, Veronica and Massacci, Giorgia and Bica, Valeria and Graziosi, Simone and Pugliese, Giusj Monia and Iannuccelli, Marta and Frioni, Filippo and Minnella, Gessica and Marra, John Donald and others},
  journal={Elife},
  volume={12},
  pages={RP90532},
  year={2024},
  publisher={eLife Sciences Publications Limited}
}

```

