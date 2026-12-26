# \[287\] TOLEROGENIC-DENDRITIC-CELLS

 - Variables: 49
 - Inputs: 1
 - Regulations: 99
 - Publication: https://doi.org/10.1101/2023.08.22.554293
 - Source: https://github.com/karenunez/logical_model_tolDC/blob/fb329e957403a41ac1b4d4f0449677c12ff06ba8/model_tolerization_IL10.zginml
 - Keywords: ginsim, curated


### Modifications

The model was converted from the authors' GINsim archive to BNET without changing any update expressions. IL10 remains the original free input. The original archive is retained as `source.raw.zginml`.

### Source

The model and analysis notebook were obtained from the authors' repository at commit `fb329e957403a41ac1b4d4f0449677c12ff06ba8`. The publication is a bioRxiv preprint.

### Declared and effective regulators

The symbolic audit of `source.raw.zginml` found 6 inactive declared edges: `CEBPB -> CCL18`; `GAL4 -> CCR7`; `TCF7L2 -> CCL18`; `TCF7L2 -> CCR7`; `TCF7L2 -> IL10_gene`; `TFCP2L1 -> IL10_gene`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.


### Model citation

```
@article{bbm-287,
  title={Logical model of human tolerogenic dendritic cells and their participation in autoimmune disease},
  author={Nu{\~n}ez-Reza, Karen J. and Lozano-Jim{\'e}nez, Isaac and Mart{\'i}nez-Hern{\'a}ndez, Leslie and Medina-Rivera, Alejandra},
  journal={bioRxiv},
  year={2023},
  publisher={Cold Spring Harbor Laboratory},
  doi={10.1101/2023.08.22.554293}
}

```

