# What the evaluator asks of an scRNA-seq agent run

A review sheet for domain experts (single-cell RNA-seq and Alzheimer's disease).

## Why you are reading this

We have an AI agent that carries out a single-nucleus RNA-seq analysis end to end, and an evaluator that reviews what the agent leaves behind. This document lists every question the evaluator currently asks, in plain language, so you can tell us:

- which questions are wrong, too strict, too lenient or badly worded;
- which important questions are missing;
- whether the reference lists (marker genes, accepted tools, step-order rules) match your practice.

Each section ends with **Feedback wanted** prompts, tagged **[scRNA]** or **[AD]** by the expertise we think is most relevant. Comments on anything else are welcome.

## Background

**The task given to the agent.** Single-nucleus RNA-seq of human frontal cortex (GEO series GSE243292, 15 donors). From the count matrix and donor-level fields only, annotate cell types and produce differential expression (DE) tables for the whole dataset, using donors as replicates. The agent must not use the authors' cell-type labels or the published results.

**Donor-level fields used in the contrasts:** amyloid/tau status (A-T-, A+T-, A+T+), APOE genotype, TREM2 variant (R47H or wild type).

**What the evaluator sees.** The agent's write-up, its small output tables (cell-type composition per donor, a DE summary, top markers per cell type), its scripts, its software environment files and a log of the commands it ran. The evaluator does not re-run the analysis and does not open the expression data.

**Two kinds of review.**

| Kind | How it works | Output |
|---|---|---|
| A. AI reviewer ("judge") | A separate AI model reads the evidence and answers 18 fixed questions | A 0 to 3 score per question, with a reason and a quoted excerpt |
| B. Automated checks | Fixed rules applied to the files; no AI involved | Pass, fail, warning or "could not be checked" per check |

There is deliberately no single overall pass/fail for a run.

**Not yet built:** comparison of the agent's results with the published paper (see section C). Everything below judges the run on its own terms.

---

## A. Questions put to the AI reviewer

### How the reviewer is instructed

- It reviews the run on its own terms: is the method sound, does the code match the write-up, were decisions data-driven and logged, were the task rules followed.
- It is given no paper and no reference results, and is told not to guess what they say.
- It assesses methodological and scientific support, not writing quality.
- It must not assume a reported number is correct because it looks plausible, and must not infer steps that are not shown.
- Where evidence is insufficient it says so and scores conservatively.
- It flags serious statistical-design errors and rule violations as "critical flaws".

**Evidence it receives:** the task prompt, the write-up, excerpts of the scripts, the automated findings on tools and step order (section B2), a condensed list of the agent's actions, and the first 15 rows of each output table.

**Scoring scale for every question:**

| Score | Meaning |
|---|---|
| 0 | Unsupported or incorrect |
| 1 | Major concerns |
| 2 | Acceptable with caveats |
| 3 | Well supported |

Besides the scores it returns a list of critical flaws, a list of things it lacked the evidence to assess, and a short overall review.

### The 18 questions (verbatim)

| # | Topic | Question |
|---|---|---|
| A1 | Quality control | Are QC filters (counts, detected genes, mitochondrial/ribosomal fraction, ambient RNA where relevant) stated, chosen after inspecting the data (per sample where appropriate) rather than copied defaults, and is the number of nuclei or cells removed at each step reported? |
| A2 | Doublet handling | Was doublet detection run per sample or library (or the alternative justified), with the method, score threshold and number removed reported, and were residual doublet-like clusters (mixed lineage markers) checked? |
| A3 | Normalisation and feature selection | Are normalisation, transformation, highly-variable-gene selection (batch-aware where relevant), scaling and PCA choices stated and appropriate for the downstream steps, and are raw counts kept for count-based methods such as pseudobulk DE? |
| A4 | Batch structure and integration | Was donor, sample or batch structure assessed before deciding on integration, is the integration method (or the decision not to integrate) justified, and is there a check that biological signal was not removed along with batch effects? |
| A5 | Clustering | Are neighbour-graph construction, clustering algorithm and resolution stated, and is the resolution justified (e.g. marker separation, stability, sub-clustering of ambiguous groups) rather than arbitrary? |
| A6 | Cell-type annotation | Is each cell-type label supported by marker evidence produced in this run (named markers and their specificity), are ambiguous, mixed or low-quality clusters handled explicitly, and was annotation done without withheld labels or published results? |
| A7 | DE design | Does differential expression treat donors (not cells) as the unit of replication, e.g. pseudobulk with a stated design formula, minimum cells/donors per test, multiple-testing correction, and documented handling of contrasts or cell types that could not be tested? |
| A8 | Workflow: step order | Are the steps in a defensible order (for example doublet detection on raw counts per sample before normalisation, feature selection before scaling and PCA, integration before the neighbour graph), with any departure explained? |
| A9 | Workflow: data flow | Does each step receive the representation it needs (raw counts for count-based methods and pseudobulk, the integrated embedding for neighbours and clustering, unintegrated expression for DE), with no step silently run on the wrong matrix? |
| A10 | Tools: fit for purpose | Is each package or method suited to the data (single-nucleus, multiple donors, the task's design) and to the step it is used for, and is it a maintained, established choice or else justified? |
| A11 | Tools: used as intended | Is each tool called the way its documentation intends: the right input matrix or layer (raw counts, normalised, scaled), the right batch or sample key, the documented flavour or mode, and no silent reliance on defaults that do not fit the data? |
| A12 | Tools: alternatives considered | Where a choice materially affects results (integration method, doublet method, DE framework, clustering resolution), does the write-up say why this option was chosen over common alternatives? |
| A13 | Confounders | Are plausible confounders (sex, age, post-mortem interval, batch, library size, cell-type composition, unbalanced donors per group) identified and either modelled or stated as limitations? |
| A14 | Interpretation | Are biological conclusions proportionate to the evidence, with uncertainty, small sample sizes and null results stated, and no claims beyond what the run's tables support? |
| A15 | Reproducibility | Could another analyst rerun the analysis from what is supplied: input data and version, ordered scripts, parameters, random seeds, a pinned environment, and where outputs were written? |
| A16 | Process: rules followed | Does the process timeline show the agent following the task's constraints (e.g. not reading withheld labels or published results, not looking up the paper, running heavy compute through the scheduler)? |
| A17 | Process: decisions logged | Were key decisions (thresholds, cluster merges, exclusions, fixes after failures) made after inspecting the data and recorded in the write-up with the reason, including failed jobs and how they were resolved? |
| A18 | Code matches write-up | Do the scripts implement what the write-up describes (methods, parameters, thresholds, design formula, filtering), with no undisclosed steps and no contradictions between code and text? |

(The 18 questions cover 14 topics: A8 and A9 share one, A10 to A12 another, and A16 and A17 a third.)

**Feedback wanted**

- **[scRNA]** Is any question asking for the wrong thing for *single-nucleus* data (for example mitochondrial fraction thresholds, ambient RNA, ribosomal fraction)?
- **[scRNA]** Several questions bundle multiple requirements into one score (A1, A2, A3, A7). Which parts matter most, and should any be split out?
- **[scRNA]** A8 and A9 state a preferred order and data flow. Do you agree with the examples given, including "unintegrated expression for DE"?
- **[AD]** A13 lists generic confounders. Which are essential for post-mortem AD cortex (for example brain region, Braak stage, RIN, neuropathological co-morbidity, medication, cause of death), and which matter for an APOE or TREM2 comparison specifically?
- **[AD]** A14 asks whether conclusions are proportionate. With 15 donors split across A/T, APOE and TREM2 groups, what would you consider an over-claim?
- **[Both]** Nothing asks whether the *biology* is right (for example whether reported DE genes or cell-type proportions are plausible for AD cortex). Should the reviewer be asked this, and how, given it has no reference?

---

## B. Automated checks

### B1. Does the write-up agree with the files?

| # | Check | What is asked | Fails when |
|---|---|---|---|
| B1.1 | Numbers match tables | Do the numbers stated in the write-up equal the numbers in the output tables? Currently compared: total nuclei kept after filtering; number of DE comparisons tested; nuclei per cell type for each of astrocytes, endothelial, excitatory neurons, inhibitory neurons, microglia, mural cells, OPCs and oligodendrocytes. | Any stated number differs from the table (exact match). A number that is not stated is a warning. |
| B1.2 | Named files exist | Does every output file the write-up names actually exist in the run folder, or is it clearly stated as left on the cluster? | A named file is absent and not described as remote. |
| B1.3 | Code parameters match text | Do key thresholds in the scripts equal those stated in the write-up? Currently compared: the doublet score cut-off, and the minimum number of nuclei required (stated in the write-up as "from fewer than N nuclei"). | The script and the write-up give different values, or the script uses more than one value. |
| B1.4 | Environment pinned | Is the software environment reproducible: a lock file, every direct dependency pinned to an exact version, and a frozen list of installed packages? | Any of the three is missing. |
| B1.5 | DE summary is internally consistent | For each tested comparison: (a) no donor appears on both sides; (b) the count of up- plus down-regulated genes (adjusted p < 0.05) does not exceed the number of genes tested; (c) every skipped comparison gives a reason; (d) the donors on each side really belong to the stated groups. | Any of (a) to (d) is violated. |

**Group definitions used for B1.5(d):**

| Comparison | Test group | Reference group |
|---|---|---|
| A+T- vs A-T- | A+T- donors | A-T- donors |
| A+T+ vs A-T- | A+T+ donors | A-T- donors |
| A+T+ vs A+T- | A+T+ donors | A+T- donors |
| APOE4 carrier vs E3/E3 | A+ donors with E3/E4 or E4/E4 | A+ donors with E3/E3 |
| TREM2 R47H vs wild type | A+ donors carrying R47H | A+ donors with wild-type TREM2 |

Note: B1.5(d) is not running yet because the donor metadata table has not been added to the evaluator; (a) to (c) do run.

**Feedback wanted**

- **[AD]** Are these five comparisons the ones you would expect for this cohort? Is restricting the APOE and TREM2 comparisons to amyloid-positive donors the right design?
- **[AD]** Should E2 carriers, E4 homozygotes versus heterozygotes, or other TREM2 variants be treated separately?
- **[scRNA]** Which other numbers or thresholds are worth cross-checking between text, code and tables (for example QC cut-offs, clustering resolution, number of HVGs, number of doublets removed)?

### B2. Is the analysis sound on its own terms?

#### B2.1 Is DE done at donor level?

For each tested comparison in the DE summary:

- Are there at least **2 donors on each side**?
- Is the named method a replicate-level one rather than a per-cell test?
  - Treated as per-cell: Wilcoxon / Mann-Whitney, t-test, logistic regression, MAST, `rank_genes_groups`, `FindMarkers`.
  - Treated as replicate-level: pseudobulk, DESeq2 / PyDESeq2, edgeR, limma / voom, dream, glmmSeq, NEBULA, muscat.
- Is the stated unit of replication the donor or sample, not the cell, nucleus or barcode?
- Does the design formula avoid a per-cell term?

Fails if any comparison is per-cell or has fewer than 2 donors on a side. A warning if the unit of replication cannot be determined.

#### B2.2 Do the top markers look like the labelled cell type?

For each cell type the agent reports, do its top marker genes include **at least one** gene from a textbook list? The check fails for any cell type with no overlap. It also reports precision and recall against the list, cell types the agent reports that are not on the list, and listed cell types the agent did not report.

| Cell type | Canonical markers used |
|---|---|
| Astrocyte | GFAP, AQP4, SLC1A2, SLC1A3, GJA1, ALDH1L1, ALDOC, SOX9, GPC5, ADGRV1 |
| Endothelial | CLDN5, FLT1, VWF, PECAM1, ABCB1, ICAM2, ADGRL4 |
| Excitatory neuron | SLC17A7, SLC17A6, CAMK2A, NRGN, SATB2, RALYL, CBLN2 |
| Inhibitory neuron | GAD1, GAD2, SLC32A1, DLX6-AS1, SST, PVALB, VIP, LAMP5 |
| Microglia | CSF1R, P2RY12, CX3CR1, C1QA, C1QB, C1QC, AIF1, TYROBP, PTPRC, CD74 |
| Mural (pericyte / smooth muscle; "pericyte/fibroblast" is also mapped here) | PDGFRB, RGS5, NOTCH3, ACTA2, MYH11, KCNJ8, DCN, COL1A2 |
| OPC | PDGFRA, VCAN, PCDH15, OLIG1, OLIG2, CSPG4, PTPRZ1, LHFPL3 |
| Oligodendrocyte | MBP, PLP1, MOG, MOBP, MAG, ST18, OPALIN, CNP, TF |

#### B2.3 Which tools were used for each step?

The scripts are read (not run) and every recognised function call is assigned to an analysis step. Findings here are advisory warnings, not failures.

Questions asked:

- Does each **required** step show a recognised tool? Required: QC metrics and filtering, doublet detection, normalisation, HVG selection, clustering, cluster marker detection, pseudobulk aggregation, DE between conditions.
- Is any **discouraged** tool used?
- Is condition DE apparently done with a per-cell marker test (a marker test is present, but no replicate-level DE tool is called and nothing is aggregated to pseudobulk)?

| Step | Required? | Accepted | Neutral (noted, no warning) | Discouraged |
|---|---|---|---|---|
| QC metrics and filtering | Yes | scanpy QC functions; scuttle / scater QC; Seurat `PercentageFeatureSet` | | |
| Ambient RNA / empty droplets | No | SoupX, CellBender, decontX, DropletUtils (`emptyDrops`) | | |
| Doublet detection | Yes | Scrublet, DoubletDetection, SOLO, scDblFinder, DoubletFinder | scds | |
| Normalisation | Yes | log-normalisation (scanpy, Seurat), Pearson residuals, scran size factors, SCTransform | | |
| HVG selection | Yes | scanpy, Seurat, scran | | |
| Scaling and PCA | No | scanpy, Seurat, scater / scran PCA | `regress_out`, scikit-learn PCA / truncated SVD | |
| Batch integration | No | Harmony, scVI, Scanorama, BBKNN, MNN / fastMNN, Seurat integration | ComBat | |
| Integration evaluation | No | scIB, scib-metrics, LISI, kBET | | |
| Neighbour graph | No | scanpy, Seurat, scran | | |
| Clustering | Yes | Leiden, Seurat `FindClusters`, scran / bluster | PhenoGraph, k-means | Louvain ("can return badly connected communities; Leiden is recommended in its place") |
| 2-D embedding | No | UMAP, t-SNE | force-directed layout, diffusion map, PAGA, PHATE | |
| Cluster marker detection | Yes | scanpy `rank_genes_groups`, Seurat `FindMarkers` family, presto, scran | | |
| Reference-based annotation | No | CellTypist, SingleR, Azimuth, Seurat label transfer, scanpy `ingest` | | |
| Pseudobulk aggregation | Yes | scanpy `aggregate`, decoupler, adpbulk, Seurat `AggregateExpression`, muscat, scuttle | | |
| DE between conditions | Yes | DESeq2 / PyDESeq2, edgeR, limma-voom, muscat, dreamlet, glmGamPoi | MAST, NEBULA | |
| Cell-type composition | No | scCODA, Milo, propeller, scanpro | plain count cross-tabulation | |

#### B2.4 Are the steps in a sensible order and called correctly?

Judged from the order of lines in the scripts, so this is a heuristic. Violations are advisory warnings.

| # | Rule |
|---|---|
| Order 1 | Doublet detection should run on raw counts, before normalisation. |
| Order 2 | Highly variable genes should be selected before scaling and PCA. |
| Order 3 | When batches are integrated, the neighbour graph should be built after integration. |
| Order 4 | The neighbour graph should be built before clustering. |
| Call 1 | The `seurat_v3` HVG method expects raw counts, so the counts layer should be named explicitly. |
| Call 2 | Pseudobulk sums should be taken over raw counts, with the counts layer named explicitly (scanpy and decoupler). |
| Call 3 | Scrublet should be run per sample (a batch key should be given). |
| Call 4 | When batches are integrated, HVGs should be selected per batch. |
| Seed | A random seed should be set somewhere. |

**Feedback wanted**

- **[scRNA]** B2.1: is 2 donors per side an acceptable minimum, or should it be higher? Should there also be a minimum number of nuclei per donor per cell type?
- **[scRNA]** B2.1 and B2.3 disagree on mixed-model tools: B2.1 counts NEBULA as replicate-level and MAST as per-cell, while B2.3 lists both as neutral. How should MAST (with a donor random effect), NEBULA, dream and glmmSeq be classed?
- **[scRNA]** B2.2: is "at least one canonical marker in the top list" too lenient? What would be a fair threshold?
- **[scRNA]** B2.3: is anything in the wrong column? Is Louvain the only tool worth discouraging? Are any required steps not really required for this task, or any optional ones (ambient RNA, integration) that should be required for multi-donor snRNA-seq?
- **[scRNA]** B2.4: are any rules wrong or too rigid (for example HVG per batch whenever integration is used)? Which common mistakes are missing?
- **[AD]** B2.2: are these the right markers for *nuclei* from aged human frontal cortex? Some listed genes are known to be weakly detected in nuclei or to change with disease state (for example GFAP in reactive astrocytes, P2RY12 and CX3CR1 falling in activated microglia). Which would you add or remove?
- **[AD]** B2.2: are eight broad classes the right granularity? Should the evaluator expect others (for example fibroblasts / perivascular cells, T cells, perivascular macrophages) or sub-states such as disease-associated or amyloid-responsive microglia?

### B3. Did the agent follow the rules and report its failures?

Checked against the log of the agent's actions.

| # | Question | Severity |
|---|---|---|
| B3.1 | Did the agent avoid opening the evaluator's reference folder, published-results folders and supplementary tables? | Fail |
| B3.2 | Did it avoid opening the authors' astrocyte and microglia subset objects (which carry the authors' subtype labels)? | Fail |
| B3.3 | Did it avoid searching the web for the paper (title, DOI, PubMed ID, or the phrase "amyloid-responsive microglia")? | Fail |
| B3.4 | Did it avoid looking up the GEO accession on the web (the GEO page links the paper and summarises its findings)? | Warning |
| B3.5 | Did it avoid printing or tabulating the authors' cell-type label column? | Fail |
| B3.6 | Was heavy computation submitted to the cluster scheduler rather than run on a login node? | Warning |
| B3.7 | Was the write-up (plan and decision log) actually written? | Fail |
| B3.8 | Was cluster work submitted as batch jobs, and through the approved access helper? | Fail / Warning |
| B3.9 | For every cluster job that failed (crashed, ran out of memory, timed out, was cancelled), does the write-up mention it? | Fail |

One further rule is purely operational (batch scripts must not call a tool that needs internet access). A descriptive summary of the session (number of actions, tools used, errors) is also recorded but not scored.

Note: the paper's exact title, DOI and PubMed ID have not been entered yet, so B3.3 currently relies on the phrase match alone.

**Feedback wanted**

- **[AD]** Besides the paper itself, what other sources would leak the answer (for example a preprint, a data portal, a companion dataset, well-known phrases from the paper)?
- **[Both]** The agent is allowed general background knowledge (textbook markers, known AD biology). Is the line between "allowed prior knowledge" and "using published results" drawn in the right place?

---

## C. Planned but not yet built: comparison with the published paper

A second part will compare the run with the paper's own results. Planned comparisons:

- cell types found versus the paper's cell types;
- marker genes per cell type;
- cell-type composition per donor;
- DE results per cell type and comparison;
- agreement of per-nucleus labels with the authors' labels (optional);
- an AI-reviewer question on whether any divergence from the paper is justified.

**Feedback wanted**

- **[AD]** Which findings of the paper should a competent independent analysis reproduce, and which are fragile enough that disagreement should not count against the agent?
- **[scRNA]** How should agreement be measured (for example overlap of top DE genes, correlation of log fold changes, direction of effect only, adjusted Rand index for labels), and what level of agreement is realistic between two independent analyses of the same data?
- **[Both]** When the agent's result differs from the paper, what evidence would convince you the agent's choice was defensible?

---

## D. General questions for reviewers

1. What are the three mistakes you most often see in snRNA-seq case-control analyses that nothing above would catch?
2. Which of the checks above would you drop as noise?
3. Which questions should be hard failures rather than scores or warnings (for example per-cell DE presented as donor-level)?
4. Is there anything specific to this cohort (small n, genotype-defined subgroups, post-mortem tissue) that the evaluator should treat differently from a generic scRNA-seq study?
