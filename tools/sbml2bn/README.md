# SBML2BN conversion pipeline

This directory contains the CNA2021 **SBML2BN** research pipeline, recovered from Software Heritage and patched for the current Python/libSBML environment used for issue #36. It converts complete quantitative SBML reaction models into sets of Boolean networks in BoolNet `.bnet` format.

## Provenance

- Upstream repository: `avaginay/CNA2021` (the CNA 2021 paper's reproduction repository).
- Archived master revision: `8492c9204a0b3d825fc30f665121bbb8a6dca627`.
- Software Heritage snapshot: `7697af0b56353d45ba8054a9ec98558180f0c95e`.
- The upstream `README` is retained as `README.upstream`.
- `compatibility.patch` records the two source adjustments described below. The corresponding changes are already applied in `code/`.

No license file was present in the archived upstream tree. Confirm the authors' licensing terms before redistributing the pipeline or derived models; the input SBML models retain their own licenses and citations.

## What was changed for current dependencies

1. `code/sbmlparser.py` handles libSBML versions where `getListOfNodes()` returns an unwrapped SWIG object, using `getNumChildren()` and `getChild()` instead.
2. `code/generate_lp.py` materializes the powerset with `save_mem=False` and removes the obsolete `inplace` argument from `DataFrame.set_axis` for current pandas. The upstream generator is consumed by its first pass, leaving the second pass empty.
3. `code/clingoidentification.py` passes `nb_model=args.nbmaxgeneratedBNs` to clyngor, bounding enumeration instead of requesting every optimal model by default. This keeps large conversions within memory limits without changing the synthesis constraints.
4. `code/clyngoranswerparser.py` replaces interactive `pdb` breakpoints with explicit errors. Some upstream answers choose a constant clause despite inconsistent observations and have no `constant` predicate; these now fail with the answer printed instead of hanging in a debugger. This is a robustness fix, not a way to infer an unsupported constant value.

The archived running example also needs a leading newline removed and its `listOfspecies` tag corrected to `listOfSpecies` before it can be imported by current COPASI/libSBML. The example in `report/issue-36-pilot/` shows the corrected input and the resulting run.

## Installation

The pipeline was exercised with Python 3.14 and the direct dependencies in `requirements.txt`. Create an isolated environment and install them:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The original, fully pinned 2021 Conda environment is retained as `environment_env-CNA2021.yml` for historical reference; it is not the environment used for the current pilot. Four unrelated, incomplete upstream analysis scripts (`distribution_numberofinputedges_biomodels.py`, `distribution_numberofnodes_biomodels.py`, `experiment_count-minDNF.py`, and `stats-about-sbml.py`) were omitted because they do not parse; they are not used by the conversion path.

## Input

Use a complete quantitative SBML model with:

- species and initial values;
- reactions, reactants/products/modifiers and kinetic laws;
- parameters needed to reconstruct the ODE system;
- a suitable simulation duration (the upstream experiments took this from BioModels curation reports).

The default node selection is `SBMLspecies`. Models with unsupported rules, events, missing parameters, or inconsistent reaction definitions may fail; inspect the logs rather than treating a failed conversion as a valid model.

## Running the individual stages

The commands below use a working directory containing `input.xml` and `task.yaml`. The `code/` directory in this folder must be available as `code/` relative to the working directory (or adjust the paths).

```yaml
# task.yaml
sbml_id: example
sbml_path: input.xml
time_simu: 100
nodesTypes:
  - SBMLspecies
nodes_mapsafe: {}
```

```bash
export PY=/.venv/bin/python
$PY code/runsimu.py input.xml task.yaml
$PY code/sbml2sif.py --sbmlfilepath input.xml \
  --nodesTypes SBMLspecies --siffilepath pkn/example.sif
$PY code/generate_lp.py --sif_fname pkn/example.sif \
  --res_simu_fname input_ts.csv --out_dirpath lp/example \
  --optimization_option mae --globally False
$PY code/clingoidentification.py --nbcores 1 \
  --stretchedtsfilepath lp/example/knowledge_ts-stretched.lp \
  --binarizedtsfilepath lp/example/knowledge_ts-binarized.lp \
  --outputdirpath bn/example/our --optimization mae \
  --plotsdirpath plots/example --nbmaxgeneratedBNs 100 \
  lp/example/knowledge_*.lp
$PY code/ts2stretchedts.py --tsfilepath input_ts.csv \
  --outfilepath ts/example_stretchedts.csv --globally False
$PY code/stretchedts2binarizedts.py \
  --stsfilepath ts/example_stretchedts.csv \
  --outfilepath ts/example_binarizedtsts.csv
$PY code/coverage_stgVSts.py --bnetfile bn/example/our/1.bnet \
  --binarizedtscsv ts/example_binarizedtsts.csv \
  --outputfile bn/example/our/1_coverage_stgVSts_mixed.csv \
  --updatescheme mixed
```

The wildcard in the ASP command must be expanded to the generated `knowledge_sbmlspecies_*.lp` files. The included `report/issue-36-pilot/README.md` gives the exact commands used for the initial run and links the outputs.

## Limitations

This is research code, not a maintained service. The original full BioModels reproduction was resource-intensive, and ASP synthesis grows exponentially with the number of parents. Use per-model timeouts and inspect the number of alternatives, coverage, constant functions, connectivity, and biological plausibility before adding any result to BBM. Passing format parsing or BBM structural checks alone does not establish biological validity.
