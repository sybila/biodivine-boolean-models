# \[339\] CANCER-CELL-2013

 - Variables: 7
 - Inputs: 1
 - Regulations: 20
 - Publication: https://doi.org/10.1371/journal.pone.0057009
 - Source: https://www.inf.udec.cl/~lilian/FPCollector/Examples/CancerCell.bn
 - Keywords: curated


### Source

The model is the eight-node cancer regulatory network from Yang et al., *Robustness and Backbone Motif of a Cancer Network Regulated by miR-17-92 Cluster during the G1/S Transition*, PLoS ONE 8(3), e57009 (2013), DOI 10.1371/journal.pone.0057009. It was distributed as `CancerCell.bn` in the FPCollector v0.1 examples by Aracena, Cabrera-Crot, and Salinas (DOI 10.1093/bioinformatics/btaa922). The original FPCollector file is retained as `source.raw.bn`.

This network was not present under another citation or exact variable-set match in the repository. It is distinct from the larger MAPK cancer-cell-fate model 070.

### Modifications

The FPCollector `=` assignment syntax was converted to BNET `,` syntax without changing any update function or constant. The source constants (`Cdk4 = 0`) are retained in `source.bnet`; as elsewhere in BBM, synchronization represents variables without incoming regulations as free inputs in the generated models.


### Model citation

```
@article{bbm-339,
  title={Robustness and Backbone Motif of a Cancer Network Regulated by {miR}-17-92 Cluster during the {G1/S} Transition},
  author={Yang, Lijian and Meng, Yan and Bao, Chun and Liu, Wangheng and Ma, Chengzhang and Li, Anbang and Xuan, Zhan and Shan, Ge and Jia, Ya},
  journal={PLoS ONE},
  volume={8},
  number={3},
  pages={e57009},
  year={2013},
  doi={10.1371/journal.pone.0057009}
}

```

