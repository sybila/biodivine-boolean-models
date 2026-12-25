# \[311\] STOCHASTIC-BOOLEAN-DEATH-SIGNALING-MCF75C

 - Variables: 27
 - Inputs: 4
 - Regulations: 55
 - Publication: https://doi.org/10.64898/2026.09.05.749284
 - Source: https://github.com/Ktaoma/Stochastic-Boolean-Model-of-Death-Signaling-in-MCF7-5C-Predicts-Cell-Death-Inducers-and-Inhibitors/tree/e17f4a54c31b9ec3d216f6dc7fbb5080cb27b3d4
 - Keywords: curated, repaired


### Source

The preprint (DOI `10.64898/2026.09.05.749284`) defines 29 protein update functions as `Heav(W_i)`, where `W_i` is a weighted sum of Boolean regulators. `source.raw.pdf` is an unmodified copy of the preprint. `source.raw.MCF75C_Simulation.ipynb` is an unmodified copy of the authors' executable simulator at commit `e17f4a54c31b9ec3d216f6dc7fbb5080cb27b3d4`; its calibrated coefficients are `k1`-`k88`. The BNET follows this executable parameterization, as detailed below. Variable names in `source.bnet` are normalized to uppercase BNET-compatible names; `EIF2A` denotes phosphorylated eIF2α, `BECLIN1` denotes BECN1, `NFKB` denotes NFκB, and `TNFA` denotes TNFα.

### Source discrepancies

The preprint's S2 table and the executable notebook differ in six Heaviside coefficients (signs shown as used in the weighted sums):

- CCND1 baseline: preprint `-0.5`, notebook `k18 = -0.9`.
- EIF2A baseline: preprint `+0.5`, notebook `k30 = +0.9`; PERK coefficient: preprint `2.5`, notebook `k31 = 3.5`.
- BIM baseline: preprint `-0.5`, notebook `k46 = -0.9`.
- BAX baseline: preprint `-0.5`, notebook `k55 = -0.6`.
- CYCS baseline: preprint `-0.5`, notebook `k78 = -0.9`.

The executable notebook was used because the preprint's EIF2A values, together with the constitutively active PP1 rule, make EIF2A inactive and contradict the paper's PERK-to-eIF2α signaling description. The preprint and notebook are both retained for reference; no attempt was made to reconcile the stochastic or continuous parameters, which are outside the BNET.

### Conversion and omitted dynamics

- Each weighted Heaviside rule from the executable notebook was converted to an equivalent minimized Boolean sum-of-products expression, using `Heav(x) = 0` for `x <= 0` and `1` otherwise. Every converted rule was checked against its weighted rule over all regulator valuations (180 valuations in total).
- `E2` and `GL` are free inputs. `GL` is the Boolean threshold of the continuous global protein-loading variable, not one of the 29 proteins. The continuous loading dynamics, its threshold crossing, and the time-dependent E2 treatment are therefore not represented; `PERK` retains the published Boolean dependence `GL | PERK`.
- The weighted rules for `SRC` and `PP1` simplify to constant `true`. They are explicit `true` functions in `source.bnet`; the dataset's canonical input handling makes regulator-free nodes free inputs in the generated files. Fix `SRC = 1` and `PP1 = 1` when reproducing the unperturbed simulations, and set `E2` and `GL` to the desired condition-specific values.
- Stochastic asynchronous variable selection, propensities, gamma-distributed delays, continuous protein loading, and the sigmoid death readout are simulation semantics or non-Boolean outputs and are not encoded in the BNET. The notebook's commented-out time-50 PI3K inhibition (`pi3k = 0`, `k1 = -10`) and other treatment-specific perturbations are also not encoded; E2 remains a free input. The 29 protein update functions themselves are retained.

### Verification

- All 29 converted update rules were exhaustively compared with the notebook's weighted Heaviside rules (180 valuations), and all 88 notebook coefficients were cross-checked against an independent index mapping.
- The source was parsed with AEON and checked as an asynchronous graph; the dataset export was generated with `sync.py 311`.


### Model citation

```
@article{bbm-311,
  title={Stochastic Boolean Model of Death Signaling in MCF7:5C Predicts Cell Death Inducers and Inhibitors},
  author={Taoma, Kittisak and Laomettachit, Teeraphan and Sengupta, Surojeet and Wang, Yue and Clarke, Robert and Kraikivski, Pavel},
  journal={bioRxiv},
  year={2026},
  note={Posted September 10, 2026},
  doi={10.64898/2026.09.05.749284}
}

```

