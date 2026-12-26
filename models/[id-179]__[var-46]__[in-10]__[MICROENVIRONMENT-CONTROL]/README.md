# \[179\] MICROENVIRONMENT-CONTROL

 - Variables: 46
 - Inputs: 10
 - Regulations: 149
 - Publication: http://dx.doi.org/10.1158/0008-5472.CAN-19-3147
 - Source: ['http://ginsim.org/model/EMT_Selvaggio_etal', 'https://www.ebi.ac.uk/biomodels/MODEL2004040001']
 - Keywords: ginsim, biomodels, curated, multi-valued


### Modifications

The model is provided without modifications.

### Declared and effective regulators

The exact audit of the original GINML update rules found 1 inactive declared interaction: `ITG_AB -> FA` (`ITG_AB:FA`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

### Rule conflicts

The following reachable assignments have overlapping output levels. They are reported as conflicts and excluded from edge-toggle witnesses:
- FA: outputs (1, 2) at {'FAK_SRC': 1, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 1, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7
- FA: outputs (1, 2) at {'FAK_SRC': 2, 'ITG_AB': 0, 'PAK': 1}, interaction mask 5
- FA: outputs (1, 2, 3) at {'FAK_SRC': 2, 'ITG_AB': 1, 'PAK': 1}, interaction mask 7

### Model citation

```
@article{bbm-179,
  title={Hybrid Epithelial--Mesenchymal Phenotypes Are Controlled by Microenvironmental FactorsMicroenvironment Driving EMT Plasticity},
  author={Selvaggio, Gianluca and Canato, Sara and Pawar, Archana and Monteiro, Pedro T and Guerreiro, Patr{\'\i}cia S and Br{\'a}s, M Manuela and Janody, Florence and Chaouiya, Claudine},
  journal={Cancer research},
  volume={80},
  number={11},
  pages={2407--2420},
  year={2020},
  publisher={AACR}
}

```

