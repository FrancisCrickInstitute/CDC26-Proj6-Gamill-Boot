# Inputs of the key-findings slide

Copied at about 15:00 UTC on 13 Nov 2026, because B3 and B5 were applying their statistical reviews and moving their first-version tables under `superseded/`. The slide shows these first versions.

| File | Copied from (under `analyses/`) | md5 |
|---|---|---|
| `B1_covariate_ranking_wide.tsv` | `metadata_structure/tables/covariate_ranking_wide.tsv` | `0e38f03ecba173b0217fb1895f9fa60d` |
| `B3v1_limma_results.tsv` | `metadata_sensitivity_composition/superseded/tables/limma_results.tsv` (B3's first version, the one reviewed) | `449ffb8500916ef3281d568bfbc9fcf2` |
| `B5v1_claims_full_data.tsv` | `metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/tables/claims_full_data.tsv` (B5's first version, the one reviewed) | `c64cedae608bf697958b71e293e6d66b` |

The numbers in the slide's text were checked against these tables and these sources:

- B1's `clusters_defined_by_metadata.tsv` (48 clusters).
- B1's `cluster_donor_level_tests_all.tsv` (the GFAP-high astrocyte differences).
- B3's first-version `report.md`, section 3 (log2 effects and q values).
- The two reviews, `review/B3_composition_review.md` and `review/B5_claims_review.md`.

The B3 estimates in `limma_results.tsv` are natural-log changes in the centred log-ratio; the slide divides them by ln 2 to give log2, as B3's report does.
