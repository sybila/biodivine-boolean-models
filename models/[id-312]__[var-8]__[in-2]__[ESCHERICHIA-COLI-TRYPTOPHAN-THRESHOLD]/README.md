# \[312\] ESCHERICHIA-COLI-TRYPTOPHAN-THRESHOLD

 - Variables: 8
 - Inputs: 2
 - Regulations: 21
 - Publication: https://doi.org/10.1016/j.biosystems.2025.105682
 - Source: https://github.com/gruzh/EvoCRT_Nets/blob/ffc0735564c21c2180fad2996db1f18947a459fe/code/paper_code.ipynb
 - Keywords: evo-crt-nets, particle-swarm-optimization


### Source

The authors' official `EvoCRT_Nets` repository contains the code for this paper. The included `threshold-network.json` records a discrete weight matrix and threshold vector obtained with a particle-swarm search using the notebook's fitness function (seed 80130, attempt 130), with a requirement that no update rule be constant. Its error is zero under that function.

The official repository does not include its saved NumPy result arrays. Moreover, its `"discrete"` search branches round weights only when saving them, after fitness evaluation. This entry therefore uses a newly reproduced discrete solution with the same threshold dynamics and fitness, but with rounding inside the objective and a nonconstant-rule constraint. It is not claimed to be a specific weight matrix printed in the paper.

The variable order is `E`, `Em`, `L`, `M`, `R`, `T`, `W`, `Wm`, `omega_i`, `omega_im`. The first eight are dynamic variables and the last two are free parameters. As in the publication, `(omega_i, omega_im) = (1,1)`, `(0,1)`, and `(0,0)` encode high, medium, and low intracellular tryptophan; the fourth combination is meaningless and is not used for validation.

### Conversion and modifications

For each dynamic variable, the threshold update rule was translated exhaustively over all 1024 Boolean states and minimized to a Boolean expression. `source.raw.bnet` and `source.bnet` contain the same direct logical translation; no rules were repaired or otherwise changed. The raw threshold matrices are included in `threshold-network.json` for provenance. All eight update rules are nonconstant, so the model passes the repository's input-erasure and regulation-integrity checks without workarounds.

### Validation

With synchronous updating, all 256 initial states reach the unique desired fixed point for each valid parameter combination: high tryptophan within 16 steps and medium/low tryptophan within 8 steps. The desired full states in the order above are `0000110011`, `0111010101`, and `0111010100`, respectively. The threshold matrices and both BNET versions were checked against one another over all 1024 states.

The citation follows the publisher's print record (volume 259, January 2026); the article was published online in 2025.


### Model citation

```
@article{bbm-312,
  title={Evolutionary computation for reconstructing threshold networks of the tryptophan operon in {Escherichia coli}},
  author={Ruz, Gonzalo A. and Ledger, Thomas and Macauley, Matthew},
  journal={BioSystems},
  volume={259},
  pages={105682},
  year={2026},
  doi={10.1016/j.biosystems.2025.105682}
}

```

