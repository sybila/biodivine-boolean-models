# \[312\] TNFR1-SIGNALING-2022

 - Variables: 27
 - Inputs: 11
 - Regulations: 53
 - Publication: https://doi.org/10.1101/2022.07.29.502000
 - Source: https://www.biorxiv.org/content/10.1101/2022.07.29.502000v1.supplementary-material
 - Keywords: curated


### Source

The model is transcribed from Tables S1 and S2 of the Supplementary Information to Sherekar and Viswanathan, "Boolean dynamic modeling of TNFR1 signaling predicts a nested feedback loop regulating the apoptotic response at single-cell level" (bioRxiv 2022), DOI `10.1101/2022.07.29.502000`. `source.raw.supplementary.pdf` is an unmodified copy of that supplementary material.

The network has 38 entities: 9 housekeeping nodes, 2 inputs, 25 signaling nodes, and 2 outputs. The main text states that housekeeping nodes are constitutively present and fixed at Boolean value 1, while input values depend on the stimulation condition.

### Conversion and name normalization

All 27 signaling/output update rules in Table S2 are preserved in `source.bnet`; `&` and `|` have the same AND and OR meanings as in the paper, and BNET's `!` is used for the paper's `~` (NOT). The nine housekeeping rules are written as explicit `true` constants. `TNFA` (TNFα) and `FASL` (FasL) are omitted as free inputs.

Names were normalized to uppercase BNET-compatible identifiers. In particular: `p-14-3-3` is `P14_3_3`; `cIAP1/2` is `CIAP1_2`; `c8*−Comp2` is `C8_COMP2`; `c8*−DISC` is `C8_DISC`; active `c8` is `C8_STAR`; active `cIAP1/2` is `CIAP1_2_STAR`; `c3*−p20` and `c3*−p17` are `C3_P20` and `C3_P17`; active `PARP` is `PARP_STAR`; `Bad−14−3−3` is `BAD_14_3_3`; `BCL−xL` is `BCL_XL`; `IκBα*` is `IKBA_STAR`; active `IKK` is `IKK_STAR`; `Comp1−IKK*` is `COMP1_IKK_STAR`; and `NFκB` is `NFKB`. Other names are uppercase ASCII equivalents of the short names in Table S1.

### Input representation

Following the dataset's standard `sync.py` handling, all zero-predecessor nodes become free inputs in the generated model files. Thus, the generated model has 11 inputs: the 9 housekeeping nodes and the 2 stimulation inputs. To reproduce the published simulations, fix the 9 housekeeping nodes to 1 and set `TNFA` and `FASL` according to the desired condition. The explicit housekeeping constants are retained in `source.bnet`.

### Verification

An independent transcription of Table S2 was compared with the AEON-parsed source, including all 27 update rules, the 38 nodes, and the 53 regulations. `python3 sync.py 312` passed the repository's static checks and asynchronous-graph integrity check; the generated canonical BNET was parsed successfully as well.


### Model citation

```
@article{bbm-312,
  title={Boolean dynamic modeling of TNFR1 signaling predicts a nested feedback loop regulating the apoptotic response at single-cell level},
  author={Sherekar, Shubhank and Viswanathan, Ganesh},
  journal={bioRxiv},
  year={2022},
  note={Posted August 1, 2022},
  doi={10.1101/2022.07.29.502000}
}

```

