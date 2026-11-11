# Review log: otero-garcia-2022-nft-susceptibility

Final version. The authoring pass (skill steps 2 to 6) wrote the opening material; the two reviewers ran as independent passes and edited their files in place; a finishing pass checked the ground-truth reviewer's changes against the sources, dealt with the background reviewer's gaps and flags, brought the rubric into line, ran the leak check and wrote the sections from 'Background reviewer' onwards. Reviewer reports are kept as `_review_background.md` and `_review_ground_truth.md`.

## Missing supplements

None. The text cites Figures S1 to S9 and Tables S1 to S7 and no Supplementary Note or Supplementary Methods. All were supplied: `mmc1.pdf` (Fig. S1-S9 and Table S1, converted to `supplement.md`) and `mmc2.xlsx` to `mmc7.xlsx` (Tables S2 to S7, indexed in `supp_files_index.md` and opened directly for this draft).

Not supplied, and not strictly supplements:

- Analysis code. The paper states "This paper does not report original code" and links no repository (`code/SOURCES.md`). This, not a missing supplement, is the main cause of the UNSPECIFIED entries below.
- The per-series description of the GEO deposit (`data/GSE129308/background.md`, referred to by `data_readme.md`) was not available to this pass; only the one-line row in `data_readme.md` was. The GEO record was not consulted. As a result the identity of the 27 deposited libraries (the design accounts for 24), their chemistry (v2 or v3) and whether the matrices are exon-aligned or intron-inclusive are not established. `background.md` section 5 and `ground_truth.md` step 0 say so. Whoever holds the per-series description should fill these in; if the three extra libraries turn out to be the nuclei libraries of the soma/nucleus pilot, the "not established" rows in background section 5 and the attemptable-row list in the rubric notes need revisiting.
- The protocols.io soma-isolation protocol (wet-lab) was not fetched; the STAR Methods describe the same procedure.

## Equations that did not convert

No equation in the paper or supplement is typeset as an image. Three model formulae are inline text in the STAR Methods, and the "~" in each was lost in conversion (replacement character). They were restored by hand in `paper.md`, with a comment at the top of that file:

- "Statistical analysis of NFT and cell death susceptibility": `betareg(Relative.Abundance ~ Condition, data = data, type = "BC")`.
- Same subsection: `Relative.Abundance ~ AT8.condition + (1|Donor)` with `beta_family` (glmmTMB).
- "Histological validation in human brain tissue" (wet-lab): `IntDen ~ AT8 + (1|sample)`.

Also restored in `paper.md`: the "greater than or equal to" sign before percentages in the Methods and legends, which had converted to the letter "R" ("R 25%", "R 20%", "R 10%", "R20%"). Other replacement characters (the minus in "AT8-", en dashes in ranges, degree signs, "~" before approximate numbers) were left as converted. One combination rule is not an equation but is stated only in words: the Fig. 2I legend's rule for the predicted percentage of tangle-bearing neurons in tissue (ground truth step 11). Its arithmetic is UNSPECIFIED; a reconstruction that reproduces the published values is recorded there and labelled as such.

Figure panels whose embedded text did not convert usefully: Fig. 2I, Fig. 7D, Fig. 8B-D, Fig. S4. Fig. 2I and Fig. 7D were read from rendered page images (main PDF pages 5 and 13); the Fig. 8C-D quantities were recomputed from Table S6.

## Background reviewer

Changes made by the reviewer in `background.md` (as reported; all stand):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1, deliverable 2 | "the share of tangle-bearing somas, per donor, and an estimate of the proportion..." | "the share of tangle-bearing somas, and an estimate of the proportion..." | 4 (unit of analysis) |
| 1, deliverable 3 | "and the biological processes they represent, with particular attention to synaptic genes." | "and the biological processes they represent." | 5 (points at one process among the candidate hypotheses; reads as the finding) |
| 5, other-datasets table | "Pilot comparison ... from BA9 of 4 healthy donors (about 74,000 cells)" | "Pilot comparison ... from BA9 of 4 healthy donors" | 5 (authors' cell count, not a property of the deposit) |
| 5, other-datasets table | "Bulk-tissue co-expression resources (ROSMAP; AMP-AD consensus modules), ENCODE ChIP-seq, TRANSFAC motifs / No / External resources; TRANSFAC is licensed" | "Other external bulk-tissue and regulatory-genomics resources / No / External resources, some licensed" | 1, 3 (named resources reveal the co-expression-module and motif/ChIP enrichment analyses) |
| 5, scope paragraph | "The authors' comparison of soma and nucleus preparations, their re-analysis of the two published datasets and their transcription-factor analyses rely on data outside GSE129308" | "The authors' comparison of soma and nucleus preparations and their work with the published datasets and other external resources rely on data outside GSE129308" | 3 |
| 6, frozen-tissue bullet | "In the authors' pilot comparison of soma and nucleus preparations (not provided), gene detection and the recovery of neuronal populations were similar, with a modest over-recovery of two rarer excitatory populations in soma preparations." | removed | 5 (result of the authors' analysis) |
| 8, bullet 1 | "Proportions of neuronal populations are reported per donor and summarised across donors, not computed from pooled cells; the denominator (all neurons, or excitatory and inhibitory neurons separately) is stated." | "Proportions of neuronal populations are reported with the denominator stated." | 4 (unit of analysis; choice of denominators) |
| 8, bullet 2 | "The tangle-bearing against tangle-free comparison is paired within donor; the AD against control comparison is between donors." | "The tangle-bearing and tangle-free fractions come from the same donors; AD and control somas come from different donors." | 4 (reads as test structure; the pairing as a design fact remains in section 3) |

Gaps and items the reviewer listed (as reported):

- Section 4, histology bullet (tangle prevalence 6.3% overall and by layer) is a measurement from the paper and so a result in the strict sense, and its layer breakdown hints at which populations are tangle-prone. Kept because it is wet-lab data not derivable from the deposit and deliverable 2 (proportion of a population carrying tangles in tissue) cannot be produced without it; section 2 already cites layer 2-3 and layer 5 susceptibility as prior knowledge. Consider keeping only the overall figure if the per-layer values are not needed.
- Deliverable 2 and section 6 bullet 1 together imply that sorted-fraction shares are to be rescaled by histological prevalence. Left as is (stated as facts and a deliverable, no procedure given), but it does outline that step.
- Deliverable 3 "For each population with enough tangle-bearing somas" implies a minimum-size exclusion without giving a number. Left in.
- Section 3 keeps "(paired)" / "(unpaired)" on the intended comparisons as design facts; if the rubric marks the pairing choice, these are the remaining pointer to it.
- Section 8 no longer says whether proportions are per donor or which denominators to use; if the rubric needs outputs in a specific form to be comparable, that is now unspecified.
- Section 5: "restricted to the barcodes called as cell-containing by the vendor's standard processing" points at the vendor pipeline without naming it; kept as a description of the deposit. Mapping of the 27 libraries to donor/fraction and the identity of the 3 extra libraries is still unresolved in the file; the agent needs it.
- Section 4/6: which libraries are v2 vs v3 chemistry, which samples were sorted on which instrument, and how control libraries were sequenced are stated as unknown; the agent cannot model these batches from the file alone.

What was done about the gaps:

- None was filled. No listed gap stops a deliverable of section 1 from being attempted, and none could be filled from `paper.md` with a situation-only fact.
- Library identity (27 deposited, 24 in the design) and chemistry per library: the paper does not tabulate either. Section 5 already sends the agent to the GEO sample records, whose titles identify donor and sorted fraction. Left as written; see the first item under "Missing supplements".
- Sorting instrument per sample and the sequencing of the control libraries: not stated in the paper. Left as stated unknowns in sections 4 and 6.
- Per-donor reporting and the denominators (section 8), removed by the reviewer: not restored. The rubric notes record that rows P19, T8 and T9 are marked as before.
- Histological tangle prevalence by layer (section 4), the "enough tangle-bearing somas" wording (deliverable 3), "(paired)" and "(unpaired)" in section 3, and the vendor-processing sentence in section 5: left as the reviewer left them.

Possible retrofitted prior knowledge flagged by the reviewer (as reported):

- Section 7, Tau pathology: "Pathological tau may spread through synapses (Franzmeier et al., 2019; Gibbons et al., 2019; Vogel et al., 2020)" and the "synaptic function" clause of the preceding sentence, if synaptic genes are the paper's headline finding.
- Section 7: "Bulk expression and network studies suggested vulnerability of microtubule-related pathways (Roussarie et al., 2020), the heat-shock response and autophagy (Fu et al., 2019)", and the matching list of candidate processes in the section 1 hypotheses paragraph.
- Section 7: "Morphological and molecular features proposed to underlie susceptibility ... larger cell size, low expression of calcium-binding proteins, sparse myelination, dysregulation of autophagy and of microtubule dynamics".
- Section 7 markers: the specific laminar genes listed (CUX2, RORB, THEMIS, FEZF2) and the mention of chandelier cells as a distinct PVALB type are standard, but check they are not there only because those populations are the ones the paper names.

Decision on each flag, by where `paper.md` first cites it:

| Item | First cited in paper.md | Decision |
|---|---|---|
| Tau disrupts axonal transport and synaptic function, stress response, neuroinflammation (Busche 2019; Malpetti 2020; Sherman 2016; Zhou 2017) | Introduction, first paragraph | Kept |
| Pathological tau may spread through synapses (Franzmeier 2019; Gibbons 2019; Vogel 2020) | Introduction, first paragraph | Kept |
| Bulk and network studies: microtubule-related pathways (Roussarie 2020), heat-shock response and autophagy (Fu 2019); the matching candidate processes in the section 1 hypotheses paragraph | Introduction, second paragraph | Kept, in section 7 and section 1 |
| "Morphological and molecular features proposed to underlie susceptibility ... larger cell size, low expression of calcium-binding proteins, sparse myelination, dysregulation of autophagy and of microtubule dynamics" (Bussiere 2003a; Dunckley 2006; Fu 2018, 2019; Roussarie 2020) | Discussion ("Previous studies have suggested morphological and molecular features ..."), where it interprets the susceptibility finding; Fu 2018 is cited nowhere earlier | Removed from section 7 |
| Laminar marker genes CUX2, RORB, THEMIS, FEZF2 | Results, "Census of neuronal subtypes exhibiting NFTs ...", in the sentence that names the populations the authors found; not in the Introduction | Removed. The bullet now reads "Excitatory neurons fall into populations with laminar identities, told apart by marker genes described in the reference taxonomies (Hodge et al., 2019)." |
| Chandelier cells as a distinct PVALB type | Same Results paragraph, describing a cluster the authors found (Hodge 2019) | Removed (the clause only; PVALB and SST types remain) |

Not flagged by the reviewer and left in place, for the user to judge: the class markers SLC17A7, GAD1, GAD2, LHX6, ADARB2, PVALB, SST, LAMP5 and VIP in section 7 are also first named in that Results paragraph, not in the Introduction. They are field-standard class markers and do not single out the susceptible populations.

## Ground-truth reviewer

No code exists for this paper, so every check was against `paper.md`, `supplement.md` and Tables S2, S4, S6 and S7.

Additions and corrections (as reported), each checked in this pass against the source cited:

| Where | Addition or correction | Source checked | Outcome |
|---|---|---|---|
| A, B: new step 32 | Per-library median genes and UMIs per soma, AT8+ against AT8-, paired t test; previously only result R2 | Results, "Census of neuronal subtypes exhibiting NFTs ...": "1,481 and 2,440 ... 1,248 and 2,062; paired t test; p = 0.01 and p = 0.02 ... Figures 2B and 2C" | Confirmed |
| B, all blocks | Bare "(paper)", "(Results)", "(legend)" citations expanded to the subsection holding the sentence (about 110 lines) | Subsection headings of the STAR Methods and Results | Confirmed on a sample; no value changed |
| B, steps 24-26 | R 4.0.2 cited to "Quantification and statistical analysis" | "R version 4.0.2 or GraphPad Prism version 9" | Confirmed |
| B, step 7 | Seed line added; sources for Tool and Model/reference | Methods, AD-only analysis subsection | Confirmed |
| B, step 9 | Methods pointer "Figures S4G-S4J" read as a misprint for Fig. S3G-J; 26-CC sentence quoted | Methods: "(Figures S4G-S4J)"; Fig. S3G-J legend: "MultiCCA analysis with 26 CCs was chosen for downstream analysis" | Confirmed |
| B, step 10 | Version source | Fig. S3 legend ("Seurat v2.4 package") | Confirmed |
| B, step 12 | UNSPECIFIED for workflow (b) UMAP, graph and clustering parameters; Fig. S3E-F content; discrepancy 11 + 7 against 11 + 6 | Fig. S3A-F legend: "11 excitatory neuron subtypes and 7 inhibitory neuron subtypes"; "absolute numbers" | Confirmed |
| B, step 14 | Reading of "163 genes upregulated in all clusters except Ex3" | Table S2 recomputed in this pass: 102 up and 22 down in all five; 162 up in Ex1, Ex2, Ex7, Ex10 and not up in Ex3; 155 if not DE at all in Ex3 | Confirmed |
| B, step 18 | UNSPECIFIED for other g:Profiler sources; Model/reference line | Methods, "GO enrichment analysis"; key resources table | Confirmed |
| B, step 20 | Fig. 6A-B and Fig. S6 construction; UNSPECIFIED for the test behind "1% FDR"; Model/reference line | Fig. S6 legend: "at least three of the five clusters" | Confirmed |
| B, step 23 | Model/reference line | Methods, three-group subsection ("as described above") | Confirmed |
| B, step 27 | betareg 3.1-4 `type="BC"` attributed; Fig. S1B; response; Fig. S1G thresholds; discrepancy 20 against 19 subtypes | Methods, "Statistical analysis ..." (names Fig. S1); Results "20 subtypes"; Fig. S1D legend (13 + 6); Fig. S8B legend (In1-In7); Fig. S1G legend | Confirmed |
| B, step 28 | UNSPECIFIED for Braak grouping; fractions tested; Model/reference line | Fig. S8C legend | Confirmed |
| B, step 30 | Fig. 8C and 8D descriptions; three UNSPECIFIED entries | Results, "NFT-specific versus common AD-associated transcriptome changes" | Confirmed |
| B, step 31 | Discrepancy extended: Methods describe two comparisons, Results, Fig. 8F and Table S7 use three; labels differ by source; background for non-AD comparisons UNSPECIFIED | Methods: "integrate the two comparisons into a single network"; Table S7 cluster sheets carry three p-value columns and a three-element flag (opened in this pass) | Confirmed |
| C, R2 | Points to step 32 | as step 32 | Confirmed |
| C, R22 | Cell numbers 74,283; 49,424; 15,368; 9,491 and glial breakdown | Fig. S1D legend | Confirmed |
| C, R23 | Significance levels; Ex1/2 over-represented in the published datasets | Fig. S8C legend | Confirmed |
| C, new R27 | Fig. S6: genes DE in at least three of five clusters; RIMS2, PNKD, CALY down; nine genes down in Ex3 and up elsewhere | Fig. S6 legend | Confirmed |
| C, new R28 | 15, 26 and 30 CCs similar; 26 chosen; 16 samples, 63,110 somas | Fig. S3G-J legend | Confirmed |
| D | Traceability entries for the supplement-sourced trunk parameters, betareg attribution, step 32, citation expansion; two "could not resolve" entries | Section D as written | Confirmed |

Changes reverted or corrected in this pass: none. Every addition is supported by the source it cites.

Structure after review: sections A to D in the template's order; 33 steps in A (0 to 32), each with a block in B; every block from step 1 on has Tool, Figure, Path, Input, Output, Parameters and Seed lines (step 0 uses the template's input block); no parameter holds a bare tool default. Where the paper says "default parameters" (Cell Ranger `count`, the first-pass `FindNeighbors`/`FindClusters`, `FindTransferAnchors`, `RunUMAP`) the phrase is recorded and no value is filled in.

One classification to note: step 32 is tagged trunk, although its output (Fig. 2B-C, result R2) feeds no later step and no conclusion in section C rests on it. It was left as the reviewer set it; rubric row R2 and the new P27 carry weight 1.

Items the reviewer could not resolve (as reported):

- Step 0: which 27 libraries the deposit holds (the design accounts for 24), the chemistry of each, and whether the deposited matrices are exon-aligned or pre-mRNA-aligned. The GEO record was not consulted.
- Step 25: how an AD donor's AT8+ and AT8- libraries are combined into one "AD" composition.
- Step 21: cell QC filters for the three-group dataset.
- Step 23: resolution and PCs for the excitatory and inhibitory subsets.
- Step 11: exact arithmetic of the predicted tissue percentage (reconstruction retained and labelled).
- Step 27: processing parameters of the control soma/nucleus reference; whether it has 6 or 7 inhibitory clusters; its accession.
- Step 12: whether Fig. S3 shows 6 or 7 inhibitory subtypes (figure text not legible).
- Step 15: which donor pairs were excluded (Fig. S4 axis not legible).
- Step 30: axes of Fig. 8D; how the fold-change percentage differences were computed.
- Step 32: pairing unit of the paired t test.
- Step 13: Seurat version (Methods say v4; Table S2 uses the pre-v4 column name `avg_logFC`).
- All seeds, and all analysis code (none published).

Verdict (as reported): sufficient to reproduce, to the extent the published sources allow. Every step, tool, version and stated parameter in the Methods, legends and supplementary tables is recorded with its source, and every quantitative result has a C row tied to a step. Caveats: the unresolved step 0 library identity, and trunk parameters the authors never state (three-group QC filters, subset clustering resolutions, the AD composition rule of step 25), where attempts cannot be scored against exact values.

Rubric after review (`rubric.md`): 73 rows (15 tool, 27 parameter, 25 result, 6 conclusion). Existing ids unchanged. New rows: P27 (step 32, depth comparison), R24 (C row R27, Fig. S6), R25 (C row R28, Fig. S3G-J; branch). Rows updated: R2 (source now step 32), R22 and R23 (numbers added from the Fig. S8C and Fig. S1D legends). Notes block kept; branch and attemptable lists extended with the new ids, and two notes added on what the reviewed background no longer states and on the inconsistencies found in review.

## Leak check

`check_leaks.py` was run on the final `background.md` (after the reviewer's edits and the three removals above): 0 lines flagged, so no line needed a decision and none is carried as accepted. (The one line flagged on the authoring draft, L69 "were filtered" in the homogenate sentence, had already been reworded; see the notes at the end.)

## UNSPECIFIED parameters

103 lines in section B of the final `ground_truth.md` carry UNSPECIFIED (89 in the draft), counted by step below. Entries marked (trunk) matter most.

- Step 0, input (1): what loads the matrices (no code). Also not established: which 27 libraries are deposited; exon or intron-inclusive counts; chemistry per library.
- Step 1, alignment `[upstream]` (3): expected-cells or force-cells setting; chemistry per library; release of the prebuilt GRCh38 reference.
- Step 2, pre-mRNA reference `[upstream]` (2): how the annotation was modified; other count parameters.
- Step 3, tangle-free dataset filtering (trunk) (3): exact Seurat v2 version; pattern defining "ribosomal genes"; minimum cells per gene.
- Step 4, normalisation and variable genes (trunk) (3): exact Seurat version; variable-gene function and binning; regression model.
- Step 5, PCA and clustering (trunk) (5): exact Seurat version; how PC significance was judged; modularity algorithm; t-SNE perplexity; seed.
- Step 6, markers (trunk) (2): how Wilcoxon and MAST results were combined; p-value adjustment method.
- Step 7, annotation (trunk) (3): criteria for a "mixed" cluster; which clusters were merged; seed of the subset-and-recluster stability check.
- Step 8, tangle-bearing dataset alone (branch) (3): exact Seurat version; number of CCs; seed.
- Step 9, combined dataset integration (trunk) (5): whether "regressed out mitochondrial genes" means the mitochondrial fraction as covariate; ribosomal and RP-clone gene removal; normalisation and regression of UMI count and sample; number of CCs computed; seed.
- Step 10, combined clustering (trunk) (2): k, random starts and iterations; seed.
- Step 11, census (trunk) (2): tool; exact arithmetic of the predicted tissue percentage, including whether per donor or pooled.
- Step 12, robustness (branch) (4): PCs and resolution for the subsets; integration variable; UMAP, neighbour-graph and clustering parameters of the second workflow; seed.
- Step 13, tangle-bearing against tangle-free DE (trunk) (5): MAST version (and, in effect, the Seurat version); why some clusters were not tested; expression values and assay passed to MAST; minimum cells per group; seed.
- Step 14, shared versus specific (trunk) (3): `heatmap.2` package version; ranking used to truncate the lists; values clustered. The definitions of "shared" and of the 163-gene set are not given in words (reconstructed from Table S2).
- Step 15, donor subsampling (branch) (3): which donor pairs; whether ranking was signed; seed.
- Step 16, TFBS (branch) (3): tool versions; significance cut-off; seed.
- Step 17, TF networks (branch) (2): tool; seed.
- Step 18, GO enrichment (trunk) (2): ordered or unordered query; other g:Profiler data sources queried.
- Step 19, enrichment map (trunk) (3): AutoAnnotate and WordCloud versions; AutoAnnotate clustering algorithm; seed.
- Step 20, SynGO (trunk) (4): SynGO release (Tool and Model/reference lines); clustering method of the Fig. 6C heatmap; test and multiple-testing method behind "1% FDR".
- Step 21, three-group assembly (trunk) (3): exact Seurat versions; cell QC filters; gene filters.
- Step 22, SCT integration (trunk) (4): exact Seurat versions; how control samples are classed on the sorting variable; anchor parameters and dimensions; seed.
- Step 23, two-level clustering (trunk) (5): resolution for each subset; PCs for the subsets; whether integration was re-run on subsets; fate of non-neuronal and mixed clusters; seed. The "default parameters" of the first pass are not listed by the paper and were not filled in.
- Step 24, paired composition test (trunk) (4): glmmTMB version; handling of zero proportions; link function; test statistic.
- Step 25, AD against control composition test (trunk) (2): how an AD donor's two sorted fractions were combined into one composition; handling of zero proportions.
- Step 26, ratio view (branch) (1): tool.
- Step 27, soma against nucleus (branch) (4): Seurat version; QC, normalisation, integration, PCs, resolution; DE test for Fig. S1G; seed.
- Step 28, reference mapping (branch) (3): prediction-score filter; assignment of donors to Braak groups; seed.
- Step 29, three-way DE (trunk) (3): MAST version; normalisation of exon counts before testing; seed.
- Step 30, overlap classification (trunk) (4): tool; axes of Fig. 8D; whether up and down lists were intersected separately; how the "8%-23%" and "9%-58%" fold-change differences were computed.
- Step 31, three-way enrichment maps (trunk) (3): FDR q cut-off for nodes; background list for comparisons against non-AD; seed.
- Step 32, depth comparison (trunk) (4): tool; pairing unit; timing relative to cell and gene filtering; sidedness.

## Paper-versus-code discrepancies


There is no code, so there are no paper-versus-code discrepancies. The discrepancies below are within the paper (text against Methods, figure legends or supplementary tables), with what the figures and tables appear to follow.

1. DE cut-off for tangle-bearing against tangle-free (step 13). Methods: `FindMarkers` in Seurat v4, absolute log2 fold change > 0.2, for all DE. Results, Fig. 4B and 6C legends, Tables S2 and S5: log fold change > 0.1; Table S2 uses the column name `avg_logFC` (pre-v4 Seurat, natural log) and lists genes down to 0.100. Figures and tables follow 0.1. The 0.2 value matches the three-way analysis (Table S6, step 29).
2. Number of annotated clusters in the tangle-free dataset (step 7). Methods: 23 clusters (13 excitatory, 7 inhibitory, 3 glial). Results, Fig. 2B and Table S2: 17 neuronal clusters (11 excitatory, 6 inhibitory) plus three glial types and mixed groups. Figures follow 11 + 6; 13 + 7 is the three-group result.
3. Cell numbers of the AD dataset. Results and Fig. 2 headers: 38,465 tangle-free and 24,660 tangle-bearing somas (sum 63,125). Table S2 "Cell Counts": 38,457 and 24,653 (sum 63,110, the "after QC" figure in the Fig. 2 legend). The table follows 63,110.
4. Subtype numbering. The Table S2 "Cell Counts" sheet uses an older numbering (Ex1-Ex11, In1-In6) that differs from the paper's (mapping in the ground-truth header). The Results sentence giving 5.6% for a layer 6b population calls it "Ex11", which is the old number for the paper's Ex13.
5. Table S6 "SUMMARY" sheet. The cell numbers on the rows labelled Ex5, Ex6 and Ex7 match the populations that Fig. 7D labels Ex6, Ex7 and Ex5. The DE counts on those rows agree with the per-cluster sheets and with the text. Fig. 7D and the text are taken as the naming to follow; cell numbers for these three should be matched by markers.
6. Table S6 legend against sheet headers: the legend defines pct.2 as AD tangle-free and pct.3 as non-AD; the headers label them the other way round.
7. Three-way DE cut-off in the Fig. 8G legend: "log2-fold change > 0.1"; text, Methods and Table S6 give 0.2, and no gene in Table S6 is below 0.2. Table follows 0.2.
8. Enrichment-map cut-offs for the three-way maps (step 31). Methods (said to apply to both maps): p < 0.02, q < 0.1, overlap 0.7. Table S7 legend: p < 0.05, overlap 0.5. Table S4 (five-subtype map) matches the Methods. Table S7 is taken as the record for the three-way maps.
9. SynGO term count (step 20). Results: 37 biological process terms. Methods and Table S5: 39. The table follows 39.
10. Synaptic genes "about 89%-95% up in Ex1, Ex2, Ex6 and Ex7" (Results). Table S5 gives 91%, 92%, 89% and 95% for Ex1, Ex2, Ex7 and Ex10; "Ex6" is taken to be a slip for Ex10.
11. Fig. 4B legend prints the fold-change cut-off as "< 0.1 or > 0.1" (minus sign lost).
12. Donor ages. Subject details: "Donor age ranged from 66 to 93 years". Table S1 lists donors aged 57, 61 and 62; the group means in the text agree with the table. Table S1 is used in `background.md`.
13. Software versions. The paper names Cell Ranger 3.1 throughout, but the earliest analysis used Seurat v2.4 and the deposited matrices carry 33,694 genes, the gene count of the older 10x GRCh38 reference; the Cell Ranger version and reference release behind the deposited matrices are uncertain (step 0, step 1).
14. Key resources table lists only the Chromium Single Cell 3' v2 kit; the Methods say v2 or v3 chemistry, and chemistry is an integration variable in step 22.
15. Number of comparisons in the three-way enrichment maps (step 31; added in review). Methods: two input comparisons, "integrate the two comparisons into a single network". Results, Fig. 8F legend and Table S7: three (three p-value columns per gene set). The figure and table follow three. The labels of the comparisons also differ between Results, Methods and the Table S7 legend.
16. Inhibitory subtypes in the AD-only dataset under the robustness workflows (step 12; added in review). Fig. S3 legend: 11 excitatory and 7 inhibitory. Results, Fig. 2 and Table S2: 6 inhibitory. Which Fig. S3 shows could not be read; Table S2 follows 6.
17. Neuronal clusters in the control soma/nucleus reference (step 27; added in review). Results: "20 subtypes". Fig. S1D legend: 13 + 6 = 19. Fig. S8B legend: Ex1-Ex13 and In1-In7 (20). Not settled by the text.
18. Figure pointer (step 9; added in review). The Methods cite "Figures S4G-S4J" for the choice of 26 canonical vectors; the panels are Fig. S3G-J. Read as a misprint.

## Notes from the authoring pass

- `check_leaks.py` was run once on the draft `background.md` before review. It flagged one line (L69, "were filtered", in the sentence about straining the homogenate, a wet-lab step); the sentence was reworded to "passed through a 100-micrometre cell strainer". A second run flagged nothing. The final leak check is recorded under 'Leak check' above.
- Judgement calls a reviewer may wish to revisit: (a) the histological tangle density (6.3% overall, and by layer) is given in `background.md` section 4 as a wet-lab measurement because deliverable 2 cannot be produced without it; the layer values overlap with prior knowledge cited in the Introduction but also foreshadow which layers are affected; (b) the transcription-factor analyses (steps 16-17, Fig. 4E) are classed as a branch although Fig. 4E is a main-figure panel, because they feed nothing, use only external resources and support no summary-level conclusion; (c) broad class markers in `background.md` section 7 (CUX2, RORB, THEMIS, FEZF2; LHX6, ADARB2, PVALB, SST, LAMP5, VIP) are given as field knowledge from the taxonomies the authors cite, while the specific marker combinations that define the authors' subtypes are withheld.
- The reconstruction of the Fig. 2I arithmetic (step 11) and the recomputed overlap categories (step 30) were derived by this pass from Tables S2 and S6; they are checks for the marker, not statements by the authors.
