# \[295\] DLX6-AS1-MIR-16-CELL-DEATH

 - Variables: 24
 - Inputs: 1
 - Regulations: 60
 - Publication: https://doi.org/10.1016/j.ncrna.2023.08.003
 - Source: https://github.com/GuptaShan/Boolean-model-of-Cell-Death
 - Keywords: ginsim, curated


### Source

The authors provide their model in the GitHub repository linked in the paper's Code Availability section. `source.raw.ginml` is an unmodified copy of `Cell death Boolean Model.ginml` from that repository. `source.supplementary.pdf` is Supplementary Table S1 from the open-access article (PMC10520667).

### Modifications

The model was converted from GINML to `source.aeon`. The GINML auto-regulation of `Stress_Signals` and its identity update were removed so that `Stress_Signals` is represented as a free input, following the dataset convention. No other update rules were changed. Every transcribed update rule was checked exhaustively against all parameter rows in the GINML file.

### Source discrepancies

Supplementary Table S1 prints the BMI1 rule as `E2F1 AND NOT miR-16`, whereas the GINML parameter truth table corresponds to `E2F1 OR NOT miR_16`. The AEON source preserves the authors' GINML model. The supplementary BCL2 rule also mentions `miR-145` once, but its description and the GINML file use miR-16; the AEON source preserves `miR_16`.


### Model citation

```
@article{bbm-295,
  title={The lncRNA DLX6-AS1/miR-16-5p axis regulates autophagy and apoptosis in non-small cell lung cancer: A Boolean model of cell death},
  author={Gupta, Shantanu and Silveira, Daner A. and Mombach, Jos{\'e} Carlos M. and Hashimoto, Ronaldo F.},
  journal={Non-coding RNA Research},
  volume={8},
  number={4},
  pages={605--614},
  year={2023},
  publisher={Elsevier},
  doi={10.1016/j.ncrna.2023.08.003}
}

```

