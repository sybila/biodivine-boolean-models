# \[295\] GAS5-DNA-DAMAGE-GASTRIC-CANCER

 - Variables: 25
 - Inputs: 1
 - Regulations: 73
 - Publication: https://doi.org/10.1038/s41598-022-21492-x
 - Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9622883/bin/41598_2022_21492_MOESM1_ESM.xlsx
 - Keywords: curated, repaired


### Modifications

The paper links to `https://github.com/pritampanda15/lncRNA-GAS5`, but that repository is no longer publicly accessible. `source.raw.xlsx` is the published Supplementary Table S1 (SHA-256 `a19d88320f15720a85725ec74e1e90a9ceab44382cdafae05a417e2be9618600`). `source.bnet` was reconstructed from its 25 update rules; `DNA_Damage` is a free input, represented by omitting its update rule as required by the dataset convention.

Identifiers were normalized to `DNA_Damage`, `GAS5`, `miR_34c`, `p38MAPK`, `Sirt_1`, `p53_INP1`, `Caspase`, and `Cycle_Arrest`. In particular, `miR_34a` in the CDK46_CycD and CDK2_CycE rules was corrected to `miR_34c`, consistently with the interaction list and the paper's focus on miR-34c.

Two regulations omitted from the spreadsheet's interaction list but present in its rules/descriptions were included: `Cdc25A -> CDK2_CycE` and `CDK2_CycE -| Cycle_Arrest`. The resulting network has 26 nodes and 73 regulations, matching the count reported in the paper.

The following source inconsistencies were repaired or interpreted as documented here:

- `p53_A`: the printed `(p53 OR NOT p53_INP1)` term was repaired to `(p53 AND p53_INP1)`. With p53 and p53_K inactive, the original pair reduces to `p53_A = !p53_INP1` and `p53_INP1 = p53_A`, which has no fixed point. The repaired pair matches Figure 3's p53-KO states, where p53_A and p53_INP1 are inactive, while preserving the wild-type arrest state.
- `BAX`: the printed rule `NOT BCL2 AND NOT p53_K` was changed to `!BCL2 & p53_K`, because the interaction list and description state that p53-K activates BAX. This interpretation was retained after checking Figure 3: p53-active apoptosis has BAX and p53_K active, whereas p53-KO apoptosis has both inactive. Apoptosis does not require BAX; the required Caspase change below permits that outcome.
- `CDK46_CycD`: the rule was written as `Cdc25A & !miR_34c & !p21 & !GAS5`, following the description that Cdc25A is present and miR-34c, p21, and GAS5 are absent.
- `Caspase`: the printed `NOT (BCL2 OR p21) OR BAX` is used directly as `!(BCL2 | p21) | BAX`. The earlier interpretation requiring BAX was incorrect for the published p53-independent apoptosis result: Figure 3 shows apoptosis with BAX inactive when BCL2 and p21 are also inactive.

### Perturbation checks

Using biodivine-aeon 1.3.5, forcing `p53=0` and `DNA_Damage=1` gives two fixed points: one with `p21=1`, `Cycle_Arrest=1`, and `Apoptosis=0`, and one with `p21=0`, `Caspase=1`, `BAX=0`, and `Apoptosis=1`. These are the cell-cycle-arrest and apoptosis outcomes reported for p53 knockout in Figure 3. The wild-type checks also remain one proliferative fixed point with `DNA_Damage=0` and two fixed points (arrest and apoptosis) with `DNA_Damage=1`.


### Model citation

```
@article{bbm-295,
  title={Network analysis reveals that the tumor suppressor lncRNA GAS5 acts as a double-edged sword in response to DNA damage in gastric cancer},
  author={Gupta, Shantanu and Panda, Pritam Kumar and Luo, Wei and Hashimoto, Ronaldo F. and Ahuja, Rajeev},
  journal={Scientific Reports},
  volume={12},
  number={1},
  pages={18312},
  year={2022},
  publisher={Springer Nature},
  doi={10.1038/s41598-022-21492-x}
}

```

