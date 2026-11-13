# Inputs of the final one-slide summary

`snapshot_final.sh` copies these from `analyses/` and writes `STAMP.txt` and `MD5SUMS.txt`. `build_findings_final.js` reads only this folder.

| File | From | Version |
|---|---|---|
| `B1_covariate_ranking_wide.tsv` | `metadata_structure/tables/covariate_ranking_wide.tsv` | B1 v3 (unchanged since v1) |
| `B4_EXC_custom_headline.tsv`, `B4_EXC_fable_headline.tsv` | `metadata_sensitivity_clustering/tables/EXC_*/headline.tsv` | B4 v2: after review, 100 subsets per half |
| `B3_corr_full.tsv` | `metadata_sensitivity_composition/tables/corr_full.tsv` | B3 v2: six-class log-ratio; values are natural log, so the slide converts them to log2 |
| `B2_full_de_exc.tsv`, `B2_full_de_all.tsv` | `metadata_sensitivity_de/tables/full_de_<pool>.tsv` | B2 v2.1, final |
| `B5_claims_full_data.tsv` | `metadata_sensitivity_claims/tables/claims_full_data_v2.tsv` | B5 v3: registry rule, primary unchanged since v2 |
| `verdicts_B*.tsv` | `report/build/verdicts/B*.tsv` | the report's summary verdicts at the snapshot time |
| `review_notes.tsv` | `report/scripts/review_notes.tsv` | the reviewers' caveat marks (†) |
