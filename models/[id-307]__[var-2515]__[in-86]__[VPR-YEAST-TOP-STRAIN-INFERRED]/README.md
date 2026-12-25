# \[307\] VPR-YEAST-TOP-STRAIN-INFERRED

 - Variables: 2515
 - Inputs: 86
 - Regulations: 12737
 - Publication: https://doi.org/10.1016/j.biosystems.2022.104730
 - Source: https://github.com/yzongy/VPR-Boolean/blob/e2d449a0be871197b13519b1b4cb5d8e6bb8d79c/TopStrain_GRNbased.txt
 - Keywords: vpr-boolean, repaired


### Source and scope

Obtained from [VPR-Boolean](https://github.com/yzongy/VPR-Boolean) at commit `e2d449a0be871197b13519b1b4cb5d8e6bb8d79c`, file `TopStrain_GRNbased.txt`. The repository is the Boolean companion to Virtual Parts Repository 2 (Mısırlı et al., 2021, DOI [10.1021/acssynbio.1c00157](https://doi.org/10.1021/acssynbio.1c00157)); the associated SCRaMbLE yeast workflow was published by Yang et al. in *Biosystems* (2022), DOI [10.1016/j.biosystems.2022.104730](https://doi.org/10.1016/j.biosystems.2022.104730).

This entry uses the upstream, unprocessed BoolNet network. The `processed_*` files are not used because they add intermediate nodes to speed up PyStableMotifs rather than defining a separate biological model.

Upstream header caveat: the file's comment names `GRN_based_model.xml`, but that SBOL file is the smaller 1,516-component gold-standard model. This BoolNet file instead has 2,601 update rules and matches the large top-strain/inferred variant (including the 2,601-component `TopStrain_GRN_based_model.xml` and 12,737 non-self regulations after input normalization). It is therefore classified as inferred; the header inconsistency is retained in the raw source for auditability.

### Modifications

Converted 86 self-identity input rules (`X*= X`) to `X*= 1` so that the standard BBM sync step can represent them as free inputs. No other update rules were changed. Affected variables: `YAL051W_fc`, `YBL005W_fc`, `YBL021C_ExtraCopy_1_fc`, `YBL021C_fc`, `YBL103C_fc`, `YBR083W_ExtraCopy_1_fc`, `YBR083W_fc`, `YBR182C_ExtraCopy_1_fc`, `YBR182C_ExtraCopy_2_fc`, `YBR182C_ExtraCopy_3_fc`, `YBR182C_ExtraCopy_4_fc`, `YBR182C_fc`, `YBR239C_ExtraCopy_1_fc`, `YBR239C_fc`, `YBR297W_fc`, `YCR084C_fc`, `YDL056W_fc`, `YDL106C_fc`, `YDR123C_fc`, `YDR146C_fc`, `YDR207C_fc`, `YDR213W_fc`, `YDR216W_fc`, `YDR259C_fc`, `YDR310C_fc`, `YDR421W_fc`, `YDR423C_fc`, `YDR463W_fc`, `YDR520C_fc`, `YER040W_fc`, `YER111C_fc`, `YER169W_fc`, `YFL031W_fc`, `YFR034C_fc`, `YGL035C_fc`, `YGL073W_fc`, `YGR044C_fc`, `YGR249W_fc`, `YHL009C_fc`, `YHR084W_fc`, `YHR124W_fc`, `YHR178W_fc`, `YHR206W_fc`, `YIL131C_fc`, `YIR017C_fc`, `YIR018W_fc`, `YIR023W_fc`, `YJL056C_fc`, `YJL089W_fc`, `YKL015W_fc`, `YKL020C_fc`, `YKL038W_fc`, `YLR013W_fc`, `YLR014C_fc`, `YLR131C_fc`, `YLR176C_fc`, `YLR228C_fc`, `YLR403W_fc`, `YLR451W_fc`, `YML099C_fc`, `YMR016C_fc`, `YMR019W_fc`, `YMR037C_fc`, `YMR070W_fc`, `YMR164C_fc`, `YMR172W_fc`, `YMR182C_fc`, `YMR280C_fc`, `YNL027W_fc`, `YNL068C_fc`, `YNL199C_fc`, `YNL314W_fc`, `YOL028C_fc`, `YOL067C_fc`, `YOL089C_fc`, `YOL116W_fc`, `YOR028C_fc`, `YOR032C_fc`, `YOR162C_fc`, `YOR358W_fc`, `YOR363C_fc`, `YPL038W_fc`, `YPL075W_fc`, `YPL133C_fc`, `YPL248C_fc`, `YPR104C_fc`.
The unmodified upstream file is retained as `source.raw.booleannet.txt`.

As with the other BBM entries, `sync.py` applies the standard free-input representation to input variables during export.


### Model citation

```
@article{bbm-307,
  title={Modelling the fitness landscapes of a SCRaMbLEd yeast genome},
  author={Yang, Bill and Mısırlı, Göksel and Wipat, Anil and Hallinan, Jennifer},
  journal={Biosystems},
  volume={219},
  pages={104730},
  year={2022},
  doi={10.1016/j.biosystems.2022.104730}
}


```

