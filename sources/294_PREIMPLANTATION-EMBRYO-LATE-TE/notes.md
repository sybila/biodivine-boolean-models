### Source

The paper reports a family of four inferred Boolean networks for the late TE trophectoderm stage. This entry is row 1 of `late_TE/networks.csv` in the supplementary `raw_results.zip` archive. The published row reports MSE 0.19238490949031986 and Caspo size 15.

The selected mappings are retained in `logical_rules.txt`, and the complete family table is retained as `source.raw.networks.csv`. Only this representative is included as a separate BBM model; the other published variants remain available in the raw table.

### Modifications

The selected mappings were converted to `source.bnet` using `convert_sciborg_to_bnet.py`: `+` inside a mapping denotes AND, mappings targeting the same variable are OR-ed, and `/` and `-` in variable names were replaced by `_`. Input variables without update rules are left free, following the dataset convention. No other logical changes were made.
