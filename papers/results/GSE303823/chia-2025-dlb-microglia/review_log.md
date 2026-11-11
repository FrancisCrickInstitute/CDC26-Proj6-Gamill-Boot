# Review log: chia-2025-dlb-microglia

## Missing supplements

- None of the cited supplements is missing. The paper cites Additional file 1 (Tables S1–S10, supplied as `13073_2025_1519_MOESM1_ESM.xlsx`) and Additional file 2 (Figs S1–S10, supplied as `13073_2025_1519_MOESM2_ESM.docx`). There is no Supplementary Methods or Note; the Methods are in the main text.
- Not supplied and not a supplement: the per-series deposit inspection notes (`data/GSE303823/background.md`, linked from `data_readme.md`) were not available, only the summary row. Exact metadata column names, group-label spellings and any stated reference genome are therefore not recorded in `background.md` section 5.
- Inputs the code reads that are not in the repository: `rna_annotated.rds` (the integrated, clustered object behind every figure), `../../data/rna_list.rds`, the renamed `01_DEG_*` files, `05_DLB_selected.txt` / `05_PDD_selected.txt` (hand-picked GO terms for Fig. 2e) and the published DEG lists in `pub/`.

## Equations not converted

None. The paper has no typeset equations; the supplementary file has only figure images and legends.

## Background reviewer

Edits applied as given; no removed text was restored.

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 3 | "Age at death did not differ significantly between the dementia groups and NCI (Table S2; p > 0.999, 0.064 and 0.179 for AD, DLB and PDD)." | "Age at death did not differ significantly between the dementia groups and NCI (Table S2)." | 5 (p-values) |
| 5 | "These are the nuclei the authors retained after their own filtering;" | removed (the dimensions 87,470 x 33,538 are kept as a property of the deposit) | 5 (post-filtering count framed as authors' result); 3 (implies a filtering step) |
| 5 | "a cell-type label column with eight major types" | "a cell-type label column" | 5 (number of populations found) |
| 5 | "The paper compares some findings with previously published human cortex single-nucleus datasets and differential-expression results (for example Lau et al. 2020 ...). None of these is supplied." | "Previously published human cortex single-nucleus datasets and differential-expression results exist (for example Lau et al. 2020 ...). None of these is supplied." | 3 (reveals a comparison step) |
| 5 | "RNA in situ hybridisation, immunohistochemistry, RT-qPCR, western blots, a LRRK2-G2019S transgenic mouse model and a human microglial cell line were used for wet-lab validation. They produce no sequencing data." | "The paper also reports wet-lab experiments. They produce no sequencing data." | 5 (the choice of validation systems, notably a LRRK2-G2019S model and a microglial cell line, signals which findings were validated) |
| 6 | "The number of nuclei recovered differs greatly between donors; several donors contribute only a few hundred nuclei, so some cell types are sparsely represented in some donors." | "The number of nuclei recovered differs between donors, so some cell types may be sparsely represented in some donors." | 5 (per-donor post-filtering counts) |
| 8 | "Cell-type composition should be reported per donor, not pooled across donors, so that group comparisons rest on donors." | "Cell-type composition should be reported per donor." | 4 (sets the unit of analysis for the composition comparison) |

**Gaps reported**

- Section 5 no longer says whether the deposited object has been quality-filtered. The agent has the per-nucleus quality metrics columns and can inspect them, but it may not know whether to apply its own QC. The orchestrator should decide whether "the deposit is already filtered" is a property of the deposit that may be stated without the count framing.
- Section 5 names the deposit format as a Seurat v4 object. I kept it because it describes the file the agent will hold (allowed by the section 5 exception), not a tool choice.
- Section 4: read length and sequencing depth are not stated (already noted in the file).

**Action on gaps:** none filled. None of the three stops the agent attempting a section 1 deliverable: the deposit's per-nucleus quality metrics are present for the agent to judge, the deposit format is kept as a description of the file, and read length and depth are not in the paper.

**Possible retrofitted prior knowledge reported**

- Section 7, "Microglial phagocytic receptors and MSR1": MSR1 expression in microglia, its Aβ/α-Syn ligands, and especially "In multiple sclerosis, MSR1 takes part in early myelin uptake by microglia, and MSR1 knockout attenuates demyelination". Together with hypothesis 3 in section 1 and deliverable 5 (microglial state bearing on myelin clearance; receptor genes changing with disease), this has the "X regulates Y, and Y marks a state of interest" shape with X = MSR1 and Y = microglial myelin clearance. It could be the headline. Check that it comes from the Introduction.
- Section 7, "Microglia and oligodendrocytes": the microglia-oligodendrocyte interplay and myelin debris clearance. This may come from the Discussion rather than the Introduction.
- Section 1, hypotheses 2 and 3: they name MSR1 and receptor-regulated myelin clearance. They are stated as open questions, so I kept them, but check that the paper framed them before the results.
- Section 7, marker table: listing ependymal cells (FOXJ1) and "Endothelial cells and pericytes" as a joint row may reflect the authors' final cell-type set rather than a generic cortex marker list. Check.
- Section 7, "The DISCO database collects annotated single-cell reference data": DISCO also provides annotation tooling. If the authors annotated with it, this sentence points at their choice. It is kept as a reference that exists.

No further method or result content found

**Action on flagged prior knowledge** (checked against where paper.md first cites each item):

- MSR1 paragraph in section 7, including the multiple sclerosis / EAE sentence: first cited in the Introduction (refs 32–45, p. 2–3). Kept.
- "Microglia and oligodendrocytes" paragraph: the interplay sentence ("bearing on myelin integrity, neuroinflammation and synaptic dysfunction") is first cited at the start of the Results section "Identification of a distinct state of microglia" (refs 54–56), after the shared microglia–oligodendrocyte DEG finding. Removed. The sentence that microglia clear myelin debris during development and in demyelinating disease comes from the Introduction (refs 29–31) and was kept; the paragraph heading now reads "Microglia and myelin".
- Hypotheses 2 and 3 in section 1: both stated in the Introduction (p. 2–3, "the involvement of microglia in receptor-regulated myelin clearance in AD, DLB, and PDD remains unclear"; "it is hypothesised that MSR1 might contribute to DLB and PDD"). Kept.
- Marker table: ependymal cells first appear in paper.md as a Results finding (eight major types, CFAP54), not in the Introduction. The "Ependymal cells | FOXJ1" row was removed. The joint "Endothelial cells and pericytes" row, which mirrored the authors' label, was split into separate generic rows for endothelial cells and pericytes with the same markers.
- DISCO sentence: DISCO is cited only in Methods (as the annotation reference), not to interpret a finding. Kept as a reference that exists (boundary.md, Tabula Muris case).

## Ground-truth reviewer

**Additions and corrections (as reported, all checked against the cited source):**

- B Step 0: added Figure/Path lines; added "Script order" note: `01_preprocess.R:27-34` already reads `rna_annotated.rds`, so the annotated object predates the revision scripts; `03_integration.R:15` loads `../../data/rna_list.rds`, not the `02_rna_list_singlet.rds` that `02_DoubletFinder.R:57` writes.
- B Step 3: pK citation narrowed to `02_DoubletFinder.R:25` (sweep at 15-22). FindClusters resolution → UNSPECIFIED (tool default 0.8). Added the per-sample SCTransform/RunPCA/RunUMAP preprocessing (`01_preprocess.R:18-20`). scDblFinder "defaults" → UNSPECIFIED (tool defaults).
- B Step 4: SCTransform "defaults" and NormalizeData scale factor → UNSPECIFIED (tool default LogNormalize, 10,000).
- B Step 5: SelectIntegrationFeatures "default (3000)" → UNSPECIFIED (tool default 3000). Discrepancy extended: ref. 108 is the authors' FastIntegration preprint, and every script loads `library(FastIntegration)` (`03_integration.R:5`) without calling it.
- B Step 8: test "default (Wilcoxon)" → UNSPECIFIED (tool default "wilcox"). Recorded that the Fig. 1c DotPlot uses an undefined object `rna.sub` (`05_Figure1.R:99`). Added the dot-colour definition (Fig. 1c legend).
- B Step 9: added that the Fig. 1e and S3a–g box plots use all 20 donors (exclusion at `05_Figure1.R:60` is commented out). Recorded the duplicated AD-vs-CTRL comparison (line 79). The stat_compare_means method and the pheatmap clustering are now UNSPECIFIED with their tool defaults.
- B Step 11: added a step-by-step procedure (`08_deg_MAST.R:16-40`) and min.pct UNSPECIFIED (tool default 0.1). Discrepancy added: the paper names FindAllMarkers, but the code calls FindMarkers once per cell type.
- B Step 12: Discrepancy rewritten. Under `~ 0 + group`, DESeq2's documented `results()` default tests the last coefficient (the group mean against zero), not subtype vs CTRL. The tables look like a contrast and may come from another script version (they are read from the renamed `01_DEG_*` files). Also recorded that the unused BH `adjust.p` (`07_DEG_bulk.R:46`) differs from the tables' `p_adjust_bulk`, which is DESeq2's `padj` (`10_DEG_summary.R:35`).
- B Step 13: added a procedure line and a Seed line.
- B Step 14: added the Fig. 2a construction (lines 16-65), the Fig. 2b/S5 Venn keys (71-94, 154-185) and the Fig. S4 Venn (`09_DEG_compare.R:16-64`). Added the full Fig. 2c procedure (97-150) with tie analysis: 17 genes occur at least 5 times and 30 tie at 4, so the top-30 cut depends on tie order. Fig. 2d now records the RNA re-normalisation, natural log and `scale = "column"`; its clustering is UNSPECIFIED (tool default). Added a Seed line.
- B Step 15: universe, pAdjustMethod and min/maxGSSize → UNSPECIFIED with tool defaults; readable TRUE added. Added the Fig. 2e display encoding (−ln p, GeneRatio; `12_pathway.R:137, 189-193`), the source of the Jaccard gene sets (line 145) and the unselected overview (91-118). Discrepancy added: the paper names enrichplot treeplot/dotplot, but the code uses ggplot2 and ComplexHeatmap.
- B Step 16: added Figure and Seed lines. Recorded that the code never calls enrichKEGG or bitr.
- B Step 17: added Seed. Added the Fig. 3a legend as a source for the LBD definition. The heat-map and enrichment methods for Fig. 3 are marked UNSPECIFIED.
- B Step 18: added line citations (32-38, 41-74), Seed, and the "65 %" denominator as UNSPECIFIED.
- B Step 19: resolution → UNSPECIFIED (tool default 0.8); k.param UNSPECIFIED (tool default 20). Added a procedure line, the details of the h5ad export and a note that cluster ids depend on an unseeded run.
- B Step 20: AddModuleScore defaults are now sourced to paper §Gene set scoring ("default parameters"; nbin 24, ctrl 100). Seed lines cited (68, 76).
- B Steps 21, 23, 24, 25: added the missing Tool and Seed lines. Step 23 notes that whether the gene list is the step-13 kept set is UNSPECIFIED. Step 24 adds the FeaturePlot cutoffs. Step 25 notes that the upstream steps applied to GSE157827 are UNSPECIFIED.
- A 26 / B Step 26 [code-only]: added Tool, Figure and Seed lines and five more code-only analyses: shared-gene heat map (`11_deg_plot.R:187-202`), Jaccard DEG-set overlap (203-268), all-donor DEG heat map (421-471), APOE violin (506-510) and split UMAP (`05_Figure1.R:105-110`).
- B Steps 7, 8, 9, 13, 14, 17, 18, 19, 20: versions added (Seurat 4.1.0 from the paper) or marked UNSPECIFIED.
- C R9: added the full list of most frequent genes (SYT1, FAM155A, SPARCL1 also occur 6 times), the tie structure, and 854 unique pairs / 677 genes, all recomputed from Tables S5–S7. 854 matches the Discussion.
- C R14: up/down 249/211 (Table S8). C R15: positive/negative 68/226 (Table S9; reference group not stated).
- D Traceability: code parameters on trunk steps are traced through the Data availability statement (ref. 98) and the figure filenames each script writes. Tables S5–S9 are not cited in the Results text, so they are used only as evidence. No parameters needed moving because the supplement contains only figure legends. D Least certain: added FastIntegration and the DESeq2 coefficient.

Verified against code (more than 10): `01_preprocess.R:16-17` (^MT-, >500, <5); `02_DoubletFinder.R:8` (seed 2048), `:25` (pK list), `:33-35` (0.075, pN 0.25, PCs 1:10), `:52-56` (both singlet); `03_integration.R:29-30` (rpca, dims 1:30, k.anchor 20), `:42-43` (harmony, 1:50); `04_annotation.R:48-55` (cluster map); `05_Figure1.R:88-95` (0.5, 0.05, >1, top 2), `:167` (four donors excluded); `07_DEG_bulk.R:34/79/126` (>3, >1, >1), `:37` (~0+group), `:51` (p<0.05); `08_deg_MAST.R:22, 31, 39` (>30, MAST + sex/sample + 0.5, 0.05); `10_DEG_summary.R:39-44`; `11_deg_plot.R:111` (top 30); `12_pathway.R:25, 34-36, 48, 175`; `14_MIM_identification.R:28-30, 34, 55, 60-62, 68, 84-86`. All matched the file. Recomputed DEG counts, directions, cell-type splits, MAST p_adj maxima (all < 0.05) and MSR1/HSPA1A values from Tables S5–S9; all matched.

**Unresolved items (as reported):**

- Integration actually used for the published object (scVI per the paper; rPCA/Harmony tried in the code; FastIntegration loaded but not called). `rna_annotated.rds` is not built in the repository. Looked in: all 15 scripts and paper refs 107/108.
- Clustering parameters for the 47-cluster solution (step 6): the code for it is not in the repository.
- Which DESeq2 coefficient produced the bulk columns in Tables S5–S9 (step 12). The `01_DEG_*_bulk.txt` intermediates are not in the repository.
- Code for Fig. 1c's plotted object (`rna.sub` undefined), Fig. 3 (LBD and DLB vs PDD), Fig. 4c–g and the violins in 4h–i, Fig. S3h–r, Fig. S8, CellChat, KEGG and the diffusion map.
- The manual GO term lists `05_DLB_selected.txt` / `05_PDD_selected.txt` and the published DEG lists in `pub/`. Neither is in the repository.
- The denominator of the "65 % overlap" (Fig. S6) and of the Fig. 4d proportion.
- The Cell Ranger reference (inferred to be GRCh38 2020-A/3.0.0 from the 33,538 genes only).

**Verdict (as reported):** Insufficient. The integration and clustering that produced the published embedding, cluster ids and cell-type labels (steps 5–6) are not reproducible: the paper names scVI, the code tries rPCA and Harmony, and the object every downstream script loads is built outside the repository. Fig. 3, the Fig. 4d–g analyses and the manual GO term selection also have no code or parameters. The DE trunk (steps 11–15), working from the deposited labels, is recorded well enough to repeat and to score.

**Checks of the reviewer's changes.** Every cited code line was opened and matched (`01_preprocess.R:14-34`, `02_DoubletFinder.R:8-57`, `03_integration.R:5-54`, `05_Figure1.R:58-110`, `07_DEG_bulk.R:25-52`, `08_deg_MAST.R:16-40`, `10_DEG_summary.R:30-46`, `11_deg_plot.R:105-115`, `12_pathway.R:23-50, 135-150, 185-195`, `14_MIM_identification.R:20-100`). The paper statements it cites (MAST BH < 0.01; DESeq2 with sex covariate; "all DEGs identified by DESeq2"; enrichplot treeplot/dotplot; AddModuleScore "default parameters"; Seurat 4.1.0) were confirmed in paper.md §Methods. The recomputed table values were re-derived from Additional file 1: kept DEGs AD 48 (20 up / 28 down), DLB 684 (388/296), PDD 478 (229/249); Table S8 460 (249/211); Table S9 294 (68/226); 854 unique gene–cell-type pairs, 677 genes; 17 genes at ≥ 5 lists, 30 at exactly 4; NEAT1 8, KCNIP4/DPP10/NRXN1/GPC5/MT-CO1 7, SYT1/FAM155A/HSPA1A/SPARCL1 6. All matched. No reviewer change was reverted.

**Further corrections made at this stage:**

- A step 11 said "BH-adjusted p < 0.05 in the code"; the code filters on Seurat's `p_val_adj`, which is Bonferroni (as B step 11 already records). Reworded to "Seurat's adjusted p (Bonferroni) < 0.05 in the code (BH-adjusted < 0.01 in the paper)".
- Two bare tool defaults ("NormalizeData defaults" in step 11 Input and step 19 Parameters) were replaced with normalization.method and scale.factor = UNSPECIFIED (tool default LogNormalize, 10,000).
- Missing template lines added: Input and Output for steps 14, 16, 17, 20–24 and 26; Output for steps 15, 18, 19 and 25; Parameters for steps 16 and 26. Content taken from the existing block text and the figure legends.
- Structure confirmed: sections A to D in order; every A step 1–26 has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines; step 0 has the template's Input fields.

**Rubric sync.** P9 now names Bonferroni for the code threshold; P15 records the resolution as UNSPECIFIED. R6, R7, R11 and R12 carry the recomputed up/down counts and most frequent genes. New rows: T14 (cell-type marker genes, step 8), T15 (DE summaries, step 14), P17 (pseudobulk aggregation, step 12, code-only), P18 (signature gene sets, step 20), P19 (number of most frequent DEGs in the heat map, step 14), R20 (agreement of the two DE methods, ground-truth R8). Notes updated: attemptable rows are T3–T15, P4–P19, R1–R20, C1–C5; P17 added to the code-only list.

## Leak check

`check_leaks.py` on the final background.md flagged 5 lines; all kept.

- L18 "differentially expressed" (deliverable 2): scope statement in the authors' terms. Kept.
- L43 "did not differ significantly" (age at death, Table S2): a cohort design fact, not an analysis result; the p-values were removed by the background reviewer. Kept.
- L83 "Seurat object format written by version 4": the deposit's own file format. Kept.
- L88 "the cluster assignments": names a deposit column in order to forbid its use. Kept.
- L101 "though not significantly" (age difference): cohort design fact. Kept.

## UNSPECIFIED parameters

79 occurrences of UNSPECIFIED in the final ground_truth.md (76 after the ground-truth review, 3 added above). By step:

- Step 1 `[upstream]`: reference genome and annotation (33,538 genes suggests GRCh38 3.0.0, inference only); intronic reads; expected cells.
- Step 2 `[upstream]`: UMI threshold.
- Step 3 `[upstream]`: DoubletFinder and scDblFinder versions; FindClusters resolution for the homotypic model; per-sample SCTransform arguments and RunPCA npcs; scDblFinder arguments.
- Step 4: SCTransform arguments; NormalizeData method and scale factor; seed.
- Step 5: scVI version; scVI architecture, epochs, likelihood; SelectIntegrationFeatures nfeatures; seed.
- Step 6: k, resolution, algorithm; seed.
- Step 7: CELLiD and DISCO release; seed.
- Step 8: test.use; assay; which nuclei Fig. 1c plots (`rna.sub` undefined).
- Step 9: ggpubr/pheatmap versions; Fig. 1e test method; Fig. 1d scaling and clustering.
- Step 10 (branch): tool; method, reference version, thresholds; seed.
- Step 11: MAST version; NormalizeData method and scale factor; min.pct.
- Step 12: DESeq2 version.
- Step 13: base R version.
- Step 14: plotting package versions; Fig. 2c clustering; Fig. 2d clustering.
- Step 15: clusterProfiler and org.Hs.eg.db versions; universe; pAdjustMethod; min/maxGSSize.
- Step 16 `[paper-only]`: version; input lists; all parameters.
- Step 17 `[paper-only]`: tool and version; DLB-vs-PDD reference level, heat-map construction, Fig. 3c enrichment method and all other parameters; seed.
- Step 18 (branch): VennDiagram version; denominator of the "65 %" overlap.
- Step 19: NormalizeData method and scale factor; resolution; k.param; contaminant-cluster criteria; seed.
- Step 20: diffusion map.
- Step 21 `[paper-only]`: tool and version; denominator; test.
- Step 22 `[paper-only]`: CellChat version; database, min.cells, projection, thresholds; seed.
- Step 23 `[paper-only]`: tool and version; whether the list is the step-13 kept set; other parameters.
- Step 24: version beyond Seurat 4.1.0; test for Fig. 4h marks; expression shown.
- Step 25 (branch): tool; upstream steps applied to GSE157827; seed.
- Step 26 `[code-only]`: package versions.

## Paper-versus-code discrepancies

1. Integration (step 5): paper scVI on 5000 genes, 50 latent dimensions, citing the authors' FastIntegration preprint (ref. 108); code has Seurat SCT rPCA anchors (dims 1:30, k.anchor 20) and Harmony (50 dims), loads FastIntegration without calling it, and has no scVI. All figure scripts load `rna_annotated.rds`, built outside the repository. Which the figures follow cannot be determined.
2. MAST threshold and correction (step 11): paper BH-adjusted p < 0.01; code Seurat `p_val_adj` (Bonferroni) < 0.05 with a 0.5 log2FC prefilter. Tables S5–S9 follow the code (MAST p_adjust up to 0.049). The paper names FindAllMarkers; the code calls FindMarkers per cell type.
3. DESeq2 model (step 12): paper includes sex as a covariate; code design is `~ 0 + group` with no sex term, and `results()` without a contrast would test the last coefficient against zero rather than subtype vs CTRL. Pseudobulk in the code is the rounded per-donor mean of normalised expression, not summed counts (not in the paper). The tables look like a subtype-vs-CTRL contrast and may come from another script version; not resolvable.
4. Combination rule (step 13): paper keeps all DESeq2 DEGs plus MAST |log2FC| > 1; code keeps genes found by both methods plus MAST |log2FC| > 1. Tables S5–S7 and the counts 48 / 684 / 478 follow the code.
5. Fig. 2a legend threshold "log2 FC > 1, FDR < 0.01" matches neither the Methods nor the code.
6. Fig. 2c (step 14): text says top 50 most frequent DEGs (27 consistent); code takes the top 30, with the cut falling inside a 30-gene tie. Figure presumably follows the code.
7. Fig. 1d (step 9): legend says donors with > 200 nuclei; code drops PDD_1, PDD_2, PDD_4 and DLB_4 by name (every donor has > 200 nuclei in Table S1). Figure appears to follow the code.
8. GO display (step 15): paper says enrichplot treeplot or dotplot; code draws Fig. 2e with ggplot2 and a Jaccard/ward.D2 term clustering and never calls enrichplot. Figure appears to follow the code.
9. KEGG (step 16): paper describes enrichKEGG after bitr; the code never calls either, and no figure shows KEGG results.
10. Nuclei count: Fig. 1b and Table S1 total 90,733; Results text and the GEO deposit 87,470.
11. Sample naming: Tables S1 and S3 list DLB_7 and no DLB_6; the Results text discusses DLB_6.
12. MSR1 in AD: the paper says MSR1 is up in AD microglia (Fig. 4h); MSR1 is not in the AD DEG table (Table S5) and AD microglia have one DEG. HSPA1A in AD oligodendrocytes has MAST log2FC 0.93 but is not kept.
13. Annotation (step 7, code observation): `04_annotation.R` labels every unassigned cluster "Inhibitory neuron"; five of six DLB donors have almost no excitatory neurons and 32–59 % inhibitory neurons in Table S1. The DLB excitatory-loss and inhibitory-neuron DEG findings may partly reflect this.
14. Fig. 4g legend says DLB microglia vs NCI; the text says microglia in dementia subtypes vs NCI. No code.
15. Fig. 1e box plots use all 20 donors (the exclusion line is commented out), while Fig. 1d excludes four; the comparison list repeats AD vs CTRL.

## Paper-versus-code annotation (2026-11-11)

Steps tagged `[paper≠code]` in ground_truth.md section A, each with a "Paper vs code" line in section B; affected rubric rows tagged and their Expected cells rewritten as "Paper: … Code: … Figures follow: …". Points, row ids and step numbers unchanged. Within-paper inconsistencies (items 10–12, 14, 15 above) and the code-only annotation default (item 13, on which the paper is silent) are not tagged.

- Step 4 (no rubric row): paper 2000 vst variable features per sample; code SCTransform per sample with no per-sample vst call. Not in the list above; found on re-reading the step block.
- Step 5 — T3, P5: integration, paper scVI (5000 genes, 50 dims); code rPCA (dims 1:30) and Harmony (50 dims); figures undeterminable.
- Step 9 — R5: Fig. 1d donor set, paper all donors with > 200 nuclei (all 20); code drops four donors by name; figure follows code.
- Step 11 — P9: MAST threshold, paper BH p < 0.01 via FindAllMarkers; code Bonferroni p < 0.05 via FindMarkers; tables follow code.
- Step 12 — P7, P11, P17: DESeq2, paper sex covariate and subtype vs NCI; code `~ 0 + group`, no sex, `results()` default coefficient, pseudobulk as rounded mean of normalised data; undeterminable.
- Step 13 — P13, R6: combination rule, paper all DESeq2 DEGs plus MAST |log2FC| > 1; code both methods or MAST |log2FC| > 1; tables and counts follow code. The Fig. 2a legend threshold (log2FC > 1, FDR < 0.01) is recorded in the same line.
- Step 14 — P19, R7: Fig. 2c, paper top 50; code top 30; figure presumably follows code.
- Step 15 (no rubric row): GO display, paper enrichplot treeplot/dotplot; code ggplot2 with Jaccard/ward.D2 clustering; figure follows code.
- Step 16 (no rubric row): KEGG in the paper, never called in the code; no figure.

Rubric rows whose tolerance did not already say how each side is treated gained "Either side scores full pending the user's decision." (T3, P5, P7, P11, P17, R5, R6). P9, P13, P19 and R7 already accepted either side and were left as they were.
