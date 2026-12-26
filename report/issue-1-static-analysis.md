# Issue #1 triage: large-model static analysis

## Conclusion

Issue #1 is still relevant, but its original SBML-parser diagnosis is outdated. The 2022 correction on the issue identifies static analysis as the bottleneck, and that is what reproduces with the current AEON 1.4.3 pipeline.

There is no safe, easy fix in this repository's `sync.py`. Skipping `AsynchronousGraph` construction, skipping `infer_valid_graph`, or falling back to the original regulatory graph would weaken the existing integrity checks or change the inferred-graph outputs. The issue should remain open for algorithmic work in `biodivine-lib-param-bn` (and its AEON bindings), with the issue description updated to describe the static-analysis problem rather than only proposing a streaming XML parser.

## Reproduction with the cited model

I downloaded the current OMEX archive for `MODEL2007020001` and tested its main SBML file, `Muenzner2019_Yeast_Cell_Cycle_Control_Network.sbml` (24,942,117 bytes), using the installed `biodivine-aeon==1.4.3`.

The parsed network has 3,158 variables and 43,642 regulations. A focused harness performed the same operations as the relevant `sync.py` stages:

| Operation | Result |
| --- | --- |
| `BooleanNetwork.from_sbml` | Completed in about 0.60 s; approximately 228 MB maximum RSS |
| Unused-variable scan and input erasure | Completed in about 0.04 s and 0.03 s respectively |
| `AsynchronousGraph(model)` after input erasure | Exceeded a 20 s limit (exit 124) |
| `check_regulation_constraints()` after input erasure | Exceeded a 20 s limit (exit 124) |
| `infer_valid_graph()` after input erasure | Exceeded a 20 s limit (exit 124) |

Thus parsing is fast enough for this example; the symbolic static-analysis operations do not complete. Earlier longer-running reproductions were also stopped manually after remaining in these operations. The 20 s runs were bounded with `timeout -k 2s 20s` and produced exit code 124.

As a control, the unmodified `python3 sync.py <ID>` completed successfully for bundled models 001, 243, 305, and 306 in a separate worktree. The largest model in the current `models/summary.csv` has 2,601 total variables (model 307), so the current bundled dataset does not itself contain the 10,000-variable case described in the issue.

## Why a small substitution is not sufficient

`sync.py` currently uses `AsynchronousGraph(model)` in `check_integrity` and later calls `model.infer_valid_graph()` to produce the inferred-graph variant. The current `biodivine-lib-param-bn` implementation builds a `SymbolicContext` and BDD representations of update functions for these operations. `BooleanNetwork.check_regulation_constraints()` also builds symbolic update-function BDDs, so it is not a lightweight syntactic replacement; it stalled on the same model in the reproduction above.

The current `lib-param-bn` SBML importer still uses `roxmltree::Document::parse`. A streaming SBML parser could reduce XML memory use for still larger files, but it would not address the CPU/static-analysis stall demonstrated here. The installed AEON package is already the latest available release (1.4.3), so upgrading the pin is not an available fix.

A real fix therefore needs to improve or avoid the symbolic constraint/inference algorithms in `lib-param-bn` (for example, better BDD variable ordering or a non-BDD validation path), while preserving the integrity and inferred-graph semantics. No pipeline or model files were changed as part of this triage.
