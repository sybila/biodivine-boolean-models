# \[317\] ANGIOEDEMA-SP1-SUBNETWORK

 - Variables: 6
 - Inputs: 0
 - Regulations: 8
 - Publication: https://doi.org/10.3390/ijms262411976
 - Source: https://github.com/aer-neo/Frustration-and-Energy-Tool-Boolean-Networks/blob/5c9e7fef81678edd47992c5137f38b244035a039/network.txt
 - Keywords: curated


### Source

The paper studies the SP1 subnetwork regulating gene expression in familial angioedema. Reference 59 links to the authors' `Frustration-and-Energy-Tool-Boolean-Networks` repository; its `network.txt` at commit `5c9e7fef81678edd47992c5137f38b244035a039` contains an explicit six-rule Boolean network. The synchronous attractors of these rules match the length-6 and length-2 parallel-mode cycles shown in supplementary Figure S1 and in the repository's saved outputs. This entry uses that machine-readable network rather than attempting to reconstruct the larger disease networks, which are presented only as figure images.

`source.raw.rules.txt` is an unchanged copy of the repository's `network.txt` (CSV with `targets,factors` columns). `source.bnet` is a direct syntax conversion of the same six rules. The original `X1`–`X6` identifiers are retained; no unsupported mapping to gene names has been inferred.

### Model and verification

The model has six variables, eight regulations, and no free inputs. Exhaustive synchronous enumeration of all 64 states gives a length-6 attractor (`000000` → `010000` → `011000` → `111000` → `101000` → `100000` → `000000`) and a length-2 attractor (`001000` ↔ `110000`), with basin sizes 60 and 4, respectively. Figure S1 supports these parallel-mode cycles, and the repository's saved outputs also give basin sizes 60 and 4. Figure S3 instead concerns intricate block-sequential updating and shows a separate unique length-8 cycle; it is not another view of the synchronous cycles. The paper's prose reports different basin sizes (54 and 2); the explicit rules and repository outputs give 60 and 4, so the rules were preserved without adjustment.

The source rules define synchronous (parallel) updating. The paper's intricate and state-dependent updating modes are simulation schedules, not additional Boolean update functions, and therefore are not encoded in this BNET representation.


### Model citation

```
@article{bbm-317,
  title={Boolean Networks with Classic and New Updating Modes Applied to Genetic Regulation in Some Familial Diseases},
  author={Demongeot, Jacques and Diallo, Abdoul Khadir and Hazgui, Hana and Jelassi, Mariem and Kelloufi, Fatine and ben Khalfallah, Houssem and Espinoza, Alonso and Montalva-Medel, Marco},
  journal={International Journal of Molecular Sciences},
  volume={26},
  number={24},
  pages={11976},
  year={2025},
  publisher={MDPI},
  doi={10.3390/ijms262411976},
  url={https://doi.org/10.3390/ijms262411976}
}

```

