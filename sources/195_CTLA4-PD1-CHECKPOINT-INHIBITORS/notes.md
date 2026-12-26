### Modifications

Removed variables `Th2` and `f_AKAP5` since they are not connected to the rest of the network.

### Declared and effective regulators

The Booleanization-aware audit of `source.ginsim.zginml` against `source.booleanized.sbml` and `source.sbml` found 28 inactive declared edges: `ABL1 -> ABL1`; `ABL1 -> LAT`; `ABL1 -> PLCG1_binding`; `ABL1 -> ZAP70`; `CAMK2G -> CARD11`; `CBL -> LCK_activity`; `CREBBP -> FOS`; `CSK -> FYN`; `CTLA4 -> AKT1`; `DGKA -> DAG`; `FYN -> LCK_activity`; `FYN -> PAG1`; `GAB2 -> PTPN11`; `GRAP -> LAT`; `INF2 -> LCK`; `LAT -> INPP5D`; `LIME1 -> FYN`; `MAP4K1 -> LCP2`; `MAP4K1 -> MAPK1`; `PDCD1 -> BCL2L1`; `PDCD1 -> Th2`; `PIP2 -> ABL1`; `PTPN22 -> FYN`; `f_AKAP5 -> Calcineurin`; `f_ROS -> DUSP1`; `f_ROS -> DUSP5`; `f_UNC119 -> FYN`; `pY394LCK -> pY394LCK`. These edges cannot affect the corresponding Boolean target updates and may be lost during Booleanization or subsequent input normalization.