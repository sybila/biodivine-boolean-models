# \[312\] FOXO3-REDUCED

 - Variables: 48
 - Inputs: 16
 - Regulations: 85
 - Publication: https://doi.org/10.1016/j.isci.2024.110956
 - Source: https://gitlab.com/uniluxembourg/lcsb/BioCore/disease_maps/boolean-modelling-of-pd-cohorts/-/blob/539feb041b8a9cc92e318025913256d2953aed05/Models/configuration%20files/FOXO3%20activity/reduced_foxo3_activity.bnd
 - Keywords: casq, curated


### Source

This is the reduced FOXO3 network from `Models/configuration files/FOXO3 activity/reduced_foxo3_activity.bnd` in the authors' `boolean-modelling-of-pd-cohorts` repository (commit `539feb041b8a9cc92e318025913256d2953aed05`), accompanying the 2024 paper. The original MaBoSS BND file is included unchanged as `source.raw.bnd`. The adjacent MaBoSS configuration files also omit `LONP1` and `mtUPR_phenotype`, consistent with this reduction. The seven main pathway SBML files in `Models/formats` are byte-for-byte identical to raw sources already included as BBM models 213–219 and are not duplicated here.

### Conversion and modifications

Each of the 64 `Node` blocks was converted to one BoolNet BNET rule. The 48 blocks with a `logic` expression retain that expression verbatim; the 16 blocks without a `logic` expression represent free inputs. They are written with a constant `0` placeholder in `source.bnet` so that `sync.py` can apply BBM's standard free-input representation. The original BND remains available for reference.

Compared with the authors' full 66-node `foxo3_acivity.bnd`, this reduction fixes `LONP1` and `mtUPR_phenotype` to false, removes those two variables, and simplifies the rules for `mt_UPR_phenotype` and `MAPK9_phosphorylated` accordingly. No other update rules were changed. The resulting deterministic network has 48 regulated variables, 16 inputs, and 85 regulations. Probabilistic initial-state parameters and simulation configurations are not part of this deterministic model entry.


### Model citation

```
@article{bbm-312,
  title={Cohort-specific boolean models highlight different regulatory modules during Parkinson's disease progression},
  author={Hemedan, Ahmed Abdelmonem and Satagopam, Venkata and Schneider, Reinhard and Ostaszewski, Marek},
  journal={iScience},
  volume={27},
  number={10},
  pages={110956},
  year={2024},
  publisher={Elsevier},
  doi={10.1016/j.isci.2024.110956}
}

```

