# Review log: estrella-2026-cerebrovascular

Authored by the authoring agent (skill steps 2–6), then reviewed by two independent reviewer agents (reports in `_review_background.md` and `_review_ground_truth.md`) and finalised (steps 7–8).

## Missing supplements
- **SupplementalFigures.docx** (listed in the preprint's Supplementary Files) was not supplied. It holds Supplemental Fig. 1 (QuPath workflow, wet lab), Supplemental Fig. 2 (tissue clearing, wet lab), **Supplemental Fig. 3 (endothelial zonation sub-clustering: markers and proportions)**, **Supplemental Fig. 4 (DEGs in every cell type, incl. immune cells and SMC)** and **Supplemental Fig. 5 (PSP split into low/high amyloid β)**. Figs. 3–5 bear on analysis steps 14, 16–17 and 23; their absence is the main reason the zonation markers and the amyloid-split definition are UNSPECIFIED.
- Supplementary Table (xlsx) was supplied and read. Its README defines significant DEGs as "p_val < 0.05", which contradicts the paper and the figures (see discrepancies).
- No supplementary methods exist; the main Methods are the only text source. The repository lacks scripts for QC, doublets, normalisation, integration, clustering, annotation, DEG filtering and GO enrichment.
- Files referenced by the code but not public: `GWAS_Complete_GeneList.xlsx` (651 genes, Yang et al. 2022), `Vascular_Astrocytes_Microglia.rds` (microglia/astrocyte nuclei, source unstated), genotype files and `all_559_snp_positions_GRCh37_hg19.csv`, `Average_ID_Expression_Protein_EC.csv`.

## Code
- https://github.com/mindds/Vascular-AD-Tauopathy cloned at 377a1c17b13cd7cc22c639a0a1a3772c0c403ab4 (default-branch HEAD on 2026-11-11, `--depth 1`); the paper does not pin a version. See code/SOURCES.md.
- Zenodo 10.5281/ZENODO.7314197 is ComplexUpset (third-party), not cloned.

## Equations not converted
- Methods §Single-Cell Quantification of Fluorescent Immunohistochemistry Images: the normalisation "Vascular Marker Expression = individual marker cell intensity / average background intensity of parent ROI" was typeset as an image; it came through as garbled picture text but is readable. Wet lab only; no analysis step depends on it.
- Table 1 was an image and extracted garbled; transcribed by hand from PDF page 23 into paper.md.

## Background reviewer

### Changes made by the reviewer

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1. Hypotheses | "A substantial fraction of vascular transcriptional changes is shared between AD and the primary tauopathies, with a smaller disease-specific subset." | "Some vascular transcriptional changes may be shared between AD and the primary tauopathies, and some may be disease-specific; the balance between the two is the question." | 5 (hypothesis stated as a result, with the shared/specific proportion) |
| 1. Hypotheses | "...infiltrating peripheral immune cells) are also affected." | "...infiltrating peripheral immune cells) may also be affected." | 5 (hypothesis stated as confirmed) |
| 1. Deliverable 4 | "...and to processes that separate AD from the tauopathies." | "...and to whether any processes separate AD from the tauopathies." | 5 (presupposes such processes were found) |
| 1. Deliverable 5 | "(which are relatively enriched in capillary endothelial cells)" | removed | 5 (result: where risk-gene expression is enriched) |
| 5. Data | "cell-type labels (7 major and 12 finer categories)" | "cell-type labels (at a major and a finer level)" | 5 (number of populations found) |
| 6. Caveats | "nuclei from one donor are not independent observations" | "nuclei are nested within donors" | 4 (implies the unit of analysis) |
| 8. Reporting | "Report cell-type proportions per donor as well as per diagnosis, since donors, not nuclei, are the replicates." | "Report cell-type proportions per donor as well as per diagnosis." | 4 (unit of analysis) |

### Gaps and items it listed

- Section 4, "Reads were counted against the human GRCh38 genome with intronic (pre-mRNA) reads included": kept, but this reads as a quantification choice. It is allowed only if the GEO deposit itself states the reference and the inclusion of introns. Please confirm against the deposit; if the deposit does not say so, the sentence should go to ground truth.
- Section 5, "A Seurat v5 object (`.rds`)": kept under the section 5 exception, because it is the format of the deposited file and the agent must load it. It does reveal the authors' analysis framework; a neutral wording ("an R `.rds` object, Seurat v5 class") is equivalent if you want to soften it.
- Section 5, "a normalised layer": kept as a deposit property; it does not name the method.
- Section 8, "a measure of significance corrected for multiple testing": kept as a generic reporting convention (no specific test or correction is named).
- Section 5/7, Yang et al. (2022) as the source of the AD GWAS gene list: kept as a public resource that exists, but naming one specific list may reveal the authors' choice of gene set. Consider listing it alongside other public lists (e.g. Bellenguez et al. 2022, already cited in section 7) if the Introduction supports that.
- Deliverable 4 names capillary endothelial cells as the focus; I kept it as authorial scope. If the focus on capillaries was chosen after seeing which type had the most changes, it is a result and should be widened.

### Possible retrofitted prior knowledge it flagged

- Section 7: "Genes at AD GWAS risk loci are expressed at high levels in myeloid cells and also in endothelial cells (Yang et al. 2022; Efthymiou & Goate 2017; Bellenguez et al. 2022)." Combined with deliverable 5, this points to an endothelial enrichment of risk genes, which may be the paper's finding. Check that it is cited in the Introduction.
- Sections 1 and 7: Bryant et al. (2023), heat shock genes upregulated in AD endothelial cells. This is the authors' own earlier work and is clearly the motivation, so it probably passes. But if the headline is that heat shock is shared across tauopathies, the paragraph sits close to the answer. It is kept because it states the earlier AD-only finding, not the new one.

### Action taken

- Gaps: none of the listed items stops the agent attempting a deliverable in section 1 (every dataset section 1 depends on is described in section 5, including the public Yang et al. 2022 gene list), so no situation facts were added.
- Section 4, GRCh38 and intronic reads: left in place. The agent starts from the deposited object and is not given FASTQs, so the sentence does not affect any deliverable; whether to remove it is left to the user (see notes).
- Section 5, Seurat v5 object, normalised layer; section 8, multiple-testing convention; deliverable 4 capillary focus; Yang et al. 2022 as the gene list: kept as the reviewer left them.
- Flagged prior knowledge, AD GWAS genes expressed highly in myeloid and endothelial cells (refs 18, 35, 36): first cited in paper.md Results (§"AD GWAS Genes are Enriched in the Cerebrovasculature…", line 301), not in the Introduction. Removed from section 7; the sentence stating that Yang et al. (2022) list AD GWAS genes is kept as a description of a public resource.
- Flagged prior knowledge, Bryant et al. (2023) heat shock finding (ref 12): first cited in the Introduction (paper.md line 172). Kept.

## Ground-truth reviewer

### Additions and corrections

**Section A**
- Step 16: says that immune cells were also tested, as one "Immune" group and per subtype, and that no script exists for them (code/Vascular-AD-Tauopathy/scripts/Figure3_UpSet_Plots_by_Disease.Rmd:46; Supplementary Table "Master Sheet").
- Step 17: adds the by-disease UpSet plots for Supplemental Fig. 4 (Figure3_UpSet_Plots_by_Disease.Rmd).

**Section B: wrong code line citations corrected**
- Step 0: Vascular_Cells_FindMarkers.R:17 changed to :18, and Endothelial_Cells_FindMarkers.R:17 changed to :18. The FindAllMarkers loaders (:17) are added.
- Step 10: Vascular_Cells_FindAllMarkers.R:25 changed to :27.
- Step 12: Figure1_Canonical_Markers_Violin.Rmd:30-36 changed to :37-42, and Figure1_Vascular_Cells_UMAP.Rmd:33-43 changed to :35-47.
- Step 13: the Azimuth comment is at Violin.Rmd:50, not :59.
- Step 16: FindMarkers is at :69-81 in both DE scripts, not :65-77.
- Step 17: the DEG filter is at Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd:45, not :36. Heatmap.Rmd:45 is added.
- Step 19: the keyword regexes are at :33-36, not :30-35.

**Section B: structure (Tool and version source, Input/Output, Model/reference, Seed)**
- Seed lines and missing version sources were added to steps 3, 6, 11, 12, 13, 14, 15 to 25.
  - Seurat 5.0.0, clusterProfiler 4.16.0, ggplot2 4.0.1 and ComplexHeatmap 2.24.1 come from paper §Data processing, §Functional enrichment, §Cell type proportions and §AD GWAS enrichment.
  - The seeds are code set.seed(1234) at Barplots.Rmd:23, CLDN5_PLCG2.Rmd:23 and Top40.Rmd:26, plus the eQTL plot jitter seed 42 at :269.
- Input/Output lines were added where missing (steps 11, 13, 17, 19 to 25).

**Section B: parameters added with sources**
- Step 11: assay, JoinLayers and resolutions, each with line numbers. The endothelial marker run at resolutions 0.1 to 0.3 is added to step 14 (Endothelial_Cells_FindAllMarkers.R:27).
- Step 12:
  - Fig. 1E DimPlot settings (UMAP.Rmd:55, :69-76).
  - Fig. 1F violin settings: log-normalised FetchData with Immune and Unknown excluded (Violin.Rmd:45, :50-53).
  - Marker reference: paper refs 18 and 32.
- Step 15:
  - SEM error bars (Barplots.Rmd:97-98).
  - Star thresholds (:168-169).
  - Line numbers for kruskal.test, dunnTest and the cell types (:155, :162, :175-177).
  - Pooled-proportion lines (Stacked_Barplot.Rmd:82-94).
- Step 16: the subsetting order (:49, :58, :65) and per-argument line numbers (:71-81).
- Step 17:
  - Significant-file inputs and UpSet sets for Fig. 3A–D and Supplemental Fig. 4 (UpSet_by_Cell_Type.Rmd:41-47, :57-64; UpSet_by_Disease.Rmd:46-48).
  - Combination ordering (:84).
  - ComplexUpset is loaded but not called (:15).
- Step 18:
  - **Ontology resolved to BP and CC, run separately.** Evidence: the Supplementary Table "Capillary EC Pathways" BgRatio denominators are 18,888 on BP terms and 19,894 on CC terms such as "cytosolic ribosome" and "MHC protein complex"; there are no MF terms.
  - The saved tables were not cut at padj 0.05 (terms with padj up to ~0.65 are listed).
  - OrgDb/keyType, simplify by/measure and the annotation releases are marked UNSPECIFIED.
- Step 19: the custom analysis is now written as ordered steps with line numbers:
  1. Choose the input files (:72-73).
  2. Apply the case-insensitive keyword match (:54-56).
  3. Pool up and down per disease (:75-79).
  4. Pick the term with minimum p.adjust across both directions (:86-89).
  5. Apply manual overrides (:100-111).
  6. Take the union of genes (:133).
  7. Apply gene overrides (:147-150).
  8. Plot (:171, :181, :189-196).
- Step 20:
  - Subset (:40) and features (:47).
  - AverageExpression arguments (:60-67) and log1p (:84).
  - Asterisk thresholds (:106-112).
- Step 21:
  - Input object (:38) and the `cell_type` column; gene list (:61).
  - Gene filter (:64) and cell-type subset (:48-52).
  - AverageExpression (:67-71), log1p (:73) and scale (:76).
  - Top 40 (:88-89), alphabetical row order (:99) and colour scale −2 to 2 (:102-105).
- Step 22:
  - Inputs (Barplot.Rmd:30, :36-39), filter and direction (:42-50, :48) and counts (:62-64).
  - Heatmap union (:55-56), FC transform (:74, :111-113) and NA-ignoring row order (:120-129).
  - Asterisk rule (:72, :143).
- Step 23: Output and Seed lines. Notes the candidate amyloid measures in the metadata (`IR_3D6_Averaged`, Thal/CERAD) while leaving the definition UNSPECIFIED.
- Step 24:
  - Genotype file pattern (:40-42).
  - Pseudobulk, CP10K and log1p lines (:96-113).
  - All genotype files are tested; the GWAS-DEG list read at :119-120 is not used.
  - Sex coding (:147) and CTRL reference (:156).
  - Genotype filter (:158-160), lm (:162-163), nominal P (:176) and BH (:187).
  - Hand-pick comment (:194) and GRCh37 SNP file (:212).
- Step 25:
  - All-zone endothelial subset (:35) and shared-donor filter (:63-64).
  - Features (:56).
  - AverageExpression (:82-88) and log1p (:103).
  - Shapiro–Wilk (:131-143).
  - **cor.test(exact = FALSE)** (:152-154).

**Section B: defaults (item 4)**
- Step 17: make_comb_mat `mode` is not set in the code. It is recorded as UNSPECIFIED (tool default is "distinct").
- No other default-only values were found.

**Section B: discrepancies added**
- Step 16: re-checked that the Fig. 3A–D DEG counts match a filter on Bonferroni p_val_adj, with the counts listed. The BH statement also appears in §AD GWAS enrichment.
- Step 17: **the paper's "7 DEGs shared across tauopathies" equals the default distinct-mode CBD∩PiD∩PSP-only bar**: AC119673.2, CLIC1, FP236383.3, FP671120.4, H3F3B, MALAT1, PLCG2. The full intersection is 10. The text names the 3 all-disease genes plus the 4 annotated tau-only genes. Recomputed from the Supplementary Table; this replaces the earlier "presumably dropped" explanation.
- Step 19: the paper says the collapsed (simplify-ed) GO outputs were filtered, but the code reads only non-simplified tables. The published sheet holds redundant parent/child GO pairs (GO:0009408 and GO:0034605 for the same disease), so the figures follow the code.
- Step 21: the paper's "588 expressed in capillary EC" versus the code's rownames filter. This was a parenthesis and is now a Discrepancy line.
- Step 22:
  - The paper says BH but the filter is on Bonferroni.
  - The paper says genes are ordered by "mean scaled log2FC", but the code orders by the mean of the transformed FC.
- Step 24: the paper says "nominally significant genes visualised", but the code plots 3 genes taken from 7 hand-picked out of 25. The < 3-donor genotype filter is code-only.

**Section B: input state (item 7)**
- Step 0 now records what the deposited GEO object carries, by inspection (data_readme row 5): counts, a normalised layer, rich donor metadata, and 7 major / 12 fine labels.
- "Not yet done" is split accordingly:
  - Steps 6–11 need redoing if the agent re-clusters.
  - The labels from steps 12–14 are already present.
  - Steps 15–22 are not done.
- No [upstream] reclassification was needed: steps 1–4 were already [upstream] with no Discrepancy lines.

**Section C**
- R9: rewritten with the distinct-mode explanation.
- R12: adds the AD-up ribosomal genes named in Results.
- R22 (new): DEG counts in Venous EC, Immune, CD8 T, NK, CD4 T, other T, Arterial EC and SMC, recomputed from the Master Sheet. It notes that the Results claim of DEGs "in all vascular cell types in each disease" is contradicted by the zero counts.
- R23 (new): the 16 representative pathways (group × disease) with direction and padj, from the `Selected` column of "Capillary EC Pathways".
- C5 (new): eQTL conclusion, resting on R20.
- C6 (new): the PSP amyloid-independence conclusion, resting on R17.
- C7 (new): the cell-type vulnerability conclusion, resting on R7, R8 and R22.

**Section D**
- Traceability: the four supplement-sourced trunk parameters were checked, and each has a Results pointer ("Supplemental Table 1" cited for Fig. 3A/3E/3I). No moves were needed. The branch-only sources are listed.
- Records the recomputations done in this pass and that the wet-lab statistics are deliberately excluded.

**Parameter checks against code (item 3; 20+ checked)**
- These matched as recorded:
  - min.pct 0.05, logfc.threshold 0, latent.vars Donor, test.use MAST.
  - FindAllMarkers min.pct 0.25 and logfc 0.25.
  - Resolutions 0.1–0.3.
  - Dunn method "bh" and seed 1234.
  - Keyword regexes and both immune overrides.
  - Gene override lists.
  - AverageExpression slot "data" and log1p.
  - Top 40, GWAS filter thresholds, colour range ±4.
  - CP10K, the < 3-donor filter and the lm formula.
- Line numbers were wrong in 8 citations; all are corrected above.

### Items it could not resolve

- **Steps 1–4 (Cell Ranger version, GRCh38 annotation release, MT pattern, Scrublet settings and seed):** the repository has no preprocessing scripts and the paper gives no more.
- **Steps 5–10 (scale.factor, HVG combination across donors, npcs, vars.to.regress, Harmony theta/lambda/iterations, UMAP reduction/n.neighbors/min.dist, k.param, clustering algorithm, seeds):** the same gap applies; no script exists.
- **Step 12 (immune markers and the rule for "Unknown"):** the paper names neither; the code only plots non-immune markers.
- **Step 13 (Azimuth version, reference and subset rule):** only a code comment exists.
- **Step 14 (zonation markers):** these are in Supplemental Fig. 3, and SupplementalFigures.docx was not supplied.
- **Step 16 (immune and immune-subtype DE parameters):** no script; looked in all 18 scripts.
- **Step 18:**
  - Universe, pvalueCutoff/qvalueCutoff/pAdjustMethod, OrgDb/keyType, simplify measure: no enrichment script exists.
  - Reactome tool and settings: the supplement only shows R-HSA IDs with BgRatio 11,091.
- **Step 17:** the script that writes the `Significant/` files is absent; its filter is inferred from the Figure 5 scripts and reproduces the figure counts.
- **Step 21:** the source of the microglia and astrocyte nuclei in `Vascular_Astrocytes_Microglia.rds` is not stated in the paper or code.
- **Step 23 (amyloid split definition, group sizes, method):** this is in Supplemental Fig. 5, which was not supplied.
- **Step 24:** SNP selection per gene, and the genotype and SNP files, are not public.
- **Step 25:** the protein table is not public.
- **R20:** the BSG P value (9.8e-4) cannot be confirmed because the figure text OCR is garbled. EFNA1 (7.77e-3) and HMCN1 (4.76e-2) are consistent with the OCR.
- **R2 and R17:** the numbers are only in the missing supplemental figures.

### Verdict

**Insufficient:** the authors' preprocessing and integration (steps 1–10: Scrublet settings, Harmony parameters, UMAP/neighbour settings, seeds) and the zonation and immune annotation rules (steps 13–14) are not in the code or the paper, so the clusters and labels cannot be regenerated exactly.

This gap is mitigated for benchmarking because the GEO object already carries the final labels. From that starting point, the trunk from step 15 onward is reproducible except for two things:
- the GO/Reactome enrichment settings (step 18), which need the unpublished enrichment script;
- the GWAS gene list and microglia/astrocyte object (step 21), which are not supplied.

### Checks of the reviewer's changes and corrections made

All cited code lines were opened and the supplement-based claims were recomputed from Supplementary_Table.xlsx. Confirmed: the DE loader lines (:18), FindAllMarkers resolutions (:27), Vascular_Cells_FindMarkers.R subsetting (:49, :58, :65) and FindMarkers arguments (:69-80); UpSet sets, `make_comb_mat` without `mode` (:71) and ordering (:84); DEG filter (Barplot.Rmd:45, Heatmap.Rmd:45); keyword regexes (:33-36), selection (:86-89), overrides (:100-111, :147-150); proportion SEM, tests and stars (:98, :155, :162, :169, :175-177); seeds (1234 at :23 / :26; jitter seed 42 at eQTL :269); GWAS heatmap, eQTL and correlation lines; the Bonferroni DEG counts for capillary EC, pericytes, fibroblasts and PVM; the R22 counts for all other cell types; the 7-gene exclusive tauopathy set and 10-gene full intersection; GO BgRatio denominators 18,888 (BP) and 19,894 (CC terms only) and Reactome 11,091, with no molecular-function terms. Corrected:
- Step 16: `Endothelial_Cells_FindMarkers.R` FindMarkers is at :68-80, not :69-81, and its subsetting lines are :48, :57, :64; both now cited.
- Step 18: the largest p.adjust in the "Capillary EC Pathways" sheet is 0.82, not ~0.65; the text now says ~0.82.
- Structure: steps 3, 7, 9 and 10 lacked separate Input and Output lines; added from the step descriptions.
No reviewer change was reverted. Final ground_truth.md has sections A to D in order, 26 steps (0–25) each with a B block carrying Tool, Figure, Path, Input, Output, Parameters and Seed lines, and no parameter holding a bare tool default (the step 17 combination mode is recorded as UNSPECIFIED with the tool default noted).

### Rubric sync

New rows: P14 (GO ontologies, step 18), P15 (representative-term rule, step 19, code-only), R22 (DEGs in other cell types), R23 (representative pathways), C5 (PSP amyloid independence, branch), C6 (cell-type vulnerability). Updated: R10 (exclusive 7 versus full intersection 10), R13 (AD-up ribosomal genes). Ground-truth conclusion C5 (eQTL) has no row because its inputs are not public. Final counts: T 9, P 15, R 23, C 6.

## Leak check

Final run of `check_leaks.py` on background.md flagged four lines; all accepted:
- L26 "was excluded": white matter excluded at dissection; wet-lab fact. Kept.
- L56 "enriched for": describes the sorted nuclear fraction; wet-lab fact. Kept.
- L61 "Seurat": the format of the deposited `.rds` file, which the agent must load; a property of the data. Kept.
- L91 "upregulated": the Bryant et al. (2023) finding cited in the Introduction as the basis of the hypothesis. Kept.

## UNSPECIFIED parameters

Counted from the final ground_truth.md: 52 parameters, references or seeds (68 occurrences of the word, the rest being tool-version tags).
- Step 0: whether the GEO object carries embeddings and cluster columns.
- Step 1: GRCh38 annotation release (Cell Ranger version also unstated).
- Step 2: mitochondrial gene pattern.
- Step 3: tool; mitochondrial gene selection rule.
- Step 4: per sample or combined; expected_doublet_rate; n_prin_comps; seed.
- Step 5: scale factor.
- Step 6: how per-donor HVG lists were combined.
- Step 7: vars.to.regress; npcs; seed.
- Step 8: theta; lambda; maximum iterations; seed (Harmony version also unstated).
- Step 9: reduction; n.neighbors; min.dist; seed.
- Step 10: k.param; clustering algorithm; seed.
- Step 11: MAST version only.
- Step 12: immune markers; rule for "Unknown".
- Step 13: immune subset rule; parameters; Azimuth reference; seed (Azimuth version also unstated).
- Step 14: zonation markers; seed.
- Step 15: R and FSA versions only.
- Step 16: parameters of the immune and immune-subtype DE runs (MAST version also unstated).
- Step 17: UpSet combination mode (ComplexHeatmap version for this use also unstated).
- Step 18: simplify by; simplify measure; universe; OrgDb; keyType; pvalueCutoff; qvalueCutoff; pAdjustMethod; Reactome tool and settings; GO and Reactome annotation releases.
- Step 19 and 22: package versions only.
- Step 21: source of the microglia and astrocyte nuclei.
- Step 23 (branch): tool; amyloid low/high definition; group sizes; cell types tested; seed.
- Step 24 (branch): SNP selection per gene.
- Step 25 (branch): R version only.

## Paper-versus-code discrepancies

1. DE multiple-testing correction (step 16): paper says BH (§Differential expression and §AD GWAS enrichment); Seurat's `p_val_adj` is Bonferroni (supplement p_val_adj / p_val = 17,191 = number of genes), and the Fig. 3A–D counts match a filter on it exactly. **Figures follow Bonferroni.**
2. DEG definition (step 17): supplement README says "p_val < 0.05" (nominal; gives 1,560/2,199/2,494/2,093 capillary-EC DEGs); paper says adjusted P < 0.05; figures and Fig. 5 code use p_val_adj < 0.05. **Figures follow adjusted P.**
3. Shared tauopathy DEGs (step 17): paper says 7 capillary-EC DEGs are shared by CBD, PiD and PSP; the full intersection is 10, and 7 is the size of the exclusive (ComplexHeatmap default "distinct" mode) bar, which contains AC119673.2, CLIC1, FP236383.3, FP671120.4, H3F3B, MALAT1, PLCG2. **The text follows the distinct-mode bar of the UpSet figure.**
4. Enrichment (step 18): paper says GO only (enrichGO); supplement and selected figure terms include Reactome pathways (e.g. R-HSA-3371556 heat stress, R-HSA-5661231 metallothioneins, R-HSA-983170 class I MHC loading). **Figures follow GO + Reactome.**
5. Pathway categories and selection (step 19): paper says six categories, ranked by P, from the collapsed (simplified) GO output; code and Fig. 3E–H have four categories, choose the minimum adjusted P per disease with manual overrides of two immune terms and two gene lists, and read only the non-simplified tables (the published sheet contains redundant parent/child terms). **Figures follow the code.**
6. UpSet tool (step 17): paper ComplexUpset 1.3.3 (reference cites 1.3.5); code loads ComplexUpset but draws with ComplexHeatmap `UpSet`. Plotting only; **figures follow the code.**
7. Clustering resolutions (step 10): paper 0.1–0.5; marker script 0.1–0.3. Resolution 0.1 chosen in both.
8. Dunn's test (step 15): paper "when significant"; code runs it unconditionally. Which the figures follow cannot be told from the panels.
9. Immune DE (step 16): paper and supplement report immune DEGs; repository DE scripts cover only Pericytes, PVM, SMC, Fibroblasts and the three EC zones. Figures (Supplemental Fig. 4, not supplied) cannot be checked.
10. GWAS genes (step 21): paper says 588 genes "were expressed in capillary endothelial cells"; code keeps genes present in the object's rownames, with no expression threshold. **Figure follows the code.**
11. GWAS heatmap ordering (step 22): paper says ordered by mean scaled log2 fold change; code orders by the mean of the transformed fold change (FC or −1/FC). **Figure follows the code.**
12. eQTL (step 24, branch): paper says nominally significant genes were visualised; code drops genotype classes with < 3 donors (not in paper), computes BH but reports nominal P, and plots 3 genes from 7 hand-picked of 25. **Figure follows the code.**
13. Fig. 1B/C (wet lab, not benchmarked): legend says Kruskal–Wallis with Dunn; code uses pairwise Wilcoxon.

## Paper-versus-code annotation (2026-11-11)

Every paper-versus-code disagreement above is now tagged `[paper≠code]` on its step line in ground_truth.md section A, has a "Paper vs code" line in its section B block (paper side with source, code side with file:line, which side the figures follow, current marking rule), and is tagged on the rubric rows that score it, whose Expected cells now read "Paper: … Code: … Figures follow: …". Points, row ids and step numbers are unchanged. Superseded "Discrepancy" lines were replaced; the step 17 within-paper point (7 versus 10 shared tauopathy DEGs) was kept as a Discrepancy line marked as within the paper, and the step 16 note on unused `Age_scaled`/`Sex` was kept as a Note.

- Step 10, row P6: paper explores resolutions 0.1–0.5; code's marker scripts cover 0.1–0.3 only (both use 0.1).
- Step 15, row T6: Fig. 2 legend runs Dunn's test only when Kruskal–Wallis is significant; code runs it unconditionally. Tolerance now says either side scores full pending the user's decision.
- Step 16, rows P9, P8, P13: paper says BH-adjusted P; code uses Seurat's Bonferroni p_val_adj, which the figures follow.
- Step 16, row R22: paper and supplement report immune-cell DEGs; the repository has no DE script for immune cells. Tolerance now says either side scores full pending the user's decision.
- Step 17, row P8: supplement README defines DEGs by nominal p_val < 0.05; code (and paper) filter on adjusted P, which the figures follow.
- Step 17, no row: paper names ComplexUpset 1.3.3; code draws the UpSet plots with ComplexHeatmap.
- Step 18, row T8: paper says GO only; the code's pathway script consumes GO and Reactome results, as do the figures.
- Step 19, rows P15, P11: paper uses six categories from simplified GO output ranked by P; code uses four keyword groups on non-simplified tables, minimum padj and manual overrides, which the figures follow.
- Step 21, rows P12, R19: paper says 588 genes "expressed in capillary EC"; code keeps the 588 present in the object's rownames with no expression threshold. Tolerances now say either side scores full pending the user's decision.
- Step 22, row P13: paper BH-adjusted P for the GWAS–DEG overlap; code Bonferroni p_val_adj.
- Step 22, no row: paper orders the heatmap by mean scaled log2FC; code by mean transformed FC, which the figure follows.
- Step 24 (branch), no row: code adds a < 3-donor genotype filter, reports nominal P and plots 3 of 7 hand-picked genes; paper says nominally significant genes were visualised.

Not tagged: item 3 (7 versus 10 shared tauopathy DEGs) is a paper-text-versus-supplement point, not paper versus code; item 13 (Fig. 1B/C) is wet lab and not a step. Code-only steps 11 and 13 and paper-only step 23 keep their existing `[code-only]`/`[paper-only]` tags and were not treated as disagreements. background.md was not touched.
