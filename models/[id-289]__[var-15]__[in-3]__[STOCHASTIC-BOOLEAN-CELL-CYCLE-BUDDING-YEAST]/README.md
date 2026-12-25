# \[289\] STOCHASTIC-BOOLEAN-CELL-CYCLE-BUDDING-YEAST

 - Variables: 15
 - Inputs: 3
 - Regulations: 45
 - Publication: https://doi.org/10.1101/2024.01.04.574212
 - Source: https://github.com/Ktaoma/A-continuous-time-Boolean-model-of-the-endocycle-events-in-budding-yeast/tree/f51c5c97c730deea4f0bdad5fe54870f62540a37
 - Keywords: curated, repaired


### Source

This entry represents the January 2024 bioRxiv preprint (doi:10.1101/2024.01.04.574212), including its Table 1 update functions and Supplementary Table S1A wild-type coefficients. The equations and coefficients follow the authors' preprint-era repository commit `f51c5c97c730deea4f0bdad5fe54870f62540a37`: `simulate-Fig2.ipynb` and `model_parameters.py`. `source.raw.model_parameters.py` is an unmodified copy of that coefficient file.

The paper defines 15 update functions as `Heav(W_i)`, where `W_i` is a weighted sum of Boolean regulators and `Heav(x) = 1` exactly when `x > 0`.

### Modifications

Each weighted Heaviside rule was converted to an equivalent Boolean sum-of-products expression. The conversion was checked against the preprint-era weighted rules for all 204 regulator valuations.

`Cln3`, `SAC`, and `SPOC` are free inputs. In the authors' stochastic simulator, these checkpoints are updated using continuous cell-size and spindle-progress variables. Those continuous dynamics and the derived `ORI` variable are therefore not represented in this core BNET. The 15 Boolean update functions themselves are retained.

Uniform asynchronous selection of variables and gamma-distributed update delays are stochastic simulation semantics, not properties encoded by a BNET.


### Model citation

```
@misc{bbm-289,
  title={Normal and Aberrant Cell Cycles Characterized by a Continuous-Time Stochastic Boolean Model of Cell Cycle Regulation in Budding Yeast},
  author={Taoma, Kittisak and Tyson, John J. and Laomettachit, Teeraphan and Kraikivski, Pavel},
  year={2024},
  doi={10.1101/2024.01.04.574212},
  howpublished={bioRxiv}
}

```

