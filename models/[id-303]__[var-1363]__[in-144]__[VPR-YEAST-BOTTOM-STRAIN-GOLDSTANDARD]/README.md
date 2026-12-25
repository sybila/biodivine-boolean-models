# \[303\] VPR-YEAST-BOTTOM-STRAIN-GOLDSTANDARD

 - Variables: 1363
 - Inputs: 144
 - Regulations: 1616
 - Publication: https://doi.org/10.1016/j.biosystems.2022.104730
 - Source: https://github.com/yzongy/VPR-Boolean/blob/e2d449a0be871197b13519b1b4cb5d8e6bb8d79c/BottomStrain_GoldStandardGRNbased.txt
 - Keywords: vpr-boolean, curated, repaired


### Source and scope

Obtained from [VPR-Boolean](https://github.com/yzongy/VPR-Boolean) at commit `e2d449a0be871197b13519b1b4cb5d8e6bb8d79c`, file `BottomStrain_GoldStandardGRNbased.txt`. The repository is the Boolean companion to Virtual Parts Repository 2 (Mısırlı et al., 2021, DOI [10.1021/acssynbio.1c00157](https://doi.org/10.1021/acssynbio.1c00157)); the associated SCRaMbLE yeast workflow was published by Yang et al. in *Biosystems* (2022), DOI [10.1016/j.biosystems.2022.104730](https://doi.org/10.1016/j.biosystems.2022.104730).

This entry uses the upstream, unprocessed BoolNet network. The `processed_*` files are not used because they add intermediate nodes to speed up PyStableMotifs rather than defining a separate biological model.

### Modifications

Removed 9 isolated variables (no incoming or outgoing regulations): `YBR149W_fc`, `YDR032C_fc`, `YER130C_fc`, `YGL033W_fc`, `YGR005C_fc`, `YLR013W_fc`, `YLR043C_fc`, `YNL244C_fc`, `YOR210W_fc`.
These variables do not occur in any update rule, so removing them does not change the remaining network. The unmodified upstream file is retained as `source.raw.booleannet.txt`.

As with the other BBM entries, `sync.py` applies the standard free-input representation to input variables during export.


### Model citation

```
@article{bbm-303,
  title={Modelling the fitness landscapes of a SCRaMbLEd yeast genome},
  author={Yang, Bill and Mısırlı, Göksel and Wipat, Anil and Hallinan, Jennifer},
  journal={Biosystems},
  volume={219},
  pages={104730},
  year={2022},
  doi={10.1016/j.biosystems.2022.104730}
}


```

