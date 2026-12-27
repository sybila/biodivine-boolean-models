# Wider SBML2BN conversion run

This directory records the broader conversion experiment requested after the initial pilot. The reusable, patched pipeline and its instructions are in `tools/sbml2bn/`; the per-model results are in `results.csv`.

## Corpus and selection

The input corpus was the author's 2024-01-16 archive of **1,059 curated BioModels SBML files**. All 1,059 files parsed as XML. An inventory found 482 models with at least 10 species and at least one reaction; 431 of those had an influence graph extracted successfully, and 246 had a usable curation simulation duration.

The final run selected **41 models** with at least 10 species, at most five parents per species, and a curation duration of at most 500 time units. This was a bounded, tractable subset, not an exhaustive conversion of all 1,059 models. The first 15 had at most four parents; the next 26 had five parents.

## Conversion settings and outcomes

The final runs used the MAE objective, component-wise midrange binarization, and at most one generated network per model. Where necessary for tractability, trajectories were evenly downsampled to at most 200 points; the original point count and the number used are recorded in each run's `result.json` and in `results.csv`. Runs were sequential with per-stage timeouts. A separate global-binarization experiment produced predominantly constant outputs and was not used for model selection.

Of the 41 selected models:

- **33 completed** and produced a candidate `.bnet` file;
- **7 failed** during simulation or ASP synthesis (including timeouts);
- **1 was stopped** to avoid resource exhaustion (`BIOMD0000000580`).

`results.csv` includes the conversion status, trajectory size, coverage, constant-function count, connectivity, self-dependence, and the inclusion decision for every selected model. Failed and low-quality outputs were not silently discarded from the report.

## Models added to BBM

Two outputs met the inclusion checks after filtering to their largest weakly connected component and had at least 10 entities, no constant update functions, and no direct self-negation:

| BBM ID | BioModels input | Raw variables | Retained variables | Coverage after filtering | Validation |
|---|---|---:|---:|---:|---|
| 339 | `BIOMD0000000171` (Leloup & Goldbeter, 1998) | 12 | 10 | 0.739 (17/23 transitions) | `python3 sync.py 339` passed |
| 340 | `BIOMD0000000214` (Akman et al., 2008) | 16 | 10 | 1.0 (21/21 transitions) | `python3 sync.py 340` passed |

The unfiltered coverage values were approximately 0.704 and 0.816, respectively. Filtering removed isolated constant/disconnected nodes; the exact nodes and conversion settings are documented in each source model's `notes.md`. Both generated models were also checked with `biodivine-aeon` and are weakly connected.

The other 39 selected models were not added. Their outputs had one or more of the following issues: failed conversion or timeout, disconnected components, constant functions, self-regulation requiring review, or low coverage. These decisions are recorded explicitly in `results.csv`; they are not claims that every other output is biologically invalid. Nor is this a claim that two is the method's maximum possible yield: it is simply the number added by this bounded run and these inclusion criteria.

## Reproducibility and limitations

The pipeline directory contains the archived source, the compatibility patch, current direct dependencies, and run instructions. The initial running-example artifacts are in `report/issue-36-pilot/`. The wider run used current Python/libSBML/COPASI/clingo versions rather than the original 2021 Conda environment, so the compatibility adjustments are part of the experimental record.

This was a broad but resource-bounded experiment, not a validated bulk generation of the BioModels repository. Domain review is still required before treating any generated network as a biological model; BBM structural validation alone does not establish biological fidelity.
