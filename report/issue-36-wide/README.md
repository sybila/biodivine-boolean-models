# Wider SBML2BN conversion run

This directory records the broader conversion experiment requested after the initial pilot. The reusable, patched pipeline and its instructions are in `tools/sbml2bn/`; per-model outcomes are in `results.csv`.

## Corpus and selection

The input corpus was the author's 2024-01-16 archive of **1,059 curated BioModels SBML files**. All 1,059 files parsed as XML. The inventory found:

- 503 files with at least 10 species;
- 482 with at least 10 species and at least one reaction;
- 431 for which an influence graph was extracted successfully (51 failed);
- 246 with a usable curation simulation duration.

The final run selected **153 models** with at least 10 species and at most 10 parents per species. Of these, 117 had a curation duration of at most 500 time units and 36 had longer durations. This was a broad but bounded subset, not an exhaustive conversion of every model in the archive.

## Conversion settings and outcomes

The runs used the MAE objective, component-wise midrange binarization, and at most one generated network per model. Trajectories were evenly downsampled to at most 100 points where necessary; full and used point counts are recorded in `results.csv`. Runs used per-stage timeouts. A separate global-binarization experiment produced predominantly constant outputs and was not used for model selection.

Of the 153 selected models:

- **68 completed** and produced a candidate `.bnet` file;
- **85 failed** during simulation or ASP synthesis, usually after a timeout.

`results.csv` includes conversion status, trajectory sizes, coverage, constant-function count, connectivity, self-dependence, and the inclusion decision for every selected model. Failed and low-quality outputs remain visible in the report.

## Models added to BBM

Four outputs were added after filtering to a connected component and, where applicable, standard BBM input normalization. Each retained at least 10 entities, had no direct self-dependence, and passed the repository's static analysis:

| BBM ID | BioModels input | Raw variables | Retained variables | Coverage used for inclusion | Validation |
|---|---|---:|---:|---:|---|
| 339 | `BIOMD0000000171` (Leloup & Goldbeter, 1998) | 12 | 10 | 0.739 after filtering | `sync.py 339` passed |
| 340 | `BIOMD0000000214` (Akman et al., 2008) | 16 | 10 | 1.0 after filtering | `sync.py 340` passed |
| 341 | `BIOMD0000000358` (Stortelder et al., 1997) | 12 | 12 (11 non-input + 1 input) | 0.8 | `sync.py 341` passed |
| 342 | `BIOMD0000000001` (Edelstein et al., 1996) | 12 | 12 | 0.727 | `sync.py 342` passed |

For models 339 and 340, filtering removed isolated constant/disconnected nodes. Model 341 has an exogenous RVV activator represented as a free input by BBM's standard input normalization. Model 342 required no filtering. Exact nodes, conversion settings, and caveats are documented in each source model's `notes.md`.

The other **149** selected models were not added. Their outputs had one or more of the following issues: failed conversion or timeout, disconnected components, constant functions, self-regulation requiring review, or low coverage. These decisions are recorded explicitly in `results.csv`; they are not claims that every other output is biologically invalid. Nor is this a claim that four is the method's maximum possible yield: it is the number added by this bounded run and these inclusion criteria.

## Statistical summary

The conversion and review counts are:

| Stage | Count |
|---|---:|
| Curated SBML files | 1,059 |
| With at least 10 species | 503 |
| With at least 10 species and a reaction | 482 |
| Successfully imported by COPASI | 482 |
| Influence graph extracted | 431 |
| Influence graph extraction failed | 51 |
| With usable curation duration | 246 |
| Selected for conversion (at most 10 parents) | 153 |
| Completed conversion | 68 |
| Failed/timed out | 85 |
| Added to BBM | 4 |
| Not added | 149 |

All 482 models in the size/reaction-filtered set imported successfully into COPASI; this is an import check, not proof that the full SBML2BN pipeline can process them.

Among the 68 completed conversions, 13 were weakly connected, 41 had constant functions, 51 had self-dependence, 23 had coverage below 0.5, and 39 had a largest component below 10 variables. These categories overlap. Only one completed output passed all raw structural checks without filtering or input normalization; the other three additions required filtering or the documented input normalization.

## Reproducibility and limitations

The pipeline directory contains the archived source, compatibility patch, current direct dependencies, and run instructions. The initial running-example artifacts are in `report/issue-36-pilot/`. The wider runs used current Python/libSBML/COPASI/clingo versions rather than the original 2021 Conda environment, so the compatibility adjustments are part of the experimental record.

This was a broad but resource-bounded experiment, not a validated bulk generation of the BioModels repository. Domain review is still required before treating any generated network as a biological model; BBM structural validation alone does not establish biological fidelity.
