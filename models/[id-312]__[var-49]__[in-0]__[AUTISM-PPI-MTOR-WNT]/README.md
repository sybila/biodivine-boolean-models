# \[312\] AUTISM-PPI-MTOR-WNT

 - Variables: 49
 - Inputs: 0
 - Regulations: 92
 - Publication: https://doi.org/10.3390/biology13080606
 - Source: https://www.mdpi.com/2079-7737/13/8/606#biology-13-00606-t0A1
 - Keywords: curated, repaired


### Source

The model is the 30-node protein–protein interaction network in Table A1 of Nezamuldeen and Jafri, *Biology* 13 (2024), 606, DOI `10.3390/biology13080606`. The paper concerns autism-associated variants and their convergence on Wnt and mTOR signaling. `source.raw.pdf` is an unmodified copy of the article, and `source.raw.TableA1.spiddor.txt` transcribes its published update rules (only whitespace is normalized).

The article's data-availability statement links to `https://github.com/lnezamuldeen/PPI_creation_models`, but that repository returned GitHub 404 during curation. No files from that repository were available or used. The rules were therefore reconstructed from the article itself.

### History/delay conversion

The published rules use SPIDDOR's history-dependent `MOD_X` and `ANY_X` operators. SPIDDOR's `lastn.f` implements `MOD_X` as the conjunction of the regulator's states over the selected previous iterations, and `lastns.f` implements `ANY_X` as their disjunction. The paper gives a default window of 3 iterations; the same window is used for `neg_modulator` here.

When computing X_(t+1), the synchronous three-iteration window is `[X_t, X_(t-1), X_(t-2)]`: the current BNET state X plus two preceding states. For the five MOD rules (`WIF1`, `ACTB`, `FLNA`, `FGF5`, and `USP9X`), `source.bnet` adds `X_H1 = X` and `X_H2 = X_H1`, so `[X, X_H1, X_H2]` is exactly that window. `MOD_X` is therefore `X & X_H1 & X_H2`.

The three self-ANY rules (`INTS6L`, `BArrestin`, and `SUMF1`) contain the current X both outside and inside the ANY window. Writing the window directly as `[X, X_H1, X_H2]` makes the history variables logically redundant, and AEON rejects those non-effective regulations. An equivalent current-state-copy encoding is used instead: each such node has `X_H0 = !X`, `X_H1 = X_H0`, and `X_H2 = X_H1`. On the intended synchronous trajectories, with X_H0 initialized equal to X and zero initial delays, X_H0 = X_t, X_H1 = X_(t-1), and X_H2 = X_(t-2). Thus `[X_H0, X_H1, X_H2]` is the required SPIDDOR window, and the biological rules are `!(X & (X_H0 | X_H1 | X_H2))`. The copy update `!X` is the logically equivalent next state of these self-ANY nodes.

For the MOD rules, the published `& !MOD_X` component becomes `& !(X & X_H1 & X_H2)`. For USP9X, the rule is `!WNT | !(USP9X & USP9X_H1 & USP9X_H2)`.

This is a synchronous history/delay unfolding, not a memoryless approximation. SPIDDOR's random asynchronous update scheduling is not itself encoded by a BNET; it remains a simulation-mode choice. All auxiliary registers must be initialized to the desired initial history/copy state (zero delays and X_H0 = X match the paper's all-zero initial state).

Two apparent naming inconsistencies in Table A1 were repaired before conversion: `MOD_FLAN` was interpreted as `MOD_FLNA` for the FLNA rule, and `ERK12` in the RPS6KA6 rule was interpreted as the listed `ERK1/2` node. Names in `source.bnet` are uppercase BNET-compatible identifiers: `BArrestin` → `B_ARRESTIN`, `Dsh` → `DSH`, `F_actin` → `F_ACTIN`, `ERK1/2` → `ERK1_2`, `Cadherin` → `CADHERIN`, `Akt` → `AKT`, and `eIF4E` → `EIF4E`. All other logical connectives and the BCATENIN rule are retained.

The BNET encodes update functions and the required history state only. SPIDDOR's stochastic polymorphism (including patient-specific 50% and 0% activity), simulation counts, confidence intervals, attractor probabilities, and knockout/sensitivity analyses are not encoded. No additional biological input nodes were invented; the 19 added variables are delay/current-copy state.

### Verification

The source is parsed and statically analyzed with `python3 sync.py 312`; the generated model exports and metadata are checked after export. The history windows are checked directly against SPIDDOR's synchronous `lastn.f`/`lastns.f` indexing, including the case `[X1,X2,X3]=[1,1,0]`, and complete synchronous trajectories are compared with an explicit reference history implementation.


### Model citation

```
@article{bbm-312,
  title={Boolean Modeling of Biological Network Applied to Protein--Protein Interaction Network of Autism Patients},
  author={Nezamuldeen, Leena and Jafri, Mohsin Saleet},
  journal={Biology},
  year={2024},
  volume={13},
  number={8},
  pages={606},
  doi={10.3390/biology13080606}
}

```

