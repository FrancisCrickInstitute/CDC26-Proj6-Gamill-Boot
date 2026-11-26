# AD claim flow

The plot has basic stage labels, categories and claim counts. It has no overall title, subtitle or surrounding notes. Ribbon width counts claims, not cells.

There are 42 claims: Chia 2, Grubman 10, Estrella 14, Farrell 5 and Rodriguez 11. The four stages show the original paper claim, original-data within-study DE, retained-cell within-study DE, and the final integrated-data analysis.

Every stage now uses the same decision rule: expected direction and nominal P < 0.05. FDR remains in the tables but does not gate support. Matching direction without nominal significance is direction-only. Opposite effects are shown separately. Not-testable means missing or filtered genes or insufficient sample support, not failure to pass FDR.

Estrella's original and retained stages use valid donor-level DE adaptations. They no longer use the non-identifiable fixed-donor MAST specification as a gate. The exact-method audit remains available separately. Chia and Grubman retain their previously run within-paper estimators, rescored by nominal P; the methods are not identical across papers.

The final stage uses the completed study-region-adjusted joint analysis for the original 26 claims. It includes eligible AD, EOAD, DSAD and preclinical AD pathology cells. For the 16 new claims, the exact disease contrast and author subtype have support in one study only. Their retained and final estimates coincide; these are not independent replications. Fourteen Estrella capillary claims also have single-study coverage. See `joint_n_studies` and `joint_studies` in `claim_transitions.csv`.

All eligible cells means cells matching a claim's population and donor-support rules. Cells are not treated as independent donors in the donor-level models. The expanded panel does not add data outside `TIER1+TIER2_excGSE263468`.

`claim_transitions.csv` gives effects, nominal P, FDR, assignments and methods. `stage_counts.json` gives counts. `PROVENANCE.json` hashes the plot inputs. Rebuild with `python analysis/ad_consistency/final_sankey.py`. New paper scripts and sample definitions are in `../../added_claims/README.md`.
