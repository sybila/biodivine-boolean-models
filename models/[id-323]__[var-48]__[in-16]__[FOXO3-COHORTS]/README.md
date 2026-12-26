# \[323\] FOXO3-COHORTS

 - Variables: 48
 - Inputs: 16
 - Regulations: 85
 - Publication: https://doi.org/10.1016/j.isci.2024.110956
 - Source: https://gitlab.com/uniluxembourg/lcsb/BioCore/disease_maps/boolean-modelling-of-pd-cohorts/-/tree/539feb041b8a9cc92e318025913256d2953aed05/Models/configuration%20files/FOXO3%20activity
 - Keywords: casq, curated, repaired


### Source

The published article is Hemedan et al., *Cohort-specific Boolean models highlight different regulatory modules during Parkinson's disease progression*, iScience 27(10), 110956 (2024), DOI 10.1016/j.isci.2024.110956. The earlier bioRxiv version is DOI 10.1101/2024.02.20.581152.

This entry uses `reduced_foxo3_activity.bnd`, the reduced FOXO3 network supplied with the authors' cohort simulations. The unmodified BND and all seven CFG files from the authors' `Models/configuration files/FOXO3 activity` directory are retained as `source.raw.*`. The upstream repository is [boolean-modelling-of-pd-cohorts](https://gitlab.com/uniluxembourg/lcsb/BioCore/disease_maps/boolean-modelling-of-pd-cohorts), at commit `539feb041b8a9cc92e318025913256d2953aed05`.

The CFG files specify MaBoSS initial-state probabilities and, for the `dm` variants, activation/inactivation perturbations. They do not define different deterministic update functions: the supplied cohort configurations use the same BND logic. Accordingly, `source.bnet` represents the deterministic network logic only. The probabilities and rates remain available in the raw files but are not encoded in the generated AEON, SBML, or BNET models.

### Modifications

The BND `logic` expressions were converted to BNET syntax without changing their Boolean expressions. Nodes without a `logic` declaration were given placeholder `0` update rules in `source.bnet` and become canonical free inputs during synchronization. No other logical rules were changed. This is the authors' reduced FOXO3 variant, rather than a duplicate of the full FOXO3 pathway model 214.


### Model citation

```
@article{bbm-323,
  title={Cohort-specific Boolean models highlight different regulatory modules during Parkinson's disease progression},
  author={Hemedan, Ahmed Abdelmonem and Satagopam, Venkata and Schneider, Reinhard and Ostaszewski, Marek},
  journal={iScience},
  volume={27},
  number={10},
  pages={110956},
  year={2024},
  doi={10.1016/j.isci.2024.110956}
}

```

