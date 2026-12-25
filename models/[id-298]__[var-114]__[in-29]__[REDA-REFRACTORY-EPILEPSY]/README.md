# \[298\] REDA-REFRACTORY-EPILEPSY

 - Variables: 114
 - Inputs: 29
 - Regulations: 119
 - Publication: https://doi.org/10.1007/978-3-031-15034-0_5
 - Source: https://github.com/clreda/PrioritizationMasterRegulators/blob/28bbfcdbf7b6399529e22d5e4d1af9721245ee08/refractory_epilepsy/solution.bnet
 - Keywords: curated, bonesis, repaired


### Source and reconstruction

The model is the refractory-epilepsy network produced by the authors' `PrioritizationMasterRegulators` code for the CMSB 2022 paper. The repository's `model_selection.py` selects the solution maximizing its general topological criterion and writes it to `refractory_epilepsy/solution.bnet`. The saved final network is semantically identical to `bn0.bnet` in `refractory_epilepsy/solutions-1_binthres=0.265_NPC-SHSY5Y_5.zip`; that unmodified 233-variable export is retained as `source.raw.bnet`. The inference pipeline itself was not rerun.

### Modifications

The raw export contains 90 isolated variables with constant update functions and no regulatory connection to any other variable. These were removed because they cannot affect the network dynamics and are rejected by the dataset's validation pipeline:

`ACVR1B`, `ALDOA`, `AP3B2`, `ARL3`, `ATP5G3`, `ATP6V1A`, `CACNB2`, `CACNG2`, `CADPS`, `CALM3`, `CAP2`, `CDC7`, `CDH18`, `CDK14`, `CEND1`, `CKAP2`, `CKS2`, `CLSTN3`, `CNTN5`, `COX6C`, `CPNE6`, `CPNE7`, `CYP2C8`, `EPHA4`, `FAM216A`, `FGF9`, `GABRA3`, `GABRB2`, `GABRG2`, `GFPT1`, `GLS`, `GPLD1`, `GPR12`, `GPRASP1`, `IFT57`, `IMPG2`, `KCNC2`, `KCNJ3`, `KCNQ3`, `KIF3C`, `L1CAM`, `LIN7B`, `MAP3K9`, `MCF2`, `MOAP1`, `MORF4L1`, `MTRF1`, `MTUS2`, `MYO1B`, `MYO5A`, `NAP1L2`, `NAP1L3`, `NDUFB11`, `NEFM`, `NELL2`, `NLGN4X`, `NMNAT2`, `NPTN`, `NRCAM`, `NSG1`, `OPCML`, `OSBPL10`, `PAK3`, `PDP1`, `POLE3`, `PRPS1`, `RAD54B`, `RASGRP1`, `RBMS1`, `REEP1`, `REPS2`, `RTN3`, `SCN1A`, `SEZ6L`, `SH3GL2`, `SLC16A6`, `SLC25A12`, `SLC2A3`, `SLIT3`, `SMPX`, `SNX10`, `SOD1`, `SV2A`, `SV2B`, `TMEM35`, `TSPYL4`, `TTC39A`, `UCHL1`, `UQCR10`, and `VAV3`.

The remaining 29 constant update functions were omitted to represent their variables as canonical free inputs, following the dataset convention:

`ADAM22`, `AMPH`, `ARNTL2`, `ATP1A3`, `ATP1B3`, `CACNB4`, `CALY`, `ELOVL4`, `ENO2`, `FAR2`, `GABARAPL1`, `GABRA4`, `GAP43`, `GPI`, `GUCY1A2`, `PAK7`, `PCSK2`, `PDE10A`, `RAB3A`, `SCN8A`, `SLC7A8`, `SLITRK3`, `SNAP25`, `STXBP1`, `SULT4A1`, `SYT13`, `THY1`, `TSPAN13`, and `TSPAN7`.

All other update functions are preserved from the authors' selected solution. The resulting network has 114 non-input variables and 29 inputs (143 variables in total), with 119 regulations.


### Model citation

```
@incollection{bbm-298,
  title={Prioritization of Candidate Genes Through Boolean Networks},
  author={Réda, Clémence and Delahaye-Duriez, Andrée},
  booktitle={Computational Methods in Systems Biology},
  series={Lecture Notes in Computer Science},
  volume={13447},
  pages={89--121},
  year={2022},
  publisher={Springer International Publishing},
  address={Cham},
  doi={10.1007/978-3-031-15034-0_5},
  url={https://doi.org/10.1007/978-3-031-15034-0_5}
}

```

