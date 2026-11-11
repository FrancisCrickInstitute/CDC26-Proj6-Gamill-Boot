# Review log: gatt-2026-ftld-tdp

Final log. The background reviewer and the ground-truth reviewer each ran as a separate agent with a fresh context; their full reports are in `_review_background.md` and `_review_ground_truth.md`. The finishing pass (checking the ground-truth reviewer's changes against their sources, syncing the rubric, the leak check and this log) was done afterwards.

## Missing supplements

No supplement that the text cites for an analysis step is missing as a file: the paper cites Supplementary Tables 1 to 6 and Supplementary Figures 1 to 6, and all were supplied. There is no Supplementary Note or Supplementary Methods; all computational methods are in the main Methods. Three supplied supplements do not contain what the paper says they contain, and one data description was not available:

1. **Supplementary Table 4, cluster assignments.** The Fig. 3C legend says "Specific cell cluster assignments are stated in Supplementary Table 4". The supplied file has four sheets (nuclei per cell type per group; three DEG lists) and no mapping from cluster number (0 to 33) to cell-type label. Step 10 therefore has the mapping UNSPECIFIED.
2. **Supplementary Table 4, per-case nuclei.** Its legend says nuclei are summarised "across each case". The supplied sheet gives counts per diagnostic group only, so per-library yield, and what distinguished the two excluded TDP C libraries, cannot be recovered.
3. **Per-case hnRNP inclusion scores.** Step 22 (module–trait correlation, Fig. 8B(i)) uses hnRNP E1/E2, G, R and Q inclusion scores per case. Supplementary Table 3 gives group medians and ranges only. No supplied file holds per-case values, and by Supplementary Table 1 only 7 of the 15 retained snRNA-seq cases were in the hnRNP immunohistochemistry cohort.
4. **Description of the GEO deposit.** `data_readme.md` has one line for GSE288106 ("annotated Seurat; 5 control donors") plus the note that the `.rds.gz` is double-gzipped. The per-dataset note it links to (`data/GSE288106/background.md`) was not in the workspace. Dimensions, assays and layers, metadata column names, the number of libraries in the object, and whether raw counts are retained are unverified. Background section 5, ground-truth step 0 and the rubric's starting-layer note are written on that basis and say so.

## Equations that did not convert

None. The paper and its supplement contain no displayed equations. The Jaccard index (Methods, "hnRNP target Jaccard similarity analysis") and the hypergeometric enrichment (Methods, "hdWGCNA analysis") are described in words only; neither formula is written out.

## Code

The paper links no code repository and has no code-availability statement (`code/SOURCES.md`). `find_links.py` found only the article DOI, the licence URL, BioRender links, and the accessions GSE288106, GSE219281 and (in text) Synapse syn45351388. The ground truth is derived from the text, legends, figures and Supplementary Tables 1 to 6. No parameter was filled from a tool default.

## Background reviewer

Changes made by the reviewer (applied as given; nothing was restored):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| Title | "Background: hnRNP network and glia in FTLD-TDP pathological subtypes (frontal cortex snRNA-seq)" | "Background: hnRNP network in FTLD-TDP pathological subtypes (frontal cortex snRNA-seq)" ("and glia" names where the changes were found; section 1 asks "which cell types carry the largest changes" as an open question) | 5 |
| 5, Not in GSE288106 | "Two published snRNA-seq datasets of *C9orf72* cases and controls that the authors used for a confirmatory comparison: Li et al. ..." | "Two published snRNA-seq datasets of *C9orf72* cases and controls exist: Li et al. ..." (rest of the bullet unchanged) | 3 |
| 6 | "The authors report that two of the six TDP C libraries (cases 30 and 34) did not meet their quality checks. Which libraries the deposited object contains should be confirmed from its metadata." | "Which libraries the deposited object contains should be confirmed from its metadata." (outcome of the authors' sample-level QC and, by implication, the post-filtering sample count) | 5 (also 3) |
| 6 | "The authors state that the cohort is too small for sex-stratified analysis." | removed (the sex imbalance and the X-linkage of *RBMX* stay) | 4 |

Gaps and borderline items the reviewer listed, and what was done:

| # | Gap as reported | Action |
|---|---|---|
| 1 | Section 6 no longer says any library is of poor quality; if the deposited object holds only a subset, the agent sees fewer TDP C libraries than section 3 lists, with no explanation | Not filled. No deliverable in section 1 is blocked, and section 5 already tells the agent to check which libraries the object contains. The only paper.md fact that would explain a shortfall is the outcome of the authors' library-level QC, which fails boundary.md |
| 2 | Deposit sample identifiers are not matched to the case numbers in section 3, so per-case age, sex and pathology cannot be attached | Not filled. Nothing in paper.md gives the mapping; the file already says so. Deliverables 1 to 7 need diagnostic group only |
| 3 | Sequencing-batch membership per library is not given | Not filled. paper.md does not give it |
| 4 | Read lengths not stated | Not filled. paper.md does not give them; the deposit is a count matrix |
| 5 | The "not to be used" bullet in section 5 hints at the classes of step the authors ran | Left as the reviewer left it |
| 6 | "counting exonic reads only" and hg38 kept as deposit description | Left |
| 7 | Deliverables 5 to 7 map to recognisable method classes but are phrased biologically | Left |
| 8 | "Seurat format" and the `readRDS(gzcon(gzfile(...)))` call | Left (file format) |

No gap was filled from paper.md.

Items the reviewer flagged as possible retrofitted prior knowledge, with where paper.md first cites each and the decision:

| Item (section 7) | First appearance in paper.md | Decision |
|---|---|---|
| "Peripheral immune cells and leptomeningeal cells can also be present." | Results ("Single-nuclei transcriptomic distribution…"), as populations the authors recovered | Removed from background.md |
| Inhibitory subclasses "marked by *PVALB*, *SST*, *VIP*, *LAMP5* and *RELN*" | The five genes are in the Fig. 3C marker panel, which Methods say was taken from databases and literature before annotation (refs 31, 32); the statement that there are five such subclasses is a Results finding | Marker genes kept; the clause was reworded to "with subclass markers that include *PVALB*, *SST*, *VIP*, *LAMP5* and *RELN*" so that it lists markers and does not assert the subclasses found |
| Rest of the cell-type marker paragraph (*NRGN*, the four vascular and mesenchymal markers) | Fig. 3C marker panel; Methods ("canonical marker genes for neural cell types sourced from brain-focused transcriptomic databases and relevant literature") | Kept: the panel is an input chosen before the annotation step, not a citation used to interpret a finding. The paragraph still carries no literature citation of its own, because the paper gives none beyond refs 31 and 32 |
| "Excitatory neurons of layers 2 to 3 are regarded as the more vulnerable to TDP-43 pathology; pathology is less abundant in layers 3 to 5" | Results, in the sentences that open the L2–3 and the L3–5 analyses ("L2–3 excitatory neurons were analysed due to their higher vulnerability…", ref. 36); the Introduction gives the laminar distribution by subtype (type A in layer II, type C across layers) | Kept. It is not in the Introduction, but it is cited to motivate a step before the step is taken, not to interpret a finding, which boundary.md allows. The user may prefer to remove it (see the note at the end of this log) |
| POSTAR3 and CZ CELLxGENE named as existing resources | Methods | Kept, as the reviewer left them (resource-exists case in boundary.md) |
| hnRNPs-and-disease paragraph (E2, A3, H1, H3, K) | Introduction | Kept |

## Ground-truth reviewer

Additions and corrections made by the reviewer, each re-checked against the source it cites:

| Section | Change | Source | Check |
|---|---|---|---|
| A, note on `[upstream]` | Deposited object is also past steps 5 to 10; why they are not tagged `[upstream]` | `data_readme.md` row for GSE288106; step 0 | Consistent with step 0; stands |
| B, step 4 | 17 sequenced and 15 retained case numbers | Supplementary Table 1, column "Included in ScRNASeq analysis" | Confirmed in `supplement.md` (ticks on cases 2, 3, 7, 20, 21, 25, 28, 29, 30*, 33, 34*, 35, 39, 44, 47, 49, 51) |
| B, step 11, Discrepancy | "all distinct" corrected to almost all distinct (10, 1, 21 repeated values in 5243, 4444, 8394 rows); 2.4 to 2.9 % between 0.04 and 0.05 | Supplementary Table 4 | Recomputed: 10, 1, 21; 2.9, 2.6, 2.4 %. Confirmed |
| B, step 15 | Panel axis reads "−log10 p-value" while legends say "adjusted" | Fig. 5B(i); legends of Figs 4, 5, 7 | Confirmed on rendered page 12 and in the legends |
| B, step 16 | Volcano axes: log2 fold change against −log10 adjusted P | Fig. 4B(iii) and 5B(iii) legends | Confirmed in `paper.md` |
| C, R7 | Text claim (TDP A and TDP A-C9 most alike) against counts (263 against 53) | paper §Results; Supplementary Table 4 | Sentence confirmed; counts recomputed and confirmed |
| C, R8 | Text claim (TDP A-C9 and TDP C overlap more) against counts (113 against 53) | paper §Results; Supplementary Table 4 | Sentence confirmed; counts recomputed and confirmed |
| C, R10 | GABAergic receptor signalling z = −1.15 in TDP A; complex I biogenesis −log10 P 3.09, z −2.0, rank 14 in TDP A-C9 | Supplementary Table 5 | Confirmed (−1.147; 3.09, −2.0, 14th row) |
| C, R24 | Approximate values for the yellow, red, cyan and black modules | Fig. 8B(ii) | Re-read from rendered page 16; values agree. One detail added in this pass: the red point for TDP C carries the non-significant cross |
| D | Review-check line | the review | Stands |

Reverted changes: none. Every change was supported by its source.

Structure after the review: sections A to D are present in template order; all 25 step blocks have Tool, Figure, Path, Input, Output, Parameters and Seed lines (step 0 uses the input form); no parameter holds a bare tool default (the one default-looking value, `FindAllMarkers` log2 fold-change threshold 0.25, is stated in Methods).

Items the reviewer could not resolve:

1. State of the GEO object (step 0): number of nuclei and libraries (15 or 17), assays and layers (raw counts kept or not), metadata column names, whether cluster numbers 0 to 33 are stored. The object was not present and `data/GSE288106/background.md` does not exist in the workspace.
2. Multiple-testing correction in step 11 (Benjamini–Hochberg by Methods and main legends; Bonferroni by two supplementary legends). The table has no unadjusted P-values; the near absence of ties favours Bonferroni but does not prove it.
3. hdWGCNA module set (step 19): eight modules in Fig. 8A/B against five in Supplementary Table 6; metacell settings, gene selection, network type and module-detection settings absent.
4. Clustering resolution and neighbours (step 8), Harmony batch variable and whether clustering used the Harmony embedding (step 7), scDblFinder settings (step 3), library-exclusion criteria (step 4), `FindMarkers` assay, fold-change and expression filters (step 11).
5. Cluster-number to cell-type mapping (attributed by the Fig. 3C legend to Supplementary Table 4, which does not hold it).
6. POSTAR3 target definition (steps 16 and 18); the Jaccard values are not tabulated.
7. Per-case hnRNP inclusion scores for step 22, and how the 8 of 15 retained cases outside the immunohistochemistry cohort were handled.
8. Software versions other than Seurat "v.5", Prism 10.0 and SPSS v.29.
9. Step 25 and the reference mapping in step 10: starting objects, labels and method.

Verdict: **Insufficient.** In the reviewer's words: the paper has no code and leaves out the settings that determine the clusters, the DEG lists and the co-expression modules, and Supplementary Table 6 (five modules) contradicts Fig. 8 (eight modules). A second analyst can follow the same sequence of decisions and a marker can score an attempt against the tabulated results (Supplementary Tables 4 to 6, R1 to R27), but the numbers cannot be regenerated from the record. The file is complete with respect to what the sources state.

Rubric sync after the review (row ids unchanged; 72 rows: 14 Tool, 24 Param, 27 Result, 7 Conclusion):

- New row T14 (UMAP display, step 9, weight 1), so that every trunk step has a row.
- P4: retained case numbers added. P14: volcano axes added.
- R7, R8: pairwise-only overlap counts added, with the note that the text's pairwise claims are not borne out. C2: tolerance no longer requires the "type A groups more alike" claim. A Notes line records this.
- R10: GABAergic z-score note. R24: non-significant crosses and the modules not discussed in the text.
- Notes block kept; T14 added to the rows attemptable from GSE288106 alone.

## Leak check

`check_leaks.py` on the final `background.md` (after the reviewer's edits and the two changes above) flags one line:

| Line | Flag | Decision |
|---|---|---|
| L79, section 5: "A single R object in the Seurat format, serialised as `.rds` and compressed with gzip twice …" | tool: Seurat | Kept. It is the file format of the deposit, which the analyst must know to open it; it does not say what the authors did with it |

A second run gave the same single line. On the first draft the script had also flagged a section 6 sentence quoting test statistics for age at death and post-mortem interval; the author reworded it before review.

## UNSPECIFIED parameters

91 entries in section B of the final `ground_truth.md` (one per line that carries UNSPECIFIED; 2 in step 0 and 89 in steps 1 to 25; the word occurs 92 times in the file because one line holds two).

- Step 0 (2): whether filtered or raw barcode matrices were loaded; the state of the deposited object (filtered or not, raw counts retained or not, 15 or 17 libraries).
- Step 1 (5): Cell Ranger version; expected-cells or force-cells setting; chemistry setting; reference package release and annotation version; seed.
- Step 2 (4): Seurat minor version and R version; UMI-count bounds; minimum cells per gene; applied per library or after merging.
- Step 3 (7): scDblFinder version; order relative to the QC filter; per library or merged; expected doublet rate; score threshold; number of nuclei removed; seed.
- Step 4 (2): exclusion criteria; point in the workflow at which the two libraries were dropped.
- Step 5 (5): sctransform version; model flavour; number of variable features; per library or merged; seed.
- Step 6 (3): components computed; features used; seed.
- Step 7 (6): Harmony version; batch variable; theta, lambda and iterations; components passed in; whether the corrected embedding or the uncorrected components were used downstream; seed.
- Step 8 (3): resolution; number of neighbours; seed.
- Step 9 (2): dimensions, neighbours and minimum distance; seed.
- Step 10 (4): method of "comparative mapping"; which reference datasets and whether by label transfer or marker comparison; cluster-number to cell-type mapping; CELLxGENE dataset ids.
- Step 11 (4): log fold-change threshold; minimum fraction expressing; assay and layer tested; correction of SCT models across libraries. The correction method is stated, but inconsistently (see below).
- Step 12 (1): tool.
- Step 13, branch (2): tool; how the 75 genes were chosen across three comparisons.
- Step 14 (3): IPA version and content release; expression cut-offs inside IPA; Knowledge Base release.
- Step 15 (4): whether the plotted P-value is adjusted; the list used to restrict regulators; the meaning of the number beside each bar; Knowledge Base release.
- Step 16 (4): software for the overlap; POSTAR3 filters; volcano colouring thresholds; POSTAR3 download date.
- Step 17 (2): tool; how fold changes were obtained for genes that did not pass significance.
- Step 18 (3): tool; POSTAR3 filters; download date.
- Step 19 (7): hdWGCNA version; metacell parameters; gene selection; network type; module-detection parameters; eigengene harmonisation; seed. (Which nuclei entered the network is also not stated in Methods.)
- Step 20 (2): marker test, minimum fraction and P-value filter in `FindAllMarkers`; how the Fig. 8A dot values were computed.
- Step 21 (3): how a one-against-rest function was used for subtype-versus-control comparisons; nuclei included; harmonised or raw eigengenes.
- Step 22 (3): which TDP-43 pathology score; coding of diagnosis; handling of cases with no hnRNP immunohistochemistry.
- Step 23 (6): clusterProfiler version; background universe; redundancy reduction; rule for the terms shown; the "Z-score" key in Fig. 8C; GO annotation release.
- Step 24 (1): the GO terms used to flag RNA-binding-related hubs.
- Step 25, branch (3): software; starting point; cell-type labels used.

## Paper-versus-code discrepancies


There is no code, so there are no paper-versus-code discrepancies. The paper disagrees with itself in the places below; a marker should know which the figures appear to follow.

1. **Multiple-testing correction for differential expression (step 11).** Methods and the legends of Figs 3D and 6A: FDR, Benjamini–Hochberg. Legends of Supplementary Figs 5 and 6: Bonferroni across all tested genes. Supplementary Table 4 has one unnamed "Adjusted p-value" column whose values (almost all distinct: 10, 1 and 21 repeated values in 5243, 4444 and 8394 rows; sparse near 0.05) fit Bonferroni better. Which the figures follow: undetermined; the main figures claim Benjamini–Hochberg. The rubric accepts either (P9).
2. **Co-expression modules (step 19).** Results and Fig. 8A/B: eight modules (red, yellow, green, cyan, blue, brown, black, pink). Supplementary Table 6: five modules (turquoise, brown, yellow, blue, green), 3730 genes. The hub genes in Fig. 8D match Supplementary Table 6. Fig. 8A/B follow the eight-module set; Fig. 8D and the table follow the five-module set. Not resolvable from the supplied material.
3. **Hub-gene threshold (step 24).** Methods and the Fig. 8D title: top 1 % by kME. The RNA-related genes outlined in Fig. 8D (QKI, NEAT1, ZCCHC24, DDX17, MSI2, CSRP1) rank in the top 10 %, not the top 1 %, in Supplementary Table 6, and three green-module genes are shown although 1 % of 82 genes is one gene. The figure follows a mix of top 1 % and top 10 %.
4. **Gene names (step 24).** Text: "PIP4K2", "SLC39A1", "ZCCHC2". Fig. 8D and Supplementary Table 6: PIP4K2A, SLC39A11, ZCCHC24. The figure and table are taken as correct.
5. **Pathway significance (step 14).** Methods: FDR < 0.05. Legends of Figs 4, 5 and 7: −log10 P threshold of 1.3 (unadjusted P < 0.05). Figures follow the legends. The same panels are titled "Gene ontology analysis" although they show IPA canonical pathways, and they skip pathways with no activation z-score without saying so.
6. **Module–trait correction (step 22).** Methods: Bonferroni. Fig. 8B legend: Bonferroni, then "FDR is shown in parentheses". The figure shows asterisks only.
7. **Differential module eigengenes (step 21, Fig. 8B(ii)).** Text: the green module is "upregulated in TDP A-C9". Figure: the green point for TDP A-C9 carries the cross that marks a non-significant difference (so does the red point for TDP C). Text also names the function "FindAllDMEs" while describing comparisons against controls.
8. **Module–trait values (step 22, Fig. 8B(i)).** The black-module tile for TDP pathology score is printed "0.08" on a strongly negative (blue) tile, and the cyan tile for hnRNP G is printed "0.1" on a strongly negative tile; both are read as negative.
9. **Cell-type labels (step 10).** Supplementary Table 4: 19 labels with one "Astrocytes". Fig. 3D: "GFAP+ Astrocytes" and "GFAP- Astrocytes" and a single "L6-6B neurons". Figs 6A and 8A: one "Astrocytes". The DEG tables and Figs 6 to 8 follow the 19-label scheme.
10. **HNRNPL statement (Discussion versus Supplementary Table 4).** Discussion: HNRNPL "was the only hnRNP significantly altered across at least one cellular cluster in all subtypes". Supplementary Table 4: HNRNPA2B1, HNRNPC, HNRNPH1 and RBMX are also significant (up, in mature oligodendrocytes) in all three subtypes. Fig. 6A follows the table. Ground-truth R17 records HNRNPL as the only hnRNP consistently reduced.
11. **Jaccard overlap (step 18).** Text: strongest overlap in TDP C, "particularly involving astrocytes and OPCs". Fig. 6B(iii): the most intense row in TDP C is mature oligodendrocytes; astrocytes are most intense in the TDP A-C9 panel.
12. **Order of Harmony and PCA (steps 6 to 8).** The Methods describe Harmony before PCA and then say the "PCA-generated principal components were used for clustering". Whether clustering used the corrected embedding is not stated.
13. **Citation for scDblFinder (step 3).** Reference 29 is Lun et al. 2016 (a Bioconductor workflow paper), not the scDblFinder publication.
14. **Pathway scope (step 14).** Methods: Core Analyses "across all nuclei clusters". Supplementary Table 5 and the figures: four cell types only.
15. **Pairwise similarity of subtypes (step 12, Results versus Supplementary Table 4).** Text: in L2–3 neurons TDP A and TDP A-C9 show "greater transcriptional similarity"; in L3–5 neurons TDP A-C9 and TDP C "showed greater overlap" (both citing Supplementary Fig. 5). Venn counts from Supplementary Table 4, which Figs 4A(ii) and 5A(ii) reproduce: L2–3 pairwise-only overlap 263 (TDP A with TDP C), 128 (TDP A-C9 with TDP C), 53 (TDP A with TDP A-C9); L3–5 113, 53, 22 in the same order. The figures follow the counts. Rubric rows R7, R8 and C2 follow the counts.
16. **L3–5 pathway wording (step 14, Results versus Supplementary Table 5).** Text lists GABAergic signalling among pathways "upregulated" in TDP A; the table gives z = −1.15. Text names "complex I biogenesis" for TDP A-C9; it ranks 14th by −log10 P (3.09, z −2.0), outside the ten shown in Fig. 5A(iii). The figure follows the table.
17. **Upstream-regulator axis (step 15).** Legends of Figs 4, 5 and 7: regulators ranked by "−log10 adjusted P-value". Axis printed on Fig. 5B(i): "−log10 p-value". Whether the plotted value is adjusted is not determinable.

## For the user to decide

- Which version the marker follows where the paper disagrees with itself on a scored item: the differential-expression correction (item 1; rubric P9 currently accepts either) and the module set (item 2; rubric R22 tolerance spans both).
- Whether the layer 2–3 vulnerability sentence stays in background section 7 and the third hypothesis in section 1. It is first cited in Results, to motivate the layer-wise analysis, not in the Introduction.
- The GEO object was never inspected. If it holds all 17 libraries or unfiltered nuclei, the `[upstream]` rows (T2, P2, P3, P4, R1) become scorable; if it lacks raw counts, the starting-layer note in the rubric needs revisiting.
