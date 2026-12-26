# \[340\] BUDDING-YEAST-2004

 - Variables: 10
 - Inputs: 1
 - Regulations: 35
 - Publication: https://doi.org/10.1073/pnas.0305937101
 - Source: https://www.inf.udec.cl/~lilian/FPCollector/Examples/BuddingYeast.bn
 - Keywords: curated


### Source

The model is the simplified budding-yeast cell-cycle network from Li et al., *The Yeast Cell-Cycle Network Is Robustly Designed*, PNAS 101(14), 4781–4786 (2004), DOI 10.1073/pnas.0305937101. It was distributed as `BuddingYeast.bn` in the FPCollector v0.1 examples by Aracena, Cabrera-Crot, and Salinas (DOI 10.1093/bioinformatics/btaa922). The original FPCollector file is retained as `source.raw.bn`.

No exact variable-set or citation match for this 2004 network was found among the existing budding-yeast models (024, 026, 031, 146, 159, and 289). The identifiers `CIn3`, `CIn12`, `CIb12`, and `CIb56` are retained exactly as written in the FPCollector source rather than silently renaming them.

### Modifications

The FPCollector `=` assignment syntax was converted to BNET `,` syntax without changing any update function or constant. The source constant (`CIn3 = 0`) is retained in `source.bnet`; as elsewhere in BBM, synchronization represents variables without incoming regulations as free inputs in the generated models.


### Model citation

```
@article{bbm-340,
  title={The Yeast Cell-Cycle Network Is Robustly Designed},
  author={Li, Fangting and Long, Tao and Lu, Ying and Ouyang, Qi and Tang, Chao},
  journal={Proceedings of the National Academy of Sciences},
  volume={101},
  number={14},
  pages={4781--4786},
  year={2004},
  doi={10.1073/pnas.0305937101}
}

```

