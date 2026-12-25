### Modifications

The original multi-valued model is preserved without modifications in `source.multivalued.sbml` and `source.ginsim.zginml`, obtained from supplementary file S5 of the publication.

`source.sbml` and `source.booleanized.sbml` contain the Booleanized representation produced with bioLQM 0.8.1 using its `booleanize` modifier (van Ham encoding). The multi-valued output node `Immune_Response` (levels 0--2) is represented by `Immune_Response_b1` and `Immune_Response_b2`, and `Inflammation` (levels 0--3) is represented by `Inflammation_b1`, `Inflammation_b2`, and `Inflammation_b3`. No other intentional changes were made.
