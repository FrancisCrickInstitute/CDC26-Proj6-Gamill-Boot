# Review log: huuki-myers-2025-apoe-entorhinal

First draft by the authoring agent (skill steps 2–6). Both reviewers ran as separate agents (step 7); their reports are kept in `_review_background.md` and `_review_ground_truth.md`. The finishing pass below checked their changes against the sources and synced the rubric.

## Missing supplements
- Supplementary Figures PDF (PMC media-1; Figs S1–S47) was not supplied. The text points to it for nuclei-QC plots (S15–S16), cluster QC (S19–S21), resolution choice (S20), subcluster QC (S23–S24), the sex check that removed Br1289 (S25), crumblr results (S33–S34), the trajectory (S29E) and the external-DEG overlaps (S46–S47). Parameters were not taken from figures, but some result numbers (proportion effect sizes, overlap odds ratios) are unrecoverable without it.
- Supplementary xlsx (PMC media-2; Tables S1 donor demographics, S2, S4, S5 snRNA-seq sample information including manual-knee samples, S8 crumblr results, S10, S12, S14 GO, S15 external enrichment, S16 CCC) was not supplied. Donor metadata were taken instead from the authors' repository (`processed-data/04_snRNA-seq/erc_sn_sample_info.csv`, `02_droplet_QC/erc_sn_sample_QC_summary.csv`, ancestry and pathology CSVs). Table S15 statistics (Fisher's test odds ratios and FDR) are missing.
- Supplied: SuppTable_03, _06, _07, _11, _13, _17a (CSVs; headers and counts read).

## Equations not converted
- None. The Methods contain no typeset equations.

## Code
- One repository: LieberInstitute/LFF_spatial_ERC, commit 8d898bc775eb174b816abed214c40445ef9fa466 (default branch `devel` HEAD, 2026-11-10), not pinned by the paper. Shallow, blob-filtered, sparse clone of code and nine metadata CSVs (see code/SOURCES.md). HEAD postdates the preprint: neuron subcluster labels were renamed after the preprint (`28_subcluster_update_sce.R`). The Zenodo archive cited (ref 96) was not fetched; its version is not given in the text.

## Background reviewer

Changes, as reported:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1, deliverable 3 | "...within each finer subpopulation, accounting for the other donor characteristics, and which populations carry most of the difference." | "...within each finer subpopulation, and which populations carry most of the difference." | 4 |
| 5 | "About 120,000 barcodes carry 500 or more UMIs across all samples." | removed | 2 (a UMI cut-off; possibly the authors' cell-calling threshold) / 5 |
| 5 | "Processed R objects from the authors" | "Processed data objects from the authors" | 1 (names the software ecosystem) |
| 5 | "supplementary tables of cluster markers and differential-expression statistics" | "supplementary tables of population marker genes and expression-difference statistics" | 3 |
| 5 | "(Huuki-Myers et al. 2024, Science) through the `spatialLIBD` data resources;" | "(Huuki-Myers et al. 2024, Science);" | 1 |
| 6 | "...abundant in ERC grey and white matter; vascular cells are few per donor." | "...abundant in ERC grey and white matter." | 5 (an observed composition) |
| 8 | "The unit of replication for any between-group comparison is the donor." | removed | 4 (unit of analysis) |

Gaps, as reported:
- Section 5 no longer gives an approximate count of barcodes with non-trivial UMIs. The agent can compute this from the deposit, so it is not a blocking gap.
- With the vascular-scarcity clause gone, nothing warns that the vascular classes may be too small per donor for comparisons. The agent will find this in the data.

Action on gaps: none filled. Neither gap stops the agent attempting a deliverable in section 1; both are visible in the deposited data.

Items the reviewer kept but asked to be looked at (deliverable 6 naming the oligodendrocyte lineage; "ancestry- and sex-specific comparisons" in section 3; the barcode-rank remark in section 6; "report abundance per donor" in section 8): left as the reviewer left them.

Possible retrofitted prior knowledge, checked against where paper.md first cites each item:

| Item in background §7 | First cited in paper.md | Decision |
|---|---|---|
| "markers such as *SERPINA3*, *IL33* and *IL1B* track these states (ref 20 of the paper)" | Results §2.3, to interpret the subcluster finding (Fig S29B–D) | Removed. The bullet now reads "AD-associated glial states have been described: disease-associated microglia with raised *TREM2*, disease-associated astrocytes, and disease-associated oligodendrocytes (refs 16, 20, 21 of the paper)"; the parenthetical "(*SERPINA3*, *GFAP*)" after reactive astrocytes was removed with it, since *SERPINA3* comes from the same Results sentence. *TREM2* and the existence of the three disease-associated states are in the Introduction and stay. |
| "by *APOE*4 genotype, altered cholesterol handling in oligodendrocytes (Blanchard et al. 2022)" | Results §2.7 and Discussion (overlap with Blanchard DEGs); the Introduction mentions only decreased myelination in AD and in iPSC APOE4 oligodendrocytes | Cholesterol clause removed; the bullet now ends "including reduced myelination genes (Grubman et al. 2019; Mathys et al. 2019; Blanchard et al. 2022)". |
| "Decreased myelination has been observed in AD and in iPSC-derived *APOE*4 oligodendrocytes." | Introduction (refs 16, 17) | Kept. |
| "Astrocytes in AD are linked to increased lipid metabolism and brain cholesterol synthesis." | Introduction (ref 16) | Kept. |

Not flagged by the reviewer and left in place: §7 "*APOE* is expressed mostly by astrocytes, with lower expression in microglia, macrophages and pericytes (ref 34)". Ref 34 is first cited in Results §2.2 (Visium), and the cell types listed match the snRNA-seq finding in Results §2.3 (ground truth R6, rubric R4). The user should decide whether to trim this to "*APOE* is expressed mostly by astrocytes".

## Ground-truth reviewer

Additions and corrections, each checked against the cited source:

| # | Change | Source checked | Outcome |
|---|---|---|---|
| 1 | New step 0a, donor covariates [upstream]; `Anc_Afr` = FLARE YRI proportion overwritten on the final object | paper §Ancestry inference; `code/04_snRNA-seq/28_subcluster_update_sce.R:36`; `code/00_project_prep/04_ancestry_check.R:13` | Confirmed |
| 2 | Annotation discrepancy resolved: supplementary DE results follow 2024-A | `code/03_cellranger/01_cellranger.sh:35`; SuppTable_11.csv recounted: 27,817 gene IDs, 1,056 above ENSG00000289000, maximum ENSG00000292309 | Confirmed |
| 3 | Code-only donor-composition criterion in cluster QC (`max_prop < 0.5 & n_samples > 5`; `pass_clusterQC = passALL_metricQC & pass_sampleQC`); metric QC alone 125,815 nuclei | `09_cluster_QC.R:120-123, 283-297, 350`; `10_reprocess_quality_sn.R:35-40` | Confirmed |
| 4 | Step 16 distance method changed from "Euclidean" to UNSPECIFIED (tool default euclidean); log-CPM `prior.count = 1`, all genes, `hclust` ward.D2 | `20_sn_pseudobulk.R:45-57`; `32_sn_subcluster_hierarchical_cluster.R:24-25` (`dist()` with no method) | Confirmed |
| 5 | rrvgo `threshold = 0.7`, `method = "Rel"`, scores −log10(qvalue), on the rrvgo branch; `qvalueCutoff` UNSPECIFIED | `13_compile_DGE/02_GO_analysis.R:336-348` | Confirmed |
| 6 | New discrepancy: Fisher overlaps called significant at "FDR < 0.05" but code computes raw one-sided p-values only | `DE_gene_set_enrichment.R:54`; no `p.adjust` in it, `12_DE_enrichment.R` or `12.5_DE_enrichment_contrast.R`; paper Results §2.7 | Confirmed |
| 7 | New step 20a: `cleaningY` boxplots with `cleanY_P = 4`; sex plotting model adds Ancestry | `04_DEG_boxplots.R:116-120, 325, 344, 400, 428`; `utils/plot_DEG_express.R:118-123` | Confirmed |
| 8 | New step 25a: correlation of ERC Oligo enrichment logFC with Grubman o1–o6 logFC | `35_sn_subcluster_marker_modeling.R:298-327` (`cor(logFC, LFC)`) | Confirmed |
| 9 | New step 32: AD risk gene expression (Fig S10) | paper §AD risk gene set | Confirmed |
| 10 | New step 33: repository analyses with no preprint figure | code directory listing | Confirmed |
| 11 | Step 19: ≥ 2 donors per carrier group counted before Br1289 removal; pseudobulk PCA 50 components | `08_pseudoBulkDGE_sn/01_pseudobulk_data_sn.R:81-103`; Br1289 dropped in `12_voomLmFit/*.R` | Confirmed |
| 12 | Step 3: `seq_round` outlier flags computed but unused | `02_droplet_QC.R:321-323` | Confirmed |
| 13 | Step 4 seed: RNG state continues from `set.seed(821)` | `02_droplet_QC.R:272` | Confirmed |
| 14 | Line-level sources added across steps 1–3, 5–15, 17–26 | spot-checked with items above | No change |
| 15 | Missing Figure / Seed / Tool lines added; Visium seeds 20240618 and 20240905 | `05_spe_correct_cluster/01_preprocess_spe.R:33`; `05_BayesSpace.R:62` | Confirmed |
| 16 | C: R23 (analysed cohort), R24 (Visium registration, not attemptable); R17 adds *ITPA3*; R18 adds Fig S47A and S46B | paper Results §2.6–2.7, step 17 | Confirmed |
| 17 | D: traceability review, least-certain list, code files read | — | Kept |

Reverted: none.

Structural fixes made in the finishing pass: Input and Output lines added to every B block that lacked them (steps 0a, 3–19, 21–33), split where they shared one line (steps 1, 2, 20a), and an Output line added to step 20; Parameters lines added to steps 14, 15 and 33 and labelled for step 27; line 20a moved after line 20 in section A; two bare-default phrasings reworded (step 25a correlation method, step 30 MOFA options) to UNSPECIFIED with the default noted. Step 0 keeps the template's Step 0 layout (Loaded by / Object / Already done / Not yet done / Evidence).

Unresolved, as reported:
- Whether the GEO feature files carry the 2020-A or the 2024-A annotation. The GEO files were not inspected; the evidence comes from SuppTable_11 gene IDs.
- Which cluster the code-only donor-composition check removed. `sn_clusterQC_info.csv` was not checked out.
- Whether the Fisher-overlap "FDR" in the Results comes from a correction made outside the repository.
- The k values actually run in step 11. Only the last SLURM array value is in `11_cluster_sn.sh`; the paper says 10–30.
- The manual annotation decisions (`sctype_final-NOTES.xlsx`, the glia annotation spreadsheet from `27_sn_glia_check.R`); not in the sparse checkout.
- Tool versions from `sessionInfo` logs (not checked out). Versions come from the paper. ScType, FLARE, and the stats/edgeR CPM calls in step 16 have no version.
- The 23 ClinVar gene identities for Fig S10, and the Grubman and Blanchard external gene lists (`external-data/` is not in the checkout).
- The preprint-era commit. HEAD postdates the preprint and renames the neuron subclusters.
- Fig S-panel contents. The supplementary figures PDF was not supplied, so panel assignments rest on the Results text and legends.

Verdict, as reported: sufficient to reproduce (trunk). A re-analyst also needs the donor covariate table, which is not on GEO (recorded in step 0a). The cluster-level and subcluster annotation steps (12, 13) depend on manual marker review, so labels can be reproduced in kind but not mechanically.

Rubric sync: new rows T15 (step 16), P25 (step 9 donor-composition check), P26 (step 20a), R19 (C R23); R15 and R16 updated for the changed C R17 and R18; P15 source now steps 0a and 20; Notes updated (code-only rows, external data for R16, branch steps 25 and 25a). Totals: 66 rows (T 15, P 26, R 19, C 6).

## Leak check
- Author's pre-review run: one line flagged ("were excluded", about donor selection by neuropathology); reworded to "are not part of the cohort".
- Final run on the finished background.md: 0 lines flagged. Nothing to judge.

## UNSPECIFIED parameters
23 entries in section B.
- Step 0: annotation of the GEO feature files (2020-A or 2024-A; not inspected).
- Step 0a: FLARE version; seed.
- Step 2: scDblFinder arguments other than `samples`.
- Step 4: quickCluster / computeSumFactors arguments other than `cluster`.
- Step 6: harmony theta, lambda, nclust, max iterations; harmony seed.
- Step 7 (and 11): SNN edge weighting; walktrap steps.
- Step 8 (and 12): ScType version (sourced live from GitHub).
- Step 16: versions of stats `dist`/`hclust` and edgeR CPM calls; distance method (tool default euclidean).
- Step 18: crumblr arguments other than counts.
- Step 23: `qvalueCutoff` (tool default 0.2).
- Step 24: trajectory root.
- Step 25: multiple-testing correction behind "FDR < 0.05" for the Fisher overlaps.
- Step 25a: correlation method (tool default pearson).
- Step 26: LIANA+ permutation seed.
- Step 29: seed.
- Step 30: seed; MOFA options beyond those stated.
- Step 31: seed.
- Step 32: identities of the 23 ClinVar genes.

## Paper-versus-code discrepancies
1. Cell Ranger reference: paper GRCh38 2020-A; code `refdata-gex-GRCh38-2024-A`. The supplementary DE tables contain gene IDs that exist only in post-Ensembl-98 annotations, so the figures follow the code (2024-A). The GEO feature files were not inspected.
2. Doublets: paper says 10,820 doublets "were detected and dropped, leaving 149,923"; code never subsets on `scDblFinder.class` and only removes per-sample QC outliers. The reported 140,119 post-QC nuclei equals non-empty minus QC outliers with doublets kept, so reported numbers follow the code; doublet-rich clusters are removed later through the cluster median doublet-score filter.
3. Cluster-QC cutoffs: paper says "median + 3 * MAD" for sum, detected and mito; code uses median − 1 MAD (lower bound) for sum and detected and median + 3 MAD for mito. The paper's own cutoff values are lower bounds, so the figures follow the code.
4. Cluster-QC donor-composition criterion (≤ 5 donors or one donor ≥ 50 % fails): code only. The final 125,771-nucleus count matches the code with this criterion (125,815 without it), so the figures follow the code.
5. Fisher overlaps with published AD DEGs: paper reports significance at "FDR < 0.05"; code computes raw one-sided p-values with no adjustment found. Which the figures (Fig S46–S47) show cannot be told without them.
6. LIANA+ `use_raw`: paper `True`, code `False` (`04_liana_mofa_run.py`). Branch only (Fig S43); figures presumably follow the code.
7. Sex-specific DE formula: paper includes `+ Sex`; code omits it. Equivalent fits because Sex is collinear with `carrier_Sex`. The sex boxplot model (step 20a) also adds Ancestry, which the DE model leaves out.
8. Carrier contrast: paper describes the model by its formula only; code fits a four-level genotype factor and defines carrier as the average of E3/E4 and E4/E4 minus the average of E2/E2 and E2/E3. Not a contradiction, but only recoverable from code; the tables follow the code.
9. Subclustering feature count: paper says subclustering was done "similarly to the preliminary clustering" (2,000 genes); code uses 5,000 deviance genes for subclusters and for the Oligo/OPC trajectory. Figures follow the code.
10. Code-only steps: `seq_round` as batch in deviance feature selection; dropping `Oligo.ambig` (962 nuclei); Mathys AD DEG lists in the overlap analysis; extra genotype contrasts in the DE script; `cleanY_P = 4` for DEG boxplots.
11. Neuron subcluster names at HEAD differ from the preprint's (renamed after posting); the supplementary tables and figures use the preprint names.

## Paper-versus-code annotation (2026-11-11)
Each disagreement below is tagged `[paper≠code]` on its step in ground_truth.md section A, has a "Paper vs code" line in its section B block (replacing the former "Discrepancy" line where that held the same facts), and is tagged on every affected rubric row, whose Expected cell now reads "Paper: … Code: … Figures follow: …". No row ids, step numbers or weights changed. Where a row's tolerance did not already cover both sides, "Either side scores full pending the user's decision." was added (P9, P25, R1, R16, R17, R18).

| Step | Rubric rows | Disagreement |
|---|---|---|
| 0 | none (`[upstream]`) | Cell Ranger reference: paper 2020-A, code 2024-A; supplementary tables follow code. |
| 2 | P4, R1 | Doublets: paper removes them per nucleus (149,923 left), code keeps them until cluster QC; counts follow code. |
| 9 | P9 | Cluster-QC cutoffs: paper median + 3 MAD for all metrics, code median − 1 MAD for sum and detected; reported cutoffs follow code. |
| 9 | P25 | Donor-composition criterion exists only in code; 125,771 follows code. |
| 13 | P10 | Subclustering genes: paper "similarly to the preliminary clustering" (2,000), code 5,000; follows code. |
| 13 | none | Neuron subcluster names renamed at code HEAD after the preprint; tables follow paper names; rows match by markers. |
| 20 | P17 | Carrier contrast weights (mean of genotype means) only in code; paper says "E2+ vs. E4+"; tables follow code. |
| 20a | none | Sex-plot adjustment model adds Ancestry in code; paper says ancestry not considered; Fig S38 not supplied. |
| 22 | P21 | Sex DE formula: paper includes `+ Sex`, code omits it; fits identical. |
| 25 | T13, R16, R17 | Fisher overlaps: paper FDR < 0.05, code raw one-sided p only; undeterminable without Fig S46–S47 / Table S15. |
| 26 | T14, R18 | LIANA+ `use_raw`: paper True, code False; undeterminable without Fig S43 / Table S16. |

Considered and not tagged, because no scored value changes or the paper does not contradict the code: `seq_round` as deviance batch (steps 5, 10, 13, 24); dropping `Oligo.ambig` (step 13; reported 122,004 already follows code); Mathys overlap lists and extra genotype contrasts (unreported); `cleanY_P = 4` (P26, paper silent; stays `[code-only]`); 5,000 genes in the step-24 trajectory re-embedding (paper gives no gene count there); FDR ≤ 0.001 for `emptyDrops` (P2, paper silent; stays `[code-only]`).
