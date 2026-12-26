# Issue #97: corrected CellCollective models

## Outcome

The linked repository is a useful **alternative source**, but it is not a drop-in replacement for the current BBM sources. I added AEON-parseable corrected source variants for the 18 models listed in its `corrected_models_list.csv` as `sources/<model>/source.corrected.bnet`. The existing CellCollective sources and all files under `models/` are unchanged.

This distinction is intentional. BBM's `sync.py` currently canonicalizes source nodes as free inputs: identity update functions are rejected by `check_unused_variables`, and `erase_inputs` clears every update function on a variable with no predecessors, including explicit `0` and `1` functions. Consequently, simply renaming a corrected file to `source.bnet` would either fail static analysis or discard the fixed-node corrections. Promoting these alternatives to the default models requires a separate decision about fixed-node representation and a model regeneration.

## Inventory of the linked collection

I examined `kyuhyongpark/cubewalkers-analysis` at commit `ffe6358563578f009ca38303bd38ac7cc89e3011`.

- `models/corrected_models` contains 72 files, while `models/cell_collective` contains 74.
- 50 corrected files are byte-identical to their CellCollective counterparts.
- 22 files differ. Eighteen are the entries documented in `corrected_models_list.csv` and are included here as alternative sources.
- The other four differences are naming or comment-only changes and do not alter the update functions:
  - `Arabidopsis thaliana Cell Cycle.txt` (BBM 058): semicolons in node names replaced by underscores.
  - `Lac Operon.txt` (BBM 063): comments only; the file explicitly says that no rule modification is necessary.
  - `Regulation of the L-arabinose operon of Escherichia coli.txt` (BBM 067): comments only.
  - `Treatment of Castration-Resistant Prostate Cancer.txt` (BBM 071): periods in node names replaced by underscores.
- Two CellCollective files have no corrected counterpart: `Predicting Variabilities in Cardiac Gene.txt` (BBM 053) and `Signaling Pathway for Butanol Production in Clostridium beijerinckii NRRL B-598.txt` (BBM 077).

The added files retain the corrected identity and constant rules. Only `&&`/`||` were normalized to AEON's `&`/`|` syntax, and a provenance header was added. They are named `source.corrected.bnet`, rather than `source.bnet`, so the existing synchronization pipeline does not select them.

## Models with substantive corrections

The node counts below are the total number of variables plus inputs in the current distributed model and in the corrected source. The last column counts update functions that are semantically different after aligning names and treating BBM free inputs as free inputs. It is not a textual diff: equivalent De Morgan and operator-order changes are not counted.

| BBM ID | Model | Correction from the linked collection | Nodes current → corrected | Different update functions |
|---|---|---|---:|---:|
| 001 | Signaling in Macrophage Activation | Fix `External_Activator=1` and remove the merged source node; dependent rules are changed. | 321 → 320 | 83 |
| 006 | HGF Signaling in Keratinocytes | Fix `AKAP12=PTEN=DUSP1=0` and `PAI-1=1`. | 68 → 68 | 4 |
| 009 | Yeast Apoptosis | Fix `HK=1`, remove the merged source node, and change dependent rules. | 73 → 72 | 16 |
| 011 | Guard Cell Abscisic Acid Signaling | Fix `ABH1=ERA1=GCR1=1`. | 44 → 44 | 3 |
| 012 | T Cell Receptor Signaling | Fix `lckr_input=1`, `unknown_input=1`, `unknown_input2=0`, and `unknown_input3=1`; remove the three merged `unknown_input*` source nodes. | 101 → 98 | 14 |
| 014 | T-LGL Survival Network 2008 | Fix `TAX=CD45=0`; change `IFN` to `IFNG` in the `CREB` rule and remove `IFN`. | 61 → 60 | 3 |
| 016 | IL-1 Signaling | Fix six nodes to 1 (`abin2`, `ck2`, `ikka`, `ikkb`, `mtorc2`, `pdk1`) and six to 0 (`irakm`, `pten`, `sil1r12`, `smyd88`, `socs1`, `socs3`). | 118 → 118 | 12 |
| 018 | EGFR & ErbB Signaling | Fix 12 nodes to 1 and `mkp`, `pp2a`, `pp2b` to 0. | 104 → 104 | 15 |
| 019 | IL-6 Signalling | Fix 11 nodes to 0 and `gab1_kin`, `mtor`, `pdk1` to 1. | 86 → 86 | 14 |
| 025 | T-LGL Survival Network 2011 | Fix `TAX=CD45=0`. | 60 → 60 | 2 |
| 033 | BT474 Breast Cell Line Long-term ErbB Network | Delete isolated `BAX`. | 24 → 24 | 0 |
| 034 | HCC1954 Breast Cell Line Long-term ErbB Network | Delete isolated `Nfkb` and `BAX`. | 23 → 23 | 0 |
| 039 | HIV-1 interactions with T Cell Signalling Pathway | Fix 11 nodes to 1 and `RASA=0`. | 138 → 138 | 12 |
| 048 | Glucose Repression Signaling 2009 | Fix 15 nodes (`GAL11`, `GAL2`, `GAL80`, `GLC7`, `GRR1`, `MALT`, `MIG1`, `REG1`, `RGT1`, `RGT2`, `SNF1`, `SNF3`, `SNF4`, `STD1`, `YCK1_2`) to 1. | 73 → 73 | 15 |
| 050 | CD4 T cell signaling | Fix `CAV1_ACTIVATOR=0`. | 188 → 188 | 1 |
| 052 | Septation Initiation Network | Fix `ppc89=1` and `CK1=etd1=ras1=0`; encode the CDK-level constraints, replace `cdk_0`, and make `sid2_mob1` depend on `cdc7`. | 31 → 30 | 9 |
| 059 | Bortezomib Responses in U266 Human Myeloma Cells | Fix `TNFA=TNFAR=X=1` and `SHP1=0`. | 67 → 67 | 4 |
| 060 | Stomatal Opening Model | Encode the invalid `CO2_high=1 & CO2=0` combination by using `CO2 || CO2_high` in the affected rules. | 49 → 49 | 4 |

Thus, **16 of the 18 corrected models have at least one semantic update-function difference from the currently distributed model**. Models 033 and 034 already match the corrected functions after BBM's existing repairs and input canonicalization, so their alternative files are retained for provenance rather than because a default replacement is needed. Five models (001, 009, 012, 014, and 052) also lose a node in the corrected collection.

For the semantic comparison, I used the current `models/*/model.aeon` files and the corrected sources, normalized BBM's `v_` prefixes and punctuation, and accounted for three naming aliases (`4ORFs`/`number_4ORFs`, `Ca2_`/`Ca2_plus_`, and `PMV_pos_`/`PMV_pos`). I exhaustively evaluated each pair of update functions over their combined support; every compared support had at most 20 variables. Identity input rules were treated as BBM free inputs, while the corrected `0`/`1` rules were retained as fixed functions.

## Recommendation

Keep the corrected files as alternative sources for now. If the corrected versions are to become the defaults, first specify how BBM should represent fixed nodes (and whether identity inputs should remain identity functions), then update the synchronization/bundle handling and regenerate the affected models. Models 033 and 034 should not need functional changes; the other 16 should be reviewed individually against the corrections above.
