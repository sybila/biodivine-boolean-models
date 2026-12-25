### Source

The paper studies the SP1 subnetwork regulating gene expression in familial angioedema. Reference 59 links to the authors' `Frustration-and-Energy-Tool-Boolean-Networks` repository; its `network.txt` at commit `5c9e7fef81678edd47992c5137f38b244035a039` contains an explicit six-rule Boolean network. The synchronous attractors of these rules match the length-6 and length-2 cycles shown for this subnetwork in the paper's supplementary material. This entry uses that machine-readable network rather than attempting to reconstruct the larger disease networks, which are presented only as figure images.

`source.raw.rules.txt` is an unchanged copy of the repository's `network.txt` (CSV with `targets,factors` columns). `source.bnet` is a direct syntax conversion of the same six rules. The original `X1`–`X6` identifiers are retained; no unsupported mapping to gene names has been inferred.

### Model and verification

The model has six variables, eight regulations, and no free inputs. Exhaustive synchronous enumeration of all 64 states gives a length-6 attractor (`000000` → `010000` → `011000` → `111000` → `101000` → `100000` → `000000`) and a length-2 attractor (`001000` ↔ `110000`), with basin sizes 60 and 4, respectively. These cycles agree with supplementary Figures S1 and S3 and with the repository's saved outputs. The paper's prose reports different basin sizes (54 and 2); the explicit rules and repository outputs give 60 and 4, so the rules were preserved without adjustment.

The source rules define synchronous (parallel) updating. The paper's intricate and state-dependent updating modes are simulation schedules, not additional Boolean update functions, and therefore are not encoded in this BNET representation.
