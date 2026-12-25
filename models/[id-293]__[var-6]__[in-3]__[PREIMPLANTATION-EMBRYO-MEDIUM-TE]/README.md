# \[293\] PREIMPLANTATION-EMBRYO-MEDIUM-TE

 - Variables: 6
 - Inputs: 3
 - Regulations: 8
 - Publication: https://hal.science/hal-04206397
 - Source: https://github.com/mathieubolteau/scRNA2BoNI/blob/480b7c27671a111ed6adc94e6528864109180dc5/ISBRA_2023_Supp/medium_late_TE_discrimination/raw_results/raw_results.zip
 - Keywords: curated


### Source

The paper reports a family of two inferred Boolean networks for the medium TE trophectoderm stage. This entry is row 1 of `medium_TE/networks.csv` in the supplementary `raw_results.zip` archive. The published row reports MSE 0.1420978807073762 and Caspo size 8.

The selected mappings are retained in `logical_rules.txt`, and the complete family table is retained as `source.raw.networks.csv`. Only this representative is included as a separate BBM model; the other published variants remain available in the raw table.

### Modifications

The selected mappings were converted to `source.bnet` using `convert_sciborg_to_bnet.py`: `+` inside a mapping denotes AND, mappings targeting the same variable are OR-ed, and `/` and `-` in variable names were replaced by `_`. Input variables without update rules are left free, following the dataset convention. No other logical changes were made.


### Model citation

```
@inproceedings{bbm-293,
  title={Inferring Boolean Networks from Single-Cell Human Embryo Datasets},
  author={Bolteau, Mathieu and Bourdon, J{\'e}r{\'e}mie and David, Laurent and Guziolowski, Carito},
  booktitle={Bioinformatics Research and Applications},
  series={Lecture Notes in Computer Science},
  pages={431--441},
  publisher={Springer Nature Singapore},
  year={2023},
  doi={10.1007/978-981-99-7074-2_34},
  note={HAL Id: hal-04206397}
}

```

