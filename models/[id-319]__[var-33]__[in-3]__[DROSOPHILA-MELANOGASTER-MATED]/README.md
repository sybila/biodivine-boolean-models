# \[319\] DROSOPHILA-MELANOGASTER-MATED

 - Variables: 33
 - Inputs: 3
 - Regulations: 66
 - Publication: https://doi.org/10.1371/journal.pone.0304102
 - Source: https://github.com/zigapusnik/SAILoR/blob/b1c4d5b1d0ebf2fff9648ef90fa6b9d12642fac2/results/DrosophilaMelanogaster/cpm_C_network.txt
 - Keywords: SAILoR, repaired


### Source and scope

The SAILoR paper reports two context-specific Boolean subnetworks of female *Drosophila melanogaster*. This entry is the post-mating (M) network, stored upstream as `results/DrosophilaMelanogaster/cpm_C_network.txt` in the SAILoR repository at commit `b1c4d5b1d0ebf2fff9648ef90fa6b9d12642fac2`. The complete upstream rule file is retained as `source.raw.network.txt`, and the upstream gene-ID mapping is retained as `source.raw.gene_names.txt`.

The published network has 37 nodes. Gene IDs were mapped to the symbols in `data/DrosophilaMelanogaster/subnetwork_genes_names.txt`; hyphens in symbols were replaced by underscores for BNET compatibility. The E. coli files in the same results directory are benchmark inference outputs and are not used here.

### Modifications

- Converted the upstream BooleanNet `target = expression` syntax to BNET `target, expression` syntax and translated `and`, `or`, and `not` to `&`, `|`, and `!` without changing the Boolean expressions.
- Removed the isolated constant node `SPR` (`FBgn0029768`, published rule `= 1`). It has no incoming or outgoing regulation, cannot affect any other update rule, and is rejected by BBM's unused-variable check. It remains in the raw source.
- The other constant rules (`egh = 1`, `NPF = 1`, and `Gadd45 = 0`) are retained in `source.bnet`. As with other BBM entries, `sync.py` represents regulator-free nodes as free inputs in the generated files. To reproduce the exact published dynamics, fix these three nodes to their published constant values.

The resulting BBM model has 36 nodes, including three free inputs, and 66 regulations.


### Model citation

```
@article{bbm-319,
  title={SAILoR: Structure-Aware Inference of Logic Rules},
  author={Pu{\v{s}}nik, {\v{Z}}iga and Mraz, Miha and Zimic, Nikolaj and Mo{\v{s}}kon, Miha},
  journal={PLOS ONE},
  volume={19},
  number={6},
  pages={e0304102},
  year={2024},
  doi={10.1371/journal.pone.0304102}
}

```

