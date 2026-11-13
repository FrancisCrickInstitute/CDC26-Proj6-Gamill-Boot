[]{#tbl-claims-scenarios}

| Analysis | Tested of registered | Reproduced, registry rule | … of which uncorrected tier only | Reproduced, claim-level rule (review) | Direction only (registry) | Against the claim (registry) |
|--------------------------|----------|----------|----------|------------|----------|----------|
| Primary (v2) | 45 of 59 | 10 | 6 | 40 | 33 | 2 |
| S2 Chia with sex | 45 of 59 | 9 | 5 | 38 | 34 | 2 |
| S3 Rodriguez-Rodriguez with DESeq2 | 45 of 59 | 17 | 6 | 40 | 26 | 2 |
| S4 Estrella one batch | 45 of 59 | 10 | 6 | 33 | 33 | 2 |
| S2+S3+S4 together | 45 of 59 | 16 | 5 | 32 | 27 | 2 |
| S5 2-nucleus floor | 59 of 59 | 13 | 6 | 46 | 43 | 3 |
| S6a Chia, striatal fraction as covariate | 45 of 59 | 8 | 4 | 39 | 35 | 2 |
| S6b Chia, DLB/PDD donors < 20% striatal | 43 of 59 | 9 | 5 | 38 | 32 | 2 |

: **Table 7.2.** Claims: how many reproduce depends on the rule and the analysis (B5 version 2).

::: {.tablenote}
Registry rule (primary): claimed direction, the claim's own p below its threshold (BH-adjusted, or nominal where the registry says so) and |log2FC| above its minimum. Claim-level rule (the reviewer's): the claim gene's one-sided p, BH-corrected across the tested claims. Every sensitivity analysis (S2 to S5) was chosen after the primary results were seen: S2 adds sex as a covariate for Chia; S3 uses DESeq2 for Rodriguez-Rodriguez, as the paper did; S4 keeps one library per Estrella donor (removing the controls' second, other-batch library); S5 lowers the nucleus floor to 2, which makes every claim testable; S6a adds each donor's striatal fraction as a covariate for the Chia DLB/PDD claims, S6b keeps only DLB/PDD donors with less than 20% striatal tissue. With Holm instead of BH in the claim-level rule, B5's report gives 21 of 45 for the primary analysis (stated in its report, not in its tables). Table file: `analyses/report/tables/tab7-2_claims-scenarios.tsv`.
:::
