[]{#tbl-comp-astro}

| Teams' clusters | Data | AD/control donors | Log-ratio GFAP-high : other (log2), p | Share (percentage points), p | Quasi-binomial (log2), p |
|----------|--------------------------|----------|--------------------|------------------|------------------|
| custom | sorted excluded (primary) | 27/23 | +3.01, p 0.005 | +29.3, p 0.003 | +1.67, p 0.048 |
| custom | GSE327289 included (B1's setting) | 30/26 | +2.27, p 0.026 | +23.4, p 0.016 | +1.60, p 0.043 |
| fable5.1 | sorted excluded (primary) | 27/23 | +1.04, p 0.005 | +15.0, p 0.004 | +0.65, p 0.017 |
| fable5.1 | GSE327289 included (B1's setting) | 35/29 | +0.90, p 0.002 | +13.4, p 0.002 | +0.66, p 0.006 |

: **Table 5.5.** Composition addendum: the share of a donor's astrocytes in the GFAP-high state, AD against control (B1's signal), excGSE263468.

::: {.tablenote}
Chosen after B1 saw the signal, in the same data: a confirmation, not an independent replication. Donor-level, study as covariate, donors with at least 20 astrocytes; clusters are B1's (custom cluster 8, fable5.1 cluster 11, against the team's other astrocytes). ClawBio keeps one astrocyte class and no team's ALL labels split astrocytes this way, so it is not testable there. Log-ratio and quasi-binomial estimates converted to log2 from B3's natural-log table. Source: B3 `astro_models.tsv`. Table file: `analyses/report/tables/tab5-5_comp-astro.tsv`.
:::
