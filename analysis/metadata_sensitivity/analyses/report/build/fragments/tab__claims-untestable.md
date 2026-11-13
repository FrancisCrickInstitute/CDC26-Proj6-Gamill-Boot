[]{#tbl-claims-untestable}

| Reason | Claims | Which | Detail (B5) |
|--------------------------|------|----------------------------------------|----------------------------------------------------------------------|
| too few donors with enough nuclei in a group or reference state | 14 | nguyen2020 C01, nguyen2020 C02, nguyen2020 C03, nguyen2020 C04, nguyen2020 C05, nguyen2020 C06, nguyen2020 C07, nguyen2020 C08, nguyen2020 C09, nguyen2020 C10, nguyen2020 C11, grubman2019 C01, grubman2019 C02, grubman2019 C03 | fewer than 3 donors with >= 10 cells in a group (case 2, control paired) / fewer than 3 donors with >= 10 cells in a group (case 1, control paired) / fewer than 3 donors with >= 10 cells in a group (case 1, control 3) |
| no deposited labels, and no author cluster could be named | 2 | farrell2025 C01, farrell2025 C02 | the authors deposited no cell-type labels; their clusters were named by the majority Azimuth class with a 70% floor fixed in advance, and no cluster reached it for this class (endothelial cluster 7: 61%; pericyte cluster 24: 62%) |
| subcluster present in essentially one condition | 1 | grubman2019 C11 | a2 is the authors' AD-specific astrocyte subcluster: 213 of its 219 nuclei come from one AD library (AD3_AD4) and 3 from controls, so AD vs control within a2 cannot be formed. The paper's C3 result is a2 against other astrocytes; that is a different comparison and is not substituted. |
| subpopulation not mapped in the registry | 1 | grubman2019 C12 | registry leaves the OPC subpopulation unmapped (UNMAPPED); the paper's APOE result is subcluster O1 against the rest of the OPCs, not AD vs control. Not substituted. |

: **Table 7.2.** Claims: the untestable claims and why.

::: {.tablenote}
Reasons as B5 recorded them for each claim (`claims_full_data.tsv`, `claim_mapping.tsv`). A donor enters a comparison with at least 10 nuclei in the group; a comparison needs at least 3 donors per group. Subtypes were never inferred from the claimed marker genes. Table file: `analyses/report/tables/tab7-2_claims-untestable.tsv`.
:::
