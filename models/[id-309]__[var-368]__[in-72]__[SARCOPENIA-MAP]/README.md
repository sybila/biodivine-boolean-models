# \[309\] SARCOPENIA-MAP

 - Variables: 368
 - Inputs: 72
 - Regulations: 888
 - Publication: https://doi.org/10.3389/fnut.2022.989453
 - Source: https://github.com/sbi-rostock/AIR/tree/master/SarcopeniaMap
 - Keywords: curated, repaired, multi-valued


### Source

The model was retrieved from the authors' [AIR repository](https://github.com/sbi-rostock/AIR/tree/master/SarcopeniaMap) (commit `df090efcf87355d01a50120b0740a0590fa783f2`). The unmodified `boolean.json`, `Elements.json`, and `Interactions.json` files are included here as `source.boolean.json`, `source.elements.json`, and `source.interactions.json`. The paper's data-availability statement points to this directory. The published article is Hoch et al., *Frontiers in Nutrition* 9 (2022), 989453, DOI `10.3389/fnut.2022.989453` (the preprint DOI is `10.1101/2022.03.23.485443`).

### Conversion

`convert.py` converts the 369 rules in `boolean.json` to `source.bnet`. `DO` clauses are disjunctions of conjunctions, while `NOT` clauses switch a variable off. The conversion preserves the simulator's priority order (`dNOT`, `dDO`, `NOT`, `DO`, then the fallback state), including the separate disease rules for cirrhosis (`s363`) and intestinal dysfunction (`s244`). Names are derived from `Elements.json`, with compartment information retained to make duplicate molecule names distinct. The initial-state inference in `fetchdata.js` is reproduced; 55 elements have an initially active fallback when no rule fires. Rule-less elements are represented as canonical free inputs. AEON valid-graph inference is applied during conversion to remove regulations that become non-effective through Boolean simplification.

The following 60 elements have no incoming or outgoing Boolean rule and are omitted because the dataset integrity check rejects unused variables: `s59`, `s65`, `s83`, `s88`, `s112`, `s113`, `s157`, `s160`, `s161`, `s164`, `s169`, `s191`, `s201`, `s206`, `s211`, `s216`, `s219`, `s222`, `s225`, `s230`, `s237`, `s242`, `s248`, `s249`, `s250`, `s251`, `s252`, `s262`, `s265`, `s269`, `s276`, `s342`, `s343`, `s361`, `s366`, `s367`, `s368`, `s369`, `s370`, `s371`, `s372`, `s373`, `s374`, `s375`, `s376`, `s394`, `s398`, `s413`, `s443`, `s445`, `s450`, `s457`, `s475`, `s495`, `s496`, `s497`, `s498`, `s499`, `s500`, and `s501`. Their names remain available in `source.elements.json`.

Constant folding also makes `LEP` (`s60`) a free input and removes `probiotics` (`s224`), whose only outgoing rule is redundant under the published fallback logic. Thus the BNET contains 440 variables in total: 368 non-input variables with update functions and 72 inputs. The 369 source rules include the constant `LEP` rule, which is normalized to an input.

### Modifications and limitations

The JavaScript simulator gives `TAG (liver)` (`s291`), `Glycogen (liver)` (`s310`), and `Glycogen (muscle)` (`s418`) integer storage levels from 0 to 9. BNET cannot directly represent those counters. These three nodes are therefore Boolean memory nodes: a positive rule switches them on, a negative rule switches them off, and no matching rule retains their previous Boolean state. This is an abstraction of the original multi-valued storage dynamics, not an exact simulation of storage levels. The UI-only locking and perturbation controls are not encoded; the disease and other input nodes can be used for perturbations instead.


### Model citation

```
@article{bbm-309,
  title={In silico investigation of molecular networks linking gastrointestinal diseases, malnutrition, and sarcopenia},
  author={Hoch, Matti and Ehlers, Luise and Bannert, Karen and Stanke, Christina and Brauer, David and Caton, Vanessa and Lamprecht, Georg and Wolkenhauer, Olaf and Jaster, Robert and Wolfien, Markus},
  journal={Frontiers in Nutrition},
  volume={9},
  pages={989453},
  year={2022},
  publisher={Frontiers Media SA},
  doi={10.3389/fnut.2022.989453}
}

```

