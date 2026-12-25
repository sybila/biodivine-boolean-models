# \[300\] COVID-19-INTRA-CELLULAR-INFECTION

 - Variables: 100
 - Inputs: 11
 - Regulations: 190
 - Publication: https://doi.org/10.1371/journal.pcbi.1010443
 - Source: https://doi.org/10.1371/journal.pcbi.1010443.s005
 - Keywords: ginsim, curated, multi-valued


### Modifications

The original multi-valued model is preserved without modifications in `source.multivalued.sbml` and `source.ginsim.zginml`, obtained from supplementary file S5 of the publication.

`source.sbml` and `source.booleanized.sbml` contain the Booleanized representation produced with bioLQM 0.8.1 using its `booleanize` modifier (van Ham encoding). The multi-valued output node `Immune_Response` (levels 0--2) is represented by `Immune_Response_b1` and `Immune_Response_b2`, and `Inflammation` (levels 0--3) is represented by `Inflammation_b1`, `Inflammation_b2`, and `Inflammation_b3`. No other intentional changes were made.


### Model citation

```
@article{bbm-300,
  title={A novel logical model of COVID-19 intracellular infection to support therapies development},
  author={Piretto, Elena and Selvaggio, Gianluca and Bragantini, Damiano and Domenici, Enrico and Marchetti, Luca},
  journal={PLOS Computational Biology},
  volume={18},
  number={8},
  pages={e1010443},
  year={2022},
  publisher={Public Library of Science},
  doi={10.1371/journal.pcbi.1010443}
}

```

