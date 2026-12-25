# \[301\] MACROPHAGE-POLARIZATION-BOOLEAN

 - Variables: 93
 - Inputs: 13
 - Regulations: 217
 - Publication: https://doi.org/10.3390/biology12030376
 - Source: https://www.mdpi.com/2079-7737/12/3/376/s1
 - Keywords: curated, repaired


### Source

The 2022 SSRN preprint (DOI `10.2139/ssrn.4207592`) was published in 2023 as *Biology* 12(3), 376 (DOI `10.3390/biology12030376`). The model was reconstructed from Supplementary Tables S1 and S2 and the MATLAB code in the paper's supplementary ZIP file. The original download is included as `source.supplementary.zip`; its source URL is recorded in `metadata.json`.

### Conversion and repairs

- Applied the Table S1 `Group` collapsing procedure to obtain the paper's 106 nodes, and retained all 217 edges and weights from Table S2.
- Implemented the published weighted threshold rule, `S(t+1) = thr(W S(t) - theta)`, and translated every threshold function into an equivalent minimized Boolean expression. Variable names were normalized to BNET-compatible names (`-`, `/`, and `.` replaced by `_`).
- The MATLAB code selects zero thresholds with `contains`, which also matches complex names containing `JAK` or `TYK`. Applying that condition literally does not reproduce the supplementary simulation tables. The conversion sets threshold zero only for the four constitutive proteins `JAK1`, `JAK2`, `JAK3`, and `TYK2`; this reproduces the published results.
- The nine extracellular inputs have no update functions. The four constitutive proteins have `true` update functions in `source.bnet`. BBM's canonical input handling makes all source nodes free inputs in the generated files, so the generated model has 13 inputs. Fix `JAK1`, `JAK2`, `JAK3`, and `TYK2` to active when reproducing the paper's simulations.

The regulatory graph contains feedback loops; the model is not acyclic.

### Verification

- Every converted update rule was checked against its weighted threshold function over all valuations of its regulators.
- The reconstruction reproduced all 64 distinct uninhibited input combinations and all 2,112 polarization values in Table S4, including the single- and double-inhibition conditions.


### Model citation

```
@article{bbm-301,
  title={Effective Reversal of Macrophage Polarization by Inhibitory Combinations Predicted by a Boolean Protein--Protein Interaction Model},
  author={Szegvari, Gabor and Dora, David and Lohinai, Zoltan},
  journal={Biology},
  volume={12},
  number={3},
  pages={376},
  year={2023},
  publisher={MDPI},
  doi={10.3390/biology12030376}
}

```

