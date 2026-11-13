::: {.landscape .smalltable}
[]{#tbl-de-headline}

| Pool | Flag (half 1; half 2) | AD/control donors per half (range over classes) | Verdict by cell type | (a) Half replicates the full data worse than random subsets | (b) Interaction beyond its permutation null |
|-----------|----------------------|------------------------|------------------------------|----------------------------------------------|----------------------------------------------|
| excGSE263468 | Sex (female; male) | female 15/7; male 17/9 | no detectable effect (all 4 classes) | Astrocyte (male: r 0.91, random 5th pct 0.88, P 0.010) | – |
| excGSE263468 | Chemistry (10x v3; other) | 10x v3 16/7; other 23/9 | not separable (all 4 classes) | – | – |
| excGSE263468 | Region (frontal; other) | frontal 16/7; other 23/9 | not separable (all 4 classes) | – | – |
| excGSE263468 | Sort (sorted; unsorted) | sorted 16/7; unsorted 23/9 | not separable (all 4 classes) | – | – |
| excGSE263468 | APOE4 (ε4 carrier; no ε4) | ε4 carrier 13/0; no ε4 11/9 | not assessable (all 4 classes) | – | – |
| excGSE263468 | Age (≥ median; < median) | ≥ median 0–14/0–6; < median 12–15/4–5 | no detectable effect (3 classes); not assessable (1 class) | – | – |
| excGSE263468 | PMI (≥ median; < median) | ≥ median 7/1; < median 5/3 | not assessable (all 4 classes) | – | – |
| excGSE263468 | Study left out: GSE243292 | without it 22–34/11–17 | no detectable effect (all 3 classes) | – | – |
| excGSE263468 | Study left out: GSE303823 | without it 22–34/11–17 | no detectable effect (all 3 classes) | – | – |
| excGSE263468 | Study left out: GSE284141 | without it 16–34/8–17 | no detectable effect (all 4 classes) | – | Astrocyte (1 genes; no permutation null) |
| excGSE263468 | Study left out: GSE327289 | without it 16–34/8–17 | matters for Microglia (+PVM); no detectable effect (2 classes) | Microglia (+PVM) (r 0.84, random 5th pct 0.78, P 0.030) | Microglia (+PVM) (2 genes; no permutation null) |
| excGSE263468 | Study left out: GSE138852 | without it 34/17 | no detectable effect (all 2 classes) | – | – |
| ALL | Sex (female; male) | female 15/7; male 17/9 | no detectable effect (all 5 classes) | – | – |
| ALL | Chemistry (10x v3; other) † | 10x v3 12–16/7–9; other 20–23/9–14 | no detectable effect (3 classes); not separable (2 classes) | – | – |
| ALL | Region (frontal; other) † | frontal 12–16/7–9; other 20–23/9–14 | no detectable effect (3 classes); not separable (2 classes) | – | Glutamatergic (π1 0.05, permutation 95th pct 0.33, P 0.030) |
| ALL | Sort (sorted; unsorted) † | sorted 12–16/7–9; unsorted 20–23/9–14 | no detectable effect (3 classes); not separable (2 classes) | Astrocyte (unsorted: r 0.91, random 5th pct 0.88, P 0.010) | – |
| ALL | APOE4 (ε4 carrier; no ε4) | ε4 carrier 13–17/0–3; no ε4 11–18/9–22 | no detectable effect (3 classes); not assessable (2 classes) | – | – |
| ALL | Age (≥ median; < median) | ≥ median 14/6; < median 15/5 | matters for Microglia (+PVM); no detectable effect (4 classes) | Microglia (+PVM) (≥ median: r 0.83, random 5th pct 0.74, P 0.010) | Microglia (+PVM) (14 genes, permutation 95th pct 14, P 0.020) |
| ALL | PMI (≥ median; < median) | ≥ median 7–15/1–12; < median 5–15/3–9 | no detectable effect (3 classes); not assessable (2 classes) | – | – |
| ALL | Study left out: GSE263468 | without it 28–40/14–20 | no detectable effect (all 3 classes) | – | – |
| ALL | Study left out: GSE243292 | without it 28–40/14–20 | no detectable effect (all 3 classes) | – | – |
| ALL | Study left out: GSE303823 | without it 28–40/14–20 | no detectable effect (all 3 classes) | – | – |
| ALL | Study left out: GSE284141 | without it 16–40/8–20 | no detectable effect (all 4 classes) | – | – |
| ALL | Study left out: GSE327289 | without it 0–40/0–20 | no detectable effect (3 classes); not assessable (1 class) | – | – |
| ALL | Study left out: GSE138852 | without it 40/20 | no detectable effect (all 2 classes) | – | – |

: **Table 6.1.** Differential expression: verdict for each flag and pool, over the cell types, with the cell types meeting either criterion of the rule.

::: {.tablenote}
Verdict rule (B2, written down before any sensitivity result was seen): a flag matters for a cell type only if (a) the correlation r of a half's log fold changes with the full data's, over the full data's reference genes, is below that of random donor subsets of the same numbers of AD and control donors (one-sided P < 0.025 for either half; for a study left out, P < 0.05), and (b) the flag-by-condition interaction, fitted within studies in one model of all donors, has more genes at FDR < 0.05 (at least one) or a larger π1 over the reference genes than 95% of 100 permutations of the flag within study and condition (a study against the rest: at least one gene at FDR < 0.05, no permutation null). Not assessable: a half has fewer than 3 AD or 3 control donors. Not separable: the interaction cannot be estimated within any study holding both conditions. †: library flags of the ALL pool, where a half's unit is a donor's libraries at that level, so criterion (a) uses the flag permuted within donor (depth-matched) instead of random donor subsets (amended before the full runs). Each entry under (a) and (b) is a cell type meeting that criterion, whatever the verdict: one criterion alone leaves the verdict at 'no detectable effect'. P values are from 100 draws (resolution about 0.01); no correction across the verdicts. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Custom team's labels. The table file holds every class and flag. Table file: `analyses/report/tables/tab6-1_de-headline.tsv`.
:::
:::
