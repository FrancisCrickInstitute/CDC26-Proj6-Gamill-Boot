[]{#tbl-analyses}

| Analysis | Question | Folder | Report section | Status | Brought in | report.md checksum | methods.md checksum |
|--------|--------------------------------------------------|------------------------------|------|------------|----------|------------|------------|
| B1-flags | The metadata inventory and the per-donor flags (B1, step 1). | analyses/metadata_structure/ | 1 | in this report | 2026-11-13 | 867cf172a765 | 0cba75d4e950 |
| B1 | Which metadata structures each team's embedding and clustering, and which clusters one metadata value defines? | analyses/metadata_structure/ | 3 | in this report | 2026-11-13 | 867cf172a765 | 0cba75d4e950 |
| B4 | Do the cell populations (embedding and clustering) hold in each half of each flag? | analyses/metadata_sensitivity_clustering/ | 4 | in this report, interim | 2026-11-13 | 00cbd9bf2c30 | 8de7f6d5cc1f |
| B3 | Does cell-type composition, AD against control, hold in each half of each flag? | analyses/metadata_sensitivity_composition/ | 5 | in this report | 2026-11-13 | 27029c3e0674 | 9c7224240f05 |
| B2 | Does cell-type differential expression, AD against control, hold in each half of each flag? | analyses/metadata_sensitivity_de/ | 6 | in this report, interim | 2026-11-13 | e04cd6076dd4 | 37e5e9ec8d00 |
| B5 | Do the 59 published claims hold in each half of each flag? | analyses/metadata_sensitivity_claims/ | 7 | in this report | 2026-11-13 | d43ec1a09091 | 6f4f1e9f246b |

: **Table 2.1.** The analyses behind this report and their status at this build.

::: {.tablenote}
An analysis is brought in only when its author has handed back its report, methods and tables; partial outputs are never used. Checksums (SHA-256, first 12 characters) identify the version of each analysis's own report and methods read for this build. Table file: `analyses/report/tables/tab2-1_analyses.tsv`.
:::
