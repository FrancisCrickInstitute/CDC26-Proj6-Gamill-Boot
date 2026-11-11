# Review log: chen-2025-dap12-slit2

Final log. The authoring pass (skill steps 2–6), the two independent reviewers (step 7) and the finishing pass (ground-truth changes checked against sources, rubric synchronised, leak check) have all run. The reviewers' full reports are in `_review_background.md` and `_review_ground_truth.md`.

## Missing supplements

1. **Chen S. et al. 2022, Acta Neuropathol Commun 10:188 (ref. 34), the paper that generated GSE220442. Now resolved.** The whole GSE220442 analysis (Fig. 7E) defers to it: "preprocessed and integrated the six Visium datasets following the steps outlined in [34]", "excluding noise spots as previously described [34]", and levels 1–3 "based on their distance from AT8+ spots measured by our published human brain spatial transcriptome". It was not available to the authoring pass. It was in the workspace (`bench/GSE220442/chen-2022-spatial-ad-mtg/paper.md` and `supplement.md`) by the time of the ground-truth review, and the reviewer filled steps 0–4 from it; each value is sourced "ref. 34 §<section>". It is no longer missing.
2. **Supplementary Material 9, the supplementary figures (Supplementary Fig. 1–8) and their legends.** The article lists nine supplementary files; MOESM1–8 (the eight tables) were supplied and the ninth was not. The text cites these figures for analysis steps: Supplementary Fig. 3A–G (ambient removal, QC thresholds, clustering, annotation markers), 4A–C (microglial subcluster markers and signature correlation), 5A–H (neuron subclusters, inhibitory-neuron DEGs and pathways), 6A–F (oligodendrocyte subclusters, disease-associated oligodendrocyte comparison, pathways), 7A–E (CellChat pathways; Slit2 and Robo1 expression by cell type and genotype). Their legends are the likely source of the tests and thresholds now UNSPECIFIED in steps 15, 16, 19 and 20.
3. **The AT8+ spot annotations and cloupe files** at bmbls.bmi.osumc.edu/scread/stofad-2. The paper places them outside GEO. They were not fetched (the task forbids other web look-ups). Without them the grouping of step 4 cannot be reproduced; see "Notes for the reviewers and the user".
4. **A file-level description of the GSE220442 deposit.** `data_readme.md` has a single row for this series ("AD middle temporal gyrus but Visium spatial, not single-cell") and points to a `data/GSE220442/background.md` that is not in the workspace. Background section 5 and ground-truth step 0 therefore say that formats, dimensions, and the presence of counts, images, coordinates and labels are not recorded.

## Equations typeset as images

None. The paper contains no displayed equations.

## Notes for the reviewers and the user

- **Which analyses use GSE220442.** Only the spatial analysis of SLIT2 and ROBO1 in human middle temporal gyrus (Methods §"Spatial transcriptomic analysis of SLIT2 and ROBO1 using public Visium datasets"; Results §"Elevation of SLIT2 signaling and Myelin loss in human AD brain", second paragraph; Fig. 7E; supplementary Table 7 sheet `Figure7E`). Ground-truth steps 1–6. Everything else is mouse snRNA-seq (GSE246090, steps 7–20), mouse bulk RNA-seq (no accession, steps 21–22) or wet lab.
- **Deliverables against data.** The headline Fig. 7E result needs the per-spot AT8 annotation, which the paper says is not on GEO. Background section 1 therefore makes the pathology-distance deliverables conditional on that annotation being supplied, and the rubric notes list the rows that become unscorable without it. If the benchmark is to test Fig. 7E, the agent must be given the annotation as well as the GEO deposit; someone should check whether the deposit already carries it.
- **Boundary judgement in background section 1.** The gene pair (SLIT2, ROBO1) is itself an outcome of the mouse arm. It is given in the background because it is the question the human arm was set up to answer, and it is stated as the authors' hypothesis, without the mouse numbers or directions by genotype. An agent holding only GSE220442 cannot attempt the mouse rows, so nothing it can be marked on is revealed. If this background were ever reused for an agent holding GSE246090, section 1 would still point at rubric rows R11, R12 and C6, although the finishing pass removed the cell types from that sentence.
- **Level 1–3 classification withheld.** After the background review the background says only that expression may be "related to where pathological tau lies in the tissue"; the three-level scheme is in the ground truth (step 4, rubric P2 and P19).
- **Sample table.** This paper gives no per-case metadata for the six Visium cases, so background section 3 has a group-level table only.
- **Repository found by hand.** `find_links.py` reports only the two GEO accessions and the DOI, because the PDF prints URLs with a space between characters. The GitHub link was read from the "Code availability" paragraph. See `code/SOURCES.md`.
- **Pre-review leak check.** `check_leaks.py background.md` flagged 0 lines on the first draft.
- **Inconsistencies inside the paper that a marker should know about** (not paper-versus-code): (a) supplementary Table 4 sheet `Figure4B` lists Slit2 in excitatory neurons at avg_log2FC 0.019 (tau+ vs tau−) and −0.017 (Dap12−/− tau+ vs Dap12+/+ tau+), both with adjusted p = 1, while the Results say Slit2 is significantly up in excitatory neurons with tau and reduced by Dap12 deletion (Supplementary Fig. 7C, not supplied); the same sheet shows neuronal Robo1 significantly changed in both contrasts, while the text says it is unaltered. (b) Mbp, Mag, Cnp, Olig2, Myrf and Tcf7l2 are not in the oligodendrocyte DEG lists of supplementary Table 5 (sheets `Figure5A`, `Figure5C`), although Fig. 5E presents them as tau-reduced and restored. (c) In supplementary Table 7, AT8+ spots and level 1 neighbours do not differ for either gene (p = 0.72 and 0.14), and control spots score higher than level 3 spots for SLIT2; the text reports only "a significant association". (d) In the same table two different SLIT2 comparisons carry the identical p-value 6.56e-05, and `p.adj` equals `p` throughout. (e) The stereotaxic-injection method gives mice aged 2–3 months, the Results 3–4 months (wet lab; not in the rubric). (f) The Fig. 6B legend gives the comparison as Dap12−/− tau+ vs Dap12+/+ tau−; the Results describe the panel only as the network "in the absence of Dap12" and do not name the reference group.

## Background reviewer

Changes made by the reviewer (applied as given; nothing restored):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| Title | "Background: DAP12 deletion, neuronal SLIT2 and demyelination in tauopathy (human spatial arm, GSE220442)" | "Background: DAP12, SLIT2–ROBO1 and tau pathology (human spatial arm, GSE220442)" | 5 (title stated the cell type of origin of SLIT2 and a demyelination outcome as findings) |
| 1, deliverable 2 | "Whether, within AD cases, the expression of each gene differs between tissue positions that carry pathological tau and positions at increasing distance from it, and how both compare with tissue from control cases, with statistical support." | "Whether, within AD cases, the expression of each gene is related to where pathological tau lies in the tissue, and how AD tissue compares with tissue from control cases, with statistical support." | 3 (the "positions that carry tau / positions at increasing distance / control" wording laid out the grouping of spots used for the comparison) |

Possible retrofitted prior knowledge flagged by the reviewer, and what was done:

| Flagged item | Where paper.md first cites it | Decision |
|---|---|---|
| Section 7: "Loss-of-function variants in human DAP12 cause Nasu–Hakola disease, an early-onset dementia with myelin loss (refs 47–49)." | Results, §"Dap12 mediates tau-induced transcriptomic changes in oligodendrocyte lineage cells associated with demyelination" (paper.md line 234); again in the Discussion (line 326). Not in the Introduction. | Removed from background section 7. The Results sentence opens the oligodendrocyte analysis rather than explaining a finding already made, so `boundary.md` would also have allowed it to stay; it was removed because it is not an Introduction citation, it has no bearing on the GSE220442 question, and it points at the myelin outcome that the reviewer took out of the title. |
| Section 1: "That mouse work led them to one candidate pathway between neurons and oligodendrocytes: the secreted ligand SLIT2 acting on its receptor ROBO1." | A result of this paper's mouse arm (Results §"Dap12 regulates SLIT2 signaling from excitatory neurons to oligodendrocytes"; the last paragraph of the paper's Background section only summarises that finding). | The clause "between neurons and oligodendrocytes" was removed; the sentence now reads "…one candidate pathway: the secreted ligand SLIT2 acting on its receptor ROBO1." The gene pair stays, because the human question cannot be put without it. |

Gaps and notes listed by the reviewer, and what was done:

| Reviewer's note | Action |
|---|---|
| Section 5 does not itemise the deposited files (formats, spot and gene counts, images, coordinates). | Not filled. This paper says only that six Visium datasets were downloaded from GEO, and the collection's inspection notes give no file list. The agent can still attempt the deliverables by inspecting the deposit. The generating study's statement that GEO holds raw sequencing data and unfiltered UMI count matrices is recorded in ground-truth step 0 and the rubric notes, not in the background, because it comes from another paper's text. |
| The AT8-positive spot annotation is not on GEO; without it deliverables 2 and 3 cannot be attempted. | Not fillable from the paper. The background already makes those deliverables conditional on the annotation being supplied. Left for the user (see the end of this log). |
| Section 3 gives no per-case metadata (age, sex, Braak stage, PMI, slide or batch). | Not filled; this paper gives none. |
| Section 5: "Start from the least processed spot-level layer the deposit offers" is a task constraint, not a fact. | Left in place, as the skill's check on section 5 requires the starting layer to be stated. |
| Section 5: "Loupe (`.cloupe`) files" names a vendor file format. | Left; it is the paper's own description of the external files. |
| Section 6: "The generating study describes a subset of spots as noise." | Left. It is a property of the data as its generators describe it; the exclusion of those spots (rubric P1) is not stated, and the criterion is withheld. |
| Section 6: "Grey and white matter differ strongly in cell composition…" | Left. The ground truth records no stratification by layer or region (step 4: none stated). |

No gap was filled, so no text was added to `background.md` by the finishing pass.

## Ground-truth reviewer

Verdict: **Insufficient**. The per-spot AT8+, level 1–3 and noise labels that define the five groups of Fig. 7E are not in the GEO deposit (they are on the generating study's scREAD site, which was not visited), so the only GSE220442 analysis cannot be repeated from the deposit alone. With those labels supplied, arm H is sufficient to reproduce: procedure, group definitions, scoring function and tests are recorded. Two parameters would still be open: which assay fed `AddModuleScore`, and whether Aβ+ spots sit inside the AT8-based levels.

Additions and corrections, each checked by the finishing pass against the source cited:

| Section | Item | Source | Check |
|---|---|---|---|
| Header | Note on where ref. 34 is and how its values are labelled | workspace; paper §Methods pointers | Confirmed (paper.md line 150) |
| A.0, B step 0 | GEO input is count-level ("unfiltered UMI count matrices"); labels are on the external site, not GEO; ref. 34 loads Space Ranger output with `Load10X_Spatial` | ref. 34 §Availability of data and materials, §Data processing | Confirmed (ref. 34 paper.md lines 468, 119) |
| A.1, B step 1 | Space Ranger v1.2.2 `mkfastq`/`count` at defaults; GRCh38 Reference-2020-A; Loupe Browser v5.0.1; ImageJ landmark alignment; five serial 10 µm sections; AT8+ spot rule (tangle ≥ 15 µm, or more than 5 neuropil threads ≥ 5 µm; contrast 50 %); 25,293 spots | ref. 34 §FASTQ generation, §H&E and IF staining image alignment, §Visium SRT processing, §Selection of AD pathology-associated spots, §Annotation of cortical layers | Confirmed (lines 111, 93, 87, 77, 107, 97) |
| A.2, B step 2 | `SCTransform` per sample at defaults; `SelectIntegrationFeatures` nfeatures = 3000; `PrepSCTIntegration`; `FindIntegrationAnchors`; PCA, top 10 PCs to UMAP; Seurat v4.0.5 in ref. 34 against v4.1.1 here; `IntegrateData` not named in ref. 34 | ref. 34 §Data processing, §Data Integration | Confirmed (lines 119, 123; no occurrence of `IntegrateData`) |
| A.3, B step 3 | Noise spot = tissue loss or fold, assigned by hand; 245 removed of 25,293; order note (ref. 34 removes noise before integration, this paper says after) | ref. 34 §Annotation of cortical layers, §Data processing | Confirmed (lines 99, 119, 220) |
| A.4, B step 4 | Levels are rings of adjacent pathology-free spots; nominal 45/145/245 µm; noise spots dropped from all groups; manual labels in Loupe Browser | ref. 34 §Selection of AD pathology-associated spots; Fig. S8 legend | Confirmed (paper.md line 107; supplement.md line 52; paper.md line 333) |
| B step 5 | Documented `AddModuleScore` defaults (nbin 24, ctrl 100, seed 1) given for the marker and labelled as tool documentation, because the paper states defaults were used; call form UNSPECIFIED | paper §Spatial transcriptomic analysis ("by default parameters") | Confirmed that the paper states defaults (line 150). The values are labelled as tool documentation and are not a default supplied in place of a missing statement |
| B step 6 | Multiple-testing adjustment UNSPECIFIED (tool default named only as such); `p.adj` equals `p` to two significant figures in all rows, so the reported p-values are unadjusted; other `compare_means` arguments UNSPECIFIED | MOESM7 sheet `Figure7E` | Confirmed in the workbook: all 40 rows (20 comparisons, two rows each) |
| A.11, B step 11 | pK selection procedure; homotypic proportion from `modelHomotypic` | `Step1_Dap12_DF_1stRound.R:44-48`; `Step2_Dap12_DF_2ndRound.R:12-16, 20-23` | Confirmed |
| B step 12 | "not set in the code" reworded to UNSPECIFIED (not set in the code); output folder `add_2more/integration` noted | `Step3_Dap12_integration.R:27-45` | Confirmed (line 27) |
| B step 13 | Number of PCs computed = UNSPECIFIED (not set) | `Step3:56` | Confirmed |
| B step 14 | Code-only items: top-5 marker heatmap; cell-type ratio per genotype and per sample; per-cell-type subset objects | `Step3:104-107`; `Step4_Dap12_annotation.R:38-80, 88-104` | Confirmed |
| A.15, B step 15 | Written as followable steps; ratio = subcluster count over the sample's count of that cell type (WT_1 MG3 20/297 = 0.07) | MOESM3 sheet `Figure3B`; Fig. 3B legend | Confirmed in the workbook (20/297 = 0.0673) |
| C R17 | Cytokine storm, TREM1 and interferon pathways down with Dap12 deletion | paper §Results, "Dap12 mediates proinflammatory signaling" | Confirmed (line 182) |
| D | Traceability rewritten; ref. 34 files read listed; "least certain" item 1 updated | — | Read; consistent with the above |

Changes reverted: none. Every reported addition is supported by its source.

Corrections made by the finishing pass to line references (not reviewer changes): step 11, singlet re-processing `Step2:50-59` corrected to `Step2:49-58`; step 15, `Step4:88-95` corrected to `Step4:88-104`.

Structure check after the review: sections A to D are present in the template's order; steps 0–22 in A each have a block in B; every block for steps 1–22 has Tool, Figure, Path, Input, Output, Parameters and Seed lines; no parameter holds a bare tool default (the two places where a default is named, steps 5 and 6, label it as tool documentation beside the paper's own statement or beside UNSPECIFIED).

Items the reviewer could not resolve:

1. Per-spot AT8+, level 1–3 and noise labels. Ref. 34 places them on the scREAD site with the cloupe files and says GEO holds only raw data and unfiltered count matrices. `data_readme.md` has one line for GSE220442 and no file listing, so the deposit itself could not be checked.
2. Whether this paper reused ref. 34's labels unchanged. Ref. 34's levels exclude both Aβ+ and AT8+ spots; this paper's group names are `non_AT8_level1–3`. Whether Aβ+ spots are inside those groups is not stated in either paper.
3. Spots per group, and what happens to AD spots beyond level 3.
4. Assay and slot given to `AddModuleScore` (integrated, SCT or Spatial).
5. Integration call details (anchor dimensions, `IntegrateData` arguments).
6. One-way ANOVA p-values for Fig. 7E.
7. Supplementary Material 9 (Supplementary Figs. 1–8 and legends), the likely source of the open parameters in steps 15, 16, 19 and 20.
8. Mouse arm: CellBender version and settings; all values for the three Dap12−/− tau− samples; seeds; MAST, DoubletFinder, SoupX and CellChat versions.
9. Bulk RNA-seq arm: DE tool, alignment, design, sample numbers, accession.

Rubric synchronised with the final ground truth: T1, P1, P6, P10, P16 and R13 updated; P18 (normalisation and integration of the Visium datasets, step 2) and P19 (definition of the distance classes, step 4) added; existing ids unchanged. The rubric now has 50 rows (T 11, P 19, R 13, C 7). An agent holding only GSE220442 can attempt 19 of them: T1–T3, P1–P6, P18, P19, R1–R5, C1–C3.

## Leak check

`check_leaks.py background.md` was run on the final file, after the reviewer's edits and the two removals above: 0 lines flagged. It also flagged 0 lines on the first draft. There was nothing to judge, and no line remains flagged.

## UNSPECIFIED parameters

"UNSPECIFIED" appears 68 times in the final `ground_truth.md`: 6 in section A and 62 in section B. By step (count in section B in brackets):

Arm H, human Visium (GSE220442):

- Step 0 (4): which file layer of GSE220442 this paper loaded; whether the AT8+ annotation is also in the GEO deposit; the arm B input and what loads it.
- Step 1 `[upstream]` (3): spot-calling (tissue detection) settings; seed; tool versions are from ref. 34 and not stated in this paper.
- Step 2 (5): anchor dimensions and other integration arguments; clustering resolution (not needed for Fig. 7E); spot-level QC thresholds; which assay later supplies expression; seed.
- Step 3 (3): the tool as used in this paper; per-sample numbers of noise spots; where the per-spot noise labels can be obtained.
- Step 4 (5): how this paper attached the labels to its object; whether Aβ+ spots are kept in or removed from the AT8-based levels; treatment of AD spots beyond level 3; any restriction to grey matter or layers; spots per group.
- Step 5 (3): one call per gene or one call with two sets; assay and slot given to `AddModuleScore`; seed as a stated value.
- Step 6 (2): multiple-testing adjustment; `compare_means` arguments other than the method. The ANOVA p-values are not reported and the unit of analysis is inferred, not stated.

Arm M, mouse snRNA-seq (GSE246090):

- Step 7 `[upstream]` (3): gene annotation release (two mentions); seed.
- Step 8 (4): CellBender version; SoupX version; CellBender expected cells, total droplets, FPR and epochs; seed.
- Step 9 (0): none; the UMI-count threshold (20,000) and `min.features` = 200 are in the code only.
- Step 10 (1): seed.
- Step 11 (3): DoubletFinder package version; values for the three Dap12−/− tau− samples; seed.
- Step 12 (3): anchor features, reduction, k values and normalisation method; handling of the fourth genotype; seed.
- Step 13 (2): number of PCs computed; seed.
- Step 14 (3): MAST version; method for "statistical enrichment for sets of marker genes"; seed.
- Step 15 (3): re-normalisation, variable genes, PCs and resolution for each subset; whether subsets were re-integrated; seed.
- Step 16 (3): correlation method for the signature comparisons; `min.pct`, `logfc.threshold` and latent variables; seed.
- Step 17 (2): latent variables, `min.pct` and `logfc.threshold`; seed.
- Step 18 (1): MSigDB version.
- Step 19 (4): CellChat version; database subset, expression threshold, minimum cells, probability method and permutation number; which cell-type labels entered; seed.
- Step 20 (2): the tool beyond the figure citations; the test behind "significantly upregulated".

Arm B, mouse bulk RNA-seq (no accession):

- Step 21 (3): DE tool; its version; alignment, quantification, sample numbers per group and design formula. The significance threshold (padj < 0.05) is inferred from the count of 260.
- Step 22 (0): none.

## Paper-versus-code discrepancies

The repository covers arm M only, up to cell-type annotation. There is no code for the GSE220442 analysis, so no paper-versus-code comparison is possible for Fig. 7E.

1. **Samples.** Paper: twelve samples, four genotypes × 3. Code and README: nine samples, three groups (WT, Dap12+/+ tau, Dap12−/− tau); the Dap12−/− tau− mice are absent, and the README is titled "Chen-et-al-NatC-2023". The last commit is dated October 2023; the paper was received in June 2025. The figures and supplementary tables have twelve samples, so they follow the paper; the repository is an earlier state of the analysis.
2. **Ambient RNA.** Paper: CellBender `remove-background`, then SoupX. Code: SoupX only, on the Cell Ranger output. The Results and Supplementary Fig. 3A present CellBender, so the figures appear to follow the paper.
3. **Embedding.** Paper: t-SNE on 15 PCs. Code: UMAP on 15 PCs. Figures are UMAPs; they follow the code.
4. **Integration.** Not mentioned in the methods. Code: Seurat anchor integration, dims 1:30, within genotype then across genotypes. A supplementary table sheet is titled "integrated cell ratio"; figures follow the code.
5. **PCA features.** Paper: "PCA was done on all genes". Code: all genes for the per-sample objects, variable features for the integrated object.
6. **QC.** Paper lists gene-count and mitochondrial thresholds. Code adds nCount_RNA < 20,000 and `min.features` = 200 at object creation. The Results mention a UMI threshold, which agrees with the code.
7. **Mixed cluster.** Code removes cluster 5 ("unknown, mixed") before annotation; the paper does not mention it.
8. **Marker test settings.** Code: `FindAllMarkers` with `only.pos = TRUE`, `min.pct = 0.25`, `logfc.threshold = 1`, MAST. The paper gives the tool and test only.
9. **Pseudobulk.** Paper text calls the genotype comparison pseudobulk; the supplementary DEG tables are per-nucleus `FindMarkers` output (`pct.1`, `pct.2`). No code for this step. Figures follow the tables.

## For the user to decide

- Whether the agent under test is to be given the per-spot AT8+ annotation (and the level and noise labels) from the generating study's website. Without it, 9 of the 19 GSE220442 rows (P2, P3, P19, R1–R5, C1, C2) are unscorable and the ground-truth reviewer's verdict stays Insufficient.
- Whether the Nasu–Hakola sentence should go back into background section 7. It was removed because paper.md first cites it in the Results, not the Introduction; the sentence there introduces the oligodendrocyte analysis, so `boundary.md` would also permit keeping it.

## Paper-versus-code annotation (2026-11-11)

Every place where the paper and the authors' repository disagree is now tagged `[paper≠code]` in ground_truth.md section A, carries a "Paper vs code" line in its section B block, and is tagged in the rubric Item cell with both sides stated in the Expected cell. Points, row ids and step numbers are unchanged. The superseded "Discrepancy" lines of steps 8, 12 and 13 were folded into the new lines rather than kept twice.

- Step 0 (rubric R6): sample set; paper twelve mice in four genotypes, code nine in three (no Dap12−/− tau−); figures follow the paper. Step 0 has no row; R6 (nuclei yield) carries it.
- Step 8 (rubric T4): ambient RNA; paper CellBender then SoupX, code SoupX only; figures appear to follow the paper.
- Step 9 (rubric P7): QC; code adds UMI < 20,000 and `min.features` = 200; figures inferred to follow the code.
- Step 12 (rubric T6, P11): integration; absent from the methods, code runs Seurat anchor integration (dims 1:30, within then across genotypes); figures follow the code.
- Step 13 (rubric T7): embedding; paper t-SNE, code UMAP; figures follow the code. Also PCA features (paper all genes, code integrated variable features); no row scores this, figures undeterminable.
- Step 14 (rubric P12): code drops cluster 5 ("unknown, mixed"); figures undeterminable. Also marker-test settings (code only); no row scores these, T8 unaffected because both sides use MAST.

Not tagged: the pseudobulk item (step 17) is paper text against the paper's own supplementary tables, with no code, so it is a within-paper inconsistency and is left as it was. No code exists for arm H, so no GSE220442 row is affected.
