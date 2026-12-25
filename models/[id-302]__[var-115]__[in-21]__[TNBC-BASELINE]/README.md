# \[302\] TNBC-BASELINE

 - Variables: 115
 - Inputs: 21
 - Regulations: 582
 - Publication: https://doi.org/10.20944/preprints202607.0768.v1
 - Source: https://github.com/Domeniko70/TNBC_Modeling/blob/bf5c48f0fa12f112c969588dd7068441694ecfb0/supplementary_data/network_rules.txt
 - Keywords: curated


### Source

This is the generic baseline network from `supplementary_data/network_rules.txt` in the authors' `TNBC_Modeling` repository (commit `bf5c48f0fa12f112c969588dd7068441694ecfb0`), accompanying the 2026 preprint. The paper describes this 136-node network as the scaffold for 41 patient-specific pruned networks; this entry is the unpruned baseline linked in the issue, not an individual patient model. The original rule file is included unchanged as `source.raw.rules.txt`.

### Conversion

The rules were translated from `target *= expression` to BNET `target, expression`, replacing `and`, `or`, and `not` with `&`, `|`, and `!`. Parentheses, gene names, rule order, and all non-input update logic are preserved. The 21 rules of the form `X *= X` were omitted from `source.bnet`; since every one of these nodes is referenced by another rule, the BNET parser declares it as a free input. This is the standard BBM input representation, not a logical repair. The resulting model has 136 nodes in total: 115 regulated variables and 21 inputs.

The companion `network_genes.csv` lists `EEF1G`, but that gene has no rule in the linked `network_rules.txt`; it is therefore not included in this 136-node model. No other nodes or regulations were added, removed, or repaired.


### Model citation

```
@article{bbm-302,
  title={Precision Therapeutics in Triple-Negative Breast Cancer: Boolean Network Control and Pharmacological Mapping of Individualized Models},
  author={Sgariglia, Domenico and Carneiro, Fl{\'a}via Raquel Gon{\c{c}}alves and Aranibar Crespo, James Chester and Carels, Nicolas and da Silva, Fabr{\'i}cio Alves Barbosa},
  journal={Preprints.org},
  year={2026},
  note={Preprint, posted 10 July 2026},
  doi={10.20944/preprints202607.0768.v1}
}

```

