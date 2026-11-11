# Review log: nascimento-2024-temporal-lobe-neurons

Both reviewer passes ran as independent agents; their edits were checked and applied as recorded below.

## Missing supplements
- Supplementary Table 1 (case list: donor ages, sex, post-mortem interval, which donor gave which snRNA-seq sample) — cited in §Collection of human tissue and §Tissue processing for snRNA-seq; not supplied. The background's sample table was therefore built from the sample names in the code and the age levels in `1.merging.rmd`; the interpretation of the `-g1`/`-g2` suffixes as the two wells of the five-donor multiplexed run is an inference from the Methods and should be checked against the GEO sample descriptions.
- Supplementary Table 2 (macaque specimens; antigen retrieval) — not supplied; wet-lab only, no effect on the ground truth.
- No Supplementary Information PDF (no Supplementary Note/Methods are cited for analysis steps; the Methods in the PDF are complete enough).
- Supplied: MOESM5 (antibodies), MOESM6–MOESM10 (Suppl. Tables 4–8).

## Equations not converted
- None: the methods contain no typeset equations.

## Code availability
- https://github.com/massisnascimento/ECstream cloned at 5d4326f (default-branch HEAD on 2026-11-11; not pinned by the paper). See code/SOURCES.md.
- Missing from the repository: the EC-stream-only analysis (`../ec_stream/stream.exp.v5.rds` and its Monocle object, Figs. 4–5); the code that created the major cell-type labels `all.exp_type`; `mature_interneurons.RData`, `cells_in_each_lineage.Rdata`, `protein_coding_genes` files; the QLF code for Suppl. Tables 5–6; all upstream QC (SoupX, DoubletFinder, freemuxlet, DropletQC), which happened before the GEO deposit.
- README links `.qmd` notebooks; the repository holds `.rmd`. Notebook relative paths (`../3.label_transfer`, `../4.monocle`, `../6.wgcna`) do not match folder names; harmless for reading.

## Background reviewer

### Changes made by the reviewer
| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 4 | "The oligo labelling was insufficient to separate all donors from snap-frozen tissue, so donor identity of each nucleus was assigned from natural genetic variation; donors were matched to samples by the oligo counts within each genetically defined donor group." | "Donor identity of each nucleus in the multiplexed run was assigned by the authors before deposit (section 5)." | 3, 5 (demultiplexing strategy and its outcome) |
| 5 | "and possibly cluster, lineage or label-transfer columns." | "and possibly further annotation columns." | 3 (names a label-transfer step and a lineage analysis) |
| 6 | "Sex-chromosome genes (for example XIST, TSIX, UTY, USP9Y, NLGN4Y, TTTY14) vary with donor sex" | "Sex-chromosome genes (for example XIST and Y-linked genes) vary with donor sex" | 3 (the specific six-gene list reads as the authors' exclusion list) |
| 6 | "Interneurons are a minority of nuclei in each sample, and the stream sample contains many non-neuronal cell types." | removed | 5 (composition result; deliverable 1 asks for the stream sample's cell types) |

### Gaps and notes reported by the reviewer
- Section 1, paragraph 2 states a histology result from the same study (chains of DCX+ PSA-NCAM+ cells forming the "EC stream"). Kept because it defines the sampled region and the sample name, but it is the paper's own finding, and "chains" presupposes migration. The checker should decide whether to soften it to "a region between the lateral ventricle wall and the EC, rich in DCX+ PSA-NCAM+ cells, was microdissected".
- Section 4: with the demultiplexing description shortened, nothing explains why the per-donor -g1/-g2 split exists beyond "assigned by the authors". Section 6 covers this enough for analysis.
- Section 5 keeps "ambient-RNA-corrected", "after their own quality control and removal of doublets" and "roughly 125,000 nuclei" under the deposit exception. These describe the files as delivered and are needed so the agent does not redo QC on non-integer data.
- Section 1, deliverable 6 ("groups of co-expressed genes") points towards a class of method (gene modules) but names no tool. Kept as biological phrasing.

No further method or result content found

### Action on gaps
- No gap stops the agent attempting a deliverable in section 1. Every dataset the deliverables use (the 21 GSE199762 matrices, the Allen/SEA-AD MTG reference and the Fang et al. MERFISH reference) is described in section 5. No text was added.
- Section 1, paragraph 2 (the histology finding that defines the EC stream) was left as written. The user should decide whether to soften it, as the reviewer suggests.

### Flagged prior knowledge: where paper.md first cites it
| Item | First cited | Decision |
|---|---|---|
| Fang et al. 2022 MERFISH, "including LAMP5 populations at different depths" (section 7, laminar organisation) | Ref. 24, first cited in Results (paper.md line 139), when the dataset is used as a label-transfer reference after the stream cells were placed on the LAMP5 route | Bullet removed from section 7. The dataset itself stays in section 5 as public reference data, without the LAMP5 clause |
| SCGN in immature CGE-derived interneurons (Alzu'bi & Clowry 2020) | Ref. 19, first cited in Results (paper.md line 79), to interpret SCGN staining in the stream | Sentence removed from section 7 |
| DCX+ cells in cortex layer II and amygdala from infancy (Li et al. 2023) | Ref. 15, cited in the Introduction (paper.md line 14) | Kept |
| "Mature neurons: synaptic genes such as GABRB2" | GABRB2 first appears in Results (paper.md line 131), describing the maturation continuum found in the data | Bullet removed from section 7 |

## Ground-truth reviewer

### Additions and corrections
**Section A**
- A12: removed the step-level [code-only] tag. The five immature identities are in the Results (paper line 131, Fig. 6d). Only the mapping from clusters to identities is code-only (2.label_transfer.rmd:425-449). The B header was changed to match.
- A21: added the ED Fig. 13i top-25 superficial/deep heat map to the branch step and its branch tag (ED Fig. 13i legend; 6.figures.rmd:859-917).

**Step 0**
- Corrected the load line citations from 1.merging.rmd:47-96 to :52-92 (download) and :96-105 (ReadMtx/CreateSeuratObject). Noted that no min.cells/min.features filter is applied.
- Corrected the citations for the `all.exp_type`, `stream_highlight` and `dec_highlight` usage from :198/245/286 to :152/205/327.

**Steps 3–5 (upstream)**
- Step 3: the Reporting Summary (§Data exclusions) lists a minimum gene-count QC filter. Its value is still UNSPECIFIED.
- Step 3: DropletUtils v1.18.1 is listed in the Reporting Summary (§Software and code) and loaded at 1.merging.rmd:16, but it is never called. Its upstream role is UNSPECIFIED.
- Step 4: DoubletFinder version changed from UNSPECIFIED to v2.0.3 (Reporting Summary §Software and code).
- Steps 3, 4 and 5: added Input/Output lines. Steps 3 and 5 got Seed lines.

**Step 6**
- Corrected the CGE/MGE split citation from 6.figures.rmd:89 to :90-92.
- Added [code-only] details: Fig. 4c feature plots use the SCT assay (6.figures.rmd:65-74), and how the Fig. 4d fractions are computed (:79-99).

**Step 7**
- Fig. 5d gene trends use RNA-assay log-normalised data (6.figures.rmd:141). The smoother is UNSPECIFIED. Citation corrected from :146 to :145.

**Step 8: corrected 1.merging.rmd line citations**

| Item | Was | Now |
|---|---|---|
| merge | :102 | :110 |
| NormalizeData | :113 | :121 |
| sex genes | :39, :118 | :41, :126 |
| ScaleData | :115 | :124 |
| RunPCA | :121 | :129 |
| UMAP/neighbours | :124-125 | :132-133 |
| FindClusters | :126 | :134 |
| seed comment | :250 | :236 |

**Step 8: other corrections**
- Removed the wrong claim that "ED Fig. 10 displays resolution 1". The figure code plots res 0.8 (6.figures.rmd:570) and uses it as a heat-map annotation (:645). The ED Fig. 10 legend names no clustering panel. Res 1 (1.merging.rmd:160) is an inspection plot only.
- ScaleData runs before the sex genes are removed from the variable features (:124, :126).
- Unset arguments are now recorded as UNSPECIFIED with the tool default:
  - FindVariableFeatures: vst, 2,000
  - clustering algorithm: Louvain, which the nb.html log shows ran
  - k.param: 20

**Steps 9 and 10**
- Step 9: corrected the overview feature-plot citation from :132 to :141.
- Step 10: corrected citations:

| Item | Was | Now |
|---|---|---|
| subset | :300 | :231-234 |
| reorder | :303-307 | :236-239 |
| normalise/HVG/scale | :313-318 | :246-252 |
| PCA/UMAP/neighbours/clusters | :322-324 | :255-258 |
| BuildClusterTree | :327 | :260-267 |
| UMAP flip | :335 | :269 |

- Step 10: added UNSPECIFIED with tool defaults for FindVariableFeatures, the clustering algorithm and k.param. The LogNormalize value now cites paper §Merging.

**Steps 11–13**
- Step 11: "(CCA defaults)" became "reduction UNSPECIFIED (tool default is CCA)".
- Step 13: only.pos cited (2.label_transfer.rmd:504). logfc.threshold and min.pct are UNSPECIFIED, with tool defaults 0.25 and 0.1. Added the Suppl. Table 6 header ("default FindAllMarkers()"). Added Input/Output.

**Step 14**
- Version note: "Monocle (v3)" per the Reporting Summary.
- Added [code-only]: pseudotime Inf values are set to NA (3.monocle.rmd:134). As written, the line reads from `inter.exp_step2`, so its effect is UNSPECIFIED.
- Histogram setting: position "fill".
- New Discrepancy line: the Fig. 6g top row is drawn on a `umap14_1/umap14_2` embedding (6.figures.rmd:329-374) that nothing in the repository creates. 3.monocle.rmd plots the same panels on the step-10 UMAP.

**Step 15**
- Corrected "cells in none are dropped". `extract_single_non_na` returns NA for cells with zero lineages as well as for cells with several. Both are then relabelled "Overlapping Trajectories" (3.monocle.rmd:268-283; 6.figures.rmd:469-482).
- Added a Discrepancy line: the Fig. 6h label hides the no-lineage cells; the figure follows the code.
- Added Input/Output/Seed.

**Step 17**
- Added [code-only]: Lamp5 cells with any MERFISH L3 label other than iLAMP5.1/iLAMP5.3 become NA in `inter_type2` and leave the layer comparison (4.lamp5.Rmd:65-67).
- Added Input/Output/Seed.

**Step 19**
- Added the top-10 gene sets under the paper's rule (P < 0.01), read from Suppl. Table 8 (MOESM10, sheet QLF). The Fig. 6j Results sentence points to that table.
  - Superficial: COL5A2, SGO1-AS1, HS6ST3, NDNF, SST, NR2F2-AS1, NR2F2, AC005064.1, COL21A1, PLD5
  - Deep: CDH13, IL1RAP, LIN7A, TOX, PKP2, PLCXD3, SLIT2, NTNG1, UNC13C, RASGRF2
- The scored cells are the whole step-17 subset (4.lamp5.Rmd:198-199).
- nbin and ctrl are UNSPECIFIED (tool defaults 24 and 100). Seed is UNSPECIFIED (tool default seed 1).
- Added Input/Output.

**Steps 20 and 21**
- Step 20: added an Output line.
- Step 21: added the ED Fig. 10f details (6.figures.rmd:616-651):
  - ±2 clipping and even sampling of cells
  - cell-type order from BuildClusterTree on `all.exp_type` (1.merging.rmd:223-224)
  - the input marker table is not created anywhere in the repository
- Step 21: added the ED Fig. 13i block (top 25 genes per layer, no P filter, 2,000 sampled cells from the stream and postnatal EC, ±4, ordered by pseudotime; 6.figures.rmd:859-917). Added Input/Output/Seed.

**Section C**
- R5 and R6: noted that 124,917 and 20,470 nuclei and the 14 clusters come from 1.merging.nb.html, not the paper text.
- Added R15: batch effects between the duplicate wells of the multiplexed run were minimal (Reporting Summary §Replication; step 8).

**Section D**
- Traceability (this review): the ED Fig. 13i and ED Fig. 10f settings are recorded on branch step 21. The Suppl. Table 8 gene lists stay on the trunk because the Results sentence points to the table. No trunk parameter was moved.
- Could-not-resolve list extended with the `umap14` embedding, `all.exp.markers_bycelltype`, and the DropletUtils role.

**Parameters checked against code** (all values confirmed; only the 1.merging.rmd line numbers were wrong, and they are fixed):
- 1.merging.rmd: npcs 50 (:129); dims 1:22 (:132-133); npcs 20 and dims 1:8 (:255-257); resolutions (:134); cluster counts (nb.html)
- 3.monocle.rmd: cluster_cells k 50 (:71); learn_graph nn.k, minimal_branch_len, euclidean and geodesic ratios (:75-79)
- 4.lamp5.Rmd: library size > 4e4 (:102); filterByExpr 10/20 (:107); robust = TRUE (:127, :133); n_genes 10 (:193); rescale_mid 0.5 (:205)
- 5.wgcna.rmd: fraction 0.05 (:57); k 20 and max_shared 10 (:75-76); soft power 3 (:130); n_hubs 200 (:184); seed 12345 (:32)
- 2.label_transfer.rmd: dims 1:15 (:262, :348); vst 2000 (:207-208, :310-311)
- Suppl. Table 8 (MOESM10): 809 genes, 390 up / 419 down, max P 0.0099; logFC NDNF 4.70, NCAM2 3.43, RELN 3.19, RASGRF2 −2.22, CDH13 −3.92
- Suppl. Table 7 (MOESM9): hub counts 200/142/124/56/57
- Suppl. Table 4 (MOESM6): 14 stream cell types

### Check of the additions against their sources
All code line citations, parameter values and Supplementary Table values were checked against code/ECstream/, paper.md and the supplied MOESM files, and all were confirmed. This includes:
- the 1.merging.rmd line corrections
- the CGE/MGE split and the Fig. 4c/4d code (6.figures.rmd:65-99)
- the immature-identity mapping (2.label_transfer.rmd:425-453)
- only.pos (2.label_transfer.rmd:504)
- the Inf-to-NA line (3.monocle.rmd:134)
- `extract_single_non_na` (3.monocle.rmd:268-283; 6.figures.rmd:469-482)
- the `umap14` coordinates (6.figures.rmd:329)
- the Lamp5 NA behaviour (4.lamp5.Rmd:63-67)
- AddModuleScore on the whole subset (4.lamp5.Rmd:198-199)
- the ED Fig. 13i code (6.figures.rmd:859-869)
- Reporting Summary entries for DoubletFinder v2.0.3, DropletUtils v1.18.1, Monocle (v3), the minimum gene count and the duplicate-well replication (paper.md lines 610, 638, 639)
- the five immature identities in the Results (paper.md line 131)
- the Suppl. Table 8 top-10 lists, 809 / 390 / 419 counts, maximum P 0.0099 and the logFC values (recomputed from MOESM10)

No change was reverted.

Corrections made after the check (no change of content):
- The step-21 Seed line had been left at the end of section D. It was moved into the step-21 block.
- The duplicate inline seed notes on the ED Fig. 10f and 13i lines were removed.
- In step 20, Input was put before Output.
- Row R15 was moved after R14 in section C.

Structure check: sections A to D are in template order. Every A step from 1 to 21 has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines; step 0 uses the template's input block. Every tool default is recorded as UNSPECIFIED with the default named, never as a bare value.

### Items the reviewer could not resolve
- **Stream-only analysis (steps 6–7):** the construction code for `stream.exp.v5.rds` and its Monocle object is not in the repository. Clustering resolution, annotation method and the learn_graph/root settings for Fig. 5d remain UNSPECIFIED. Looked in all six notebooks and the README.
- **Major cell-type annotation (step 9):** no code or text creates `all.exp_type`. Looked in 1.merging.rmd, 6.figures.rmd and paper §Merging.
- **Missing inputs:** `mature_interneurons.RData` (the label-transfer query selection), `cells_in_each_lineage.Rdata` (the lineage cell lists) and `protein_coding_genes` are not in the repository.
- **Fig. 6g embedding:** the origin of the `umap14` embedding cannot be found. Searched every .rmd/.Rmd.
- **ED Fig. 10f marker table:** `all.exp.markers_bycelltype` is not created in the repository.
- **Suppl. Tables 5–6 QLF tests:** no code for these tests or their filters.
- **Versions:** Monocle 3 minor version, SeuratWrappers, hdWGCNA, SoupX and DropletQC versions are not given. The sessionInfo is not rendered in the 3/4/5 nb.html files; only 1.merging has outputs.
- **Upstream QC settings:** SoupX settings, DoubletFinder pN/pK, the minimum gene count and the role of DropletUtils are not given. Looked in paper §Read alignment, the Reporting Summary and the code.
- **Module-score genes the code used:** the code's unfiltered top-10 logFC lists cannot be checked against the paper's P < 0.01 lists, because the full QLF table (all tested genes) is not supplied. Suppl. Table 8 has only P < 0.01 rows.
- **Fig. 6h counts:** the per-lineage counts of stream cells are not stated in the text and are not recoverable without running the code.
- **Supplementary Tables 1–2:** not supplied (donor ages, sex, and which donor gave which sample).

### Verdict
Insufficient: the EC-stream-only analysis behind Figs. 4–5 has no code and only "SCTransform, 80 PCs" in the paper. Its clustering, annotation and radial-glia trajectory (steps 6–7) cannot be repeated as the authors ran them.

The merged-dataset trunk has three further gaps:
- The major cell-type annotation (step 9) is shipped only as labels in the GEO metadata.
- The mature-interneuron query subset (step 11) and the six lineage cell lists (step 14) were chosen by hand and saved to files that are not in the repository.

An analyst starting from the GEO labels can reproduce steps 8 and 10–20 closely and score against them. They cannot reproduce exactly which cells were selected by hand.

## Leak check
check_leaks.py on the final background.md flagged 0 lines, both before and after the prior-knowledge removals. No line needed a decision.

## UNSPECIFIED parameters
46 UNSPECIFIED entries in section B of the final ground_truth.md (recounted).

| Step | Count | Entries |
|---|---|---|
| 1 [upstream] | 1 | Cell Ranger options beyond the reference (intron inclusion etc.) |
| 2 [upstream] | 4 | SoupX version; contamination estimation; clusters supplied; seed |
| 3 [upstream] | 3 | tool; minimum genes per nucleus; DropletUtils role |
| 4 [upstream] | 3 | DoubletFinder pN/pK/expected rate; freemuxlet number of samples; seed |
| 5 [upstream] | 1 | DropletQC version |
| 6 | 4 | Seurat version used; neighbours/resolution for cell types; annotation method; seed |
| 7 | 4 | Monocle version; learn_graph/root/lineage selection; smoother for gene trends; seed |
| 8 | 3 | FindVariableFeatures method and number; clustering algorithm; k.param |
| 9 | 3 | tool; annotation procedure; seed |
| 10 | 3 | FindVariableFeatures method and number; clustering algorithm; k.param |
| 11 | 3 | criterion for "mature" query clusters; integration reduction; seed |
| 12 | 1 | criteria for grouping res-2 clusters into immature identities |
| 13 | 3 | logfc.threshold; min.pct; heat-map sampling seed |
| 14 | 3 | Monocle 3 minor version; effect of the Inf-to-NA line; seed |
| 16 | 1 | seed |
| 19 | 3 | nbin; ctrl; seed |
| 20 | 1 | hdWGCNA version |
| 21 | 2 | QLF filters for Suppl. Tables 5–6; heat-map sampling seed |

## Paper-versus-code discrepancies
- Step 19, module-score genes: the paper uses the 10 DE genes with the largest fold change and P < 0.01; the code takes the top 10 by logFC with no P filter. The figures (Fig. 6k, ED Fig. 13g–h) follow the code.
- Seurat version: the paper says v4.2; the `1.merging` sessionInfo shows 4.3.0.1 (R 4.2.3). The figures follow the code environment.
- Step 11, label-transfer normalisation: the code comment (2.label_transfer.rmd:198) says SCT; the code uses LogNormalize. The code is what ran.
- Step 14, pseudotime root: the Methods say the node closest to the MGE–CGE branching point; the Results say Im. Mix; the code picks it interactively. These agree in intent; the exact node is unrecorded.
- Step 14, Fig. 6g top row: drawn on a `umap14` embedding that nothing in the repository creates, while the graph was learned on the 8-PC Seurat UMAP. Which embedding the published panel shows cannot be confirmed.
- Step 15, Fig. 6h: the "Overlapping trajectories" bar also holds stream cells assigned to no lineage. The figure follows the code.
- Step 8, Methods heading "…integration with adult EC dataset": no batch correction is run; the adult samples are merged. The figures follow the code.
- Step 12 [code-only]: res-2 cluster 0 is listed under both MGE 1 and Mix; Mix wins.
- Step 18 [code-only details]: the pseudobulk library-size filter (> 4 × 10^4) and the filterByExpr settings are in the code only.
- Step 20: the paper says metacells come from the same sample; the code groups by cell type × sample. These are equivalent within the interneuron subset.

## Paper-versus-code annotation (2026-11-11)
Each item below is tagged [paper≠code] in ground_truth.md section A, has a "Paper vs code" line in its section B block (replacing the old Discrepancy line where that line held the same facts), and is tagged in the rubric rows listed. No row ids, step numbers, points or scoring rules were changed; "Either side scores full pending the user's decision." was added to the tolerance of P13, P14, R10 and R13, whose rules did not say how either side is treated.

| Step | Rubric rows | Description |
|---|---|---|
| 8 | T3 | Paper Seurat v4.2 and R v4.1; the notebook sessionInfo shows Seurat 4.3.0.1 and R 4.2.3 (R version newly noted in this pass). |
| 8 | P2 | Methods heading says "integration with adult EC dataset"; the code only merges, with no batch correction. |
| 10 | T3 | Same Seurat/R version difference as step 8 (same notebook). |
| 14 | none | Fig. 6g top row drawn on a `umap14` embedding absent from the repository; paper and analysis code use the 8-PC UMAP. Which the figure follows is undeterminable. |
| 15 | R10 | Fig. 6h "Overlapping trajectories" bar also holds stream cells assigned to no lineage in the code. |
| 19 | P13, R13 | Paper selects module-score genes with P < 0.01; the code applies no P filter. The figures follow the code. |
| 20 | P14 | Paper builds metacells per sample; the code groups by cell type × sample (equivalent within interneurons). |

Not annotated, because they are not paper-versus-code disagreements:
- Step 11: the SCT comment against LogNormalize is a code comment that disagrees with its own code. The paper says nothing about the normalisation of the reference.
- Step 14: the pseudotime root differs between Methods (MGE–CGE branch point) and Results (Im. Mix), which is a within-paper difference. The code chooses the root interactively and records no node, so it contradicts neither.
- Step 12 (cluster 0 listed twice) is internal to the code. The step 18 pseudobulk filters are code-only parameters that the paper does not contradict. Both already carry [code-only].
