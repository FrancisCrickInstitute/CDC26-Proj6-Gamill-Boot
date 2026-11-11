# Review log: serrano-pozo-2024-astrocytes

The first draft was written by the authoring agent (skill steps 2–6). The two reviewers ran as separate agents with fresh contexts; their reports are `_review_background.md` and `_review_ground_truth.md`. The orchestrator then applied steps 7 and 8.

## Missing supplements

- None that carries an analysis parameter. Supplementary Data 1–7 (MOESM3–MOESM9) and the Supplementary Information PDF (MOESM1, figure legends only) were supplied. Supplementary Data 8 (MOESM10, antibody list) was not supplied; it is wet-lab only.
- Not public in any supplied file: per-sample Aβ plaque load and pTau/tau ratio. The code reads them from `AD_progression_meta.csv` and `sample_metadata.csv`, which are not shipped. Only stage × region means (Table 1) are available. This makes steps 9, 10 and 14 and the pTau term of step 25 unreproducible from public files.
- Code helpers not in the repository: `cell_level_model_MAST.R` and `sample_validation.R` (sourced by the Fig. 2 MAST chunk), and all `Example_Data/` inputs.
- No code in the repository for Cell Ranger, per-region QC, rPCA integration, cell-type clustering, the astrocyte gene/nucleus filters, the merge of all regions, the gene-set mixed models, the hypergeometric overlaps, or the subcluster regression.

## Equations typeset as images

- §Bioinformatics analyses, "Analysis of normal aging brains": the MAST model `zlm(~ pTau/Tau + (1|donor/sample) + cngeneson + pcmito, sca, method = "glmer", ebayes = F)`. It was extracted as picture text and is readable; it agrees with the code (`~ (1|Donor.ID/Region) + ptau + cngeneson + ratio.mito`).
- §Identification of gene sets following distinct spatial and temporal trajectories: `meantrend ~ (1|donorID) + Aβ OR pTau/tau`. Extracted as picture text and readable; there is no code to check it against.

## Background reviewer

Changes made by the reviewer (applied as given):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1 (Deliverables, spatial) | "across all 32 donors, accounting for the repeated sampling of donors;" | "across all 32 donors (most donors contribute several regions);" | 4 |
| 1 (Deliverables, temporal) | "(1 vs 2, 2 vs 3, 3 vs 4), accounting for region;" | "(1 vs 2, 2 vs 3, 3 vs 4), across all regions;" | 4 |
| 1 (Deliverables, populations) | "how the frequency of each varies across regions and pathology stages (per sample, where a sample is one donor and one region), together with" | "how the frequency of each varies across regions and pathology stages, together with" | 4 |
| 1 (Deliverables, ordering) | "whether they can be ordered along a continuous process starting from homeostatic astrocytes, which populations are intermediate and which are end points." | "whether they can be ordered along a continuous process, and if so which populations lie at its start, which in between and which at its ends." | 3 / 5 (fixed the root of the ordering and presupposed a homeostatic population as its start) |
| 8 | "Treat donor as the unit of replication. Report compositional quantities per sample (one donor and one region), not pooled across nuclei." | removed | 4 |

Gaps and flags as reported:

- Section 8 now holds only the naming convention. If the rubric expects composition reported per donor-region sample, the marking should accept that as the agent's own choice; the file no longer prescribes it. Repeated measures by donor are still stated as a fact in section 6.
- Section 4 keeps the stage and region means of Aβ load and the pTau/tau ratio from the paper's Table 1 ("rises from about 0.07 % to about 4.9 %", "highest in PFC at late stages", "EC > ITG > PFC > V2 > V1 at every stage"). These describe the cohort's neuropathology, not the transcriptomic deliverables, so I kept them. They are still measured outcomes, so the orchestrator should confirm that none of the marked findings relies on them.
- Section 3 keeps "Stage 1 donors have essentially no Aβ plaques in any region and NFT pathology largely confined to EC." It agrees with the staging definitions, so I treated it as cohort description.

Possible retrofitted prior knowledge (flagged, not removed):
- Section 7, markers: "ADGRV1 has been reported as an astrocyte marker in human snRNA-seq (Lau et al., PNAS 2020; McKenzie et al. 2018)". It is unusually specific next to the canonical markers. Check whether the paper cites it in the Introduction or only to justify its own annotation.
- Section 7, regional diversity: "Astrocytes in the mouse are transcriptionally diverse across brain regions and circuits ... Less is known about diversity across human cortical areas." It is probably Introduction material, but it should be checked against the regional-signature result.
- Section 7, mouse studies: "disease-associated astrocytes" (Habib 2020) and distinct Aβ versus tau responses (Jiwaji 2022; Wu 2019). Check that none of these names a state the paper reports as a headline population.

What was done about them:

- Gaps: none of the reported gaps stops the agent attempting a section 1 deliverable. Every deliverable depends on GSE268599 and on the donor and library tables, all of which section 5 and section 3 describe. No text was added.
- Table 1 means in section 4: kept. The only ground-truth finding they match is result R20 (step 36), which cannot be derived from GSE268599 because per-sample values are not public. R20 therefore has no rubric row, and the rubric notes say why.
- Unit of composition reporting (section 8 removal): the rubric notes now say the unit is not scored.
- Flagged prior knowledge, checked against where paper.md first cites each item:
  - ADGRV1 as an astrocyte marker (Lau et al. 2020, ref. 13; McKenzie et al. 2018, ref. 22). First cited in Results ("A molecular survey…"), to justify the authors' own annotation markers. Removed from section 7. The general citation of McKenzie et al. for canonical markers was not flagged and stays.
  - Mouse regional diversity (Morel, John Lin, Chai: refs 25–27; Endo: ref. 8). Endo is cited in the Introduction (refs 3–8). Refs 25–32 are first cited in the opening sentence of the Results section on regional heterogeneity, which motivates the regional comparison before it is made, and the same question appears in the Introduction. Kept.
  - Mouse disease-associated astrocytes and Aβ-versus-tau responses (Habib, ref. 6; Jiwaji, ref. 5; Wu, ref. 7). Cited in the Introduction (refs 3–8). Kept.

## Ground-truth reviewer

Additions and corrections as reported:

1. A, new step 36: donor pathology staging and the Aβ / pTau-tau summary {trunk: Fig. 1d; Supp. Fig. 1c; Table 1}. Source: paper §Results (first section) and Table 1; code `Fig1.AB_plaque_ptau.Rmd:148-170, :207-221`. This code entry point had no step.
2. B, new Step 36 block. It gives the staging rule, the donors per stage (8/8/8/8, from Table 1), the box-plot definition (Supp. Fig. 1c legend, which the Results point to), and that no test was run. How the "complemented by" local measures fed into staging is marked UNSPECIFIED. It also notes that GEO has no stage labels, so they must come from Supp. Data 1 (data_readme.md).
3. C, new row R20: local pathology by region and stage (Table 1 values; Results). From step 36.
4. B Step 5, new Discrepancy line: the protein-coding filter is not seen in all downstream outputs.
   - Supp. Data 2 (MOESM4): 57 of 694 rows are lncRNA, antisense or clone-ID genes.
   - Supp. Data 6 (MOESM8): 627 of 6,136 rows.
   - The step 20 input has 39,123 features.
   - Supp. Data 4 and 5 contain none.
   - Source: supplementary workbooks opened with Python and checked by gene-name pattern.
   - Also added a Seed line, which was missing.
5. B Step 6: "NormalizeData (LogNormalize default)" became UNSPECIFIED (tool default is LogNormalize, 1e4), because the code sets no arguments and the paper says nothing. Line refs corrected (code :29, :31, :32).
6. B Step 7:
   - The Bonferroni correction became UNSPECIFIED (tool default). It is not set in the code or stated in the paper.
   - Added line refs (code :26-31, :46-47, :75, :184-186, :254-256).
   - Discrepancy line extended: the code comment at `Fig2...Rmd:74` ("-0.16: log2(1/1.12)") shows the authors meant a 1.12-fold cut-off, not 0.8.
7. B Step 9: added line refs pct_cut :300, var_cut :301, nfeatures :342, gene selection :370, model formula :410.
8. B Steps 12 and 13: corrected wrong code line citations.
   - FindMarkers :41-53 → :46-60.
   - z-score :78 → :95.
   - per-region mean :94 → :115, :147.
   - similarity :102-104 → :125-127.
   - spectralClustering :121 → :130, with k = 6 passed at :148. The function default at :113 is k = 5, which is now recorded.
   - seed :92 → :113/:123.
   - MT removal :128 → :157.
   - renaming :134-138 → :165-173.
   - The DE union filter is now cited as :66-68 and :104.
9. B Step 17: line refs :43-53 → :54-58.
10. B Step 18: line refs :63 → :79, plus :80, :83, :91, :98, :143. Renaming corrected to :163-170 and now records the actual mapping (clusters 1–6 → sets 1, 6, 4, 5, 3, 2).
11. B Step 20 (code-only detail, notebook cell 7): `samp_n` is computed before the percent.mt ≤ 10 filter, so the "> 100 nuclei" rule counts nuclei before that filter.
12. B Step 21: scale.factor 1e4 became UNSPECIFIED (tool default). LogNormalize is kept, sourced to the paper. Harmony theta became UNSPECIFIED (tool default is 2). Cell references added (cells 8, 11).
13. B Step 22: "Louvain, 10 random starts" became UNSPECIFIED (tool defaults; the modularity is kept as log output). Added k.param UNSPECIFIED (tool default is 20). Cell references added (cells 14, 15).
14. D Traceability: added a row recording that every supplement-sourced trunk parameter (steps 12, 14, 15, 18, 19, 27, 36) is pointed to by a Results sentence, so no parameter was moved. Added a row listing the default-to-UNSPECIFIED replacements. Code files list extended (step 36; `backup/marker_genes_proportion.Rmd`, a superseded Fig. 5b script).

Checked against the cited sources:

- Fig. 2 lines :26-31, :46-47, :74-75, :184-186, :254-256, :300-301, :342, :370, :410: all confirmed.
- Fig. 3 lines :24-25, :46-60, :66-68, :95, :104, :113, :115, :123, :125-127, :130, :147-148, :157, :165-173: all confirmed.
- Fig. 4 lines :54-58, :79, :80, :83, :91, :98, :143, :163-170: all confirmed, including the renaming 1, 6, 4, 5, 3, 2.
- Step 6 lines :29, :31, :32, :34-37, :42-47, :52-53: all confirmed.
- Notebook: confirmed by content.
  - `samp_n` is computed before the percent.mt filter.
  - 70,674 nuclei enter clustering.
  - Harmony converged after 5 iterations.
  - Louvain modularity is 0.8877, giving 11 clusters plus 1 singleton.
- Protein-coding discrepancy: recounted in MOESM4, 6, 7 and 8 with a narrower gene-name pattern.
  - 54 of 694 rows (Supp. Data 2) and 621 of 6,136 (Supp. Data 6).
  - 0 in Supp. Data 4 and 5.
  - The finding holds; the reviewer's 57 and 627 depend on the pattern and were kept.
- Step 36: the staging rule and donors per stage were confirmed in paper.md (Results, first section); the plotting code was confirmed at `Fig1.AB_plaque_ptau.Rmd:148-175` and `:207-226`.

Corrected or reverted after checking (no addition was reverted):

- Notebook cell numbers in the reviewer's additions were off by one against the execution counts: Harmony is [10] not 11, FindClusters [13] not 14, RunUMAP [14] not 15, set.seed(1) [2] not 1. They are now written as execution counts `[n]`, and section D explains the convention.
- Draft citations corrected while checking:
  - Step 0: Fig3 load is :21 (was :18); Fig4 load is :24 (was :20); Fig2 load :26 added; step 6 load is :15-16.
  - Step 16: the GSEA web-tool note is at `README.md:29`, `Fig3...Rmd:249` and `Fig4...Rmd:200` (was Fig3 :211-212).
  - Step 22: the outlier removal and labels are at [20] and [21].
- Remaining bare tool defaults replaced by UNSPECIFIED:
  - step 23 logfc.threshold (not set in code);
  - step 28 learn_graph options;
  - step 30 sc.tl.pca n_comps.
- Step 6 CCA is now sourced to the paper, not to a tool default.
- Structure: Input, Output and Seed lines were added to every B block that lacked them (steps 6, 8–35), from the code and paper already cited in each block. Section A lines 14 and 30 now end with their path tag.

Unresolved items as reported:

- Which "cluster group" was removed from the merged object (steps 11–18). The `ast_all.brain.regions_cluster.group_removed` builder is not in the repo. I looked at all Rmd and ipynb files, including backup/.
- No code exists for steps 1–5, 8, 11, 14, 15, 19, or the step 25 regression. For step 3 the PCs, clustering resolution and UMAP settings are unknown.
- The MAST helpers `cell_level_model_MAST.R` and `sample_validation.R` are not shipped. Unknown: the multiple-testing correction inside `sum_zlm`, and the sampling scheme of `seuratobj_ast_sampled_allpath_ptau_04222022`.
- The seed for the 500-per-sample subsample (step 20). The sampling ran before `merged_counts_70824x39123.RDS` was made, and that code is not in the repo.
- How the local Aβ and pTau measures were used in staging (step 36). Only the CERAD/Braak rule is stated.
- Whether the protein-coding filter (step 5) applied to the step 7 and step 23 inputs. The paper says it did; the deposited outputs say it did not.
- Doublet-score tool for astNeu/astMic. Not named in the paper; not in the code.
- Package versions for MAST, presto, fgsea, clusterProfiler and ReactomePA. Not in the paper, the Reporting Summary or the notebook printouts.
- The 36,601 deposited features versus the 33,538 genes of Cell Ranger 3.0.0 GRCh38 (reference or version mismatch). Not resolvable from the deposit.

Verdict as reported:

Sufficient to reproduce, for the trunk that GSE268599 supports: QC thresholds, astrocyte filters, regional DE, spatial and temporal gene-set clustering, subclustering, pseudotime and frequency analyses all have stated parameters and sources. Two limits apply.
- Steps 9, 10, 14 and the pTau term of step 25 need per-sample pTau/Aβ values. These values are not public: Supp. Data 1 (MOESM3) has the stage, Braak, CERAD and ABC scores but no per-sample Aβ or pTau/tau values, and only Table 1 gives region × stage means.
- Steps 30–31 need reads.

The main residual uncertainty is the undocumented "cluster group" removal before steps 11–18. A marker should allow for it when comparing DEG counts (504 / 798).

## Leak check

`check_leaks.py` on the final background.md flagged 2 lines:

- L250, "RNA integrity (RIN) … 83 had RIN ≥ 5" (threshold ≥ 5): kept. It is a wet-lab donor-screening criterion that describes how the cohort was assembled, not an analysis threshold.
- L262, "There is no per-nucleus metadata, normalised matrix, embedding or cell-type label in the deposit" (phrase: embedding): kept. It is a plain description of what the deposit lacks.

Both lines remain flagged and are accepted.

## UNSPECIFIED parameters

There are 52 parameters in 26 steps, recounted from the final ground_truth.md (57 occurrences of the word).

- Step 1: genome annotation release.
- Step 2: minimum cells per gene; doublet-detection tool.
- Step 3: number of PCs; clustering algorithm and resolution; UMAP parameters; seed.
- Step 4: cluster-to-cell-type assignment rule.
- Step 5: tool.
- Step 6: which cluster group was removed before the merge; NormalizeData method; chosen number of PCs; chosen resolution; seed.
- Step 7: p-value correction method.
- Step 8: marker test; MSigDB collections and version; seed.
- Step 9: MAST version; sampling scheme of the astrocyte subsample; its seed; correction method inside `sum_zlm`.
- Step 11: nuclei removed; normalisation of the data slot.
- Step 14: model package; significance threshold; formula of the region-adjusted model.
- Step 15: background universe; multiple-testing correction.
- Step 16: MSigDB collections, version and FDR cut-off.
- Step 19: tool; parameters.
- Step 20: sampling seed; source pool of astrocytes.
- Step 21: NormalizeData scale.factor; Harmony theta.
- Step 22: clustering algorithm and n.start; FindNeighbors k.param; doublet-score tool; clustering seed.
- Step 23: logfc.threshold.
- Step 24: clusterProfiler and ReactomePA versions.
- Step 25: pairwise post hoc test behind the Fig. 6 statements.
- Step 27: presto and fgsea versions; method of the senescence-gene test.
- Step 28: remaining learn_graph options; seed.
- Step 29: seed of the 3,000-per-subcluster downsample.
- Step 30: sc.tl.pca n_comps; seeds other than the neighbours random_state.
- Step 32: seed of the query downsampling.
- Step 36: how the local Aβ and pTau measures entered stage assignment.

## Paper-versus-code discrepancies

- Step 7: the regional down-regulation cut-off is FC < 0.8 in the paper (log2 −0.32) and log2FC < −0.16 in the code. The code comment reads "log2(1/1.12)". Supp. Data 2 holds genes with log2FC −0.16 to −0.23, so the published results follow the code.
- Step 5: the paper restricts analyses to 18,283 protein-coding genes. The published outputs of steps 7 (Supp. Data 2) and 23 (Supp. Data 6), and the 39,123-feature input of step 20, include non-coding genes. Supp. Data 4 and 5 contain none, so the outputs follow an unfiltered gene set for steps 7 and 20–23.
- Step 6: the paper says the CCA re-integration regressed out mitochondrial percentage; the code does not. No final figure depends on this step directly.
- Steps 12 and 17: the paper requires pct > 10 % "in both regions"; the code uses FindMarkers defaults (min.pct 0.1 in either group). The figures follow the code. The temporal DE has only region as a latent variable, as the paper says.
- Steps 12 and 18: the paper and Supp. Data give 504 and 798 genes; the Supp. Fig. 4a legend gives 512 and 806. The code drops MT- genes before plotting, which plausibly explains the gap. The gene sets follow 504 and 798.
- Step 20: the percent.mt ≤ 10 filter, the filter on samples with > 100 nuclei, the filter on clusters with > 100 nuclei and the removal of UMAP-coordinate outliers are code-only. The final n = 70,551 matches the paper, so the figures follow the code.
- Step 21: Harmony is keyed on SampleName (library); the paper says only "batch effects due to technical variation". The figures follow the code.
- Step 22: the Fig. 5a legend says ten subclusters; the text, the Fig. 5b legend and the code give nine. The figures show nine.
- Step 24: subcluster pathway enrichment uses ReactomePA and clusterProfiler in the code; the paper names no tool for Fig. 5c. Fig. 5c follows the code (Reactome).
- Step 25: subcluster frequency tests are Kruskal–Wallis in the code; the paper describes a multiple linear regression with pTau/tau, region, sex, age and interactions, for which there is no code. The Fig. 6a,b annotations follow Kruskal–Wallis; the age and sex statements follow the regression.
- Step 29: the Fig. 6e legend describes transitions of homeostatic astrocytes generally; the code subsets to astH0, astTinf and astR1. The figure follows the code.
- Step 31: the CellRank version is 2.0.2 in the Methods and the notebook and 2.0.22 in the Reporting Summary. The terminal-state claims are not computed in the notebook (GPCCA is built, but no macrostates are computed); they rest on the stream plot. The notebook also uses obsolete cluster names (astHR, astTFP).
- Step 33 (branch): the code runs pairwise Welch tests with Bonferroni, then re-adjusts the present-study comparisons by BH. The paper says Welch with BH. The Fig. 7b values follow the BH re-adjustment.
- Versions: the Reporting Summary gives R 4.0.2 and Python 3.8.5. The notebooks run Seurat 4.3.0.1 under R ≥ 4.1 (a warning names R 4.1.3) and a Python 3.9 kernel.
- Steps 0 and 1: the deposit has 36,601 features, against 33,538 genes for the GRCh38 reference of Cell Ranger 3.0.0. The deposited matrices may have been made with a different reference or Cell Ranger version than the one stated. This cannot be resolved from the files.
- Data: the Supplementary Data 1 library sheet has two "V1" libraries for donor 23 and none for donor 12's V1. The donor table lists EC and PFC for donor 23 and V1 for donor 12, which suggests a labelling error.

## Paper-versus-code annotation (2026-11-11)

Each entry below is tagged `[paper≠code]` on its step line in ground_truth.md section A, has a "Paper vs code" line in its section B block, and is tagged on the rubric rows listed. Points, row ids and step numbers are unchanged. Where a scoring rule did not already say how either side is treated, "Either side scores full pending the user's decision." was added to the Tolerance cell.

- Step 5 (P5): paper restricts to 18,283 protein-coding genes; no filter code, and the step 7 and 20–23 outputs include non-coding genes.
- Step 6 (no row): paper regresses mitochondrial percentage in the CCA re-integration; code does not.
- Step 7 (P7): down-regulation cut-off FC < 0.8 in the paper, log2FC < −0.16 in the code; Supp. Data 2 follows the code.
- Step 12 (P8, R4): paper requires > 10 % expression in both regions; code uses min.pct 0.1 in either group; the 504-gene union follows the code.
- Step 17 (R8): same expression-fraction difference for the temporal DE; the 798-gene union follows the code.
- Step 20 (P12, R11): percent.mt ≤ 10 and > 100 nuclei per sample are code-only; the paper describes only the 500-per-sample draw.
- Step 21 (T9): paper leaves the Harmony batch variable unnamed; code uses SampleName (library).
- Step 22 (R11): dropping clusters of ≤ 100 nuclei and UMAP outliers (11 clusters plus a singleton reduced to 9) is code-only.
- Step 24 (T10): paper names no tool for Fig. 5c; code uses ReactomePA and clusterProfiler.
- Step 25 (T11, R15): paper describes multiple linear regression with pTau/tau; code has Kruskal–Wallis only, which the Fig. 6a,b annotations follow; the age and sex statements have no code.
- Step 29 (no row): paper describes all homeostatic transitions; shipped code subsets to astH0/astTinf/astR1, while Fig. 6e shows three triplets, so which side the figure follows is undeterminable.
- Step 33 (R21): paper uses Welch with BH; code uses Welch with Bonferroni, then BH re-adjustment over a subset of comparisons for three studies.
- Versions (no step, section D only): R 4.0.2 / Python 3.8.5 in the Reporting Summary against R 4.1.3 / Python 3.9 in the notebooks.

Not treated as paper-versus-code: 504/798 versus 512/806 (within-paper), ten versus nine subclusters (within-paper; the code agrees with the text), CellRank 2.0.2 versus 2.0.22 (Methods and code agree; the Reporting Summary differs), the CellRank terminal states (the Results say astMet and astTinf "appeared to be terminal states", which matches the code's visual reading of the stream plot), the deposit's 36,601 features (paper versus deposit), and the Supp. Data 1 library labels (data). Existing within-paper Discrepancy lines were left in place; the step 5, 6, 7, 12, 21, 24, 25 and 29 Discrepancy lines were replaced by their "Paper vs code" lines, which carry the same facts.
