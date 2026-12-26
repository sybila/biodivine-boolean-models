# \[168\] DROSOPHILA-NOTCH-PATHWAY

 - Variables: 7
 - Inputs: 6
 - Regulations: 26
 - Publication: https://doi.org/10.1039/C3MB70187E
 - Source: http://ginsim.org/node/115
 - Keywords: ginsim, curated, repaired, multi-valued


### Modifications

Removed `Bx42`, `p300` and `Su_H` because they are not connected to the rest of the network.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.zginml` against `source.booleanized.sbml` and `source.sbml` found 3 inactive declared edges: `Bx42 -> E_Spl`; `Su_H -> E_Spl`; `p300 -> E_Spl`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.

### Model citation

```
@article{bbm-168,
  title={Logical modelling of Drosophila signalling pathways},
  author={Mbodj, Abibatou and Junion, Guillaume and Brun, Christine and Furlong, Eileen EM and Thieffry, Denis},
  journal={Molecular BioSystems},
  volume={9},
  number={9},
  pages={2248--2258},
  year={2013},
  publisher={Royal Society of Chemistry}
}
```

