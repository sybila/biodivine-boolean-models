### Modifications

The model was converted from the authors' GINsim archive to BNET without changing any update expressions. IL10 remains the original free input. The original archive is retained as `source.raw.zginml`.

### Source

The model and analysis notebook were obtained from the authors' repository at commit `fb329e957403a41ac1b4d4f0449677c12ff06ba8`. The publication is a bioRxiv preprint.

### Declared and effective regulators

The symbolic audit of `source.raw.zginml` found 6 inactive declared edges: `CEBPB -> CCL18`; `GAL4 -> CCR7`; `TCF7L2 -> CCL18`; `TCF7L2 -> CCR7`; `TCF7L2 -> IL10_gene`; `TFCP2L1 -> IL10_gene`. Such edges cannot change the target's update function and may be omitted by Boolean export or minimization.
