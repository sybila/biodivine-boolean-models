# \[314\] HUMAN-GONADAL-SEX-DETERMINATION-REDUCED

 - Variables: 10
 - Inputs: 0
 - Regulations: 40
 - Publication: https://doi.org/10.1016/j.compbiolchem.2024.108225
 - Source: https://github.com/nopeless/human-gonadal-sex-determination/blob/1a079ab2dfd15a8b3b6e128f223881355753ee45/Network10.txt
 - Keywords: curated, repaired


### Source and modifications

The update functions are unchanged from `Network10.txt` in the public reproduction repository linked above. That file identifies Table 4 of the publication as its source, and the repository documentation states that the researcher provided the file. The reduced network has 10 nodes, compared with 19 nodes in BBM model 055; it is included as a separate model variant. `source.raw.bnet` preserves the original text table.

### Repairs

In the `SOX9` update function, `GATA4` and `NR5A1` have no effect: their only occurrence is in the term `(GATA4 & NR5A1 & SRY)`, which is subsumed by the separate `SRY` term. Accordingly, `source.aeon` marks the `GATA4`–`SOX9` and `NR5A1`–`SOX9` regulations as non-essential (written with unknown signs as `GATA4 -?? SOX9` and `NR5A1 -?? SOX9`). No update function was changed.


### Model citation

```
@article{bbm-314,
  title={Dynamical robustness of a Boolean model for the human gonadal sex determination},
  author={Vivanco, Erika and Goles, Eric and Montalva-Medel, Marco and Poupin, Mar{\'i}a J.},
  journal={Computational Biology and Chemistry},
  volume={113},
  pages={108225},
  year={2024},
  publisher={Elsevier}
}

```

