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

## Version 2 of the slide (`trackB_key_findings_2026-11-13_v2`, about 15:40 UTC)

Built from the corrected analyses. The first version's files above are kept so that `trackB_key_findings_2026-11-13` can be traced.

| File | Copied from (under `analyses/`) | md5 |
|---|---|---|
| `B3v2_corr_full.tsv` | `metadata_sensitivity_composition/tables/corr_full.tsv` (B3 version 2: log-ratio over the six classes present in every unit) | `45c38593913ad8a1e2edc77f4c77b1c4` |
| `B5v2_claims_full_data.tsv` | `metadata_sensitivity_claims/tables/claims_full_data_v2.tsv` (B5 version 2; registry rule in `verdict_registry`) | `139cdc40ba455ec661ddfb4f28fcf4ba` |

Text also checked against these sources:

- B3 version 2's `report.md` ("In short", power and Hartung–Knapp results).
- B5 version 2's `counts_side_by_side_v2.tsv`.
- The B1 review, `review/B1_structure_review.md`, for the astrocyte caveats, GSE327289's batch and the chance rate of defined clusters.
