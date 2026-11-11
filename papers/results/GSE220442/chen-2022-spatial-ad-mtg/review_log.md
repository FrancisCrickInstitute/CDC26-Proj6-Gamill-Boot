# Review log: chen-2022-spatial-ad-mtg

First draft by the authoring agent (skill steps 2–6); reviewed by two independent reviewer agents (step 7); reviewer changes checked and the files finished in a separate pass (steps 7 and 8).

## Missing supplements

The following were cited for analysis steps but not supplied:

1. **Additional file 10, Table S9.** This holds the number of Aβ+, AT8+ and Aβ+/AT8+ spots and of their level 1–3 neighbours, the pathology-associated DEGs, and their GO results. It is the only source for step 24 (pathology DEGs) results and for the spot counts behind steps 22–23. Its absence also leaves the pseudo-bulk method of step 24 unresolved.
2. **Additional file 2, Table S1.** Case demographics: the per-case mapping of ages (58, 72, 82; 86, 86, 89), APOE genotype, and neuropathology. background.md gives the age sets without the mapping.
3. **Additional file 5, Table S4.** The proportion of pathology spots per layer (branch step 12). The paper's own numbering of Tables S4 and S5 conflicts between the Results text and the Supplementary Information list; the supplied MOESM6 is the deconvolution table.

No Supplementary Methods or Note exists; the computational methods are in the main PDF (pp. 2–8).

No code repository is linked by the paper. Nothing was cloned (code/SOURCES.md). The ground truth is derived from the text and the supplementary tables alone. The authors' scREAD portal (bmbls.bmi.osumc.edu/scread/stofad-2) holds cloupe files and "analysis"; it was not fetched.

## Equations typeset as images

- §Jaccard/Tanimoto similarity test (p. 6): the Jaccard index formula was an image. Its text layer reads "Jaccardi,j = B ∩ Si,j / B ∪ Si,j". It is recovered as J(i,j) = |B ∩ S(i,j)| / |B ∪ S(i,j)|. The combination counts C(6,k) are also partly garbled in superscripts, but readable.

## Background reviewer

Changes made by the reviewer (applied as given):

| Section | Original text | Replacement (or "removed") | Reason |
|---|---|---|---|
| 1. Question and hypotheses, deliverable 4 | "and the most central genes of those groups." | "and the genes most representative of those groups." | Network-centrality / hub-gene wording implies a co-expression network method |
| 5. Data, not in GSE220442 | "The Loupe browser files. The paper places these, with other processed data, ..." | "Interactive viewer files. The paper places these, with other processed data, ..." | Loupe is a named 10x analysis and viewer tool |
| 5. Data, not in GSE220442 | "The reference and comparison data the paper drew on, which come from other public sources:" | "Public reference and comparison datasets relevant to the question, which are held elsewhere:" | Stated that the authors used these datasets; their existence stays |
| 5. Data, not in GSE220442 | "Visium data of human cortex from 10x Genomics (Adult Human Brain 1 and 2) and from Maynard et al. 2021 (dorsolateral prefrontal cortex samples 151673 and 151674)." | "Visium data of human cortex from 10x Genomics public datasets and from Maynard et al. 2021 (dorsolateral prefrontal cortex)." | The specific samples are the authors' selection |
| 7. Prior knowledge | "Weighted co-expression network analysis is an established framework for finding co-expressed gene groups (Zhang & Horvath 2005)." | removed | Names the co-expression method used for deliverable 4 |

Gaps and notes, as reported:

- Section 3, "Tissue spots" column (3,742 to 4,832 per case): a processing output if these are the authors' curated counts; can stay if they are the vendor-pipeline spot calls.
- Section 6, "Layers II–VI are not separated by sharp transcriptional boundaries": may restate a finding rather than prior knowledge; kept by the reviewer as a general property of cortex.
- Removing the WGCNA sentence leaves deliverable 4 without a cited framework; intended, not a gap.
- Section 5 cannot itemise the deposited files; the agent is told to establish them itself.

What was done:

- Gaps: none stops the agent attempting a section 1 deliverable (deliverables 1–4 rest only on GSE220442, which section 5 describes). No text was added.
- "Tissue spots" column: Table S2 places these counts under "Web Summary", i.e. Space Ranger's under-tissue spot calls, and they include the 245 noise spots later removed by hand. They are vendor-pipeline output, so the column was kept.
- "Layers II–VI are not separated by sharp transcriptional boundaries": left as the reviewer kept it. It overlaps result R2 (clusters do not resolve the grey-matter layers); see the note at the end of this log.
- Flagged prior knowledge, checked against where paper.md first cites each reference:
  - Chen et al. 2020 (PIG network, OLIG response; ref 16): first cited in the Introduction ("AD-like mouse models have revealed a plaque-induced gene (PIG) network, an oligodendrocyte gene (OLIG) response ... [16, 17]"). Kept.
  - Safaiyan et al. 2021 (ref 24): first cited in the Introduction, within "previously published DEGs [12–15, 20–25]". Kept.
  - Johnson et al. 2020 (ref 25): first cited in the Introduction, same sentence. Kept.

## Ground-truth reviewer

The reviewer had no code to check against and recomputed values from Tables S2, S3, S5, S6, S7 and S8.

Additions and corrections it reported:

| Section | Item | Source |
|---|---|---|
| A | Step 25 added: correlation of Visium and RNAscope fold changes, {branch: Fig. S11}, needs non-deposited RNAscope counts | paper Results (smFISH section); Fig. S11 legend |
| B Step 0 | Table S2 spot counts are Space Ranger "Web Summary" under-tissue counts including the 245 noise spots (25,048 remain); GEO file inventory marked UNSPECIFIED | Table S2; data_readme.md |
| B Step 5 | Discrepancy: Methods say SelectIntegrationFeatures(nfeatures = 3000); the Table S2 sheet and note say the 3,000 features came from SCTransform | paper §Data Integration; Table S2 sheet 2 |
| B Step 7 | Marker sets compared, boxplot display, procedure, seed; whether step 6 cut-offs apply within subsets marked UNSPECIFIED | Fig. S4 legend; paper §Jaccard |
| B Step 10 | Unit: per-sample layer means, n = 3 per group; log2FC = log2(mean AD / mean CT), reproducing 1.336 | Fig. S6B legend; Table S5 |
| B Step 11 | Pooling: unweighted mean of per-sample layer means; correlation per cell type across six layers, all seven r reproduced; discrepancy with the Results wording and astrocyte r 0.997 against 0.9668 | paper §Statistical analysis; Table S5 |
| B Step 12 | Procedure; whether pathology classes were summed marked UNSPECIFIED | paper Results; SI list |
| B Step 13 | Spot-level unit source; Table S6 threshold check | paper Results; §Statistical analysis; Table S6 |
| B Step 14 | Discrepancy extended: Methods' GeneRatio encoding against the legend's overlap/term-size axis (Enrichr's Overlap field); inference only | paper §DEG and GO; Fig. 4B legend |
| B Step 15 | Tool changed to Fisher's exact test, implementation UNSPECIFIED (GeneOverlap kept on step 19 only); BH family per list over 2 tests; significance from §Statistical analysis (P < 0.05); universe back-calculation does not fit one universe | Fig. 4A legend; Table S6; §Statistical analysis |
| B Step 16 | Table S7 check (7,699 rows; min log2FC 0.2500; max p_adj 0.0450); procedure | Table S7 |
| B Step 19 | BH family per list over the 8 modules; output format | Table S8 |
| B Step 21 | power = 3 (inferred, not stated) replaced by UNSPECIFIED | paper §WGCNA |
| B Step 22 | Fig. S8B added; procedure; "see C7" corrected to "see R18" | Fig. S8B and 5B legends |
| B Step 23 | Input: AD sections only, pathology plus levels 1–3 | Fig. S8C legend; Discussion |
| B Step 24 | Fig. S9 heatmap parameters; procedure | Fig. S9 legend; Results |
| B Steps 3, 18, 20 and others | Seed, Figure and Input lines | — |
| C R1 | 8,377 UMIs/spot not reproduced from Table S2 (mean of sample means 8,807; pooled 8,847) | Table S2 |
| C R6 | Astro L1 range corrected to 0.21–0.32 in all five samples with L1 | Table S5 |
| C R10 | RBFOX3 claim qualified: not in the 1,008 list; test UNSPECIFIED | Discussion; Table S6 |
| C | R21 (r = 0.80, p = 0.0002), R22 (pathology spot counts, Table S9) and C7 (DEG reliability) added | Fig. S11; SI list |
| D | Traceability entries for steps 15, 21, 9, 10/11 and the supplement-sourced trunk parameters; GEO file inventory added to the unresolved list | — |

Each was checked against its source. All values were confirmed: the Table S2 spot, UMI and noise counts (25,293; 245; 8,807 and 8,847); the Table S5 WM microglia log2FC (1.336), the astrocyte L1 pooled mean (0.2682) and the seven r values; the Table S6 bounds (min avg_log2FC 0.2500, max p_val_adj 7.1e-42, down max −0.2519; C1QB 1.06; RBFOX3 absent) and the BH-per-pair pattern (Brokaw DOWN 0.0321 → 0.0642; Mathys DOWN 0.2847/0.3576 → 0.3576/0.3576); the Table S7 per-layer and layer-specific counts and bounds; the Table S8 module sizes (840 genes) and BH pattern (Green 0.1146 → 0.4585); the paper wording for steps 11, 14, 15, 21 and 25 and the Fig. S6B, S8 and S11 legends. Nothing was reverted.

Further changes made in this pass:

- Output lines added to the B blocks of steps 8, 10, 11, 12, 14, 15, 18–25, and Input lines to steps 18, 19 and 20, which lacked them.
- Step 15 line in section A: "adj p ≤ 0.05" changed to "adj p < 0.05", to match the reviewer's move of the ≤ rule to step 19.
- Section D: the first-draft traceability entry attributing GeneOverlap 1.26.0 to step 15 marked as superseded by the reviewer's move.
- Section C: C6 placed before C7.

Unresolved, as reported:

- Table S9 (Additional file 10) not supplied: no pathology and level spot counts, no pathology DEGs or GO results; the step 24 pseudo-bulk unit, test and thresholds stay unresolved.
- Tables S1 and S4 not supplied.
- Steps 4–5: SCTransform arguments; anchor dims; npcs; FindNeighbors dims; clustering resolution and algorithm; seeds.
- Steps 13/16: assay (SCT, RNA or integrated) and test name.
- Steps 14/18: clusterProfiler or Enrichr; gene universe.
- Steps 15/19: gene universe; back-calculation from Table S6 does not fit one universe.
- Step 9: cell2location version, N_cells_per_location, detection_alpha, spatial-model epochs, batch keys.
- Step 17: expression matrix; soft-threshold criterion; flashClust method; minClusterSize.
- Steps 21–23: graph weighting; connectivity measure; edge threshold. No hub-gene lists supplied.
- R1: the basis of 8,377 ± 1,482 UMIs per spot.
- Step 0: the GEO deposit's file list; the manual layer and pathology labels (steps 2–3) are not in GEO.

Verdict, as reported: **Insufficient.** The trunk depends on manual layer and pathology spot labels (steps 2–3) made from non-deposited IF images. The pathology-DEG step (24), the main result for Fig. 6, has no recoverable method (pseudo-bulk unit, test, thresholds), and its results table (S9) was not supplied. The clustering, integration and DE assay settings are also unstated. The remaining steps (global and per-layer DE, overlap tests, WGCNA module sizes, deconvolution summaries) are recorded well enough to score an attempt against.

## Rubric sync

- T13 updated to the reviewed step 15 (Fisher, implementation not stated, BH per list over its two tests, adj p < 0.05).
- R15 updated to list the significant and non-significant overlaps of Table S6 in full.
- Added R21 (pathology spots concentrated in layers II–V; from C R9), R22 (Visium against RNAscope; from C R21), C5 (conserved layer markers; from C C1), C6 (layers II–V carry most pathology; from C C6) and C7 (DEG reliability; from C C7).
- C R22 (pathology spot counts per class) has no row: its numbers are in Table S9, which was not supplied.
- Notes updated: attemptable rows from GSE220442 alone are T1–T11, P1–P9, R1–R11, C1, C2 and C5; R22 and C7 need RNAscope counts; R21 and C6 need pathology labels; branch rows extended accordingly.
- Final counts: 14 T, 10 P, 22 R, 7 C.

## Leak check

Run on the final background.md:

- L136 "Spatial transcriptomics of AD mouse models has described a plaque-induced gene (PIG) network and an oligodendrocyte gene (OLIG) response (Chen et al. 2020, Cell 182:976). Spatial transcriptomics has also described regionally differentially expressed genes in AD mice (Navarro et al. 2020)." Flag: "differentially expressed". Kept: both references are cited in the paper's Introduction for these findings in mice; this is prior work, not this paper's result or method.

No other lines flagged.

## UNSPECIFIED parameters

65 parameters across section B (64 occurrences of the word in the whole file).

- Step 0 (input): whether the deposited matrices are filtered or raw and whether the spatial folders are deposited.
- Step 4 (SCTransform): individual arguments ("default settings" only); any spot QC beyond the manual noise removal; seed.
- Step 5 (integration and clustering): PrepSCTIntegration and FindIntegrationAnchors arguments; anchor dims; RunPCA npcs; FindNeighbors dims; FindClusters resolution; clustering algorithm; seed.
- Step 6 (conserved markers): DE test name; assay or slot; meta-p combination method (Tippett cited only); the rule for choosing the heatmap genes from the 52 markers.
- Step 7 (Jaccard, branch): significance test settings; whether the step 6 cut-offs apply within subsets.
- Step 8 (module scores, branch): preprocessing of the external Visium datasets; seed.
- Step 9 (cell2location): version; RegressionModel batch or covariate keys; Cell2location batch_key; N_cells_per_location; detection_alpha; Cell2location max_epochs; proportion definition; the high/low split in Fig. 3A; seed.
- Step 10 (two-way ANOVA, branch): post-hoc or multiple-comparison test.
- Step 12 (pathology per layer, branch): counting tool; whether the three pathology classes were summed.
- Step 13 (global DE): assay or slot.
- Step 14 (GO): gene universe; OrgDb and keyType; ordering for the top 20 terms.
- Step 15 (overlap): implementation and version; universe size; mouse-to-human symbol mapping.
- Step 16 (per-layer DE): assay; which genes appear in Fig. 4C.
- Step 17 (WGCNA): expression matrix; pickSoftThreshold criterion; flashClust method; cutreeDynamic minClusterSize; cutreeDynamic method; seed.
- Step 18 (module GO): background.
- Step 19 (module overlap, branch): genome size.
- Step 20 (MA plot): tool; normalisation; selection rule for the four modules.
- Step 21 (hub genes): power, networkType and TOMType for the within-module TOM; graph weighting and mode.
- Step 22 (co-expression): connectivity measure among hub genes; edge display threshold.
- Step 23 (distance levels, branch): connectivity measure and edge threshold (as step 22); seed.
- Step 24 (pathology DEGs): tool; pseudo-bulk aggregation unit; test; thresholds; selection rule for the 14 genes in Fig. S9.
- Step 25 (RNAscope correlation, branch): Visium fold-change definition; which probes and cell types or layers contribute a point.

## Paper-versus-code discrepancies

There is no code, so these are internal inconsistencies within the paper.

- **GO enrichment tool (steps 14, 18, 24).** Methods say clusterProfiler 3.18.0 enrichGO (BP). The Fig. 4B and 5A legends say Enrichr. The legends' x-axis (overlap over term size) matches Enrichr's Overlap field, not enrichGO's GeneRatio, so the figures appear to follow Enrichr; this is an inference.
- **Integration features (step 5).** Methods attribute the 3,000 features to SelectIntegrationFeatures; the Table S2 sheet says they came from SCTransform. Both give 3,000 genes; which the figures used cannot be told.
- **DE thresholds (step 13).** Methods say FindMarkers "default parameters" and adj p < 0.05; the Fig. 4B legend adds logfc.threshold 0.25 and Bonferroni. Consistent: these are the Seurat 4 defaults. Table S6 follows them.
- **Pathology DEGs (step 24).** The Fig. 6A legend says "pseudo-bulk level"; the Methods describe only FindMarkers on spots. Which applies to Fig. 6 is unknown (Table S9 not supplied).
- **pciSeq correlation (step 11).** The Results say coefficients were computed "across all cell types for each layer"; Table S5 computes them per cell type across layers, and the reported r and p follow the table. The text gives astrocyte r = 0.997; the table (and recomputation) gives 0.9668. The table appears correct.
- **Supplement numbering.** The Results cite deconvolution as "Additional file 5: Table S4" and pathology proportions as "Additional file 6: Table S5"; the Supplementary Information list says the reverse. The supplied MOESM6 holds the deconvolution.
- **Fig. 5A legend.** Cites "Fig. S5" for WGCNA; Fig. S7 is meant.
- **"14 published datasets".** These are 20 gene lists, because several datasets are split into up and down lists (Tables S6 and S8).
- **UMIs per spot (R1).** The Results' 8,377 ± 1,482 is not reproduced from Table S2 (8,807 or 8,847).

## For the user

- background.md section 6 keeps "Layers II–VI are not separated by sharp transcriptional boundaries", which overlaps result R2 (clusters resolve WM but not the grey-matter layers) and rubric row R1. Decide whether to remove it.
