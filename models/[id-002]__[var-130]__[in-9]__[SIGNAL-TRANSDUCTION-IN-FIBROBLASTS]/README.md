# \[002\] SIGNAL-TRANSDUCTION-IN-FIBROBLASTS

 - Variables: 130
 - Inputs: 9
 - Regulations: 557
 - Publication: https://doi.org/10.1073/pnas.0705088105
 - Source: https://research.cellcollective.org/?dashboard=true#module/1557:1/signal-transduction-in-fibroblasts/1
 - Keywords: cell-collective, curated, repaired


### Modifications

The following changes have been made to make sure the regulatory graph is consistent with the network's update functions:

 - Regulation `PIP3_345 (S_91) -> RalGDS (S_5)` sign changed to `unknown`.
 - Regulation `PDK1 (S_28) -> RalGDS (S_5)` sign changed to `unknown`.
 - Regulation `PKA (S_80) -> MLCP (S_18)` sign changed to `unknown`.
 - Regulation `SAPK (S_26) -> SAPK (S_26)` sign changed to `unknown`.
 - Regulation `Crk (S_15) -> WASP (S_38)` marked as non-essential.
 - Regulation `Cas (S_48) -> Cas (S_48)` sign changed to `unknown`.
 - Regulation `PTEN (S_55) -> PTEN (S_55)` sign changed to `unknown`.
 - Regulation `Src (S_103) -> Cdc42 (S_57)` sign changed to `unknown`.
 - Regulation `Src (S_103) -> Csk (S_66)` sign changed to `unknown` and marked as non-essential.
 - Regulation `Fak (S_128) -> Csk (S_66)` sign changed to `unknown` and marked as non-essential.
 - Regulation `PKC (S_67) -> PKC (S_67)` sign changed to `unknown`.
 - Regulation `DAG (S_70) -> DAG (S_70)` sign changed to `unknown`.
 - Regulation `PKA (S_80) -> PKA (S_80)` sign changed to `unknown`.
 - Regulation `PIP3_345 (S_91) -> PIP3_345 (S_91)` sign changed to `unknown`.
 - Regulation `Src (S_103) -> Src (S_103)` sign changed to `unknown`.
 - Regulation `PP2A (S_130) -> IP3R1 (S_104)` sign changed to `unknown`.
 - Regulation `EGF (S_68) -> PTP1b (S_111)` sign changed to `unknown`.
 - Regulation `Mek (S_123) -> Mek (S_123)` sign changed to `unknown`.
 - Regulation `PAK (S_137) -> Mek (S_123)` marked as non-essential.
 - Regulation `Fak (S_128) -> Fak (S_128)` sign changed to `unknown`.

### AEON v2 migration

The following regulations were changed from `dual` to `unknown` because their update functions do not satisfy the dual (non-monotonic) constraint:

 - `AA -> PLC_g`
 - `ARF -> PLD`
 - `CaM -> IP3R1`
 - `Crk -> WASP`
 - `DOCK180 -> Rac`
 - `Fak -> PLC_g`
 - `Ga_1213 -> Gbg_1213`
 - `Gai -> Gbg_i`
 - `Gaq -> Gbg_q`
 - `Gaq -> PLC_B`
 - `Gas -> Gbg_s`
 - `Gbg_1213 -> Csk`
 - `Gbg_i -> Csk`
 - `Gbg_q -> Csk`
 - `ILK -> Integrins`
 - `IP3 -> IP3R1`
 - `IP3R1 -> IP3R1`
 - `PIP3_345 -> PLC_g`
 - `PKA -> Csk`
 - `PKA -> IP3R1`
 - `PKC -> PKC_primed`
 - `PTEN -> Shc`
 - `Pix_Cool -> Cdc42`
 - `Rac -> Rac`
 - `Raf_DeP -> Raf_Rest`
 - `Ras -> Raf`
 - `RasGRF_GRP -> Rac`
 - `Src -> PLC_g`
 - `Tiam -> Rac`
 - `alpha_1213L -> alpha_1213R`
 - `alpha_1213R -> alpha_1213R`
 - `alpha_iL -> alpha_iR`
 - `alpha_iR -> alpha_iR`
 - `alpha_qL -> alpha_qR`
 - `alpha_qR -> alpha_qR`
 - `alpha_sL -> alpha_sR`
 - `alpha_sR -> alpha_sR`
 - `p190RhoGAP -> p190RhoGAP`


### Model citation

```
@article{bbm-002,
  title={Emergent decision-making in biological signal transduction networks},
  author={Helikar, Tom{\'a}{\v{s}} and Konvalina, John and Heidel, Jack and Rogers, Jim A},
  journal={Proceedings of the National Academy of Sciences},
  volume={105},
  number={6},
  pages={1913--1918},
  year={2008},
  publisher={National Acad Sciences}
}
```

