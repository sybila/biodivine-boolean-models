# \[312\] ARABIDOPSIS-ROOT-EPIDERMIS

 - Variables: 19
 - Inputs: 10
 - Regulations: 72
 - Publication: https://doi.org/10.1038/s41540-025-00551-9
 - Source: https://github.com/AaronCastilloJimenez/meta-GRN-Root-Epidermis/tree/4152081c212199fbd0e08a428dbd7945c2303790
 - Keywords: curated, multi-valued


### Source

The final paper does not provide a standalone downloadable model file. Its code-availability statement links the authors' `meta-GRN-Root-Epidermis` repository. This entry uses the single-cell GRN truth tables from the authors' supplementary information; the accessible preprint supplementary PDF is included unchanged as `source.raw.preprint-supplementary.pdf` (preprint DOI `10.21203/rs.3.rs-4428406/v1`). The executable reference is `metaGRNcode.c` at commit `4152081c212199fbd0e08a428dbd7945c2303790`, included unchanged as `source.raw.metaGRNcode.c`. The model publication is Castillo-Jiménez et al., *npj Systems Biology and Applications* 11 (2025), article 107, DOI `10.1038/s41540-025-00551-9`.

### Model and conversion

`source.multivalued.json` contains the 18 published GRN nodes and their valid-level truth tables. Twelve nodes have update rules and six are inputs: `TTG1`, `JKD`, `WRKY75`, `ET`, `AUX`, and `CK`. The supplementary model treats the last four as condition inputs rather than dynamically updated hormonal/environmental nodes. `convert.py` generates `source.bnet` using threshold (van Ham-style) encoding: for a three-level node `X`, `X_b1` means level at least 1 and `X_b2` means level 2; valid pairs are `00`, `10`, and `11`, representing levels 0, 1, and 2. Binary nodes have one bit. The invalid pair `01` is decoded as level 0 when evaluating a rule, and every generated update pair is valid. The resulting BNET has 29 Boolean bits: 19 regulated bits and ten input bits.

For the usual wild-type conditions, use `TTG1=1`, `WRKY75=1`, `ET=1`, `AUX=1`, and `CK=1`; `JKD` is the positional input (1 at H positions and 0 at N positions).

### Abstractions and source discrepancies

This is the single-cell GRN, not a Boolean encoding of the full spatial reaction–diffusion simulation. The 24×24 lattice, neighbor coupling, continuous diffusion coefficients, stochastic degradation, and clipping of `CPC` and `GL3_EGL3` are not encoded; their local logical rules are used without the diffusion/degradation contribution. The C driver's ten-iteration `MYB23` startup delay is also omitted, leaving the supplementary steady-state rule `MYB23 = (AC > 0)`. `AC` and `IC` are explicit derived nodes with synchronous update rules rather than being inlined into other rules as in the C implementation.

The supplementary truth tables are followed where they differ from the C driver:

- `CPC`: supplementary row D gives `CPC=1` for `AC=1`, `AUX=1`, `WRKY75∈{1,2}`, and `ZFP5∈{0,1}`. The C driver additionally requires `WRKY75<2` and therefore returns 0 for `WRKY75=2`; this entry follows the published table. The level-2 cases (`WRKY75=0` or `ZFP5=2`) remain unchanged.
- `TRY`: the table gives `TRY=2` for `AC=1`, `AUX=2` regardless of `WRKY75`; the C driver instead returns 0 for `WRKY75=1,2` in that case.
- `IC`: supplementary row G gives `IC=1` for `CPC=2`, `TRY=0` for either `ETC1` value; the C driver returns 2 when `ETC1=1`.
- `SCM`: the executable rule is used (`JKD=1`, `IC>0`, and `AC<2`). The preprint table has overlapping/ambiguous rows for `AC=2` and nonzero `IC`.

For combinations left unspecified by the tables, the C driver supplies the behavior: notably `AC` for `MYB=2`, `GL3_EGL3=2`, `TTG2=0`, `IC=0`, and the `ZFP5` rules for `ET=0` (copy `CK`) and `ET=1` (1 only for `CK=0`, otherwise 2). The unspecified `ET=2`, `CK=0` case of `ZFP5` is set to 2 by extending the table's `ET=2` row. These choices are explicit rather than silent repairs.

### Verification

- `convert.py` regenerated both source files byte-for-byte across different Python hash seeds; both included raw source files match their downloaded originals.
- All 398 valid-level table entries were checked against an independent Python transcription of the supplementary rules and the documented C fallbacks. All 1,856 encoded BNET evaluations (including invalid threshold pairs) matched the table semantics, and every generated three-level output pair was valid. The included `verify.py` additionally checks both CPC row-D counterexamples (`WRKY75=2`, `ZFP5=0` and `ZFP5=1`) in JSON and BNET, plus the level-2 preservation cases.
- AEON parsed the source and all seven exported model formats. `python3 sync.py 312` completed successfully and reported 19 regulated variables, ten inputs, and 72 regulations.


### Model citation

```
@article{bbm-312,
  title={Cellular patterns in {Arabidopsis} root epidermis emerge from gene regulatory network and diffusion dynamical feedback},
  author={Castillo-Jim{\'e}nez, Aar{\'o}n and Garay-Arroyo, Adriana and S{\'a}nchez, Mar{\'i}a de la Paz and Mart{\'i}nez-Garc{\'i}a, Juan Carlos and {\'A}lvarez-Buylla, Elena R.},
  journal={npj Systems Biology and Applications},
  volume={11},
  number={1},
  pages={107},
  year={2025},
  doi={10.1038/s41540-025-00551-9}
}

```

