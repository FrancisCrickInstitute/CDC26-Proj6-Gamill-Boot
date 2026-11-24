# Genome-wide meta-analysis versus the joint model

The NEMO run completed, all 42 downloaded output files passed SHA-256 verification, and the genome-wide pooling is complete. The input receipt matches the preceding all-cell-type joint analysis. The study fits use the same canonical Fable retained-cell raw counts and donor/pool aggregation. Cases combine AD, EOAD, DSAD and preclinical AD neuropathology; controls are counted once within each study.

## Result

**Random-effects meta-analysis produced no FDR < 0.05 hits across 96,434 gene–cell-type tests in nine cell types.** The joint analysis produced 4,849 hits across 95,436 tests in ten cell types, representing 3,675 distinct genes.

Among the **71,327 gene–cell-type pairs tested by both methods**, the counts are **0 meta-analysis hits and 4,517 joint-model hits**. These counts retain each method's original within-cell-type, genome-wide BH correction; FDR was not recalculated on the shared subset.

| Cell type | Meta tests | Meta hits | Joint hits, full set | Joint hits, shared set |
|---|---:|---:|---:|---:|
| Astrocytes | 13,797 | 0 | 816 | 805 |
| Endothelial cells | 6,737 | 0 | 655 | 460 |
| Excitatory neurons | 20,887 | 0 | 1,570 | 1,515 |
| Fibroblasts | 1,109 | 0 | 0 | 0 |
| Inhibitory neurons | 16,367 | 0 | 566 | 561 |
| Microglia/PVM | 8,215 | 0 | 504 | 456 |
| Mural cells | 3,011 | 0 | 17 | 7 |
| OPCs | 10,604 | 0 | 124 | 121 |
| Oligodendrocytes | 15,707 | 0 | 597 | 592 |
| T/NK cells | Not estimable | — | 0 | — |

T/NK cells have only one independently eligible study fit and cannot enter random-effects meta-analysis. Ependymal cells and unresolved neurons remain unsupported. There were 38 completed study–cell-type fits and 34 explicitly untestable slots across the 12 source labels and six studies.

## Interpretation

The joint findings remain pooled associations. They are not genome-wide FDR-supported random-effects meta-analysis discoveries. A leave-one-study-out joint result is also not independent replication.

The zero count does not establish absence of biology. Meta-analysis estimates use only 2–6 studies per gene, with study-specific donor support and expression filtering. REML allows between-study heterogeneity; modified Hartung–Knapp uses t intervals with k−1 degrees of freedom and a variance scale bounded below by one. Those choices can yield much wider intervals than the joint model, even when fitted directions agree. The smallest nominal meta P value was approximately 0.000539 (HSPB1 in astrocytes); the smallest adjusted FDR across all cell types was approximately 0.642.

Study support, expression filters and tested gene sets differ between methods. The raw counts come from cells retained in the final canonical integration, rather than every cell in each original deposited dataset. The primary fits do not adjust for age or sex. Brain-region/study confounding, subtype composition and unresolved cohort overlap remain limitations.

## Comparison sentence

“Genome-wide random-effects meta-analysis of study-specific donor-level differential-expression effects identified no genes at FDR < 0.05, whereas the study-adjusted joint model identified 4,849 gene–cell-type associations; among the 71,327 pairs tested by both methods, 4,517 were significant only in the joint model.”

## Files and reproduction

- `results/meta_vs_joint_hits.csv`: requested comparison, restricted to shared gene–cell-type pairs.
- `results/full_and_shared_hit_counts.csv`: full and shared denominators side by side.
- `results/meta_all_genes.csv.gz`: all eligible meta-estimates, uncertainties, heterogeneity and FDR.
- `results/meta_vs_joint_all_genes.csv.gz`: matched meta/joint estimates.
- `results/headline.json`: total counts.
- `results/POOL_RECEIPT.json`: input, script and output hashes.
- `download/VERIFIED_OUTPUTS.json`: remote worker receipt.

The submitted job is recorded in `run_state.json` (63976389). No resubmission was needed. `fetch.py` downloads and verifies outputs. `uv run --with pandas --with numpy --with scipy python pool_and_compare.py` pools all eligible genes with the existing checked estimator in `../combined/meta.py`. `python3 summarize_comparison.py` records full and shared universes separately. Each study–cell-type fit and each gene within a fit was checked for uniqueness; effect estimates and positive standard errors were checked before pooling.
