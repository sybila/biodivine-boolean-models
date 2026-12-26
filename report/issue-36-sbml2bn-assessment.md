# Issue #36: can SBML2BN produce models suitable for BBM?

Assessment checked on 2026-12-26 against the linked papers, the author's later thesis and software pages, the archived source repositories, and the current BBM contribution rules.

## Conclusion

**Yes in principle, but not as an unattended bulk import.** SBML2BN/SBML2BNET really does produce Boolean networks in BoolNet's `.bnet` format from quantitative SBML reaction models. BBM explicitly allows automatically synthesised models, provided they concern a real biological system (`report/report.tex`, “Eligible models”). A small, documented and quality-checked subset could therefore be suitable.

The linked material does **not**, by itself, provide a ready-made, validated collection suitable for wholesale addition. Conversion is non-unique, the quality of individual results varies considerably, the original BioModels results were not published, and the available software is a legacy research pipeline rather than a maintained conversion service. I recommend a small pilot with explicit provenance and biological review before adding any generated models.

## What the linked material describes

There are two related but distinct papers:

| Material | Contribution | Associated code |
|---|---|---|
| [HAL hal-03256693](https://hal.science/hal-03256693) — *Automatic synthesis of Boolean networks from biological knowledge and data* (OLA 2021) | ASKeD-BN: synthesises Boolean networks from a prior knowledge/influence graph and a multivariate time series. This is the synthesis component, not by itself an SBML converter. | `avaginay/OLA2021` |
| [HAL hal-03481396](https://hal.science/hal-03481396) — *From quantitative SBML models to Boolean networks* (CNA 2021) | SBML2BN: extracts structure and simulated dynamics from quantitative SBML, then uses ASKeD-BN and a coverage measure. Its availability note points to `avaginay/CNA2021`. | `avaginay/CNA2021` |

Thus the issue's `CMSB2021` link is the earlier CMSB 2021 poster/flash version of the pipeline; the CNA paper itself names **CNA2021**, not CMSB2021, as its reproduction repository. The [CMSB poster](https://github.com/nanls/nanls.github.io/blob/master/docs/posters/2021-poster-from-qsbml-to-boolnet.pdf) confirms the same basic pipeline.

The SBML2BN workflow is:

1. Extract a signed prior influence graph from SBML reactions and modifiers.
2. Reconstruct and numerically simulate the ODE system with COPASI, using a simulation duration obtained from the BioModels curation report.
3. Binarise each species' trajectory using the midrange threshold `min + (max - min)/2`.
4. Synthesise a **set** of candidate Boolean networks with ASKeD-BN, constrained by the prior graph and fitted to the binarised trajectory.
5. Evaluate each candidate by the proportion of observed transitions covered by its general-asynchronous state-transition graph.

The output is consequently not one canonically “correct” Booleanisation: there can be several alternatives, and the result depends on simulation duration and binarisation choices.

## What the evaluations say about model quality

The CNA paper evaluated an old BioModels release (r31, 2017): 640 curated SBML models, of which 369 were complete enough for the pipeline and 209 had fewer than ten parents per component. It reports that 155 models finished within 30 hours, with an average of 6.5 synthesized networks per model. Only 39 models had only perfect-coverage results; the median of the per-model median coverage was 0.77.

The 2023 PhD thesis by Athénaïs Vaginay, [*Synthesis of Boolean networks from the structure and dynamics of reaction networks*](https://tel.archives-ouvertes.fr/tel-04257373), is the most useful later assessment. Its SBML2BNET chapter reports more nuanced results and limitations:

- In the reactions-only setting, 139 of 155 completed models had perfect median coverage, but this is not true across all settings and most synthesized networks overall did not have coverage 1.
- Only 64 of the 209 models were considered well-formed by Biocham. The thesis discusses missing reactants/modifiers and other SBML inconsistencies that can produce an incomplete influence graph.
- A single simulated trajectory and binarisation can make many update functions constant. The thesis explicitly says that the choice of binarisation strongly affects the resulting network and that some outputs are not biologically meaningful.
- Relaxing the influence-graph constraint can improve dynamic coverage but can also produce networks encoding activation contexts rather than the biological causation represented by the input model.
- The author states that the synthesized networks had not yet been applied in biological analyses and that expert assessment of their relevance would be needed.

These are not reasons to reject every output, but they are reasons not to treat “the pipeline ran” or “BBM's structural checks passed” as evidence of biological validity.

## Current code and data availability

### Original repositories

On the assessment date, `gitlab.inria.fr` returned its “Serveur occupé / Busy server” page for the CNA2021, CMSB2021 and OLA2021 URLs; `git ls-remote` for CMSB2021 failed because the response was not a Git repository.

Software Heritage has preserved the research repositories:

- [CNA2021 snapshot](https://archive.softwareheritage.org/api/1/snapshot/7697af0b56353d45ba8054a9ec98558180f0c95e/), with master revision [`8492c9204a0b3d825fc30f665121bbb8a6dca627`](https://archive.softwareheritage.org/api/1/revision/8492c9204a0b3d825fc30f665121bbb8a6dca627/). The archived tree contains 82 files, including Snakemake workflows, Python/ASP sources, tests and a running-example SBML file. It does not contain a published directory of generated BioModels BNs—only a list of model IDs—and no `LICENSE`/`COPYING` file was present in the archived manifest.
- [CMSB2021 snapshot](https://archive.softwareheritage.org/api/1/snapshot/fba3c1e9f98a47274a525542b6d35d1b1d97de0b/), with master revision [`3085bf8807e2ae68b9a9dfc2cd1777113cda80d2`](https://archive.softwareheritage.org/api/1/revision/3085bf8807e2ae68b9a9dfc2cd1777113cda80d2/). This archive contains 118 files, including tests and example data, but likewise no license file in the manifest.
- [CNA2021_extension snapshot](https://archive.softwareheritage.org/api/1/snapshot/2c0d92b57317f625204a7313106af28ca1cbf3fc/), referenced by the 2023 thesis, contains only a README saying “not ready, see CNA2021 instead” at revision [`af5d561acfb0f0b828a7f99cfd8d081ccf095750`](https://archive.softwareheritage.org/api/1/revision/af5d561acfb0f0b828a7f99cfd8d081ccf095750/). It is not a newer full implementation.

The CNA README describes a full reproduction as approximately 200 hours on 56 cores with about 700 GB RAM. Its environment pins Python 3.6.12, clingo 5.4.0, python-copasi 4.29.227, Snakemake 5.32.2 and PyBoolNet 2.2.8. This is a research reproduction environment, not a turnkey current toolchain.

I did **not** run an end-to-end conversion. The container has no Conda or Snakemake/clingo executables and none of the required Python packages (libSBML, COPASI or PyBoolNet) was importable; the original host was also unavailable. I inspected the archived manifests and workflow files instead; I am not claiming that the pipeline was executed successfully here.

### Later and related work

- The author's [BioModels download page](https://nanls.github.io/research/biomodels-sbml.html) offers a 2024-01-16 scrape containing **1,059 curated SBML files**. I downloaded that archive and successfully XML-parsed all 1,059 files. This is useful for obtaining a newer input corpus, but it contains SBML inputs, not synthesized Boolean results; the page also warns that the scraper uses many special-case hacks.
- The newer [BoNesis](https://bnediction.github.io/bonesis/overview.html) project can synthesize Boolean networks from an influence graph/domain and Boolean dynamical properties. It does not directly perform SBML parsing, ODE simulation or trajectory binarisation, so it is a possible component for a future adapted pipeline, not a drop-in replacement.
- [Core SBML](http://researchers.lille.inria.fr/niehren/Core-SBML/) provides SBML/Core-SBML/BioCham/Julia compilers and converted BioModels inputs, but not the requested Boolean-network functions.
- The 2025 [FOBNN/SAT paper](https://arxiv.org/abs/2506.19156) improves analysis of first-order Boolean transition graphs and fixed points; those are different objects from the `.bnet` models accepted by BBM.
- The currently available [CaSQ](https://github.com/soli/casq) converter handles CellDesigner/SBGN-ML structure into SBML-Qual/Boolean models. It does not reproduce SBML2BN's quantitative ODE simulation and dynamics fitting.

I found no maintained, full SBML2BN/SBML2BNET successor in the author's public GitHub repositories, publication links, or Software Heritage origin searches. This is a scoped search result, not proof that no private or unindexed successor exists.

## Fit with this repository

BBM's own technical report is unusually permissive about provenance: “the model can be hand made, automatically synthesised, or anything in between.” It requires a real biological system, not a particular curation level. Therefore automatically generated SBML2BN models are **eligible in principle**.

For a responsible inclusion, each proposed model should nevertheless have:

- the BioModels ID and exact input SBML version/hash, original publication and applicable source licence;
- the converter revision or Software Heritage identifier, conversion settings, simulation interval and binarisation thresholds;
- the coverage result and the number of alternative networks returned, plus a documented reason for selecting or retaining each alternative;
- notes identifying constant/disconnected functions and any manual normalisation or repair;
- a successful `python3 sync.py <ID>` run and inspection of the generated BBM files.

The repository also has known limitations for very large models (issue #1) and for metadata preserved through SBML conversion (issue #60), so large models need individual validation rather than assuming that conversion success implies BBM compatibility. I found no existing Vaginay/SBML2BN/SBML2BNET entries in the current source tree.

The archived repositories' lack of a license file also needs clarification before redistribution. The papers' description of the tools as open-source is not, on its own, a licence grant for the code or for a derived model collection.

## Recommended next step

Run a pilot of roughly 5–10 small, well-formed BioModels models with low parent counts. Prefer models with non-constant, connected outputs and high coverage; record all conversion parameters and alternatives. Have a domain expert review biological plausibility, then run the normal BBM static analysis on each candidate. Only after that pilot succeeds should a larger, explicitly labelled `sbml2bn`/`sbml2bnet` collection be considered. Contacting the authors for a licence and a maintained reproduction is also necessary if the archived code is to be used.
