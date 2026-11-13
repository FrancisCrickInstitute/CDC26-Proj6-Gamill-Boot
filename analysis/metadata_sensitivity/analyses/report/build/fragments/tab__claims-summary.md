::: {.landscape}
[]{#tbl-claims-summary}

| Study (paper) | Claims | Untestable | Tested | Reproduced, corrected | Reproduced, uncorrected only | Direction only | Not reproduced | Contradicted | Tested claims with an assessable half | Reproduced claims with an assessable half | Flags splitting the study |
|--------------------------|------|--------|------|---------|---------|--------|--------|--------|----------|----------|----------------------|
| GSE303823 (Chia 2025) | 6 | 0 | 6 | 0 | 5 | 1 | 0 | 0 | 0 | 0 | Sex |
| GSE287652 (Rodriguez-Rodriguez 2025) | 11 | 0 | 11 | 3 | 1 | 7 | 0 | 0 | 0 | 0 | Sex |
| GSE327289 (Estrella 2026) | 14 | 0 | 14 | 0 | 0 | 14 | 0 | 0 | 14 | 0 | Age, APOE4, Sex |
| GSE284141 (Farrell 2025) | 5 | 2 | 3 | 0 | 0 | 3 | 0 | 0 | 3 | 0 | PMI, Sex |
| GSE138852 (Grubman 2019) | 12 | 5 | 7 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | none |
| GSE243292 (Nguyen 2020) | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | none |
| All six studies | 59 | 18 | 41 | 3 | 6 | 32 | 0 | 0 | 17 | 0 |  |

: **Table 7.1.** Claims: summary per study.

::: {.tablenote}
Reproduced: claimed direction, p below the claim's threshold and |log2FC| above its minimum (team skill `ad-sc-claim-reproducer`). 'Corrected': the claim's p is BH-adjusted, or its BH FDR also passes; 'uncorrected only': the registry's criterion for that claim is a nominal p and the BH FDR does not pass. Direction only: claimed direction, threshold not met. A half is assessable with at least 3 donors of each compared group. Counts include the three Farrell 2025 claims tested in adapted form (authors' clusters named by our Azimuth labels). Table file: `analyses/report/tables/tab7-1_claims-summary.tsv`.
:::
:::
