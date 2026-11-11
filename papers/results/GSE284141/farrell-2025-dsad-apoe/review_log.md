# Review log: farrell-2025-dsad-apoe

GEO series GSE284141. Authoring pass (skill steps 2–6), then two independent reviewer passes run as fresh agents (reports in `_review_background.md` and `_review_ground_truth.md`), then this finishing pass (ground-truth changes checked against their sources, rubric synchronised, final leak check). No code is linked by the paper; nothing from `code/` was executed.

## Missing supplements

- **Supplementary Information 1** (the proteomics workbook; by the journal's numbering presumably `401_2025_2889_MOESM2_ESM`) was not supplied. The text cites it for the full list of quantified and significantly changed proteins, including the 23 Hsa21-encoded proteins. For the transcriptomic trunk it matters in one place only: the Fig. 2 legend defines the Hsa21 dot-plot panel as "Hsa21-encoded genes identified in the proteomics dataset, and other commonly investigated Hsa21 genes", and without the workbook it is not possible to say which of the 35 plotted genes came from the proteomics. The panel itself was read from the figure axis, so step 12 is complete apart from that attribution.
- **Per-series inspection notes for the deposit** (`data/GSE284141/background.md`, which `data_readme.md` points to) were not available, only the one-row summary. Background section 5 and ground-truth step 0 therefore do not give exact metadata column names, the content of the mtx export, or any reference genome the deposit may state.
- Supplied and used: `401_2025_2889_MOESM1_ESM.pdf` (Supplementary Tables 1–4, Supplementary Figs. 1–9) and `401_2025_2889_MOESM3_ESM.xlsx` (the paper's "Supplementary Information 2": nuclei per cluster per donor, and the three full differential-expression tables). No Supplementary Note or Supplementary Methods exists for this paper; the computational methods are one subsection of the main text.
- No code is linked by the paper (see `code/SOURCES.md`). The ground truth is from the text and supplements alone.

## Equations that did not convert

None. Neither the main text nor the supplement contains an equation.

Figures that did not convert as text and were read from the PDF instead: Fig. 2 (main PDF p. 20), for the marker genes on the Fig. 2k axis, the gene panels on the Fig. 2l, n and o–q axes, and the printed panel letters. Supplementary Fig. 3 has no picture text and was not read beyond its legend.

## Background reviewer

Changes made by the reviewer (applied as given; nothing was restored):

| Section | Original text | Replacement | Rule (1-5) |
|---|---|---|---|
| 6 | "The paper reports no difference between the three groups in age at death (p = 0.109) or post-mortem interval (p = 0.515), but post-mortem interval ranges from 4 to 84 hours." | "The paper reports no difference between the three groups in age at death or post-mortem interval, but post-mortem interval ranges from 4 to 84 hours." | 5 |
| 6 | "The number of nuclei recovered differs considerably between donors, and the authors caution that not every cell population is well represented in every donor." | "The number of nuclei in the deposit differs considerably between donors, so a given cell type may not be well represented in every donor." | 3, 5 |

Kept on purpose by the reviewer, as judgement calls:

- Section 5, "Seurat object format, written by version 4 of that package": a package name, kept as the file format of the deposit.
- Section 5, "Dimensions: 89,649 nuclei × 33,738 genes" with "the deposited nuclei are the set the authors retained after their own filtering": together these give the authors' post-filtering nucleus count. Kept as the dimension of the deposited matrix. The reviewer advised dropping the number if the rubric marks the retained-nuclei count. Rubric R1 does mark it. Left in place in this pass, because the agent sees the dimension on loading the file; see the note for the user at the end of this section.
- Section 5, mentions of the authors' normalised layer, stored embeddings and numeric grouping column: described as contents of the deposit, and the agent is told not to use them.
- Section 6, RNA integrity sentence: see "Changed in the finishing pass" below.
- Section 7, proteomic-arm findings (2,855 proteins, 241 differing, named proteins and directions): results of the companion arm, given as the starting point the deliverables depend on.
- Section 2, "(Ensembl release 109)" attached to the Hsa21 gene count. Checked: it is from the Introduction (paper.md line 74) and qualifies the gene count only; the paper does not state the annotation used for quantification. Kept.

Gaps listed by the reviewer:

- Section 5: exact metadata column names not available; reference genome and annotation of the counts not stated. The agent has to discover both.
- Section 3: how samples map to batches is unknown, so batch-to-group confounding cannot be judged from the file.
- No section was left empty by the edits.

What was done about the gaps: nothing was filled. Neither gap stops a deliverable in section 1 from being attempted, and paper.md holds none of the missing facts (it names no metadata columns, no reference genome and no batch assignment). Every dataset the deliverables depend on is described in section 5.

Items flagged as possible retrofitted prior knowledge, and the outcome of checking where paper.md first cites each:

| Item | First cited in paper.md | Decision |
|---|---|---|
| Section 7, APOE bullet (lipoprotein function, genetic risk factor; Fortea 2024, Martens 2022; refs 16, 44) | Results, line 339, in the sentence that interprets the proteomic APOE finding. Not in the Introduction | Removed from background.md. The proteomic hit list that names APOE stays, as do deliverable 4 and the title |
| Section 7, cell-type marker table | Methods (§Single-nuclei RNA-sequencing, ref. 35) and the Fig. 2 legend and axis; not cited to interpret a finding | Kept. The rows do follow the populations the authors plotted markers for (the reviewer's concern), but each is a canonical marker of a cell type expected in cortex with vessels and meninges, which boundary.md places in the background |
| Section 7, "changed ratio of inhibitory to excitatory neurons and altered microglial states" (Palmer 2021; Miyoshi 2024; refs 49, 51) | Introduction, line 76 | Kept |
| Section 6, "The EOAD and DSAD cases probably differ in what drives disease (altered APP processing against APP over-production), independently of trisomy 21" | Discussion, §Study limitations (line 820), where it rests on the paper's own measurements ("our data indicate that the EOAD cases … have unchanged APP and amyloid-β40 abundance, but elevated amyloid-β42") | Removed from background.md. The a-priori part (EOAD of unknown genetic cause; APP triplication in DSAD) is already in section 2 from the Introduction and §Case demographics |

Changed in the finishing pass, beyond the reviewer's edits:

- Section 6, RNA integrity. "…(mean RIN 3.4, against 5.1 in DSAD and 5.3 in HA) and was related to case type and Braak stage, not to age, sex or post-mortem interval." → "…(mean RIN 3.4, against 5.1 in DSAD and 5.3 in HA)." The reviewer advised removing the second clause if the rubric marks covariates; rubric P3 does. The clause is also a statistical result, and its source sentence (Supplementary Table 2 legend) reads "was affected by age, sex or PMI, but an effect of case type … and Braak stage … were found", which contradicts itself. The per-group means, which are wet-lab numbers, stay.

For the user to decide: section 5 gives the deposit as 89,649 nuclei and says these are the authors' retained set, and rubric R1 scores the nucleus total within ±20 %. An agent that does no further filtering matches R1 by construction. Either leave R1 as a low-weight check (it is weight 2) or mark it unscorable.

## Ground-truth reviewer

Additions and corrections, each checked in this pass against the source cited. All were confirmed; none was reverted or altered.

| Section | Item | Change | Source | Check |
|---|---|---|---|---|
| A, B step 16 | `[paper-only]` tag | Removed; with no code every step is paper-only. A sentence saying so was added under the tag key | `code/SOURCES.md` | Confirmed: no repository is linked |
| A, B step 15 | Donors in the RIN correlation | UNSPECIFIED → 14 (the discovery donors with a RIN; HA1 and DSAD7 have none). Variables added; sidedness UNSPECIFIED added | Supplementary Table 2; SI2 nuclei sheet; paper §Results | Confirmed by recomputation: Pearson of the 14 RIN values against the SI2 per-donor totals gives R = 0.2255, p = 0.4382, as reported (paper.md line 498) |
| B step 1 | Note | Ref. 73, cited for Cell Ranger, is a V(D)J reagent-kit guide and fixes no version | paper reference list | Confirmed (paper.md line 1022) |
| B step 10 | New Discrepancy line | Methods say DEGs "between identified cell clusters"; Results, Fig. 2l–q, Supplementary Fig. 3 and SI2 are case type against case type within a cluster | paper §Single-nuclei RNA-sequencing; SI2 | Confirmed (paper.md line 266; SI2 sheet names and `pct.1`/`pct.2` headers) |
| B step 10 | T-cell Discrepancy line | "row for row" → "gene for gene"; the row order differs in the DSAD v EOAD sheet | SI2 | Confirmed by re-reading SI2: the `T_cell` block has the same four values for all 31,743 genes in the three sheets; row order is the same in two sheets and different in DSAD v EOAD; MALAT1 log2FC −0.52, adjusted p 0.024 |
| B step 10 | Panel-letter Discrepancy line | Results use the legend's lettering, cite "Fig. 2n" for printed panel o, and once cite "Fig. 3m, n" where Fig. 2 is meant | paper §Results; Fig. 2 as printed | Confirmed (paper.md lines 504, 645, 738; main PDF p. 20 rendered) |
| B step 12 | Two parameters | Dot-plot encoding (colour for direction, solid or faint for significance, size key 0.0–0.9) and which clusters are on the y-axis | Fig. 2 as printed | Confirmed from the rendered page: key under panel n; no smooth-muscle row |
| A, B step 17 | Two parameters, figure list | Pearson correlation of APOE with the seven raised Hsa21 proteins, all cases and euploid only (Prism 10; correction UNSPECIFIED); repeat with APOE genotype; "top 30 pathways" for Supplementary Fig. 1; Table 7 added to Figure and Path | paper §Results, Table 7 legend, §Experimental design; Supplementary Fig. 1 legend | Confirmed (paper.md lines 306, 719–734; supplement.md line 152) |
| C | R17 (new) | Table 7 correlations, R and p, all cases and euploid cases | paper Table 7 and §Results | Confirmed, all 14 pairs of values and the two slopes and F statistics |
| C | R18 (new) | APP raised in the same cell types as APOE: astro_2, endo, peri in DSAD v EOAD | paper §Results; SI2 | Confirmed (paper.md line 738; SI2: APP log2FC 0.40, 0.20, 0.35, all adjusted p < 0.05) |
| D | Traceability | Three rows added (SI2 on trunk steps; Supplementary Table 2 and Supplementary Fig. legends on their own branches only; how the step-15 donor count was set) | as above | Consistent with the sources; nothing was moved between trunk and branch |

Structure after review: sections A to D are present in the template's order; steps 1–17 each have a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines (step 0 uses the template's input block); no parameter is recorded with a bare tool default.

Items the reviewer could not resolve:

- Per-series inspection notes for the deposit (`data/GSE284141/background.md`) do not exist in the workspace, so step 0 rests on the one-row summary: exact metadata column names, the content of the mtx export and any reference genome stated in the deposit are not recorded.
- Supplementary Information 1 (the proteomics workbook) is not among the supplied files, so which of the 35 Hsa21 panel genes came from the proteomics cannot be stated (step 12).
- Multiple-testing method behind "FDR" in step 10. SI2 holds no raw p-values, so it cannot be settled.
- Why the smooth-muscle cluster has no differential-expression results.
- Which comparison the duplicated T-cell block belongs to.
- All numeric settings of QC, doublet removal, SCTransform, PCA, clustering and UMAP, and the Cell Ranger version and reference.
- Step 14: which genes were given to IPA and with what cut-off.
- Step 16: accession, samples and settings of the Miyoshi et al. re-analysis.
- Supplementary Fig. 3 was not read as a picture; its numbers in R8 come from SI2.
- R11 does not record the EOAD v HA results for the non-APOE genes in printed Fig. 2q (one significant LRP1 dot is visible, a decrease in OPC_1); the paper text does not discuss them.

Verdict: **Insufficient** for exact reproduction. The paper gives no numeric parameter for any trunk processing step (QC thresholds, doublet settings, SCTransform options, number of principal components, clustering resolution, UMAP settings, Cell Ranger version and reference, `FindMarkers` arguments and correction method) and no code exists, so the 38-cluster partition and the per-cluster tests cannot be repeated exactly. The reviewer adds that the file is complete as a record of what the sources state and is sufficient for marking: design, tools, comparisons, omission rule, significance threshold, gene panels and every result in C are sourced and checked, and the deposit's cluster assignments and the full DEG tables in SI2 give a marker a fixed reference.

Changes reverted in this pass: none.

Rubric synchronised with the final ground truth: R14 now states the 14 donors and the variables (step 15); new row R16 for ground-truth R18 (next free id; ground-truth R16 and R17 are the proteomic arm and have no rows); notes updated for the new row, for the attemptable-rows list and for the "between clusters" wording in the Methods. Rubric rows: 45 (T 9, P 15, R 16, C 5).

## Leak check

`check_leaks.py` on the final `background.md`, run after the removals above. One line flagged, on the first run and on the re-run:

| Line | Flag | Decision |
|---|---|---|
| L81, "A processed single-cell object in R serialised form (Seurat object format, written by version 4 of that package), supplied as `.rds.gz` …" | tool: Seurat | Accepted. It is the deposit's own file format, which the agent needs to open the file and will see on loading; it says nothing of how the authors analysed the data |

Lines still flagged and accepted: 1.

## UNSPECIFIED parameters

Recounted from the final `ground_truth.md`: 58 entries in section B (62 occurrences of the word in the file, the other four in section D). Nothing was filled from a tool default.

- Step 0 (input), 1: reference genome and annotation of the deposited counts. (Also not checked, though not marked with the word: whether the mtx export holds the same nuclei; exact metadata column names.)
- Step 1 (Cell Ranger, upstream), 6: version; reference transcriptome or genome build; annotation release; whether intronic reads were counted; cell-calling settings; model or reference.
- Step 2 (QC, upstream), 4: minimum genes per nucleus; maximum genes per nucleus; minimum and maximum UMIs per nucleus; gene-level filter.
- Step 3 (scDblFinder, upstream), 5: version; per sample or merged; expected rate, score threshold, cluster-aware mode; number of nuclei removed at steps 2 and 3; seed.
- Step 4 (SCTransform), 6: mechanism for removing the four confounders; whether other variables were removed ("such as"); merged or per sample; number of variable features; regularisation flavour; seed.
- Step 5 (PCA), 4: components computed; components retained; selection rule; seed.
- Step 6 (clustering), 3: neighbours; resolution; seed.
- Step 7 (UMAP), 2: dimensions, neighbours and minimum distance; seed.
- Step 8 (annotation), 2: T-cell marker; which of `inhib_1`–`inhib_4` in the DEG sheets is VIP, SST, PVALB or LAMP5.
- Step 9 (nuclei table), 1: tool.
- Step 10 (differential expression), 5: reason the smooth-muscle cluster has no results; `logfc.threshold`, `min.pct` and `min.cells.group` arguments; assay and layer tested; multiple-testing method; seed.
- Step 11 (DEG totals), 1: tool.
- Step 12 (Hsa21 panel), 2: plotting tool; which panel genes came from the proteomics.
- Step 13 (non-Hsa21 panel), 1: plotting tool.
- Step 14 (IPA, branch), 4: version and content release; gene input and cut-off; ranking criterion for "top 30"; background set.
- Step 15 (RIN correlation, branch), 2: tool; sidedness.
- Step 16 (published dataset, branch), 7: Scanpy version; accession; normalisation target and scaling; source of cell-type labels; region, samples and cells used; multiple-testing correction; seed.
- Step 17 (proteomics, branch, other accession), 2: Progenesis QI version; multiple-testing correction for the APOE correlations.

## Paper-versus-code discrepancies

There is no code, so there are no paper-versus-code discrepancies. The following are disagreements inside the paper, or between the paper and its own supplementary workbook or deposit. Where a figure is involved, the figures follow the supplementary workbook.

1. **"FDR" in the differential expression (step 10).** The Methods define significance as "a false-discovery rate of < 0.05". In the supplementary DEG tables about 98 % of the "FDR" values are exactly 1, with few values between 0.05 and 1, which is the pattern of a Bonferroni-type adjusted p as reported by `FindMarkers`, not of Benjamini–Hochberg. The figure panels (Fig. 2l–q as printed) agree with the table at that column < 0.05. The marker should accept either correction.
2. **Unit of replication.** §Experimental design says the donor is the unit of replication. The single-nucleus differential expression tests nuclei (Wilcoxon in `FindMarkers`, with per-group detection fractions). The figures follow the nucleus-level test. The user may want to decide whether a donor-level analysis by the agent should score as a match (the rubric currently gives it full marks as a justified alternative, rows T7 and P8).
3. **Cluster count.** The Results text itemises 37 clusters against a stated 38. The supplementary table and Fig. 2k show the 38th, a smooth-muscle cluster.
4. **Smooth-muscle cluster never tested.** It has 830 nuclei and at least 180 per group, but no rows in any of the three DEG tables. The Methods give only the fewer-than-four-nuclei rule, which does not explain it.
5. **T-cell results duplicated.** The `T_cell` block is identical in all three DEG tables, so at least two of the three T-cell comparisons are copies. No conclusion depends on it.
6. **Fig. 2 legend against printed panels.** The legend's l, m, n do not match the printed l (Hsa21 dot plot, DSAD v HA), m (DEG totals), n (Hsa21 dot plot, DSAD v EOAD); the legend's "o, q" for APOE means printed o and p. The Results text cites "Fig. 2n" for an APOE finding that is in printed o and p. The ground truth uses the printed letters.
7. **Hsa21 panel contains WDR44.** The plotted gene and its one significant dot match WDR44 in the table. WDR44 is not on chromosome 21 (WDR4 is).
8. **Seurat version.** The paper says Seurat version 5; `data_readme.md` describes the deposited object as Seurat v4 format.
9. **Reference for the re-analysed dataset.** The Results cite ref. 41 once for the re-analysis; the Methods and the second Results sentence cite ref. 49 (Miyoshi et al.). 49 is meant.
10. **scDblFinder wording.** The paper says nuclei "with an unusually high number of UMIs … were also excluded using scDblFinder", which mixes a UMI cut-off with a doublet classifier. Recorded as written.
11. **"Several cell types" for CCT8 and USP16.** In the supplementary table CCT8 is significant in one cluster (astro_2, DSAD v EOAD) and USP16 in two to three per DSAD comparison.
12. **Wording of the differential-expression design (step 10; added at review).** The Methods say genes "differentially expressed between identified cell clusters"; every reported result (Results text, Fig. 2l–q, Supplementary Fig. 3, the supplementary DEG tables) is case type against case type within a cluster. The figures follow the within-cluster, between-case-type design.
13. **Figure citation.** One Results sentence cites "Fig. 3m, n" for APP and APOE in the single-nucleus data; Fig. 2 is meant.

## Author's notes

- **Boundary decision: proteomic findings are in `background.md`.** The single-nucleus experiment was designed after, and because of, the proteomic result, and deliverables 3 and 4 cannot be stated without naming the proteins found changed. Section 7 gives the proteomic hit list as given input from a dataset outside GSE284141. No transcriptomic result is given. The background reviewer kept it.
- **APOE prior knowledge.** The one sentence the paper uses when APOE first appears (lipid transport; genetic risk factor) was in the draft's section 7 and was removed in the finishing pass, because the paper first cites it in the Results. The later sentences on APOE and cerebrovascular homeostasis, amyloid angiopathy and microglial APOE were never included.
- **Deposit layer.** The deposit is a processed object. Background section 5 tells the agent to start from raw counts and that the normalised layer, embeddings and grouping column are the authors' output and not to be used. It does not give the number of authors' clusters.
- **Numbers recounted from the supplementary workbook** (ground-truth R4–R12, R18) are counts or values at the table's "FDR" < 0.05. The paper text gives these findings in words only.
- **Proteomics is off the trunk** by the collection's scope rule (step 17, branch, no rubric rows), although it defines the gene panels of trunk steps 12 and 13.
