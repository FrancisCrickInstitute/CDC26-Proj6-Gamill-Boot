# Integrated reproducibility full-data run

Input: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad`.

Selected **384,354 of 401,767 nuclei**, giving **1,090 donor/pool–region–cell-type profiles** and **35,707 genes**.

Selection includes every QC-passing nucleus; there is no downsampling. All genes are retained before expression filtering. Raw counts come from layers/counts; duplicate gene symbols are summed.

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

This run estimates study-specific donor-level disease contrasts using the integrated object’s curated labels. It does not reproduce exact paper methods or establish independent replication. Grubman replicate units are deposited two-donor pools.

AD, EOAD, DSAD, preclinical AD pathology and pathological ageing remain separate. Models require at least 20 selected nuclei per replicate, six replicate units total, two per condition, and three residual degrees of freedom. Age/sex adjustment uses reported sex only and saves an unadjusted estimate on the same complete-case replicates.

The output contains 21 exploratory study-pair comparisons. Each records its two regions. Different regions, diagnostic definitions, unresolved cohort overlap limit interpretation. No pooled meta-analysis or binary replication verdict is produced.

CD163 and KCNIP4 are broad-cell disease-context estimates here. Microglia/PVM is a mixed label and does not identify ARM. Ex5 and the original KCNIP4 pathology contrast are not established; GSE263468 is excluded by design. Exact subtype claims require reviewed mappings.

A gene absent from a study or removed by expression filtering is untested, not a failed replication. Evidence of low power in these contrasts must not be treated as absence of an effect.

Files: status.csv (all model outcomes), inclusions.csv (replicate membership), de/*.csv.gz (full gene results and confidence intervals), anchor_context.csv, pairwise_concordance.csv, sessionInfo.txt and completion receipts.

## Pilot comparison

The same 73 models completed in both runs: 52 unadjusted models and 21 age/sex-adjusted models. No model became newly testable or untestable. Across the 73 models, median Spearman correlation of gene effect estimates was 0.840 (minimum 0.616). Median agreement in effect direction was 82.5%. These comparisons use genes tested in both versions of each model. The pilot is a subset of the full data, so this measures sampling sensitivity, not independent replication.

The 91 untestable models comprise 58 with missing or constant age/reported sex, 32 with inadequate replicate support, and one with an unsupported statistical design. These are model outcomes, not biological claim verdicts.

![Sampling sensitivity and exploratory study agreement](comparison.png)

Tables: [effect stability](downloads/pilot_comparison/effect_stability.csv), [study-pair agreement](downloads/analysis/pairwise_concordance.csv), and [all model outcomes](downloads/analysis/status.csv).

Across the 21 full-data AD-versus-control study-pair comparisons, the median gene-effect Spearman correlation was 0.194 (range −0.049 to 0.456). Every pair spans different recorded brain regions. This is limited exploratory agreement and cannot isolate biological irreproducibility from region, cohort, annotation or measurement differences.
