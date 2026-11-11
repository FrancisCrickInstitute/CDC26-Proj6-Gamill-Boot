# Review log: lau-2020-ad-pfc-snrnaseq

## Missing supplements
- None missing. The main text cites "SI Appendix, Table S1–S5". These are the supplied Datasets S1–S5 (`lau/pnas.2008762117.sd01.xlsx` to `sd05.xlsx`). The SI Appendix (Figures S1–S7) was supplied and converted to supplement.md. It holds figures and legends only; no Supplementary Methods or Note is cited.
- External inputs to branch steps are not supplied and are not needed for the trunk: the Mathys et al. 2019 DEG lists, GSE33000, GSE15222 and MOUSEAC.
- No code repository is linked (find_links.py found none; see code/SOURCES.md). The ground truth comes from the text and the Datasets alone.

## Equations not converted
- None. The paper has no typeset equations. The subpopulation enrichment score is defined in words only: "averaging the z-scores of all AD-associated DEGs" (§Methods, Subcluster analysis; SI Fig. S5 legend). Its exact definition is UNSPECIFIED (see below).

## Background reviewer

Changes reported by the reviewer, applied as given:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1. Question and hypotheses | "Which of them carry the AD-associated expression changes of their parent type. Whether their share differs between AD and control. The genes and biological processes that set the AD-associated subpopulations apart." | "Which of them, if any, carry the AD-associated expression changes of their parent type. Whether their share differs between AD and control. The genes and biological processes that set any such AD-associated subpopulations apart." | 5 (presupposed that AD-associated subpopulations exist in each of the four types) |
| 3. Experimental design | "The comparison built into the design is AD against NC, with each donor as a biological replicate." | "The comparison built into the design is AD against NC." | 4 (unit of analysis for testing) |
| 5. Data | "Not provided and not part of the task: the bulk-tissue microarray cohorts and mouse-model expression data the paper used for comparison, and the published gene lists of earlier single-nucleus AD studies." | "No external expression data (other human cohorts, mouse models, or gene lists from earlier single-nucleus AD studies) are provided, and none are part of the task." | 3 (revealed which external comparisons the authors ran) |
| 8. Reporting conventions | "Report cell-type and subpopulation proportions per donor (the donor is the replicate), summarised by group with a measure of spread." | "Report cell-type and subpopulation proportions per donor, summarised by group with a measure of spread." | 4 (unit of analysis) |

Kept on purpose by the reviewer: the section 5 deposit dimensions (179,392 barcodes × 33,538 genes) and the deposit's cell-calling and GRCh38 pre-mRNA description, as properties of the deposited matrices; TaqMan, Qubit, Fragment Analyzer, OptiPrep, 10x Chromium 3′ v3 and NovaSeq 6000 as wet-lab assays or instruments.

Gaps reported: none that require filling. No gap was filled.

Flagged possible retrofitted prior knowledge, checked against where paper.md first cites each item:
- Section 7, glia support synapses (Parkhurst et al. 2013, ref. 7; Christopherson et al. 2005, ref. 8; Liddelow et al. 2017, ref. 9): first cited in the Introduction ("the loss of neurotrophic support (7–11)"). Kept.
- Section 7, glutamate excitotoxicity (Hynd et al. 2004, ref. 6): first cited in the Introduction ("impaired synaptic functions (3–6)"). Kept.
- Section 7, *C3* as a canonical microglial marker: the paper uses C3 only in Results, as its own marker for the microglial class (Results, Fig. 1B; ground truth R3). Removed from the microglial marker list.
- Section 1 opening (loss of blood–brain barrier protection and neurotrophic support) and the section 7 neurovascular-unit bullet (Zlokovic 2011, ref. 10; Zhao et al. 2015, ref. 11): Introduction. Kept.

## Ground-truth reviewer

Additions and corrections reported, each checked against its cited source:
1. Step 17, new discrepancy: the Dataset S5 Endo sheet has no gene below |log2FC| 0.2502, against about 0.00002–0.00009 in the other three sheets. Confirmed by recomputation from Dataset S5 (Endo minimum 0.2502; significant counts Astro 2,034, Endo 958, Mic 505, Oligo 701 also confirmed).
2. Step 17, display parameter for Fig. 4C/G, 5C and SI Fig. S6C (one direction, adjusted P < 0.1, log2FC ≥ 0.1). Confirmed against the Fig. 4, Fig. 5 and SI Fig. S6 legends.
3. Step 9, Fig. 1D top-five heatmap and SI Fig. S1C marker plot. Confirmed against the Fig. 1 and SI Fig. S1 legends and §Data Visualization.
4. Step 11, assay inference from 3,585–8,005 tested genes per type. Confirmed against Dataset S3 row counts.
5. Step 15, only positive scores plotted. Confirmed against the SI Fig. S5 and S7 legends.
6. Tool defaults added as "(tool default is …)" to UNSPECIFIED entries in steps 2, 4, 6–9, 11 and 17. The step 2 comparison with ~16,000 nuclei targeted was confirmed against §Methods (40 µL at 400 nuclei/µL; "we targeted ∼16,000 nuclei per sample"). The defaults themselves are tool documentation, not paper values, and are recorded as such in D.
7. C: R24 per-type overlap counts and GO terms (confirmed, paper Results and SI Fig. S4); new R26 (confirmed, paper Results "concordant in both sexes but to different degrees"); new C9 and C10 (confirmed, paper Results on validation and on mouse models, "conserved between humans and mice").
8. D Traceability: pointer check and default sources recorded.

Reverted: none.

Completed after the review (structural check): B blocks for steps 12, 18–25 lacked Seed lines, and steps 22–25 lacked some of Tool, Figure, Input, Output and Parameters. These were added from paper §Methods ("Data Validation by Comparison with Previous Studies"), the SI Fig. S1 and S7 legends and the existing step text. Sections A to D are in order, every A step has a B block, and no parameter holds a bare tool default.

Unresolved items, as reported:
- Integration settings, scaling, clustering, UMAP settings and seeds (steps 6–8): not in the Methods; there is no code.
- Cluster-to-cell-type map for the 43 clusters: not in the paper, the SI or the Datasets.
- The extra filter behind Dataset S2 (log2FC ≥ 0.50 floor, padj = 1 rows).
- Fold-change base (natural log from Seurat 3 against "log2"), P-adjustment method and DE assay (steps 11 and 17).
- z-score definition of the enrichment score (step 15).
- Statistical tests for the proportion comparisons (steps 10 and 16).
- GO, STRING and IPA versions, backgrounds and cutoffs (steps 13, 18, 19 and 20).
- The gene filter from 33,538 to 29,171 genes (step 3).
- OCR-garbled figure statistics (SI Fig. S1A, S5C/H, S7C P values; Fig. 3 P values; SI Fig. S7D).
- The 11 against 10 shared DEGs (step 12).

Verdict: Insufficient. The integration and clustering settings beyond dims, resolution and npcs are unstated and there is no code; the 43-cluster-to-cell-type map is not given; the enrichment score is defined in words only. Pipeline structure, stated thresholds, major cell-type proportions, per-cell-type DEG counts and the qualitative subpopulation findings remain scorable.

## Leak check

check_leaks.py on the final background.md: 0 lines flagged. Nothing to judge.

## UNSPECIFIED parameters

59 lines in section B carry UNSPECIFIED (62 occurrences in B).

- Step 1 (2): annotation release; reference build package (and mkref version).
- Step 2 (1): expected or forced cell numbers.
- Step 3 (3): mitochondrial gene pattern; the gene filter from 33,538 to 29,171 genes; the test behind "independent of age, sex, PMD and pathology … no batch effect".
- Step 4 (1): scale.factor.
- Step 6 (6): anchor.features; reduction; k.anchor, k.filter, k.score, k.weight; reference samples; features to integrate; seed.
- Step 7 (3): vars.to.regress; JackStraw replicates; seed.
- Step 8 (4): k.param; clustering algorithm; UMAP n.neighbors and min.dist; seed.
- Step 9 (6): min.pct and only.pos; P-adjustment method; assay; extra filter behind Dataset S2; Fig. 1D ranking and drawing tool; SI Fig. S1C plotting function.
- Step 10 (2): tool; statistical test.
- Step 11 (3): min.pct; P-adjustment method; assay.
- Step 12 (1): tool.
- Step 13 (5): service version; background list; test and correction; FDR cutoff; whether up and down genes were run separately.
- Step 14 (3): neighbour dims; whether HVGs, scaling, PCA or integration were recomputed; seed.
- Step 15 (1): z-score definition.
- Step 16 (2): tool; statistical test.
- Step 17 (2): min.pct, adjustment method and assay; number of genes shown in the signature plots.
- Step 18 (2): service version; background, test and cutoff.
- Step 19 (2): STRING version; score cutoff, evidence channels, list size and module method.
- Step 20, branch (2): IPA version; all settings.
- Step 21, branch (2): limma version; method for the sex-stratified plots.
- Step 22, branch (1): limma version.
- Step 23, branch (2): tool; concordance definition and GO settings.
- Step 24, branch (1): all parameters.
- Step 25, branch (2): tool; correlation type.

## Paper-versus-code discrepancies
No code exists, so there are no paper-versus-code discrepancies. Internal paper-versus-supplement inconsistencies a marker should know about:
- Fold-change base (step 11, 17). The paper and the Dataset headers say "log2". Seurat 3.0 FindMarkers reports a natural-log avg_logFC. Fig. 2C counts reproduce exactly from Dataset S3 values as given at \|value\| ≥ 0.1 and padj < 0.1, so the figures follow the Dataset values whatever their base.
- Shared DEGs (step 12). Fig. 2D and the text report 11 genes DE in all six types. Recomputation from Dataset S3 at the stated cuts gives 10 (eight MT- genes, SNAP25, VSNL1). The "2,190 DEGs" is the sum across types; the union is 1,685.
- Endothelial signature contrast (step 17). Methods say up- against down-subpopulations. Dataset S5 Endo is up against no change, as no endothelial down-subpopulation exists. The figures follow Dataset S5.
- Endothelial signature threshold (step 17). Methods give logfc.threshold = 0 for all subpopulation comparisons. The Dataset S5 Endo sheet has no gene below |log2FC| 0.25, so that comparison was probably run at 0.25 (the FindMarkers default). The figures follow Dataset S5.
- Cell-type marker table (step 9). The Methods say logfc.threshold 0.25 and padj < 0.1. Dataset S2 holds only rows with log2FC ≥ 0.50 and includes padj = 1 rows, so the cut for the table is unstated.
- Cell calling (step 2). The paper's wording for the Cell Ranger default ("top 10% of the 99th percentile") misstates the rule. It is recorded as the Cell Ranger 3.0.1 default.
- Cell types (step 9). No OPC class was called. The inhibitory-neuron signature genes LHFPL3 and PCDH15 are OPC markers, so OPCs were probably merged into "inhibitory neurons". This affects R1 and R2 marking: an agent that separates OPCs should not be penalised.
- OCR-garbled figure statistics (SI Fig. S1A R and P values, SI Fig. S5C/H and S7C P values, Fig. 3 P values). Check them against the PDF before marking on them.
