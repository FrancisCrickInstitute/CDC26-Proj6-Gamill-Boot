# Review log: acosta-ingram-2025-gramd1b

Authoring (skill steps 2–6) by one agent; the background and ground-truth reviews (step 7) were run as separate fresh agents; this log was finalised after checking both reports.

## Missing supplements
- No Supplementary Note or Methods is cited for an analysis step. Supplementary Information (MOESM1) and Supplementary Data 1–6 were supplied and read.
- The Reporting Summary (MOESM2) converted to only 669 characters. It carries no software versions.
- The Source Data file was not supplied. It holds wet-lab data only and is not needed for the sequencing analysis.
- Code inputs held outside the repository were not available. The repository README sends users to a Dropbox `storage/` folder, which was not fetched, so the following were not inspected:
  - the marker table `Human cortical development-gene-list summary - page3.tsv`
  - `RNAscope-genes.tsv`
  - `Pathways_forEmir_091522_101222.xlsx`, a hand-curated pathway list that may underlie Fig. 4b
  - the g:Profiler GMT files
  - the Bhaduri 2020 reference files
  - cached `sessionInfo()` output, so package versions cannot be recovered.
- `data_readme.md` has only a one-line entry for GSE278619 ("MAPT R406W iPSC organoids", score 1), with no file-level inspection. The `data/GSE278619/background.md` it links to does not exist in the workspace. Background section 5 therefore describes the deposit from the paper's Data availability statement and tells the agent to inspect it.

## Equations typeset as images
- None relevant to the analysis. Figure-panel images in paper.md and supplement.md converted to garbled OCR text; their legends converted cleanly.

## Background reviewer

### Changes (as reported)
| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 6. Known structure and caveats | "In immunostaining of HNOs from the same lines (separate from the sequenced organoids), the mutants had more phosphorylated tau at D120 than at D60." | removed | 5 (a finding of the paper, stated as confirmed: the mutation raises phospho-tau and the effect grows with maturation) |
| 8. Reporting conventions | "Report genotype effects separately for each stage. Each library is one pool of organoids, so there are two independent observations per genotype per stage." | "Report genotype effects separately for each stage." | 4 (when it sits under reporting conventions, the clause tells the agent what unit of analysis to use. The design fact itself stays in sections 3 and 6.) |

### Gaps and borderline items (as reported)
- Section 1, deliverable 3, restricts the pathway question to "the later stage". This may encode a result (that D72 had little signal) rather than the authors' prior scope. Check the paper's framing. If the restriction was decided only after the results, change the deliverable to cover both stages.
- Removing the pTau immunostaining line leaves the maturation hypothesis (section 1) without that motivating observation. This is acceptable, because the hypothesis already stands as a question.
- Section 5 has not been checked against the actual GEO deposit (file formats, matrix dimensions, metadata columns). The file says so itself. Someone with the deposit should fill this in.

No further method or result content found

### Action on gaps
- Deliverable 3 restricted to "the later stage": not changed. The paper motivates its gene-set analysis only after reporting that D72 excitatory neurons had few DEGs (Results, "Mutant HNOs show dysregulated pathways…"), so the restriction does reflect a result. It does not stop the agent attempting the deliverable, so it is left for the user to decide (see notes below).
- Removal of the phospho-tau immunostaining line: no fill; the maturation hypothesis stands as a question in section 1.
- Section 5 not checked against the GEO deposit: no fill possible from paper.md, which says only that raw data, processed data and a metadata worksheet are deposited. Section 5 already tells the agent to inspect the deposit.
- No situation-only fact was added to background.md.

### Action on flagged prior knowledge
| Item | First cited in paper.md | Decision |
|---|---|---|
| Section 7, lipid transport "vesicular and non-vesicular" | Introduction (refs 35, 36, 39–41: nonvesicular transport by Aster proteins) | Kept |
| Section 7, SREBF2 / HMGCS1 / HMGCR / LDLR bullet | HMGCS1 and SREBP2 first named in Results, to interpret the filipin and lipid-droplet findings; HMGCS1 again in Results as a DEG (ref. 65) | Removed |
| Section 1, deliverable 5 example genes "HMGCS1, SREBF2, APOE" | HMGCS1/SREBP2 in Results (as above); APOE in the Discussion's cholesterol-source analysis | Example genes removed; the deliverable itself kept |
| Section 7, marker table (sub-type rows; microglia, endothelial, mural rows) | Bhaduri 2020 (ref. 47) first cited in Results, in the sentence that motivates annotation before it is done ("cell type annotations were based on previously published gene marker lists"); the rows are Bhaduri reference categories | Kept (boundary.md allows a Results sentence that motivates a step) |
| Section 7, "Gene-set resources" (GO BP/MF/CC and Reactome) | Only in Methods, as the authors' chosen collections; not in the Introduction | Removed (decision, not prior knowledge; rubric P9 scores this choice) |
| Section 7, Glasauer 2022 "progressive cholesterol dyshomeostasis" | Introduction (ref. 4, cited for transcriptional changes and raised cholesterol in MAPT-mutant organoids; the reference's own title states the finding) | Kept |

## Ground-truth reviewer

### Additions and corrections (as reported)
**Section A**
- Added step 21 [code-only]: candidate-gene review from `RNAscope-genes.tsv` (source: `code/.../R/comb/08_select_genes.Rmd:94-163`). It is an entry-point script that the first pass did not list.
- Added step 22 [code-only]: curated pathway review from `Pathways_forEmir_091522_101222.xlsx` (source: `R/comb/09_select_gene_sets.Rmd:100-272`). The first pass mentioned this only in a note to step 15.

**Section B: corrections**
- Step 7 input. The first pass said RCAv2 gets "raw counts and SCT data". That is wrong. The default assay at `02_annotation.Rmd:275` is SCT (set by SCTransform at `comb/01_prep.Rmd:181`), so RCAv2 gets the SCT-corrected counts and the SCT log data.
- Step 15 line references were wrong and are now corrected:
  - getGmt: 135-137
  - size filter: 138 and 194
  - term filter: 144-184
  - overlap filter: 196-207
  - gsva: 252-254
  - write.fit: 262-264
  - (source: `R/comb/05_GSE.Rmd`)
- Step 2 tail direction. The first pass recorded "not set in the call". It is now UNSPECIFIED (tool default is lower tail for library size and detected genes, upper tail for mitochondrial %) (`01_prep.Rmd:129`).
- Step 2 nmads = 3. Kept, because the authors state 3 MADs in a code comment (`01_prep.Rmd:157`). The file now says the call itself does not set it.
- Step 5 clustering algorithm. "Left at default" is now UNSPECIFIED (tool default is Louvain). The same was done for steps 8 and 9.
- Step 14 row clustering. Distance and linkage are now UNSPECIFIED (ComplexHeatmap default is Euclidean distance, complete linkage). Hierarchical clustering itself is kept, citing the paper.
- Step 13. The decideTests adjust.method is not set in the call, so it is now UNSPECIFIED (tool default BH). The write.fit BH is explicit in the code (`04_DEGs.Rmd:130-134`).

**Section B: new UNSPECIFIED entries for defaults the authors did not set**
- Step 5: SCTransform variable.features.n and return.only.var.genes, and RunPCA features and npcs (`comb/01_prep.Rmd:181-183`).
- Step 7: computeUMAP arguments (`02_annotation.Rmd:280`).
- Step 10: FindAllMarkers test and thresholds (`03_subclusters.Rmd:249, 308`).
- Step 13: the other filterByExpr arguments (`04_DEGs.Rmd:119`).
- Step 15: ssGSEA alpha (`05_GSE.Rmd:252`).

**Section B: additions**
- Step 2: protocol flags and vars_to_regress (`01_prep.Rmd:74-75`).
- Step 6: pseudobulk, rescaling and the manual 33-cluster naming (`02_annotation.Rmd:135-197`).
- Step 11:
  - The code's sub-type marker list is the step-6 TSV with 31 genes removed (BCL11B added) (`03_subclusters.Rmd:111-138`).
  - Where each label set is assigned (`:566-610`, `:1048-1130`, `:1338`, `:1566`, `:1797`, `:2021`, `:2066-2090`).
- Step 13: code-only violin and volcano3D radial outputs (`04_DEGs.Rmd:1126-1166`).
- Step 15:
  - The pseudobulk input is the same as step 13 (`05_GSE.Rmd:119-129`).
  - Set names are swapped in from the GMT description field (`:139-143`).
  - The per-source GMTs (GO:BP, GO:MF, GO:CC, REAC) are read at `:284-314`. This is evidence that the combined GMT holds GO and Reactome, which partly resolves the earlier source question.
  - "-alt" handling of duplicate symbols (`:211-250`).
  - write.fit without F.adjust (`:262-264`).
  - Heatmap construction (`:336-361`).
- Step 16: the code at v1.0.0 plots only GRAMD1B (`11_misc_expression.Rmd:127`). No script names HMGCS1, SREBF2 or APOE, so the source script for Supp. Fig. 2c and 3 is UNSPECIFIED.
- Line references added to steps 4, 5, 6, 7, 8, 9, 10, 12, 13, 14 and 16. They replace chunk names.
- New B blocks for steps 21 and 22, each with Figure, Path, Input, Output, Parameters and Seed.

**Section D**
- Added a review-pass Traceability line. No trunk parameter is sourced from the supplement: the supplement holds figure legends only. No parameter was moved.
- Added a list of the code files read in this pass.

**Parameters confirmed against code** (each matched the value recorded)
- `^MT-` (`01_prep.Rmd:124`)
- batch NULL (`:113`)
- gene filter >0 (`:207`)
- res_divider 3000 and dims 1:30 (`utils.R:151, 183`)
- SCTransform v2 with return.only.var.genes FALSE (`utils.R:168-169`)
- 1:39, min.dist 0.75, resolution 1 (`comb/01_prep.Rmd:189-201`)
- Spearman with min.cell.number.expressing 0 (`02_annotation.Rmd:276-279`)
- resolution 5.5 giving 75 clusters (`:311`, `:344-384`)
- cc FALSE with res_divider 1500 (`03_subclusters.Rmd:156`)
- edge_cutoff 0.01 (`:379`)
- min.total.count 10, prior.count 3, trend TRUE, global, BH (`04_DEGs.Rmd:119-134`)
- top 25 genes and the [-1, 1] scaling (`:169-171`)
- size 5–50 and overlap 0.75 (`05_GSE.Rmd:138, 194, 206`)
- ssgsea.norm FALSE (`:253`)
- Unclassified removed (`10_abundance.Rmd:99`)
- Supplementary Data 1 cell counts: RG OPC absent from D120 WT and HET; D120 HOM inhibitory share (checked in MOESM3).

**Not changed**
- Section C rows were checked against the Results text, the Fig. 1, Fig. 4 and Supp. Fig. 2–3 legends, and Supplementary Data 1. No missing sequencing-derived finding was found.

### Check against sources
Every addition and correction above was checked against the cited code lines at tag v1.0.0 and, where cited, paper.md §Analysis of scRNA-seq data. All were supported, including: RCAv2 input taken from the SCT default assay (`comb/02_annotation.Rmd:275`; the assay is first changed at `:308`); the step-11 marker removal list (31 genes, the step-6 list of 30 plus BCL11B, `03_subclusters.Rmd:123-127` against `02_annotation.Rmd:113-117`); the 05_GSE term, size and overlap filters; `write.fit` without F.adjust in 05_GSE; and the absence of HMGCS1, SREBF2 and APOE from every `R/comb/*.Rmd`. No change was reverted.

Completed after the review: B blocks for steps 17–20 lacked Input, Output or Seed lines; these were added from `12_markers.Rmd:95-155`, `06_WGCNA.Rmd:93`, `07_GSE_DEG_overlap.Rmd:104` and `R/glasauer_2022/01_prep.Rmd:104`. One parameter line was added to step 17 (other FindAllMarkers arguments UNSPECIFIED). ground_truth.md keeps sections A to D in order; every A step (0–22) has a B block, and steps 1–22 each have Tool, Figure, Path, Input, Output, Parameters and Seed lines.

### Could not resolve (as reported)
- Cell Ranger version and reference genome. Looked in the paper Methods, the supplement, the Reporting Summary, the code and the README.
- R package versions other than R 4.2.0. `apptainer.def` installs packages unpinned, and the `sessionInfo()` outputs are in the Dropbox `storage/` folder, which was not fetched.
- g:Profiler release and download date, and the Ensembl release used by biomaRt. Neither the code nor the paper gives them.
- Which script draws Fig. 4b: step 15 (unbiased top sets) or step 22 (curated list). The curated xlsx is in `storage/`, not fetched.
- Which script draws Supp. Fig. 2c and Supp. Fig. 3 (HMGCS1, SREBF2, APOE), and the test behind the Supp. Fig. 2 asterisks. Searched every `R/comb/*.Rmd`. The `RNAscope-genes.tsv` contents were not inspected.
- Contents of the marker TSV `Human cortical development-gene-list summary - page3.tsv`, so whether it equals the Supplementary Data 1 sub-type table is open. It is in `storage/`, not fetched.
- Seeds for SCTransform, UMAP, clustering and RCAv2 UMAP. None is set in the code.
- File-level content of the GSE278619 deposit. `data_readme.md` has a one-line entry only, and its linked `data/GSE278619/background.md` does not exist locally.

### Verdict (as reported)
Insufficient: the trunk can be repeated step by step from the paper and code, but the published Fig. 4b gene-set heatmap cannot be pinned to a script or gene-set list. It comes from either the unbiased ssGSEA (step 15) or a curated pathway list that was not inspected (step 22). The Bhaduri marker TSV used for every annotation call (steps 8 and 11) was also not inspected. Cell Ranger version, reference genome and package versions are unknown. A marker can score DEG and composition results (R1–R11, R13–R15) but cannot fully score the Fig. 4b pathway selection.

## Leak check
Final run of `check_leaks.py` on background.md: 1 line flagged.
- L33 "…Matrigel embedding at day 13…" (method/result phrase "embedding"): wet-lab organoid-culture step, not an analysis embedding. Accepted.

## UNSPECIFIED parameters
23 parameter lines in section B carry UNSPECIFIED (47 occurrences in the file, counting tool versions, seeds and reference releases).
- Step 1 (Cell Ranger, upstream): expected or forced cell number; other pipeline options. Also version and reference genome and annotation.
- Step 2 (QC): tail direction per metric.
- Step 5 (joint normalisation): SCTransform variable.features.n and return.only.var.genes; RunPCA features and npcs; other UMAP arguments; clustering algorithm.
- Step 7 (RCAv2): computeUMAP arguments.
- Step 8: clustering algorithm.
- Step 9: clustering algorithm.
- Step 10: FindAllMarkers test and thresholds for ClusterMap inputs.
- Step 11: whether the code's marker TSV equals the Supplementary Data 1 sub-type table.
- Step 13: other filterByExpr arguments; decideTests adjust.method (not set in the call).
- Step 14: row-clustering distance and linkage.
- Step 15: g:Profiler release and download date; Ensembl release for symbol mapping; ssGSEA alpha.
- Step 16 (branch): source script for Supp. Fig. 2c and 3; test behind the Supp. Fig. 2 asterisks; Glasauer 2022 astrocyte gene list.
- Step 17 (code-only branch): other FindAllMarkers arguments.
- Versions: every package except R 4.2.0 (from `apptainer.def`); seeds for SCTransform, PCA, UMAP, clustering and RCAv2 UMAP are not set in the code.

## Paper-versus-code discrepancies
1. **ClusterMap scope.** The paper says each broad cell type was subset and ClusterMap applied across genotypes and timepoints. The code applies ClusterMap only to Excitatory Neuron and Radial Glia; IPC, Inhibitory Neuron, Mural and Unclassified keep plain Louvain clusters. The figures follow the code.
2. **Number of broad types.** The paper says five broad cell types were identified. The code assigns six labels, the five plus an Unclassified group of about 11,000 cells (44,697 minus 33,691 classified cells in Supplementary Data 1). Fig. 1c shows the Unclassified group; Fig. 1e, f drop it. The figures follow the code.
3. **Astrocytes.** The Results text lists astrocytes among the cell types; in the code they are a Radial Glia sub-type ("RG Astrocyte"). The figures follow the code.
4. **GO term filter.** The paper says terms with directional modifiers (up/downregulation) were removed. The code removes every term containing "regulation of", plus "activation of", "inhibition of", "maintenance of" and "termination of". The supplementary tables follow the code.
5. **Gene-set source.** The paper names GO and Reactome; the code reads the g:Profiler combined GMT. The per-source GMTs read in the same script (GO:BP, GO:MF, GO:CC, REAC) suggest it holds those sources, and Supplementary Data 4 contains GO and Reactome terms; its full composition was not inspected.
6. **Sub-type annotation.** The paper says sub-types were annotated with Bhaduri fine-grained annotations; the code does not run RCA at sub-type level and names clusters by hand from marker plots. Consistent with marker-based use of the Bhaduri annotations; the figures follow the code.
7. **Per-sample processing (code-only).** Each sample is SCTransformed, clustered and cell-cycle scored on its own before merging. Not in the paper; no effect on the trunk, because the merged object is re-normalised from raw counts.
8. **Replicate wording.** The Methods call the two libraries per genotype "technical replicates"; the Fig. 1 legend and Statistical analysis call them individual samples within two independent experiments (the two timepoints). The code treats each library as one pseudobulk replicate.
9. **Fig. 4b source.** The paper presents Fig. 4b as the ssGSEA result; the code holds both an unbiased ssGSEA (`05_GSE.Rmd`) and a curated-pathway review (`09_select_gene_sets.Rmd`) reading an uninspected list. Which the figure follows is unresolved; the three highlighted sets are all among the ten significant sets in Supplementary Data 4, which is consistent with `05_GSE.Rmd`.

## Notes for the user
- Background section 2 states that the organoid protocol produces no microglia; this is general knowledge of unguided organoids but makes rubric R6 (no microglia) close to given. Background deliverable 3 restricts the pathway question to the later stage, which follows from a result. Decide whether to relax either.
- The HOM line (GIH-143) is not isogenic with WT and HET; this is in background section 6.
- Composition numbers in ground_truth.md R5 and R6 are derived here from Supplementary Data 1 cell counts; the paper does not state them.
- Code was cloned with `--filter=blob:limit=1m` at tag v1.0.0; nothing in it was executed.

## Paper-versus-code annotation (2026-11-11)
Each paper-versus-code disagreement is now tagged `[paper≠code]` on its step in ground_truth.md section A, has a "Paper vs code" line in its section B block, and is tagged on every affected rubric row, whose Expected cell states both sides. Points, row ids and step numbers are unchanged. The superseded "Discrepancy" lines in steps 10 and 15 were replaced, because they held only the same facts.

| Step | Rubric rows | Disagreement |
|---|---|---|
| 8 | P4, R2 | Paper says five broad types; code assigns six, including about 11,000 Unclassified cells (figures follow code). |
| 10 | T6 | Paper applies ClusterMap to every broad type; code applies it to Ex and RG only (figures follow code). |
| 11 | R4 | Paper lists astrocytes alongside radial glia; code makes them an RG sub-type (figures follow code). |
| 11 | none | Paper annotates sub-types with Bhaduri fine-grained annotations; code names clusters by hand from marker plots (figures follow code). No row scores the method; recorded in the rubric notes. |
| 15 | P10 | Paper removes GO terms with up/downregulation modifiers; code removes every "regulation of" term and four other kinds (tables follow code, weak evidence). |
| 15 | P9 | Paper names GO and Reactome; code reads the g:Profiler combined GMT, not inspected (undeterminable). |
| 22 | R13, C2 | Paper presents Fig. 4b as the top unbiased GSEA pathways and describes no curated selection; code also holds a hand-curated pathway selection that may draw the panel (undeterminable). |

Not tagged:
- Discrepancy 7 (per-sample processing, step 3): code-only, with no effect on the trunk or on any scored item.
- Discrepancy 8 (replicate wording): a within-paper inconsistency (Methods against the Fig. 1 legend and Statistical analysis). The code's per-library pseudobulk agrees with the paper's "summed per sample".
- Step 16 (Supp. Fig. 2c and 3 panels with no plotting script at v1.0.0): a gap in the code, not a disagreement, and not in the discrepancy lists.
