::: {.landscape}
[]{#tbl-structure-ranking}

| # | Covariate | Varies at | custom, excGSE263468 | fable5.1, excGSE263468 | ClawBio, excGSE263468 | custom, ALL | fable5.1, ALL | Null (999 restricted permutations) |
|---|----------------------|----------------|-------------|-------------|-------------|-------------|-------------|----------------------------------------|
| 1 | Library | library | 23.4 | 4.0 | 18.7 | 19.0 | 7.4 | none: unit of replication |
| 2 | Donor | donor | 23.4 | 4.0 | 18.6 | 15.8 | 6.8 | none: unit of replication |
| 3 | Genes per nucleus (log) | cell | 7.7 | 9.1 | 8.3 | 13.0 | 7.5 | none: per nucleus |
| 4 | Counts per nucleus (log) | cell | 7.8 | 8.7 | 9.0 | 12.6 | 7.2 | none: per nucleus |
| 5 | Batch within study | library | 4.3 (p 1.00) | 1.4 (p 0.001) | 8.7 (p 0.32) | 3.2 (p 0.002) | 3.8 (p 0.001) | libraries within study |
| 6 | Region (detailed) | study (exc); library (ALL) | 4.0 | 1.2 | 7.3 | 3.6 (p 0.001) | 3.2 (p 0.001) | libraries within donor (ALL); excGSE263468: not separable from study |
| 7 | Study | study | 4.1 | 1.3 | 8.3 | 2.4 | 3.1 | none: top of the design |
| 8 | Mitochondrial % | cell | 4.9 | 1.5 | – | 3.0 | 1.3 | none: per nucleus |
| 9 | Condition (4 levels) | donor | **6.9 (p 0.001 → 0.001)** | 0.8 (p 0.20 → 0.27) | 2.0 (p 0.037 → 0.14) | **1.6 (p 0.001 → 0.006)** | 1.1 (p 0.003 → 0.38) | donors within study |
| 10 | Chemistry | study (exc); library (ALL) | 1.1 | 0.6 | 3.7 | **1.2 (p 0.001 → 0.001)** | **1.1 (p 0.001 → 0.001)** | libraries within donor (ALL); excGSE263468: not separable from study |
| 11 | Age (numeric) | donor | 1.2 (p 0.32 → 0.14) | 0.2 (p 0.21 → 0.20) | 4.3 (p 0.43 → 0.090) | 0.8 (p 0.21 → 0.035) † | 0.5 (p 0.32 → 0.39) | donors within study |
| 12 | G2/M score | cell | 4.4 | 0.4 | – | 0.4 | 0.3 | none: per nucleus |
| 13 | Age (median split) | donor | 0.7 (p 0.20 → 0.15) | 0.2 (p 0.11 → 0.27) | 4.4 (p 0.13 → 0.20) | 0.7 (p 0.080 → 0.087) | 0.3 (p 0.68 → 0.25) | donors within study |
| 14 | S score | cell | 3.3 | 0.2 | – | 0.7 | 0.2 | none: per nucleus |
| 15 | Region (frontal/other) | study (exc); library (ALL) | 0.3 | 0.2 | 2.7 | **1.5 (p 0.001 → 0.001)** | **0.8 (p 0.001 → 0.001)** | libraries within donor (ALL); excGSE263468: not separable from study |
| 16 | Doublet score | cell | 1.4 | 0.7 | 1.1 | 1.5 | 0.8 | none: per nucleus |
| 17 | PMI (median split) | donor | 2.7 (p 0.014 → 0.14) | 0.1 (p 0.053 → 0.12) | 1.7 (p 0.026 → 0.10) | 0.4 (p 0.009 → 0.025) † | 0.1 (p 0.031 → 0.015) † | donors within study |
| 18 | Sort | study (exc); library (ALL) | 0.3 | 0.2 | 2.3 | 1.1 (p 1.00 → 1.00) | 1.1 (p 0.95 → 0.16) | libraries within donor (ALL); excGSE263468: not separable from study |
| 19 | PMI (numeric) | donor | 2.1 (p 0.11 → 0.12) | 0.1 (p 0.34 → 0.13) | 1.3 (p 0.11 → 0.13) | 0.5 (p 0.078 → 0.14) | 0.3 (p 0.20 → 0.11) | donors within study |
| 20 | APOE ε4 | donor | 1.8 (p 0.11 → 0.13) | 0.1 (p 0.39 → 0.29) | 1.7 (p 0.14 → 0.24) | 0.5 (p 0.27 → 0.48) | 0.2 (p 0.79 → 0.82) | donors within study |
| 21 | AD vs control | donor | 1.3 (p 0.030 → 0.058) | 0.1 (p 0.10 → 0.21) | 1.1 (p 0.058 → 0.10) | **1.0 (p 0.004 → 0.007)** | 0.1 (p 0.40 → 0.68) | donors within study |
| 22 | Sex | donor | 0.7 (p 0.40 → 0.42) | 0.2 (p 0.78 → 0.81) | 1.5 (p 0.27 → 0.33) | 0.4 (p 0.18 → 0.11) | 0.1 (p 0.65 → 0.84) | donors within study |

: **Table 3.1.** Covariates ranked by the share of within-class embedding variance they explain (%), with the p-values of the restricted permutation tests where one exists.

::: {.tablenote}
Columns: the five pooled objects (team, pool). Statistic: cell-type-adjusted principal component regression (scIB definition) on each team's graph representation, as % of the embedding's within-class variance; point estimates, cell-weighted. p: one-sided restricted permutation test of the variance the covariate explains inside study (donor-level covariates; within-study batch: libraries within study) or inside donor (chemistry, region and sort in ALL: libraries within donor); 999 permutations, so p = 0.001 is the smallest possible. 'p a → b': a under B1's version-1 null (superseded), b with the design held fixed (strata study × batch × chemistry × region × sort, donors permuted within study × batch; chemistry, region and sort each with the other two held fixed), from B1's `design_null_r2.tsv` (the independent review's rerun, adopted by B1 in its version 2); bold: b ≤ 0.05 and BH q < 0.05 within object; †: b ≤ 0.05 but q ≥ 0.05. The review ran ClawBio with 199 permutations (smallest p 0.005). Rank: B1's, by the mean over objects; the independent review notes that it mostly orders nested quantities (library ⊇ donor ⊇ study), not strength. B1's and the design-fixed BH q within object, the observed and null values, and the mixing test are in the table file. A covariate constant within every study of a pool has no valid null and is not separable from study. Table file: `analyses/report/tables/tab3-1_structure-ranking.tsv`.
:::
:::
