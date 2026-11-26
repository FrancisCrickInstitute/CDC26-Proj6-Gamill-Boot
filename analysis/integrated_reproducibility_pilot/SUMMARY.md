# Integrated reproducibility development pilot

Input: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad`.

Selected **65,621 of 401,767 nuclei**, giving **1,090 donor/pool–region–cell-type profiles** and **35,707 genes**.

Selection uses seed 20261113 and at most 100 QC-passing nuclei per study, donor/pool, region and curated cell type. All genes are retained before expression filtering. Raw counts come from layers/counts; duplicate gene symbols are summed.

Completed 73 models; 91 untestable models. Unadjusted and adjusted fits are separate models, not independent claim tests.

| Study | Complete | Untestable |
|---|---:|---:|
| GSE138852 | 4 | 18 |
| GSE243292 | 13 | 25 |
| GSE284141 | 32 | 10 |
| GSE287652 | 7 | 15 |
| GSE303823 | 6 | 16 |
| GSE327289 | 11 | 7 |

## Interpretation

This run develops study-specific donor-level disease contrasts using the integrated object’s curated labels. It does not reproduce exact paper methods or establish independent replication. Grubman replicate units are deposited two-donor pools.

AD, EOAD, DSAD, preclinical AD pathology and pathological ageing remain separate. Models require at least 20 selected nuclei per replicate, six replicate units total, two per condition, and three residual degrees of freedom. Age/sex adjustment uses reported sex only and saves an unadjusted estimate on the same complete-case replicates.

The output contains 21 exploratory study-pair comparisons. Each records its two regions. Different regions, diagnostic definitions, unresolved cohort overlap and downsampling limit interpretation. No pooled meta-analysis or binary replication verdict is produced.

CD163 and KCNIP4 are broad-cell disease-context estimates here. Microglia/PVM is a mixed label and does not identify ARM. Ex5 and the original KCNIP4 pathology contrast are not established; GSE263468 is excluded by design. Exact subtype claims require reviewed mappings.

A gene absent from a study or removed by expression filtering is untested, not a failed replication. Evidence of low power in this pilot must not be treated as absence of an effect.

Files: status.csv (all model outcomes), inclusions.csv (replicate membership), de/*.csv.gz (full gene results and confidence intervals), anchor_context.csv, pairwise_concordance.csv, sessionInfo.txt and completion receipts.
