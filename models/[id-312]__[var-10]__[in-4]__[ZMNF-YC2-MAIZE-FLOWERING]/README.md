# \[312\] ZMNF-YC2-MAIZE-FLOWERING

 - Variables: 10
 - Inputs: 4
 - Regulations: 18
 - Publication: https://doi.org/10.1093/jxb/erab364
 - Source: https://doi.org/10.1093/jxb/erab364
 - Keywords: curated


### Source and scope

The paper provides a schematic regulatory network in Figure 7, but no executable Boolean model or published truth tables. `source.raw.pdf` is the article supplied with the issue and `source.raw.supplementary.pdf` is its supplementary PDF. The BNET was manually reconstructed from Figure 7 and the accompanying text, including the DLF1–ZCN8 complex described in the cited Dong et al. (2012) model.

The model contains 14 variables, including the `Flowering` output. Hyphens and periods in gene names were replaced by underscores for BNET compatibility (`ZmNF-YC2` becomes `ZmNF_YC2`, and `ZmRap2.7` becomes `ZmRap2_7`).

### Modifications and interpretation

- The large blue box in Figure 7 groups `ZmCML42`, `ZmPIF3`, `ZmNF-YB8`, and `ZmPRR9`. Each is represented as a separate variable, with `ZmNF_YC2` as its activator and each as an activator of `Flowering`; this expands the grouped drawing into individual Boolean variables.
- `DLF1` and `ZCN8` are treated as a complex required for one activation path to `ZMM4`. The dashed direct `ID1` path to `ZMM4` is represented as an alternative activation path. `ZmAP2` and `ZmRap2_7` are inhibitory inputs to `ZMM4`.
- Since the article does not specify Boolean logic, the update functions use the simple convention that activation paths are OR-ed and inhibition requires the inhibitor to be absent. Thus `ZMM4` is active when either the DLF1–ZCN8 complex or `ID1` is active and both inhibitors are absent. `Flowering` is active when `ZMM4` or any of the four grouped target genes is active.
- `ZmNF_YC2`, `VGT1`, `ID1`, and `DLF1` have no incoming regulations and are left as free inputs, following the dataset convention. No claim is made that these curator-assigned functions are the authors' original dynamical model.


### Model citation

```
@article{bbm-312,
  author  = {Su, Huihui and Chen, Zhihui and Dong, Yahui and Ku, Lixia and Abou-Elwafa, Salah Fatouh and Ren, Zhenzhen and Cao, Yingying and Dou, Dandan and Liu, Zhixue and Liu, Huafeng and Tian, Lei and Zhang, Dongling and Zeng, Haixia and Han, Shengbo and Zhu, Fangfang and Du, Chunguang and Chen, Yanhui},
  title   = {Identification of {ZmNF-YC2} and its regulatory network for maize flowering time},
  journal = {Journal of Experimental Botany},
  year    = {2021},
  volume  = {72},
  number  = {22},
  pages   = {7792--7807},
  doi     = {10.1093/jxb/erab364}
}

```

