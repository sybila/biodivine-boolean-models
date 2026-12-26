# Biodivine Boolean Models (BBM) Benchmark Dataset

**What is this?** BBM is a collection of Boolean models (Boolean networks) used in systems biology. It aims to be a comprehensive collection suitable for benchmarking and testing new tools and methods. At the moment, there are **230+ models** from major model repositories (GINsim, CellCollective, Biomodels, etc.) or individual publications. Additionally, the repository is configured to automatically check integrity of all models and generate different model formats for different tools.

Note that this is **not** a biological database. Each model has a link to the original source where you can find more biologically relevant data. However, we do not aim to preserve or categorise this additional information in any way.

If you want to learn more, you can read our [technical report](./report/report.pdf).

**Where are the models?** If you just need individual models, you can head to the `./models` directory where each model has a subdirectory containing `bnet`/`aeon`/`sbml` source files as well as JSON metadata file and a human-friendly readme. There is also a `models/summary.csv` file with the full list of models. Alternatively, you can download one of the "edition archives" in the [repository releases](https://github.com/sybila/biodivine-boolean-models/releases). These contain the same model files as the `./models` directory, but are grouped by model format and exported as a single directory, so they are easier to digest by scripts or programs.

> Note on model inputs (source nodes): By default, all inputs (entities with no incoming regulations) are represented as "free" variables (i.e. their update function is omitted). However, this is not supported by all tools. If you need to, you can change this input representation when generating a custom "edition" of the dataset (see below).

> Note on AEON formats: `model.v2.aeon` is the experimental AEON v2 format and retains dual regulation signs. The regular `model.aeon` files remain backwards-compatible by replacing dual signs with unrestricted ones. The inferred `model.inferred-graph.aeon` files use the experimental v2 format directly.

> Note on multivalued models: The dataset also includes Booleanized versions of multi-valued models. If you wish to exclude these, they can be identified using the keyword `multi-valued`.

### Citation

If you found this dataset useful in your academic work, you can cite the [technical report](https://doi.org/10.1101/2023.06.12.544361):

```
Repository of logically consistent real-world Boolean network models
Samuel Pastva, David Safranek, and others
bioRxiv 2023.06.12.544361; doi: https://doi.org/10.1101/2023.06.12.544361
```

### Custom Model Editions

If you need to generate models with specific properties (or formats), you can use `bundle.py` to generate custom model editions. In particular, for each edition you can pick the desired format (`bnet`/`aeon`/`aeon-v2`/`sbml`), desired input representation (`free`, constant `true` or `false`, `random`, or the `identity` function), and you can filter the models using a Python expression (e.g. you want to only include models with specific keywords or size). The `aeon` format retains the backwards-compatible .aeon files for original networks. Inferred editions use the experimental v2 format directly; `aeon-v2` produces the experimental `.v2.aeon` files with dual regulation signs.

> Random input valuations: If you select `random` input values, you'll be given the option to specify how many samples should be taken for each model (assuming the model has enough valuations). Each sample is unique and is saved as an individual model file. Furthermore, you will be able to select what random seed should be used to initialize the generator for each model. As such, the process should be fully reproducible.

Once you have [AEON.py](https://github.com/sybila/biodivine-aeon-py) installed (`pip install -r requirements.txt`), you can simply run `python3 bundle.py` and answer the script prompts with your desired specification. For inspiration, here are several filter expression that can be useful for generating custom editions:

```
# Models with at least 10 variables and 5 inputs:
len(variables) > 10 and len(inputs) > 5
# Models that are on GINsim but not on CellCollective:
'ginsim' in metadata['keywords'] and not 'cellcollective' in metadata['keywords']
# Models with variable ERK that are originally multi-valued.
'ERK' in variables and 'multi-valued' in metadata['keywords']
```

### Contributing

We accept new models and improvements through issues and pull request. In [CONTRIBUTING.md](./CONTRIBUTING.md), you can find how to let us know about a new model through an issue or a pull request.

### Random networks

Currently, we only accept networks that have a demonstrated relationship with some biological system. However, we do not assume any specific level of curation---the models can be hand made, inferred from data, or anything in between. This rules out randomly generated models though. If you would also like to test your tool on randomly generated networks, we can recommend [this](https://zenodo.org/record/3714876#.YxXVYi8Rr0o) or [this](https://github.com/daemontus/artifact_cav2021/tree/master/benchmarks_random) dataset (and the associated network generators). 

### Unresolved issues

When working with the dataset, you may want to consider the following limitations:

- [ ] GINsim model export automatically "hides" some logical errors in models ([Issue 57](https://github.com/sybila/biodivine-boolean-models/issues/57)).
- [ ] Regulatory network data is unavailable for `.bnet` models ([Issue 61](https://github.com/sybila/biodivine-boolean-models/issues/61)).
- [ ] Extra metadata available in `.sbml` models is erased by the static analysis workflow ([Issue 60](https://github.com/sybila/biodivine-boolean-models/issues/60)).
- [ ] In the future, we may incorporate more structural metadata; SCCs of the regulatory graph, feedback vertex set, positive/negative edges, etc. ([Issue 59](https://github.com/sybila/biodivine-boolean-models/issues/59)).

### Auditing GINsim models

Run `python3 check_ginsim.py MODEL.zginml` after installing the repository requirements. The checker reads the original `.ginml` or `.zginml` file and reports declared regulators that cannot change their target's update rule. For Boolean GINML it uses binary decision diagrams to analyze parameter tables and logical expressions. Add `--witnesses` to see an assignment that demonstrates each effective regulation.

Use `--sbml EXPORT.sbml` to compare the update rules with a Boolean SBML-qual file that uses the same node IDs. The command exits with status 1 if the rules differ and 2 if it cannot analyze the inputs. For multivalued GINML, the checker exhaustively evaluates the original parameter and expression rules over regulator levels and counterfactual interaction masks, including exact interaction ranges and level-specific `effects` interactions. It does not infer inactivity from Booleanized update-function support. Overlapping output levels are reported as conflicts rather than resolved by taking a maximum. Edges without a nonconflicting witness in a conflict-bearing target are reported as undetermined instead of inactive. The checker reports findings without modifying model files.

Run `python3 -m unittest discover -s tests -p 'test_check_ginsim.py'` for the repository-wide regression audit. It checks every GINML source using the native Boolean rules or the exact multivalued rules, and verifies that each inactive interaction is listed in that model's `notes.md`.

> Copyright of all models belongs to their respective authors and/or publishers. All other information is provided as is for free reproduction.
