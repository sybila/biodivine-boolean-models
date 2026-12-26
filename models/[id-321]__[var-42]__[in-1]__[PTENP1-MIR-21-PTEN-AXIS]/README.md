# \[321\] PTENP1-MIR-21-PTEN-AXIS

 - Variables: 42
 - Inputs: 1
 - Regulations: 117
 - Publication: https://doi.org/10.3390/ijms25158264
 - Source: https://github.com/GuptaShan/Dynamic-PTENP1-miR-21-PTEN-BNM-Model/blob/main/PTENP1_miR21_PTEN_Model.ginml
 - Keywords: ginsim, curated


### Source

The paper links to the authors' repository `https://github.com/GuptaShan/Dynamic-PTENP1-miR-21-PTEN-BNM-Model`. `source.raw.ginml` is an unmodified copy of `PTENP1_miR21_PTEN_Model.ginml` from that repository (SHA-256 `b5fd8f75ab6f98bf2ac428fe28669e727ccc2ae5fb35182037b5a7a14050b2d5`). `source.supplementary.pdf` is Supplementary Table S1 from the open-access article (SHA-256 `f33964b24c8079cca25ab8673d4c951b5a17ec893ba15a3d817f197376fbe9ea`).

### Modifications

`source.bnet` is a readable conversion of the GINML logical parameters. Each parameter row was interpreted as a minterm over the target's incoming regulators: sources listed in `idActiveInteractions` are active, and all other incoming sources are inactive; a parameter without `idActiveInteractions` is the all-zero minterm. The resulting expressions were checked exhaustively against the raw GINML truth tables (572 valuations in total). The raw file has 43 nodes and 118 edges, including the `DNA_Damage` auto-regulation. Its self-update was omitted so that `DNA_Damage` is a free input, following the dataset convention; the BNET therefore has 42 update rules and one input. No other update-rule logic was changed.

### Source discrepancy

Supplementary Table S1 interaction 98 and its `YY1` rule print `PTEN` as the negative regulator (`NOT PTEN AND NFkB`). The raw GINML instead has `PTENP1 -| YY1`, and its parameter rows implement `!PTENP1 & NFKB`. The main paper also describes a PTEN/PTENP1/YY1 circuit, consistently with the raw file. The BNET preserves the authors' GINML logic rather than silently repairing this discrepancy. The other Table S1 rules were found equivalent after conversion.


### Model citation

```
@article{bbm-321,
  title={LncRNA PTENP1/miR-21/PTEN Axis Modulates EMT and Drug Resistance in Cancer: Dynamic Boolean Modeling for Cell Fates in DNA Damage Response},
  author={Gupta, Shantanu and Silveira, Daner A. and Lorenzoni, Pedro R. and Mombach, Jos{\'e} Carlos M. and Hashimoto, Ronaldo F.},
  journal={International Journal of Molecular Sciences},
  volume={25},
  number={15},
  pages={8264},
  year={2024},
  publisher={MDPI},
  doi={10.3390/ijms25158264}
}

```

