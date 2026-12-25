### Source

The final adjusted (“HCT-116 adjusted”) model was transcribed from Supplementary Table S3, logical formula (2), of Folkesson et al. (2023). The paper also states that GINsim model definition files are available in its Figshare repository: https://figshare.com/s/2795463950dfe7e1e804.

### Modifications

The published adjusted model has 85 nodes, including the four-valued `Overall_phenotype` output node (states 0–3). This Boolean entry omits that output-only node and its three incoming regulations, leaving 84 Boolean nodes. All other update rules are preserved from Table S3. The input nodes `Fluorouracil` and `Oxaliplatin` have no update functions.

In the paper's simulations, `MLH1` is additionally knocked out as a perturbation condition. Its Table S3 update rule (`MLH1 = MYC`) is nevertheless preserved here.
