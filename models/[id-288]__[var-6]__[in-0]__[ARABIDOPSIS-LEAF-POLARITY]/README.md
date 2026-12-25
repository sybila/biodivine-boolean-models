# \[288\] ARABIDOPSIS-LEAF-POLARITY

 - Variables: 6
 - Inputs: 0
 - Regulations: 10
 - Publication: https://doi.org/10.3389/fevo.2024.1330827
 - Source: https://github.com/marianayuste/Polaridad/blob/main/radial_exploration.grf
 - Keywords: curated


### Model representation

This is one concrete synchronous Boolean network from the Minimum Network studied by Yuste et al. The variable names follow the authors' Griffin query: `YAB` = YAB1, `ARF3` = ARF3, `miR` = miR165/166, `KAN` = KAN1, `REV` = REV, and `AS12` = the AS1-AS2 heterodimer.

### Source and selection

The paper reports 1,905 Boolean networks satisfying the Minimum Network and does not provide a ready-to-use BNet file. The authors' [`Polaridad` repository](https://github.com/marianayuste/Polaridad) provides the Griffin query, retained here as `source.radial_exploration.grf`. I ran that query with Griffin 0.1.6 and selected network `0000001008` from its output.

This network has the six mandatory regulations and the four hypothetical regulations shared by the two most robust final BNs in the paper: REV→AS12, YAB→AS12, REV⊣KAN, and KAN⊣miR. Filtering the Griffin results for this topology returns exactly two networks, `0000001008` and `0000001009`; I selected the lower-ID network. The original Griffin record is retained as `source.raw.griffin`.

The Griffin 0.1.6 rerun produced 1,815 networks, whereas the paper reports 1,905. The total-count discrepancy was not resolved; the selected network was therefore checked directly rather than relying on reproduction of the full result set.

### Modifications

`source.bnet` contains a logically equivalent simplification of the Griffin update functions, most notably `AS12 = REV | (YAB & !KAN)`, together with a standard BNet header. No biological rules or regulations were changed.

### Verification

Independent enumeration of all 64 synchronous states gives exactly two fixed-point attractors and no cyclic attractors. In the variable order `YAB,ARF3,miR,KAN,REV,AS12`, they are `000011` and `111100`, matching the paper's expected adaxial pattern `*00011` and abaxial pattern `1111*0`. All six mandatory and four hypothetical regulation signs were also checked.


### Model citation

```
@article{bbm-288,
  title={A gene regulatory network model that recovers the abaxial-adaxial polarity in {Arabidopsis thaliana} leaf primordium},
  author={Yuste, Mariana and Pi{\~n}eyro-Nelson, Alma and Azpeitia, Eugenio},
  journal={Frontiers in Ecology and Evolution},
  volume={12},
  pages={1330827},
  year={2024},
  publisher={Frontiers},
  doi={10.3389/fevo.2024.1330827}
}

```

