# Initial SBML2BN pilot (issue #36)

The feasibility assessment was moved to [issue #36](https://github.com/sybila/biodivine-boolean-models/issues/36#issuecomment-8102186293). This directory contains the requested initial conversion run and its outputs for inspection in PR #212.

## Input and provenance

- Input: the running enzymatic-reaction example archived with CNA2021, not a BioModels production model.
- Source tree: CNA2021 master revision `8492c9204a0b3d825fc30f665121bbb8a6dca627` (Software Heritage snapshot `7697af0b56353d45ba8054a9ec98558180f0c95e`).
- Simulation duration: 100 time units, as in the paper's running example.
- The archived XML had a leading newline and a `listOfspecies` typo. The included `runningexample.xml` is a scratch copy with only those two syntax corrections; it is not represented as an unchanged upstream file.

## Environment and compatibility adjustments

The run used Python 3.14 with libSBML 5.22.0, COPASI 4.49.313, clingo 5.8.3, clyngor 1.0.0, PyBoolNet 3.0.16 and pandas 3.1.2. The original Snakemake workflow was not run; the individual pipeline scripts were invoked directly.

Two compatibility fixes were needed in the scratch copy of the source:

1. `sbmlparser.py`: use `getNumChildren()`/`getChild()` when the newer libSBML returns an unwrapped SWIG object from `getListOfNodes()`.
2. `generate_lp.py`: materialize the powerset with `save_mem=False`; the original generator is consumed by the first pass and would otherwise produce an empty second pass.

No conversion algorithm was intentionally changed. These adjustments are needed to reproduce this run with the current dependency versions and should be reviewed before using the pipeline for new models. The included patch also records later robustness changes used for the wider run; see `tools/sbml2bn/README.md` for the complete list.

## Commands

From the archived source directory, with the virtual environment's Python on `PATH`:

```bash
python code/runsimu.py runningexample.xml taskdescr.yaml
python code/sbml2sif.py --sbmlfilepath runningexample.xml \
  --nodesTypes SBMLspecies --siffilepath runningexample.sif
python code/generate_lp.py --sif_fname runningexample.sif \
  --res_simu_fname runningexample_ts.csv --out_dirpath lp/runningexample \
  --optimization_option mae --globally False
python code/clingoidentification.py --nbcores 1 \
  --stretchedtsfilepath lp/runningexample/knowledge_ts-stretched.lp \
  --binarizedtsfilepath lp/runningexample/knowledge_ts-binarized.lp \
  --outputdirpath bn/runningexample/our --optimization mae \
  --plotsdirpath plots/runningexample --nbmaxgeneratedBNs 100 \
  lp/runningexample/knowledge_sbmlspecies_ES.lp \
  lp/runningexample/knowledge_sbmlspecies_P.lp \
  lp/runningexample/knowledge_sbmlspecies_S.lp \
  lp/runningexample/knowledge_sbmlspecies_E.lp
python code/ts2stretchedts.py --tsfilepath runningexample_ts.csv \
  --outfilepath ts/runningexample_stretchedts.csv --globally False
python code/stretchedts2binarizedts.py \
  --stsfilepath ts/runningexample_stretchedts.csv \
  --outfilepath ts/runningexample_binarizedtsts.csv
python code/coverage_stgVSts.py --bnetfile bn/runningexample/our/1.bnet \
  --binarizedtscsv ts/runningexample_binarizedtsts.csv \
  --outputfile bn/runningexample/our/1_coverage_stgVSts_mixed.csv \
  --updatescheme mixed
```

The full logs are included alongside the outputs.

## Result

One Boolean network was generated (`runningexample.bnet`):

```text
sbmlspecies_E, !sbmlspecies_S
sbmlspecies_ES, sbmlspecies_S
sbmlspecies_P, sbmlspecies_ES
sbmlspecies_S, sbmlspecies_ES
```

The trajectory contains 179 configurations and five distinct observed transitions. The mixed-update coverage result is **4/5 = 0.8**, recorded in `runningexample_coverage.csv`. This is the same coverage reported for the corresponding running-example setting in the 2023 thesis.

The generated file was also parsed successfully with `biodivine-aeon` 1.4.3: four variables and four regulations were recovered. This checks format readability, not biological validity; the model still needs domain review before any BBM inclusion.

## Files

- `runningexample.xml`: syntax-corrected input copy
- `runningexample.sif`: extracted prior influence graph
- `runningexample_ts.csv`: COPASI trajectory
- `runningexample.bnet`: generated Boolean network
- `runningexample_coverage.csv`: coverage measurement
- `taskdescr.yaml`: simulation task description
- `compatibility.patch`: the two source compatibility adjustments described above
- `runsimu.log`, `sbml2sif.log`, `generate_lp.log`, `clingoidentification.log`, `coverage.log`: run logs
