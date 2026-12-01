# \[097\] DROSOPHILA-WINGS-AP

 - Variables: 8
 - Inputs: 2
 - Regulations: 14
 - Publication: http://dx.doi.org/10.1534/genetics.106.061218
 - Source: http://ginsim.org/node/69
 - Keywords: ginsim, curated


### Modifications

The model is provided without modifications.

### Declared and effective regulators

This is the two-cell Apterous-dependent model in the [GINsim model repository](https://ginsim.github.io/models/2006-drosophila-DV-boundary/). The GINsim graph declares 16 regulatory edges. Fourteen can change their target's next value for at least one assignment of its other regulators. The two exceptions are `N -> Ser` and `N2 -> Ser2`, the Notch-to-Serrate edge in each cell.

The same four cases cover both cells. Hold Apterous fixed and read across a row to see the effect of switching Notch on. These values also appear in Table 2 of the [two-cell model publication](https://doi.org/10.1016/j.biosystems.2005.10.003).

| Apterous | Next Serrate with Notch off | Next Serrate with Notch on |
| --- | --- | --- |
| 0 | 0 | 0 |
| 1 | 1 | 1 |

The SBML export omits both edges and preserves all ten GINsim update tables. The BBM BNET preserves the eight regulated updates and exposes `Ap` and `Ap2` as free inputs. Their GINsim basal values are 1 and 0, respectively.

From the repository root, run `python3 sources/097_DROSOPHILA-WINGS-AP/check_regulations.py` with the repository requirements installed. It prints a witness for each effective edge and checks the exports across all 1,024 Boolean states.


### Model citation

```
@article{bbm-097,
  title={Dynamical analysis of the regulatory network defining the dorsal--ventral boundary of the Drosophila wing imaginal disc},
  author={Gonz{\'a}lez, Aitor and Chaouiya, Claudine and Thieffry, Denis},
  journal={Genetics},
  volume={174},
  number={3},
  pages={1625--1634},
  year={2006},
  publisher={Oxford University Press}
}

```

