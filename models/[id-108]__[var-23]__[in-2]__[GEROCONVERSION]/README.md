# \[108\] GEROCONVERSION

 - Variables: 23
 - Inputs: 2
 - Regulations: 67
 - Publication: http://dx.doi.org/10.1111/acel.12504
 - Source: ['http://ginsim.org/model/T2DM', 'https://www.ebi.ac.uk/biomodels/MODEL1611180000']
 - Keywords: ginsim, biomodels, curated, repaired


### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `GF`, `Insulin`. Input `Therapy` is removed completely because it is unused.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 1 inactive declared edge: `Therapy -> mTORC1_S6K1`. This edge cannot change the target's update function and may be omitted by Boolean export or minimization.


### Model citation

```
@article{bbm-108,
  title={A comprehensive approach to the molecular determinants of lifespan using a Boolean model of geroconversion},
  author={Verlingue, Loic and Dugourd, Aur{\'e}lien and Stoll, Gautier and Barillot, Emmanuel and Calzone, Laurence and Londo{\~n}o-Vallejo, Arturo},
  journal={Aging cell},
  volume={15},
  number={6},
  pages={1018--1026},
  year={2016},
  publisher={Wiley Online Library}
}

```

