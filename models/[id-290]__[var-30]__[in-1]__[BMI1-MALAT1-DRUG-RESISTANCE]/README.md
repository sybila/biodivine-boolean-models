# \[290\] BMI1-MALAT1-DRUG-RESISTANCE

 - Variables: 30
 - Inputs: 1
 - Regulations: 91
 - Publication: https://doi.org/10.1016/j.ncrna.2023.10.008
 - Source: https://github.com/GuptaShan/Dynamic-BNM-Drug-Resistance/blob/main/Drug%20Resistance%20Model.ginml
 - Keywords: ginsim, curated, repaired


### Modifications

The original authors' GINML 2.1 file is preserved as `source.raw.ginml` (SHA-256 `e635ac96177d0a890b794e777e1fc184f5b32ef519aaa45c45c3181edac9926c`). `source.bnet` is a readable conversion of its logical parameters. `DNA_Damage` is declared implicitly as a free input by omitting its update rule, matching the dataset convention; its identity auto-regulation remains in the raw GINML.

One rule was repaired using Supplementary Table S1 and its accompanying description:

- `Myc`: the supplement gives `(E2F1 OR p38MAPK OR NOT p21) AND NOT RB AND NOT miR-145`. The raw GINML instead has the opposite truth values for the two valuations with `miR145 = RB = 0`, `p21 = 1`, and `E2F1 = 0`: it activates Myc when `p38MAPK = 0` and does not activate it when `p38MAPK = 1`. The BNET follows the supplement. This also makes `p38MAPK` a positive regulator in the inferred graph, unlike the raw GINML's negative edge annotation; the supplement describes p38MAPK as activating Myc.

The supplement and raw file contain a few internal inconsistencies. The BNET follows the raw GINML and the accompanying biological descriptions in these cases:

- `ATM`: the printed supplement rule says `OR BMI1`, but its description says “absence of BMI1”; the raw GINML implements `NOT BMI1`.
- `BAX`: the printed supplement rule says `AND NOT p53_K`, but its description and the raw GINML require `p53_K`; the BNET uses `p53_K & (!BCL2 | !KLF4)`.
- `Senescence`: the printed supplement rule says `p21 AND NOT CDK2_CycE`, but the raw GINML and description use the p53_A, p21, and Myc regulators; the BNET uses `p53_A & p21 & !Myc`.

The raw GINML contains 31 nodes and 92 edges, including the DNA_Damage auto-regulation and four output nodes. The paper prose instead mentions 27 signaling components and 85 direct interconnections; the file was not changed to force agreement with that prose.


### Model citation

```
@article{bbm-290,
  title={A dynamic Boolean network reveals that the BMI1 and MALAT1 axis is associated with drug resistance by limiting miR-145-5p in non-small cell lung cancer},
  author={Gupta, Shantanu and Silveira, Daner A. and Piedade, Gabriel P. S. and Ostrowski, Miguel P. and Mombach, Jos{\'e} Carlos M. and Hashimoto, Ronaldo F.},
  journal={Non-coding RNA Research},
  volume={9},
  number={1},
  pages={185--193},
  year={2024},
  publisher={Elsevier},
  doi={10.1016/j.ncrna.2023.10.008}
}

```

