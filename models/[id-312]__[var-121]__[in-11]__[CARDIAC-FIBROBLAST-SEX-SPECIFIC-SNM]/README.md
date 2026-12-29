# \[312\] CARDIAC-FIBROBLAST-SEX-SPECIFIC-SNM

 - Variables: 121
 - Inputs: 11
 - Regulations: 242
 - Publication: https://doi.org/10.1038/s41598-023-44440-9
 - Source: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10564891/supplementaryFiles?format=zip
 - Keywords: curated, multi-valued


### Source

The complete model is given in Supplementary Table S1 of Watts, Nichols, and Richardson (2023), DOI `10.1038/s41598-023-44440-9`. The unmodified workbook is included as `source.netflux.xlsx`. Its first worksheet contains 132 species and 202 logic-based reactions. The paper's data-availability statement links to the authors' `Fibroblast_Signaling_Network_Model` repository; that repository contains the earlier 109-species model, so this entry uses the newer supplementary model instead. The supplement is a Netflux workbook rather than a CellDesigner interaction map, so no direct CaSQ translation was used.

### Conversion

`convert.py` (which requires `openpyxl` and `biodivine-aeon`) reads the species and reaction tables and writes `source.bnet`. Within each reaction, all reactants are combined with AND and a leading `!` denotes NOT. Alternative reactions targeting the same species are combined with OR, matching Netflux's logic-based ODE construction. The isolated `+` in reaction `r165` (`CREB + CBP => IL6fb`) separates two AND reactants, consistent with Netflux's parser and its generated ODE code; it is not an independent OR operator.

The 11 reactant-free input rules define external inputs (`AngIIin`, `TGFBin`, `tensionin`, `IL6in`, `IL1in`, `TNFain`, `NEin`, `PDGFin`, `ET1in`, `NPin`, and `E2in`). These are represented as free inputs, consistently with the dataset's standard input handling. All 132 species are retained: 121 regulated variables and 11 inputs. Trailing whitespace accidentally present in the source IDs `FAK ` and `AP1 ` was trimmed.

AEON valid-graph inference was then applied to make the regulatory constraints consistent. It removed three logically redundant regulations: `AT1R -> AC` from reaction `r26` (the `BAR => AC` rule already implies `AC`), `PKC -> B1int` from `r84` (the `tension => B1int` rule already implies `B1int`), and `p130Cas -> Rac1` from `r95` (the `abl => Rac1` rule already implies `Rac1`). The remaining update functions are logically equivalent to the published rules; no species were removed.

### Modifications and limitations

This is a Boolean abstraction of the published logic-based ODE model, not a native Boolean model from the authors. Continuous activity levels, Hill coefficients, EC50 values, reaction weights, time constants, and quantitative simulation behavior are not encoded. In particular, the paper's male, post-menopausal female, and pre-menopausal female models differ through continuous `Ymax` values for `ERX`, `ERB`, and `GPR30`; a single Boolean network cannot represent those quantitative differences. No arbitrary thresholding or condition-specific receptor clamping was introduced.


### Model citation

```
@article{bbm-312,
  title={Computational screen for sex-specific drug effects in a cardiac fibroblast signaling network model},
  author={Watts, Kelsey M. and Nichols, Wesley and Richardson, William J.},
  journal={Scientific Reports},
  volume={13},
  number={1},
  pages={17068},
  year={2023},
  publisher={Nature Publishing Group},
  doi={10.1038/s41598-023-44440-9}
}

```

