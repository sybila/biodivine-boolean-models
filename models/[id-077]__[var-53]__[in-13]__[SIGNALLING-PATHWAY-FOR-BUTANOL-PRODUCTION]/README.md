# \[077\] SIGNALLING-PATHWAY-FOR-BUTANOL-PRODUCTION

 - Variables: 53
 - Inputs: 13
 - Regulations: 139
 - Publication: http://hdl.handle.net/11012/177647
 - Source: https://research.cellcollective.org/?dashboard=true#module/36604:1/signaling-pathway-for-butanol-production-in-clostridium-beijerinckii-nrrl-b598/10
 - Keywords: cell-collective, curated, repaired


### Modifications

The regulatory graph was modified to ensure consistency with the update functions:

 - Regulation `sporulation (S_6) -> glucose___PTS (S_40)` marked as non-essential.
 - Regulation `sigA (S_29) -> spo0A_p (S_60)` marked as non-essential.
 - Regulation `spoIIE (S_49) -> spoIIAB (S_63)` sign set to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `cell_membrane -> glucose___PTS`
 - `spoIIE -> sigF`


### Model citation

```
@mastersthesis{bbm-077, 
	title={Signaling pathway for butanol production in solventogenic clostridium bacteria}, 
	author={Musilová, Jana}, 
	school={Brno University of Technology},
	year={2019}
}

```

