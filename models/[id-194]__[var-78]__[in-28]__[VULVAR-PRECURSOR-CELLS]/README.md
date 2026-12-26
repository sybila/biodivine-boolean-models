# \[194\] VULVAR-PRECURSOR-CELLS

 - Variables: 78
 - Inputs: 28
 - Regulations: 236
 - Publication: http://dx.doi.org/10.3389/fgene.2013.00112
 - Source: http://ginsim.org/node/178
 - Keywords: ginsim, curated, multi-valued, repaired


### Modifications

Constant update functions removed from variables that are effectively inputs: `AAPX1`, `ADSL1`, `ALAG2`, `ALIN3_b1`. Variable `GAP1` was removed because it is not connected to the rest of the network.

### Declared and effective regulators

The exact audit of the original GINML update rules found 1 inactive declared interaction: `GAP1 -> LET60` (`GAP1:LET60`). Each listed interaction was checked by toggling it with the other regulator levels and interaction states held fixed.

The self-regulations `AAPX1 -> AAPX1`, `ADSL1 -> ADSL1`, and `ALAG2 -> ALAG2` are effective identity updates in the original GINML model. They become inputs only during later `source.sbml` normalization and are not classified as inactive original edges.

### Model citation

```
@article{bbm-194,
  title={A network model for the specification of vulval precursor cells and cell fusion control in Caenorhabditis elegans},
  author={Weinstein, Nathan and Mendoza, Luis},
  journal={Frontiers in Genetics},
  volume={4},
  pages={112},
  year={2013},
  publisher={Frontiers Media SA}
}

```

