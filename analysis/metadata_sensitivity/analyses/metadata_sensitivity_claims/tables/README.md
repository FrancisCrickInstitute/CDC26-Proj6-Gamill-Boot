# B5 tables (current version: v2, 2026-11-13 ~14:00 UTC, after the independent review)

Unversioned names hold the **current** version (identical to the `_v2` file of the same name). v1 (13:23 UTC) is in
`../superseded/v1_2026-11-13T1323/tables/`. On NEMO the same assembled files are in `tables/local_copies/`; the raw
step-04 outputs are in `tables/` there (tags `v2primary`, `v2sens_*`; files tagged `primary`, `explore_min3`, `test`
are v1 or the smoke test and are superseded).

| File | One row per | Content |
|---|---|---|
| `claim_mapping.tsv` | claim (59) | cells, comparison, unit of analysis, threshold, status (testable / adapted), reason |
| `donors.tsv` | donor of the six studies | claim diagnosis and the flags (from B1's `donor_flags.tsv`, 13:19 version) |
| `sample_exclusions.tsv`, `sample_exclusions_estrella_one_batch.tsv` | sample | none for the primary; the 5 control "...MG" libraries for sensitivity S4 |
| `claims_full_data.tsv` | claim | primary (registry rule) estimate and verdict, `tier` (nominal-P tier), and the claim-level rule (`p_one_sided`, `q_claimset`, `verdict_claimlevel`) |
| `claims_by_scenario_v2.tsv` | claim x analysis | primary and sensitivities S2-S5, verdicts under both rules |
| `counts_side_by_side_v2.tsv`, `counts_by_paper_scenario_v2.tsv` | analysis (x paper) | reproduced counts under both rules, with denominators |
| `claims_by_half.tsv` | claim x flag half | donors, assessable, half estimate and verdict (registry rule), matched-random shares, `random_p_lower` / `random_p_upper`, interaction with `interaction_assessable` and `mde80_log2` |
| `claims_interactions.tsv` | claim x flag | interaction estimate, p, assessable (every flag x group cell >= 3 donors), BH over assessable tests, approximate SE and 80%-power minimum detectable difference |
| `claim_flag_categories.tsv` | claim x flag | methods section-6 category under the registry rule; rule-free evidence columns |
| `summary_by_study.tsv`, `summary_by_flag.tsv` | study / flag | the summaries in `report.md` |
| `claims_by_half_S4_estrella_one_batch_v2.tsv`, `claims_interactions_S4_estrella_one_batch_v2.tsv` | | S4 halves and interactions |
| `claims_by_half_S5_floor2_v2.tsv`, `claims_interactions_S5_floor2_v2.tsv` | | S5 halves and interactions |
| `nemo_v2/` | | raw v2 outputs of steps 04 and 07 copied from NEMO, including every random draw |

On NEMO, `tables/local_copies/claim_mapping_exploratory.tsv` and `tables/local_copies/report_fragments.md` are v1
leftovers (the share's no-rm rule keeps them); they are superseded and also archived in `superseded/v1_2026-11-13T1323/`.
