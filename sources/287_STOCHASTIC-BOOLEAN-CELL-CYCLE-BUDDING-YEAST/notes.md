### Source

The paper defines 15 update functions as `Heav(W_i)`, where `W_i` is a weighted sum of Boolean regulators and `Heav(x) = 1` exactly when `x > 0`. This entry uses the wild-type coefficients from the authors' final-article code repository at commit `a91ade6` (2024-09-21), which is linked from the published article. `source.raw.model_parameters.py` is an unmodified copy of that coefficient file. The January bioRxiv preprint contains an earlier coefficient set (Supplementary Table S1A); this entry follows the final-article code instead.

### Modifications

Each weighted Heaviside rule was converted to an equivalent Boolean sum-of-products expression. The conversion was checked against the weighted rules for all 216 regulator valuations.

`Cln3`, `SAC`, and `SPOC` are free inputs. In the authors' stochastic simulator, these checkpoints are updated using continuous cell-size and spindle-progress variables. Those continuous dynamics and the derived `ORI` variable are therefore not represented in this core BNET. The 15 Boolean update functions themselves are retained.

Uniform asynchronous selection of variables and gamma-distributed update delays are stochastic simulation semantics, not properties encoded by a BNET.
