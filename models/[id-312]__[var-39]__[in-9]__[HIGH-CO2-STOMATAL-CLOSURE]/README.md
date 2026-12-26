# \[312\] HIGH-CO2-STOMATAL-CLOSURE

 - Variables: 39
 - Inputs: 9
 - Regulations: 96
 - Publication: https://doi.org/10.1371/journal.pbio.3002592
 - Source: https://doi.org/10.1371/journal.pbio.3002592.s005
 - Keywords: curated


### Source

The authoritative update rules are the 39 functions in the “Pseudo-code of all regulatory functions” section of S1 Text (DOI `10.1371/journal.pbio.3002592.s005`). S2 Table (DOI `10.1371/journal.pbio.3002592.s002`) was used to cross-check the node and edge sets. Unmodified copies of both supplementary documents are included as `source.raw.S1-Text.docx` and `source.raw.S2-Table.docx`.

The authors' simulation repository (`https://github.com/jack802gan/CO2-model`) is at commit `32f42e7c4726b1599edf8b6e40d965557d840136`. Its older sample input, `source.raw.CO2model_2023_0726.txt`, is retained for reference but was not used as the model definition: it differs from the published S1 Text in several update rules and omits some substrate/cofactor inputs.

### Scope and naming

The source contains 48 variables: the 47 nodes listed in S2 Table plus ABA. ABA is omitted from the S2 node list, but S1 Text explicitly lists it as a source node and uses it in the `OST1 activated` update function. The nine source nodes are `HIGH_CO2`, `ABA`, `CO2_PORINS`, `CAS`, `GTP`, `MPKS`, `NAD_P`, `NADPH`, and `NITRITE`.

Variable names were normalized to uppercase AEON/BNET-compatible names. In particular, `CAs` → `CAS`, `NAD+` → `NAD_P`, `Ca2+cyt` → `CA2_CYT`, `Ca2+ATPase` → `CA_ATPASE`, `8-nitro-cGMP` → `NITRO_CGMP`, `NIA1/2` → `NIA12`, `H+ ATPase` → `H_ATPASE`, `K+ efflux` → `K_EFFLUX`, `MPK activity` → `MPK_KINASE_ACTIVITY`, and `MPKs-HT1 complex` → `MPKS_HT1_COMPLEX`.

Input update functions are `true` in the source; the canonical dataset export represents them as free inputs. To reproduce the paper's default high-CO2 simulation setting, set `HIGH_CO2=1`, `ABA=0`, and the other seven inputs to 1. The paper's initial state (CBC12, HT1, ABI1, ABI2, HAB1, and H_ATPASE initially ON; all other non-source nodes OFF) and its random-order asynchronous simulation semantics are not encoded in the Boolean network.

### Source discrepancies and modifications

- No published update function was changed. The four edges listed in S2 Table but deliberately excluded from the final S1 Text update functions are retained as non-essential regulations: `RHC1 -| HT1`, `NO -| KOUT`, `ROS -| KOUT`, and `ROS -> NITRO_CGMP`. Thus the source has all 95 S2 edges plus the additional `ABA -> OST1_ACTIVATED` edge (96 regulations total). These non-essential annotations do not affect the update functions, and the inferred-graph export omits them.
- S2 Table marks `GHR1 -> SLAC1_GENERIC` and `GHR1 -> SLAC1_CO2` as negative edges, but S1 Text's update functions and accompanying prose describe GHR1 as an activator. The source follows S1 Text, giving both regulations a positive essential sign.
- Name normalization and the non-essential annotations above are the only modifications to the published model representation.


### Model citation

```
@article{bbm-312,
  title={A network-based modeling framework reveals the core signal transduction network underlying high carbon dioxide-induced stomatal closure in guard cells},
  author={Gan, Xiao and Palanivelu, Sengottaiyan and Park, Kyu Hyong and Assmann, Sarah M. and Albert, R{\'e}ka},
  journal={PLOS Biology},
  volume={22},
  number={5},
  pages={e3002592},
  year={2024},
  publisher={Public Library of Science},
  doi={10.1371/journal.pbio.3002592}
}

```

