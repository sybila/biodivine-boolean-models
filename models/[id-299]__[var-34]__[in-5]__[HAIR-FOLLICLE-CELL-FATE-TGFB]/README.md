# \[299\] HAIR-FOLLICLE-CELL-FATE-TGFB

 - Variables: 34
 - Inputs: 5
 - Regulations: 56
 - Publication: https://doi.org/10.1016/j.bpj.2022.05.035
 - Source: https://pmc.ncbi.nlm.nih.gov/articles/instance/9300639/bin/mmc2.zip
 - Keywords: curated


### Source

The article and its supplementary material are available in PubMed Central (PMC9300639). Data S1 (`mmc2.zip`) contains the authors' Boolean code files `Bool1.txt` and `Bool2.txt`; the unmodified archive and both extracted files are retained here as `source.raw.mmc2.zip`, `source.raw.Bool1.booleannet`, and `source.raw.Bool2.booleannet`. The `.booleannet` suffix is added only to the extracted copies so AEON's `from_file` can auto-detect their format; the archive retains the original filenames.

This entry uses `Bool2.txt`, the associated deterministic network with separate `TGFB` and `StrTGFB` inputs and cross-inhibition among the three cell-fate nodes. The probabilistic update probabilities described in the paper are not representable in BNET and are not encoded in `source.bnet`.

### Modifications

The authors' `*=` assignments and `and`/`or`/`not` syntax were converted to BNET `,` and `&`/`|`/`!` syntax. The constant rules for `Smad4` (1), `BMP` (1), `TGFB` (0), and `TNF` (0), together with the absent rule for `StrTGFB`, are represented as free inputs following the dataset convention; their original values remain in the raw file. No other logical changes were made.

The printed supplement and the supplied code are not fully consistent. In particular, the PDF prints `CASP3/7 = CASP8/10 AND CASP9`, whereas both code files use `CASP37 = CASP810 OR CASP9`; the PDF also describes `TGF-β = Str-TGF-β`, whereas `Bool2.txt` sets `TGFB = 0`. This entry follows the supplied code files and documents these discrepancies rather than silently repairing them.


### Model citation

```
@article{bbm-299,
  title={A probabilistic Boolean model on hair follicle cell fate regulation by TGF-$\beta$},
  author={Dinh, Katherine and Wang, Qixuan},
  journal={Biophysical Journal},
  volume={121},
  number={13},
  pages={2638--2652},
  year={2022},
  doi={10.1016/j.bpj.2022.05.035}
}

```

