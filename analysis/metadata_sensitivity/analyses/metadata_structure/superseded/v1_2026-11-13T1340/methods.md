# B1 methods: how "this metadata structures the data" was measured, and why

Agent B1, 2026-11-13. Code in `scripts/` (run order 00 → 07; 02 is the analysis). Every number in `report.md` comes from a table in `tables/`.

## 1. What I read, and what I took from each

| Source | What it says that matters here | Used for |
|---|---|---|
| Luecken et al. 2022, *Nat Methods* 19:41, "Benchmarking atlas-level data integration" (scIB), main text and Methods; scIB docs for `pc_regression`, `pcr` | Integration metrics fall in two families: batch removal (PCR, batch ASW, graph iLISI, graph connectivity, kBET) and bio-conservation (ARI, NMI, cLISI, cell-type ASW). kBET and batch ASW are computed **per cell-identity label** "to account for cell-type frequency shifts". PCR: `Var(C|B) = Σ_i Var(C|PC_i)·R²(PC_i|B)`. kNN graphs at k = 15; LISI at k = 90 | The variance-explained measure (PCR) and the principle of adjusting for cell type |
| scib-metrics source, `utils/_pcr.py` (`principal_component_regression`, `_pcr`) | Same formula: R² of each PC on the (one-hot) covariate, weighted by PC variance | Exact definition. With every PC of an embedding kept, PCR equals the share of the embedding's total variance (trace) explained by the covariate. I compute it that way, from per-library × class sums, which makes restricted permutations cheap. Checked numerically on 20,000 nuclei per object: identical to 1e-12 (`results/<object>/pcr_check.json`) |
| Lütge et al. 2021, *Life Sci Alliance* 4:e202001004 (CellMixS) | Benchmark of eight batch metrics. Cell-specific metrics (cms, LISI, entropy) scale with batch strength and are sensitive; PCR is stable but insensitive to mild batch effects; cell-type-specific metrics (ASW, kBET, graph connectivity) fail to scale; kBET saturates and is impractical above 50,000 cells; LISI is less stable when batches differ in composition | Use both a global variance measure (PCR) and a neighbourhood measure; normalise the neighbourhood measure by the composition it should be compared with; do not use kBET |
| Rautenstrauch & Ohler 2025, *Nat Biotechnol* (doi 10.1038/s41587-025-02743-4), "Shortcomings of silhouette in single-cell integration benchmarking" | Silhouette's assumptions (compact convex clusters, nearest-cluster term) are violated in integration; batch ASW can reward bad integration and rank embeddings inversely; recommended instead: cell-type-adjusted local mixing (CiLISI) with ARI/NMI, or BRAS (cosine, mean distance to all other batches) | No silhouette-by-covariate as a result. BRAS appears only in the cross-check, through PR #542. The neighbourhood measure is cell-type-adjusted, as CiLISI is |
| Amezquita et al., OSCA *Multi-Sample* book, ch. 1–2 (correction diagnostics) | The cluster × batch table is the standard diagnostic. A cluster made of one batch is ambiguous: failed correction, or a population unique to that batch; "one can always debate" which | The per-cluster dominance table, and the rule that a one-study cluster is reported as *not separable from study*, not as an artefact or as biology |
| Winkler et al. 2015, *NeuroImage* 123:253, "Multi-level block permutation" | When observations are nested, permute only within exchangeability blocks (or whole blocks); this keeps the dependence structure and controls false positives | The null: donor-level covariates shuffled across donors **within study**; library-level covariates across libraries **within donor** |
| Zimmerman et al. 2021, *Nat Commun* 12:738, "A practical solution to pseudoreplication bias in single-cell studies" | Cells of one individual are pseudoreplicates; treating them as independent inflates type I error, more so as cells per individual grow | No cell-level test of any donor-level covariate; donors (GSE138852: libraries) are the unit |
| Hoffman et al. 2023, dreamlet (Research Square / Bioconductor vignette), and variancePartition | Pseudobulk per sample × cell cluster, then per-gene variance fractions attributable to donor, batch, disease, sex with linear mixed models | Considered and not run: it needs the count matrices and is gene-level, which is B2's ground. The library × class decomposition of embedding variance used here is its analogue in embedding space (sums of squares from per-sample, per-class aggregates) |
| Büttner et al. 2019, *Nat Methods* 16:43 (kBET), abstract and its use in scIB | kBET tests neighbourhood batch composition against the global composition with a χ² test per neighbourhood | Not used: the test treats each neighbourhood's cells as independent draws, and Lütge et al. show it saturates |
| ClawBio PR #542 (`scrna-embedding-audit`, branch `feat/scrna-embedding-audit`, commit `76cecf0`), `embedding_audit_metrics.py` and `SKILL.md` | numpy/scikit-learn re-implementation of scib-metrics 0.6.1, held to a fixture from that release: LISI (perplexity-calibrated), iLISI/cLISI, BRAS, batch ASW, graph connectivity, KMeans NMI/ARI; PCR comparison and kBET deliberately omitted | Copied read-only as `scripts/embedding_audit_metrics_pr542.py` and called for a cross-check: cell-type-adjusted iLISI (per class, k = 90, perplexity 30, on a stratified 30,000-nucleus subsample) and BRAS, by covariate. Its PCA baseline and verdict machinery were not used: the question here is not "embedding vs PCA" |

## 2. What is measured, per object

**Which embedding and which clusters.** The representation each team built its neighbour graph on (`uns['neighbors']['params']['use_rep']`): `X_pca_harmony` for custom (k = 20) and fable5.1 (k = 15), `X_scvi` for ClawBio (k = 15). The clustering is the team's resolution-1 Leiden column, the one it annotated from: custom `leiden_r1` (= `cluster`), fable5.1 `leiden_int_r1.0` (six-study) and `leiden_r1.0` (ALL), ClawBio `atlas_leiden`. The unintegrated PCA (and scVI where the team also has it) is scored too, to show what integration removed. The ClawBio ALL object did not exist when this ran.

**Covariates.** One harmonised set, identical in every object, from `donor_flags.tsv` / `library_flags.tsv` joined by library: study, donor, library, chemistry (10x v3, 10x v2, Drop-seq; GSE243292 as v2 from its barcodes), region (frontal / other, and the detailed region), sort, within-study batch, condition (AD, Control, Intermediate, Non-AD dementia), AD vs Control only, sex, APOE ε4, age and PMI (numeric, and split at the pool median). Per-cell QC (log genes, log counts, mitochondrial %, doublet score, cell-cycle scores) from each team's own columns. The team's cell labels, mapped to 13 broad classes (spellings from the team's `cell_type_names.json` where they exist), are the reference and the adjustment variable. Other `obs` columns (author labels, classifier outputs, the authors' original fields) are in the inventory but not scored: they are labels, duplicates of a harmonised field, or defined in one study only.

**A. Variance explained (PCR).** For covariate V, the share of the embedding's variance explained by V:

- `r2_global`: all nuclei together (the scIB number);
- `r2_within_class`: V fitted separately inside each broad class and pooled. This removes "V changes the cell-type mix" (sorting for neurons trivially moves nuclei in the embedding) and keeps "V moves nuclei of the same type". **This is the ranking statistic**;
- `r2_within_unit`: V fitted inside class × study (donor-level V) or class × donor (library-level V): what V explains that study (or donor) cannot.

Categorical V: one mean per level; numeric V: a linear slope (per stratum).

**B. Neighbourhood mixing.** On the team's own kNN graph, keeping only edges between nuclei of the same broad class: mixing = (observed fraction of neighbours with a different value) / (fraction expected if values were spread at random within that class). 1 = mixed as by chance; 0 = a nucleus never has a neighbour with another value. The expectation is exact (computed from the class composition), which is what CiLISI approximates; this avoids LISI's sensitivity to composition (Lütge et al.). `mixing_within_unit` repeats it on edges inside one study (or donor).

**C. Clustering.** NMI and ARI between clusters and V; `cnmi_class` = I(cluster; V | class) / H(V | class), the share of V's within-class information that the clustering carries; `cnmi_within_unit` additionally conditions on study (or donor). AMI was not computed: with 3.5–8 × 10⁵ nuclei the chance correction is negligible and its exact computation is impractical.

**D. Null distributions.** Restricted permutation (Winkler et al. 2015), 999 permutations (199 for cNMI): donor-level V shuffled across donors within study; library-level V (chemistry, region, sort, which vary inside GSE263468 donors) across libraries within donor; within-study batch across libraries within study. Statistics tested: `r2_within_unit` (one-sided, larger), `mixing_within_unit` (one-sided, smaller), `cnmi_within_unit` (one-sided, larger). A covariate constant within every study of the pool has no within-study variation and no valid permutation: it is reported as **not separable from study**, whatever its descriptive R². Study itself is the top of the hierarchy and has no null; donor and library are the units of replication and are reported as upper bounds. Per-cell QC covariates get effect sizes only.

The test asks whether V organises the embedding more than an arbitrary grouping of the same donors would, inside each study. Because the permuted statistic keeps every donor's own position, a covariate can have a large R² and still sit inside its null if donors simply differ from each other.

**E. Clusters defined by one metadata value.** For each cluster and covariate: share of the top value, normalised entropy, the share expected from the cluster's own class make-up (Σ_c p(class c | cluster) · p(value | class c) over the pool), and coverage (share of the cluster's nuclei with a recorded value). A cluster is **defined by a value** if:

- share ≥ 0.90 ("nearly all": at most one nucleus in ten has another value; at 0.95 the list barely changes), and
- the share expected from its class make-up is below 0.75 (otherwise the value is simply what nuclei of that class carry in this pool, e.g. T cells come almost only from the vascular-sorted study; these go to `clusters_dominated_by_composition.tsv`), and
- coverage ≥ 0.5;
- or one donor holds ≥ 90% of it, or two donors hold 90%.

Each defined cluster gets one explanation, by the nesting of the design: donor (finest: everything about that donor follows) → study (and everything constant within it) → design variables that vary between libraries → donor-level covariates. The other dominant values are listed as implied. QC medians are compared with the pool median of the cluster's class (a crude flag: depth differs by study). The best-matching cluster in each other team's object is given, with whether it is dominated by the same value.

**F. Donor-level test per cluster.** For AD vs Control and female vs male: per donor, the proportion of the donor's nuclei of the cluster's majority class that fall in the cluster; the difference between groups is averaged across studies that have at least two donors in each group (weights n_a·n_b/(n_a+n_b)); null by permuting labels within study (999); Benjamini–Hochberg within object and covariate. This is the "is this cluster enriched for AD" question asked at the level of donors.

**G. Cross-check.** Cell-type-adjusted iLISI and BRAS from PR #542 on a 30,000-nucleus stratified subsample, k = 90.

**H. Cross-team comparison.** Nuclei matched across objects by study and barcode (the teams use different separators); ARI and NMI between the teams' clusterings and agreement of broad class on shared nuclei (`04_cross_team.py`).

## 3. Choices I did not make, and why

- **Silhouette by covariate**: unreliable for this purpose (Rautenstrauch & Ohler 2025). Only BRAS, as a cross-check.
- **kBET**: cell-level χ² with neighbourhood cells as independent draws; saturates; impractical at this size (Lütge et al. 2021).
- **Cell-level tests of "this cluster is enriched for AD"**: pseudoreplication (Zimmerman et al. 2021). Replaced by F.
- **Pseudobulk variance partitioning on genes**: needs the counts and belongs with differential expression (B2). The embedding-space decomposition answers the question asked here ("what shapes the embedding and the clustering").
- **Re-embedding or re-clustering**: B4's task. Everything here is on the teams' own objects.

## 4. Limits

- `r2_*` weight donors by their number of nuclei; donors with many nuclei count more. The permutation null keeps this weighting, so the tests remain valid; effect sizes are cell-weighted.
- The broad classes come from the teams' labels, which were made from the same clusters. Conditioning on them removes composition, and it also removes any covariate effect large enough to have changed a cluster's label.
- In the excGSE263468 pool, PMI is recorded for the 16 GSE284141 donors only; age for GSE284141 and most of GSE327289; APOE for GSE243292 and part of GSE327289. Tests of these covariates speak for those studies only.
- Inside GSE327289, every non-AD dementia donor is in the "Tauopathy" sequencing batch and every AD donor in "AD Progression": the 4-level `condition` is confounded with batch there. `AD_vs_Control` is not (controls are in both batches).
- p-values are per covariate and object; 12–14 tests per object, read with that in mind (BH within object is given in the ranking table).
- These are not blind analyses: they use labels and metadata the teams computed with knowledge of the design.
