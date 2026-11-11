# Review log: alsema-2020-microglia-ad-cortex

Final log (skill steps 7 and 8). The two reviews were run as separate agents with fresh contexts; their full reports are `_review_background.md` and `_review_ground_truth.md`. The paragraph that follows is the author's note from the first draft (skill steps 2 to 6). An earlier pass on this paper was interrupted after it had written `background.md`, `ground_truth.md` and `code/SOURCES.md`; this pass checked those against the templates, the paper and Supplementary Table S9 and S5 (spot checks of cluster sizes, gene-set statistics, regression formulae and comparison blocks all agreed), then wrote `rubric.md` and this log.

## Missing supplements

- No Supplementary Note or Supplementary Methods exists for this paper; the computational methods are in the main text (PDF pages 4 and 5), and the text has no "(Methods)" pointers to a supplement. Nothing the text cites for an analysis parameter is missing.
- Supplementary Tables S1 to S11 were supplied (one workbook, `Table 1.xlsx`) and were all read.
- Supplementary Figures S1 to S5 were not supplied; only their legends are in the PDF. They carry no parameters. What is lost: the per-sample read-depth and RIN plots (S2), the per-donor and per-cluster QC distributions for bc-Smart-seq2 (S4), which would have shown the per-donor library-size windows of step 19, and the GO dot plot (S5; its content is in Table S8).
- The per-file description of the GSE146639 deposit was not available: `/home/claude/cdc/data_readme.md` holds only a summary row (bulk + Smart-seq2 + 10x, about 11.8k + about 4k cells, no per-cell metadata, no cell-type labels) and the caveat that the 10x files are unfiltered droplet matrices. The file `data/GSE146639/background.md` that the row links to does not exist in the workspace. As a result background section 5 and ground-truth step 0 cannot give file names, formats, whether the bulk table holds raw deduplicated counts, or how a bc-Smart-seq2 cell is tied to its donor. This is the main gap a user can close.
- External inputs not in the paper's supplement and not fetched (the task forbids searching for them): the three signature gene sets (Keren-Shaul et al., 2017; Friedman et al., 2018, Data S4; Mathys et al., 2019) and the cell-type marker lists behind Figure 1B (Lake et al., 2016; Galatro et al., 2017a; Zhong et al., 2018).

## Code

- The paper links no code. `find_links.py` on `paper.md` found one accession (GSE146639, Data Availability Statement) and three non-code URLs (brain bank home page, the journal's supplementary-material page, a truncated reference URL). There is no Code Availability section. Nothing was cloned; see `code/SOURCES.md`.
- The ground truth is therefore derived from the paper text, figure legends and Supplementary Tables alone, and no parameter was filled from a tool default.

## Equations typeset as images

- None. The only formula in the Methods, CPM = (counts of gene i / sample library size) × 10^6 (§Downstream Analysis), converted as text. The regression formulae for the gene-set comparison are printed as text in Supplementary Table S9.

## Author's pre-review leak-check run

Author's pre-review run of `check_leaks.py` on `background.md` (2026-11-11): 0 lines flagged. Points the author raised for the background reviewer, since the script does not see them (the outcome of each is under 'Background reviewer' below):
- Section 4 gives the authors' reported average UMIs per cell for each platform (19,050 and 629). These are properties of the deposited counts, kept as a description of depth.
- Section 6 says the authors report that some bc-Smart-seq2 pools yielded very few reads assignable to genes. Kept as a known property of the data; the exclusion rule and the number of pools are withheld.
- Section 7 names the three published signatures and where each is found (including "Data S4" of Friedman et al.). Kept because deliverable 6 cannot be attempted without knowing which signatures are meant; the selection rule applied to each (top 500, 126 genes, 77 genes) is withheld.
- Section 7 says Mathys et al. associate one microglial population with AD pathology. That sentence comes from the paper's Discussion, not its Introduction; it describes the cited study, not this paper's result, and is needed to identify the signature.

## Background reviewer

The reviewer read only `background.md` and `boundary.md`. Its edits stand as given; no removed text was restored.

Changes it made (rule numbers are the reviewer's own: 3 = presupposes a method or step, 5 = result or outcome of the authors' processing):

| Section | Original text | Replacement (or "removed") | Rule |
|---|---|---|---|
| 4 (bc-Smart-seq2 libraries) | "The authors report an average of 19,050 UMIs per cell once reads were assigned to genes and duplicates collapsed." | removed (raw reads per cell kept) | 5, 3 |
| 4 (10x libraries) | "on average about 42,500 raw reads per cell, which the authors report gave an average of 629 UMIs per cell." | "on average about 42,500 raw reads per cell." | 5, 3 |
| 6 | "The authors report that some pools yielded very few reads that could be assigned to genes." | removed (rest of the bullet kept) | 5, 3 |
| 6 | "about 350,000 reads and an average of about 19,000 UMIs per cell for bc-Smart-seq2, against about 42,500 reads and an average of about 630 UMIs per cell for 10x." | "about 350,000 raw reads per cell for bc-Smart-seq2, against about 42,500 raw reads per cell for 10x." | 5 |
| 6 | "Differences between individual donors are expected to be large relative to any effect of diagnosis in human post-mortem material." | "Differences between individual donors are expected to be large in human post-mortem material." | 5 |
| 7 (cell-type reference profiles) | "Published expression profiles from which cell-type-specific genes can be taken: adult human cortical microglia ..." | "Published expression profiles of relevant cell types: adult human cortical microglia ..." | 3 |

Gaps and points it listed, as reported, with what was done:

| Reviewer's point | Action |
|---|---|
| Low-yield bc-Smart-seq2 pools: sentence removed; should a method-free version go in section 6? | Not restored. It does not stop any deliverable. The fact stays in ground truth (step 7). |
| Section 4 gives 15,792 cells sorted and section 5 about 11,800 cells in the deposit; check that 11,800 is the deposit's dimension and not a post-filtering count | Checked: about 11.8k is the cell count of the deposited matrix in `/home/claude/cdc/data_readme.md`; the authors' post-filtering count is 9,764 and is not in the background. Kept. |
| Section 5, "counts were produced by the authors from reads mapped to the human GRCh38 genome with Ensembl gene annotation": remove if it comes only from the paper's Methods | Left in. The sentence names no tool, and the build and annotation source are what the deposit's gene identifiers refer to. Its source here is the paper (§Preprocessing of RNA-Sequencing Data); the GEO record's own wording was not available in the workspace. Open point for the user (see the end of this section). |
| Section 8, "a significance value adjusted for the number of genes tested" | Left in; names no method. |
| Section 8, per-donor distribution of cells over subpopulations | Left in; a reporting format. |
| Section 1, deliverables 5 and 7 treat the two single-cell platforms separately | Left in; the two datasets have different donors and scope in the authors' question. |
| Number of cells loaded on the 10x chip not given | Not in the paper (§10x Genomics Chromium Single-Cell 3' Library Construction gives only the number sorted). No fill possible. |
| Which bulk sample went into which sequencing pool not given | Not in the paper or Table S1. No fill possible. |

No gap stops the agent attempting a deliverable in section 1: all three datasets that the deliverables depend on are described in section 5 and are in GSE146639. No fill was made.

Items flagged as possible retrofitted prior knowledge, checked against where `paper.md` first cites each:

| Item | First cited in paper.md | Decision |
|---|---|---|
| Section 7, Krasemann et al. (2017) gene list with directions, and "triggered by phagocytosis of apoptotic neurons" | Introduction (paragraph on AD mouse models); the gene list in the background is the Introduction's own list | Kept |
| Section 7, Keren-Shaul et al. (2017) two-stage DAM gene list | Introduction, same paragraph; list as printed there | Kept |
| Section 7, Sala Frigerio et al. (2019) activated response and interferon response microglia | Introduction, same paragraph | Kept |
| Section 7, Friedman et al. (2018) | The study is first cited in the Introduction ("functional changes ... seem to be diverse"), and again in a Results sentence that introduces the signature comparison before it is made. The pointer "(their Data S4)" appears only in the Methods (§Gene Set Analysis), where it is the authors' selection of the gene list | Study and module kept; "(their Data S4)" removed from `background.md` |
| Section 7, Mathys et al. (2019), "one of which they associate with AD pathology" | The study is first cited in the Introduction (about 2,400 microglia of 48 donors, about 50 per donor). The statement that one population is associated with AD pathology is first made in the Discussion | Study kept; the clause ", one of which they associate with AD pathology" removed from `background.md` |
| Section 6, "Differences between individual donors are expected to be large in human post-mortem material." (uncited) | No Introduction source. It first appears in the Results as the reason for analysing the 10x donors one at a time, and in the Discussion as an explanation of the null result | Removed from `background.md` |

Open point: the author's earlier note that the "Data S4" pointer and the Mathys clause were needed to identify the signatures no longer holds for the final file. Deliverable 6 can still be attempted: the three studies are named, with what each published, and the rubric (P23) gives half marks for the DAM signature alone.

## Ground-truth reviewer

The reviewer read `ground_truth.md`, `paper.md`, `Table 1.xlsx` and `data_readme.md`. There is no code to read.

Additions and corrections it made, each checked here against the source it cites:

| Section | Item | Source | Check |
|---|---|---|---|
| B, step 0 | Design line: 27 donors (CTR 6, CTR+ 9, AD 11, MCI 1); bulk 25 samples from 17 donors (CTR 3, CTR+ 7, AD 7), eight with both regions; single cell 14 donors (CTR 4, CTR+ 5, MCI 1, AD 4); the two 10x donors among the 14; four donors in both cohorts | paper §Results; Figure 3 legend; Tables S1, S2 | Confirmed |
| B, step 12 | Input no longer asserts the filtered table; "count table passed to rlog (before or after the step 9 filter) = UNSPECIFIED" | paper §Downstream Analysis | Confirmed: the text says only "rlog transformed counts of the top 500 most variable genes" |
| B, step 15 | Display: JAML, CST7, TREM1 FDR < 0.001, AC011451.1 FDR = 0.04; HBEGF not in the legend | Supplementary Figure S3 legend | Confirmed |
| B, step 16 | Reason for the age and sex covariates; Figure 2B display (SIGLEC1 FDR 0.002; CXCL10, CXCR2 FDR 0.02) | paper §Results; Figure 2 legend | Confirmed |
| B, step 24 | Tool changed from "Seurat" to UNSPECIFIED (Seurat implied) | Figure 3 legend | Confirmed: UMAP is named only in the Figure 3 and Figure 4 legends |
| B, step 26 | Threshold values UNSPECIFIED in the paper; Seurat 3.1 defaults noted beside the observed values of Table S6; adjusted p is Bonferroni over 17,819 genes | paper §Downstream Analysis; Table S6 | Confirmed by recomputation: 609 rows, 252 with adjusted p < 0.05, smallest avg_logFC 0.250, smallest pct.1 0.102, largest p 0.00998, one constant factor of 17,819 |
| B, step 32 | Same note for 10x; 49 of 117 and 68 of 125 rows with adjusted p < 0.05; latent variables UNSPECIFIED | Tables S10, S11 | Confirmed by recomputation (factors 12,259 and 13,970) |
| B, step 28 | Box-plot display: line at the mean, hinges at 25th and 75th percentiles | Figure 3E legend | Confirmed |
| B, step 33 | Same display; "number of tests corrected over = UNSPECIFIED" | Figure 4 legend | Confirmed |
| C, R2 | ENCODE depth statement | paper §Downstream Analysis, §Results | Confirmed |
| C, R8 | APOE, TREM2, ITGAX FDR 0.65 to 1 in all four comparisons; ITGAX logFC 1.11 in GFS AD against CTR | Table S5 | Confirmed by recomputation (lowest FDR 0.652, TREM2, LPS AD against CTR+) |
| C, C8 | Discussion calls the small clusters "4–8" (Results: 3 to 6); Results report no GO annotation for the small clusters while Table S8 lists terms for clusters 3 and 4 | paper §Discussion, §Results; Table S8; Figure S5 legend | Confirmed (Table S8: 33 terms for cluster 3, 12 for cluster 4) |
| C, C11 (new) | Discussion claim that bc-Smart-seq2 clusters 0 to 2 are "most similar" to the three 10x clusters, with no analysis described | paper §Discussion | Confirmed |
| D, Traceability | Check of the four supplement-sourced trunk steps (16, 26, 28, 33) and their pointers | paper §Results | Confirmed |
| D, Least certain | Arithmetic behind the "25 % filtered" base (188 pools of 84; 15,036 after nine pools; about 13,000 implied) | paper §Microglia Isolation and Sorting, §Downstream Analysis | Confirmed |
| D | Reviewer-verification line | `Table 1.xlsx` | Kept |

Changes reverted: none. Every addition is supported by its source.

On tool defaults: steps 26 and 32 now mention Seurat's default threshold values. They are not recorded as the parameter. The paper says "default thresholds", the parameter line stays UNSPECIFIED in the paper, and the values that count are those observed in Supplementary Tables S6, S10 and S11, which the defaults happen to match. No other parameter holds a tool default.

Structure after the review: sections A to D in template order; section A has step 0 (input) and steps 1 to 33, each ending in a trunk or branch tag; every step 1 to 33 has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines.

Items the reviewer could not resolve:

- State of the deposit files: whether the bulk table is raw deduplicated counts or normalised, how a bc-Smart-seq2 cell is tied to its donor, and whether the nine failed pools (step 7) are already absent from the deposit.
- Base of "approximately 25 % of the cells were filtered out" (step 19).
- Bulk gene filter (step 9): implementation and settings of the data-adaptive flag method; whether filtering was per comparison.
- Group comparison (step 16): one three-group model per region with contrasts, or separate two-group fits.
- edgeR dispersion estimation and the method behind "FDR" (steps 14 to 16).
- Highly variable gene cutoffs and count (step 21); which of "sequencing superpool or i7 sample index" was regressed (step 22); neighbours, UMAP settings and seeds (steps 23, 24, 31).
- 10x analysis (steps 29 to 31): Cell Ranger version, whether >100 UMIs was a plain cutoff or the lower bound of an empty-droplet test, the upper UMI ceiling and assumed multiplet rate, normalisation and variable-gene selection for clustering, Seurat version.
- Gene sets as used (step 28): the DAM set after orthologue mapping is not listed anywhere; the three source lists and the Figure 1B marker lists are external and were not fetched. The 36 genes of Figure 2D were read from the figure by the author and were not re-verified, because the converted text of that panel is not legible.
- Number of tests in the Bonferroni correction for gene-set scores (steps 28, 33).
- Whether the AD-donor 10x model uses the formula printed under the MCI block of Table S9.
- Supplementary Figures S1 to S5 not supplied; the BIOO Scientific deduplication script has no URL.

Verdict: insufficient. The file records everything the paper and its tables state, and the bulk analysis (steps 9 to 18) can be repeated and marked from it, but the single-cell results cannot be reproduced exactly: no code was released, and the paper leaves open the variable-gene cutoffs, the batch variable regressed, the neighbour and seed settings, all 10x normalisation and doublet-ceiling values, and the gene sets as used; the state of the deposited files (step 0) is also unestablished. A marker can still score an attempt at the level of decisions, cluster numbers and sizes, directions and the reported statistics.

Rubric changes after the review: row C11 added (weight 1) for the new ground-truth row C11; R2 and R8 expected values updated with the reviewer's added numbers; two notes added (C11; step 24 has no row). No existing id changed. The rubric now has 72 rows: T 11, P 31, R 19, C 11.

## Leak check

`check_leaks.py` was run on the final `background.md` (after the reviewer's edits and the three removals above): 0 lines flagged. It was also run before those removals: 0 lines flagged. There was therefore no flagged line to judge, and none is accepted.

Not seen by the script, read by hand in the final file: kit, instrument, sorter and reagent names (wet-lab, kept); "GRCh38 genome with Ensembl gene annotation" in section 5 (kept, see above); no analysis tool, threshold, step order, test or result found.

## UNSPECIFIED parameters

Recounted from the final `ground_truth.md`: 56 parameter lines in section B are marked UNSPECIFIED. Beyond those, 27 further lines in section B carry UNSPECIFIED in a tool, version, reference, seed or step-0 field (83 lines in all).

- Step 0 (input fields, not counted as parameters): state of the deposited bulk table (raw deduplicated counts or normalised); how bc-Smart-seq2 cells map to donors in the deposit; whether the deposit already excludes the nine failed pools.
- Step 1 `[upstream]` (3): tool used to strip the molecular labels; HISAT2 options for bulk; strandedness. Seed also unspecified.
- Step 2 `[upstream]` (1): which tool did which BAM operation, and all options.
- Step 3 `[upstream]` (1): featureCounts options (feature type, strandedness, multi-mapping, pair counting).
- Step 4 `[upstream]` (2): how the barcode whitelist was built; barcode pattern and lengths.
- Step 5 `[upstream]` (1): sorting and indexing tool. Seed also unspecified.
- Step 6 `[upstream]` (2): other featureCounts options; UMI deduplication method.
- Step 7 `[upstream]` (1): which pools and donors were dropped. Tool also unspecified.
- Step 8 `[upstream]` (1): expected-cells setting. Cell Ranger version and Ensembl release also unspecified.
- Step 9 (2): settings of the data-adaptive flag filter; whether filtering was on all 25 samples or per comparison. Implementation and R version also unspecified.
- Step 10 (1): whether library size is raw or normalised. Tool also unspecified.
- Step 11 (2): whether "top 25" is in total or per cell type and how abundance was ranked; the marker genes. Heat-map tool also unspecified.
- Step 12 (4): blind or design-aware rlog; count table passed to rlog (before or after the gene filter); variance measure; centring and scaling. Package for rlog also unspecified.
- Step 13 (1): quantile passed to the upper-quartile method.
- Step 14 (2): coding of age; dispersion estimation and the multiple-testing method behind "FDR".
- Step 15 (1): dispersion estimation.
- Step 16 (2): one three-group model with contrasts or separate two-group fits; dispersion estimation and multiple-testing method.
- Step 17 (0): tool only.
- Step 18 (1): the rule that selected the 36 DAM genes of Figure 2D. Plotting tools also unspecified.
- Step 19 (3): log base and MAD constant; minimum genes per cell; order of filters. Tool also unspecified.
- Step 21 (2): mean and dispersion cutoffs; number of variable genes.
- Step 22 (3): whether superpool, i7 index or both were regressed; definition of ribosomal content; regression model and scaling options.
- Step 23 (3): how stability over resolutions was judged; neighbours, pruning and graph type; number of components computed. Seed also unspecified.
- Step 24 (1): UMAP dimensions, neighbours and minimum distance. Tool and seed also unspecified.
- Step 25 (0): tool only.
- Step 26 (2): values of the "default thresholds" (observed values recorded from Table S6); latent variables.
- Step 27 (3): ontology; function, adjustment method, identifier type, set-size limits and simplification; which marker rows were passed.
- Step 28 (2): orthologue mapping and final size of the DAM set; number of tests in the Bonferroni correction. Scoring and regression tool and ggplot2 version also unspecified.
- Step 29 (1): plain cutoff or lower bound of an empty-droplet test, and any FDR. DropletUtils version and seed also unspecified.
- Step 30 (2): UMI ceiling values and assumed multiplet rate; minimum genes per cell. Tool and version of the 10x user guide also unspecified.
- Step 31 (3): normalisation for clustering; variable-gene selection; neighbours and UMAP settings. Seurat version and seed also unspecified.
- Step 32 (2): values of the "default thresholds" (observed values recorded from Tables S10 and S11); latent variables. Seurat version also unspecified.
- Step 33 (1): number of tests in the Bonferroni correction. Tool also unspecified; the regression formula for the AD donor block is printed only under the MCI donor block.

## Paper-versus-code discrepancies

No code was released, so there are no paper-versus-code discrepancies. Inconsistencies within the paper and between the text and its supplementary tables:

- Step 14, Supplementary Table S3, GFS block: the Methods define the reported log fold change as the difference of group mean log2 CPM. The LPS block follows that; the GFS logFC column is exactly 5/12 of that difference. The Results' "two autosomal genes in GFS" follows the column as printed; with the Methods' definition 11 autosomal genes would pass. The reported result follows the table.
- Step 33, gene-set regression for 10x: the Methods list library size, number of detected genes, donor and cluster as independent variables without distinguishing platforms; Supplementary Table S9 prints a 10x formula with cluster and UMI count only. Figure 4 is reported from Table S9, so it follows the table.
- Step 23: Seurat is given as version 3.1.5 (normalisation) and 3.1.4 (clustering) within one paragraph. Cannot be resolved.
- Step 19: "approximately 25 % of the cells were filtered out" matches none of the available ratios (15,792 sorted; nine pools of 84 excluded, leaving 15,036; about 11,800 in the deposit; 9,764 analysed, which is 38 % fewer than sorted and about 17 % fewer than deposited). The cell number 9,764 is the figure the results follow.
- Step 27: the Results say GO enrichment gave no annotation for the small clusters (3 to 6); Supplementary Table S8 lists 33 terms for cluster 3 and 12 for cluster 4, and the Figure S5 legend excludes only clusters 5 and 6. The table and legend agree with each other; the figure follows the table.
- Library pooling: the Methods say the bulk libraries went into "two sequencing pools of 13 samples each" although 25 samples are reported.
- Discussion refers to "the smaller clusters in the bc-Smart-seq2 data (4–8)"; the Results and tables number the small clusters 3 to 6. The Results numbering is used.
- Supplementary Tables S1 and S2 give different pH for donor 2018-018 (6.63 and 6.48); noted in background section 3.
- Checked and consistent, noted for markers: four donors (1 CTR, 3 CTR+) are in both cohorts, as Tables S1 and S2 show; the MCI donor is among the 14 single-cell donors and is in no bulk comparison group.
