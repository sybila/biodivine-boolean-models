### Source

The paper defines 15 update functions as `Heav(W_i)`, where `W_i` is a weighted sum of Boolean regulators and `Heav(x) = 1` exactly when `x > 0`. This entry uses the wild-type coefficients and corresponding equations from the authors' final-article code repository at commit `a91ade613b100ab786eac983611d0efa7ef21324` (2024-09-21), which is linked from the published article. `source.raw.model_parameters.py` is an unmodified copy of that coefficient file. The January 2024 bioRxiv preprint (doi:10.1101/2024.01.04.574212) also exists, but its model equations and coefficients differ; this entry follows the journal version.

### Modifications

Each weighted Heaviside rule was converted to an equivalent Boolean sum-of-products expression. The conversion was checked against the final-article weighted rules for all 216 regulator valuations.

`Cln3`, `SAC`, and `SPOC` are free inputs. In the authors' stochastic simulator, these checkpoints are updated using continuous cell-size and spindle-progress variables. Those continuous dynamics and the derived `ORI` variable are therefore not represented in this core BNET. The 15 Boolean update functions themselves are retained.

Uniform asynchronous selection of variables and gamma-distributed update delays are stochastic simulation semantics, not properties encoded by a BNET.
