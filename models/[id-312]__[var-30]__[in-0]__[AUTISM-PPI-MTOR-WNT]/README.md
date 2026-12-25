# \[312\] AUTISM-PPI-MTOR-WNT

 - Variables: 30
 - Inputs: 0
 - Regulations: 54
 - Publication: https://doi.org/10.3390/biology13080606
 - Source: https://www.mdpi.com/2079-7737/13/8/606#biology-13-00606-t0A1
 - Keywords: curated, repaired


### Source

The model is the 30-node protein–protein interaction network in Table A1 of Nezamuldeen and Jafri, *Biology* 13 (2024), 606, DOI `10.3390/biology13080606`. The paper concerns autism-associated variants and their convergence on Wnt and mTOR signaling. `source.raw.pdf` is an unmodified copy of the article, and `source.raw.TableA1.spiddor.txt` transcribes its published update rules (only whitespace is normalized).

The article's data-availability statement links to `https://github.com/lnezamuldeen/PPI_creation_models`, but that repository returned GitHub 404 during curation. No files from that repository were available or used. The rules were therefore reconstructed from the article itself.

### Conversion and modifications

The published rules use SPIDDOR's history-dependent `MOD_X` and `ANY_X` operators. In SPIDDOR, `MOD_X` tests whether X was active throughout a specified number of previous iterations (3 by default), while `ANY_X` tests whether X was active in any of those iterations. These are temporal operators, not ordinary memoryless Boolean variables. The BNET cannot reproduce their history exactly.

`source.bnet` therefore uses an explicitly documented **current-state approximation**: each `MOD_X` or `ANY_X` is replaced by the current state of X. Consequently, the affected published rules become:

- `INTS6L`, `BArrestin`, and `SUMF1`: `!(X & ANY_X[neg_modulator])` becomes `!X`.
- `WIF1`, `ACTB`, `FLNA`, and `FGF5`: the `& !MOD_X` component becomes `& !X`.
- `USP9X`: `!WNT | !MOD_USP9X` becomes `!WNT | !USP9X`.

This approximation is not claimed to be equivalent to SPIDDOR's delayed or asynchronous dynamics. The raw transcription is retained so the original temporal rules can be studied separately.

Two apparent naming inconsistencies in Table A1 were repaired before conversion: `MOD_FLAN` was interpreted as `MOD_FLNA` for the FLNA rule, and `ERK12` in the RPS6KA6 rule was interpreted as the listed `ERK1/2` node. Names in `source.bnet` are uppercase BNET-compatible identifiers: `BArrestin` → `B_ARRESTIN`, `Dsh` → `DSH`, `F_actin` → `F_ACTIN`, `ERK1/2` → `ERK1_2`, `Cadherin` → `CADHERIN`, `Akt` → `AKT`, and `eIF4E` → `EIF4E`. All other logical connectives and the BCATENIN rule are retained.

The BNET encodes update functions only. SPIDDOR's asynchronous update order, stochastic polymorphism (including patient-specific 50% and 0% activity), simulation counts, confidence intervals, attractor probabilities, and knockout/sensitivity analyses are not encoded. No additional biological input nodes were invented.

### Verification

The source is parsed and statically analyzed with `python3 sync.py 312`; the generated model exports and metadata are checked after export.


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

