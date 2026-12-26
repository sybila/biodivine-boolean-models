# \[312\] ICD-PHENOMENOLOGICAL

 - Variables: 11
 - Inputs: 2
 - Regulations: 26
 - Publication: https://doi.org/10.3389/fphys.2020.590479
 - Source: https://github.com/sysbio-curie/ICD/tree/8b2764b61bdd4b452a036b2af21c4a219cb98289
 - Keywords: curated


### Source

The paper's authors deposit the phenomenological UPMaBoSS model as `ICD_phenomenological.bnd`, `ICD_phenomenological.cfg`, and `ICD_phenomenological.upp` in [sysbio-curie/ICD](https://github.com/sysbio-curie/ICD), commit `8b2764b61bdd4b452a036b2af21c4a219cb98289`. Unmodified copies are retained as `source.raw.bnd`, `source.raw.cfg`, and `source.raw.upp`. The paper describes this as a 13-node phenomenological model of immunogenic cell death.

### Boolean conversion

`source.bnet` is a Boolean abstraction of the deposited model, not a byte-for-byte copy of the BND file. I used the MaBoSS logical-rule construction `(!X & U) | (X & !D)`, where `U` and `D` are the conditions under which `rate_up` and `rate_down` are nonzero. Static transition rates determine timing in UPMaBoSS and are not encoded in the Boolean network.

The UPP population updates were included as Boolean conditions: `$expCALR`, `$secrATP`, and `$secrHMGB1` refer to `CALR`, `ATP`, and `HMGB1`; `$popCTL` refers to `CTL`; and `$popTumorCell` refers to `TumorCell`. Population probabilities were thresholded to the corresponding node being active. Continuous population sizes, initial probability distributions, and population-level death/division kinetics are not represented. `TumorCell` and `DC` are free inputs. The resulting network has 13 nodes: 11 update rules and 2 inputs.

### Verification

The converted BNET was parsed with biodivine-aeon 1.4.3, and its asynchronous graph was constructed successfully with 13 variables and 2 inputs. Its update functions were exhaustively compared with the MaBoSS-generated logical rules over 100 regulator valuations. The repository's `sync.py 312` export was also run successfully.


### Model citation

```
@article{bbm-312,
  title={Dynamical Boolean Modeling of Immunogenic Cell Death},
  author={Checcoli, Andrea and Pol, Jonathan G. and Naldi, Aurelien and Noel, Vincent and Barillot, Emmanuel and Kroemer, Guido and Thieffry, Denis and Calzone, Laurence and Stoll, Gautier},
  journal={Frontiers in Physiology},
  volume={11},
  pages={590479},
  year={2020},
  publisher={Frontiers Media SA},
  doi={10.3389/fphys.2020.590479}
}

```

