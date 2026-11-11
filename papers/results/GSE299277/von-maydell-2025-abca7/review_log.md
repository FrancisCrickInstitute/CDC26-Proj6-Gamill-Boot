# Review log: von-maydell-2025-abca7

Authored in skill steps 2–6; reviewed in step 7 by two independent reviewer agents (reports kept as `_review_background.md` and `_review_ground_truth.md`); finished in step 8 on 2026-11-11.

## Missing supplements
- **Supplementary Table 10** (fGSEA results and Kernighan–Lin cluster memberships for WT vs p.Tyr622\*, WT vs p.Glu50fs\*3 and p.Tyr622\* ± CDP-choline). It is cited for iN steps 23–24 and was not supplied: the bundle has MOESM3–MOESM8, while papers_index lists tables up to MOESM11. Without it, R9–R10 and R14 rest on the main text, the figures and the code's print-outs (LE sizes, graph sizes). The authors' code writes it as `extended_tables/{y622,g2,choline}_wiki.csv` and `{Y622,G2,Choline}_frame.csv`.
- **Supplementary Tables 12 and 13** (lipidomics, metabolomics): wet-lab and not needed for the ground truth.
- **Supplementary Table 4** (matched-control selection) may be MOESM3. The MOESM-to-table numbering was inferred from content.
- The GEO deposit itself was not inspected. data_readme.md gives one line for GSE299277 ("Bulk RNA-seq of iPSC neurons; the paper's post-mortem snRNA-seq is not in this series"), and the linked `data/GSE299277/background.md` does not exist on disk. The deposit contents in background §5 (17 batch-1 libraries, `counts.txt` featureCounts table with GENCODE v47 IDs, FASTQ names, GEO sample fields) come from the authors' upload notebook `code/ABCA7lof2/open_data/bulk_rna_upload_to_GEO.ipynb` and the paper's data-availability statement. Check them against the actual download before use.
- The Zenodo code archive (10.5281/zenodo.15722817) could not be fetched, because zenodo.org was refused by the egress proxy. The GitHub repository was used instead (see code/SOURCES.md).

## Equations typeset as images
- Methods §Differential gene expression: the linear model was typeset as an image. It converted as legible picture text (Gi = β0 + β1·ABCA7 LoF + β2·msex + β3·nft + β4·amyloid + β5·age_death + β6·PMI + β7·batch + β8·APOE4 + Σ βSVj·SVj) and agrees with `ABCA7lof2/degs.r`, so nothing is missing.
- No other image equations were found. The ED Fig. 9–12 and Fig. 4 legends lost their right-hand columns in paper.md and were re-read with `pdftotext -layout` (paper.md itself was not patched).

## Background reviewer

### Changes (as reported)
| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1. Question and hypotheses | "to test in a controlled, isogenic system whether *ABCA7* LoF causes the neuronal changes seen in carrier brains, they engineered..." | "to test in a controlled, isogenic system whether *ABCA7* LoF causes changes in neuronal gene expression, they engineered..." | 5 (presupposes a finding of the post-mortem part: that neuronal changes were seen in carrier brains) |

No tool names, analysis parameters, step-order phrasing, statistical choices or post-filtering counts were found elsewhere. The RNA quality cut-off (RQN > 9.5) in section 4 is a wet-lab sample-acceptance criterion and was kept. The `counts.txt` description in section 5 describes the deposit as it is (columns, annotation release, biotypes), so it was kept under the section-5 exception.

### Gaps and borderline items (as reported)
- Section 7, "Reference resources": the list of exactly four pathway collections plus "dated versioned releases of each are distributed by gene-set library resources" may point toward the specific gene-set libraries (and a particular enrichment service) the authors used. No tool is named, so it was left, but the generator may want to confirm these collections are listed as field resources rather than as the authors' choice, or broaden the list.
- Deliverable 3 ("summarised into a small number of non-redundant biological themes") and deliverable 4 ("a measure of how much they overlap and whether that overlap exceeds chance") are phrased as scope, but they hint at a pathway-redundancy-reduction step and an overlap test. Left as scope statements in the authors' terms.
- Section 5, "Start from `counts.txt` unless you have reason to re-process the FASTQ files" is mild guidance on the starting point rather than a property of the data. Left because it does not prescribe a method.
- No section was left empty by the edit.

No further method or result content found

### Action on gaps
None of the listed items stops the agent attempting a deliverable in section 1, so no gap was filled. The borderline items were left as the reviewer left them.

### Possible retrofitted prior knowledge (flagged by the reviewer)
| Item in background §7 | First citation in paper.md | Decision |
|---|---|---|
| Kawatani et al. 2023 (ref. 11), mitochondrial lipid metabolism in ABCA7-deficient neurons | Introduction (line 18, "disturbances in lipid metabolism as potential mechanisms", refs 11–13) | Kept |
| Boumann et al. 2006 (ref. 31), PC depletion in yeast gives shorter, more saturated acyl chains | Results, "CDP-choline reverses ABCA7 LoF effects" (line 136), after the PC-saturation lipidomic finding | Removed |
| Sienski et al. 2021 (ref. 32), exogenous choline reverses APOE4-induced lipid defects in iPS-cell-derived glia | Results, same sentence as ref. 31 (line 136) | Removed |

The PC-metabolism paragraph now ends after "Cells take up choline through dedicated transporters." The textbook description of the Kennedy pathway and Lands cycle is uncited and stays. The CDP-choline treatment remains described in §1–3 as part of the design.

## Ground-truth reviewer

### Additions and corrections (as reported)
1. A4 / B4: the GMM is not 10 components. `run_gaussian_mixture` ignores the 10 passed in and runs a BIC grid over 11–15 components × 4 covariance types, selecting 15 with full covariance and random_state 0 (code/ABCA7lof2/ABCA7lof2/annotation.py:174–202; single_cell_qc_anno.ipynb cell 10 output). Added a Discrepancy line (paper ten clusters and two removed; code 15 and three removed). Also added StandardScaler, IncrementalPCA batch size and seed.
2. B3: the mitochondrial-fraction GMM grid (1–14 components × 4 covariance types; qc.py:151–160) selected 5 spherical components (cell 8 output). 19,926 cells removed (cells 8 and 19 outputs). Seed recorded as UNSPECIFIED (tool default).
3. A6 / B6: the subcluster threshold is mean + 1.5 s.d. in code (qc.py:17–33) against 2 s.d. in the paper; Discrepancy added. Harmony is Python `harmony.harmonize` with batch_key = individual dummies only, and its input is the step 4 marker-gene PCs (umaps.ipynb cells 1, 3, 8). The label rule is t-test logFC averaged over markers, then argmax (cells 21–22). Supp. Fig. 2 UMAP parameters added. Seed changed from "Scanpy default" to UNSPECIFIED (tool default 0). Leiden resolutions tagged [code-only].
4. A7 / B7: [code-only] second round of neighbours, Leiden (resolution 1) and re-labelling after the individual filter. This round defines the six types used downstream (umaps.ipynb cells 32–39, 49). Tool, Figure and Seed lines added.
5. B8: the degs.r line citation was corrected (74–80 → 75–76). Added num.sv method "be" and the SVA/voom sequence (degs.r:81–90), APOE4 coding {24, 34, 44} (stats_inputs.ipynb cell 11), seq_batch coding (compute_stats cell 5) and the expressed-gene rule > 0.10 pooled per type (prep_data.r:39).
6. B9: added the remaining UMAP arguments, the GMM BIC grid (14–24 components; 15 tied selected), the cluster-naming rule, and the permutation procedure. Discrepancy: paper 100,000 permutations; the final figure uses 1,000,000 (seed 42, two-sided (min+1)/(B+1), BH; projections.ipynb cells 39–46 and execution order).
7. B10: the seed claim was qualified, because set.seed(5) sits in cell 1, not immediately before fgsea. Recorded that all_paths = WikiPathways_2019_Human (run_partitioning.py:41–44).
8. B11 / B24: added layout parameters (k 15 for PM, k 10 for iN, 10,000 iterations, seed 5, intracluster edges of weight 0.05; plotting_geneclusters.py:87–122), the re-run with the argmin seed (kl_additional_plotting.py:80–87), the per-start seed and the colour-mapping rule. The apparent iN gene–pathway file mismatch (all_paths.npy vs WikiPathways_2019_Human.npy) was resolved as identical content.
9. B12: added Tool, Figure and Seed lines. Discrepancy: Supp. Note 2 gives 50,000 starts and the Supp. Fig. 3 legend gives 5 × 10⁵; code and main text give 50,000.
10. B13: the resolution, PCs and thresholds previously UNSPECIFIED are now resolved (ex_neuronal_subtypes.ipynb cells 4, 6, 8, 11: > 15 % markers, IPCA 50, Harmony on individual, n_pcs 50, Leiden 1, logFC > 0.1).
11. B14: the covariate set, previously UNSPECIFIED, is now resolved (common_variant_degs.ipynb cells 5, 7, 9: genotype binary + amyloid + nft + msex + age + apoe + pmi + seq_batch + niareagansc; ≥ 10 cells; genes > 0 in > 15 individuals). fGSEA settings added (common_variant_fgsa.ipynb cell 4). Discrepancy: niareagansc is not in the paper's model.
12. B15: the test, previously UNSPECIFIED, is now resolved from the ED Fig. 4 legend and plotting.ipynb cell 2 (paired Wilcoxon for 4b; paired t-test on log2 RPKM, control samples, for 4c).
13. B17–19, B21 (defaults rule): Trim Galore -q and --length, STAR options, featureCounts -s and -M/-O, and eBayes trend/robust changed from "defaults (code)" to UNSPECIFIED (tool default is …).
14. B0 / B19: recorded a code defect. featurecounts.sh:17 has `-B \ ` with a trailing space, so the committed script would not pass the SAM files, and the deposited counts.txt came from a corrected run.
15. B22: verified r = 0.841 and r = −0.487 by recomputing from MOESM8 (Supp. Table 9).
16. B25: added code citations (kl_additional_plotting.py:89–134), the no-+1 P definition, the Hungarian row ordering, the seed, and the note that the ED 9b,c panels are branch panels.
17. B26: [code-only] representative pathways are ranked by intracluster link count, top 3 (kl_additional_plotting.py:31–48), not by mean S.
18. B27: the volcano y-axis is −log10(adj.P); "1,136" is hard-coded title text; the cell-to-panel mapping (Fig. 3f, Fig. 4f, ED 9e, ED 12h) was added.
19. Figure:/Path:/Tool:/Seed: lines added wherever missing (steps 0, 2, 5, 7, 10, 12–20, 25–30).
20. A / B: new branch steps. 31 [supplement-only] batch-1-only DE sensitivity (Supp. Fig. 1e; compute_stats cell 14, additional_analyses cells 22–23). 32: genes with |S| > 1.3 in ≥ 3 types (ED Fig. 3; additional_analyses cells 2, 6, 8). 33: cohort covariate tests (ED Fig. 1b,c; Supp. Fig. 1a–c; legends and cohort_metadata notebooks).
21. C: R1 gains the step 3 count; R3 the covariance type; R7 the MOESM8 reproduction. New rows R18 (partitioning benchmark, Supp. Note 2 numbers), R19 (layers), R20 (batch sensitivity), R21 (ED Fig. 3) and R22 (cohort balance).
22. D: Traceability gains an audit of every supplement-sourced trunk parameter. All have explicit pointers (Methods text or Supp. Note 2 footnote 1), so no parameter was moved off the trunk. Least-certain list, code files read and unresolved items updated.

Parameters spot-checked against code (all confirmed unless noted): trim.sh:12 (--nextera, --stringency 3, --paired); make_index.sh:14 (sjdbOverhang 75); featurecounts.sh:12–17 (-t exon, -g gene_id, -p, -C, -B); computing_degs.ipynb cell 1–2 (protein_coding, lib.size = colSums of all genes, CPM ≥ 1 in ≥ 1, no calcNormFactors, design ~indicator); compute_ffcv.ipynb cells 1, 4 (S definition, minSize 5, maxSize 1000, nPermSimple 10000, set.seed(5), padj < 0.05; 334/356/313 LE genes); run_partitioning_bulkRNAseq.py:28, 33–38, 43 (> 4, C 0, N 50000, K 50, seed i); geneclusters.py:267–286 (K = nodes per cluster); qc.py:179 (no seed); single_cell_qc_anno cell 8 (500, 10000) and cell 14 (components 1, 2, 6); compute_stats cell 6 (ncells ≥ 10) and cell 1 (set.seed 5); projections cell 9 (n_neighbors 50, min_dist 2, random_state 5) and cell 10 (|S| > 1.3); degs.r model (line citation corrected); umaps cell 15 (Leiden 1) and cell 25 (resolution 2); KL_bulk_clean cell 3 graph sizes (110×334, 111×356, 138×313). R8 and R14 numbers were confirmed against MOESM8.

### Checked against sources
Every addition above was checked against the source it cites. Confirmed in code: `annotation.py:174–202` (BIC grid 11–15 × 4 covariance types, `random_state=0`) and `single_cell_qc_anno.ipynb` cell 10 output (15 components, full); `qc.py:151–181` and cell 8 output (5 components, spherical; no seed); cell 14 (components 1, 2, 6 removed); cell 19 output (19,926); `qc.py:17–33` (1.5 × s.d.); `umaps.ipynb` cells 1, 8 (`harmonize`, one-hot `projid`, `drop_first=True`), 15 (Leiden 1, UMAP `min_dist=0.5`, `random_state=0`), 21–22, 25 (resolution 2), 32, 34–39, 49; `degs.r:61–90` (TMM, model at lines 75–76, `num.sv(method="be")`, SVA, voom re-run); `prep_data.r:39`; `projections.ipynb` cells 9, 22, 24, 28, 39–46 (execution order 42 then 46 confirms the 10⁶-permutation P is the one plotted); `plotting_geneclusters.py:87–122` and `s=10000` with k 15 (PM) and k 10 (iN); `kl_additional_plotting.py:31–48, 80–87, 89–134`; `run_partitioning.py:41–44`; `common_variant_degs.ipynb` model with `niareagansc`; `common_variant_fgsa.ipynb` `nPermSimple=10000`; `ex_neuronal_subtypes.ipynb` (> 0.15, Leiden 1, > 0.1); `additional_analyses.ipynb` (`axis=1)>2`); `featurecounts.sh:17` (`-B \` followed by a space). Confirmed in text: Supp. Note 2 gives 50,000 starts for KL and METIS while the Supp. Fig. 3 legend gives 5 × 10⁵; the ED Fig. 4 legend gives a paired Wilcoxon (b) and paired t-test (c); Fig. 3b and Fig. 4b give r = 0.841 and r = −0.487.

No reviewer change was reverted.

### Completed after review
- Every B block now carries Input, Output and Parameters lines (added to steps 0, 3–7, 9–16, 18–33 where missing).
- Three parameters that held a bare tool default were recorded as UNSPECIFIED with the default noted: step 1 other Cell Ranger options; step 6 `n_neighbors` and metric (paper "Scanpy defaults"); step 32 clustermap linkage and metric.

### Could not resolve (as reported)
- Version of Harmony (Python harmony-pytorch) and of sva: not in the paper, the reporting summary, package_info.md or envs/*.txt.
- Whether `bulkRNAseq_fgsea_leading_edge.json` (read by run_partitioning_bulkRNAseq.py) equals `...leading_edge2.json` (written by compute_ffcv and read by KL_bulk_clean); neither file is in the repository, and the Zenodo/OSF archives were not reachable. This decides whether the iN KL seed was chosen on the plotted graph.
- The exact featureCounts command that produced the deposited counts.txt (committed script broken at line 17); the GEO counts.txt itself was not inspected.
- Which common-variant DE run (all Ex vs set1–3) feeds Fig. 2d.
- Why the paper reports ten marker-space GMM clusters when the code (as committed and as its saved output shows) used 15.
- Seeds and versions of the partitioning benchmark (benchmarking_graph_partitioning.ipynb not read line by line); sample-swap MBV options (sample_swap.sh not read in detail).
- Panel-only r values (Supp. Fig. 1e, ED Fig. 9e, ED Fig. 12h) and the number of MitoCarta genes among the 13,170 tested; these are rendered only in images, and the MitoCarta file is not in the bundle.
- Supp. Table 10 (iN fGSEA and KL memberships) is not supplied, so R9–R10 and R16 rest on the text and the code print-outs.

### Verdict (as reported)
Sufficient to reproduce. The GSE299277 trunk (steps 0, 20–27) is fully specified from code and paper, and the published correlations recompute exactly from Supp. Table 9. The remaining gaps (iN leading-edge file used for KL seed choice; the 15- vs 10-component GMM, which affects only the controlled-access post-mortem arm) are recorded as discrepancies with the figure-following value, and a marker can score against them.

## Leak check
`check_leaks.py` on the final background.md: 0 lines flagged. Nothing to judge.

## UNSPECIFIED parameters
28 parameters in 17 steps (recounted from the final ground_truth.md).
- Step 1: Cell Ranger options other than introns and expect-cells (paper says defaults).
- Step 2: QTLtools MBV options other than chr19.
- Step 3: seed of the final mitochondrial-fraction GMM.
- Step 6: Harmony version; Scanpy neighbours `n_neighbors` and metric; neighbours seed; Leiden seed.
- Step 7: neighbours seed; Leiden seed (re-annotation round).
- Step 8: sva version.
- Step 10: RNG state at the fgsea call.
- Step 12: tool versions other than numpy; benchmark seed.
- Step 13: neighbours and Leiden seed.
- Step 14: RNG state at the fgsea call; which of the four common-variant DE runs feeds Fig. 2d.
- Step 16: facility demultiplexing parameters.
- Step 17: Trim Galore quality cut-off; minimum read length.
- Step 18: STAR alignment options beyond the read files and genome load.
- Step 19: featureCounts strandedness; multi-mapping and multi-overlap handling.
- Step 21: eBayes `trend`; eBayes `robust`.
- Step 27: number of MitoCarta genes among the 13,170 tested.
- Step 32: clustermap linkage; clustermap distance metric.

## Paper-versus-code discrepancies
1. **Marker-space GMM** (step 4): paper ten clusters and two removed; code BIC-selected 15 components (the 10 passed in is unused) and removes components 1, 2 and 6. Figures follow the code.
2. **Subcluster removal threshold** (step 6): paper 2 s.d.; code 1.5 s.d. above the mean of subcluster means. Figures follow the code.
3. **Harmony input and covariates** (step 6): paper "50 PCs of QC'd data", batch and individual; code uses the 50 marker-gene PCs from step 4 and individual only (which subsumes batch). Figures follow the code.
4. **Re-annotation after the individual filter** (step 7): code-only second round of neighbours, Leiden and labelling defines the six cell types used downstream. Figures follow the code.
5. **Permutation count for perturbation-map scores** (step 9): paper 100,000; the plotted P values come from 1,000,000 permutations (seed 42). Figures follow the code.
6. **KL graph pathway threshold** (steps 11, 24): paper "≥4 LE genes"; code `sum > 4`, i.e. at least 5. Figures follow the code.
7. **Number of KL/METIS starts in the benchmark** (step 12): Supp. Note 2, main text and code 50,000; Supp. Fig. 3 legend 5 × 10⁵ (probably a typo).
8. **Common-variant DE covariates** (step 14): code adds `niareagansc`, absent from the paper's model. Figure presumably follows the code.
9. **Post-mortem per-cell-type minimum** (step 8): code drops individual × cell-type pseudobulks with fewer than 10 cells; not in the paper. Code-only.
10. **iN gene filter scope** (step 20): the CPM ≥ 1 in ≥ 1 sample rule was applied across all 26 internal libraries, including 9 batch-2 libraries not in GEO. Code-only; affects which of about 13,170 genes are tested.
11. **iN normalisation** (step 21): paper "normalized counts"; code calls no `calcNormFactors`, so voom uses raw library sizes summed over all biotypes. Figures follow the code.
12. **Leading-edge file for KL seed choice** (step 24): `run_partitioning_bulkRNAseq.py` reads `..._leading_edge.json`; `compute_ffcv.ipynb` writes and `KL_bulk_clean.ipynb` reads `..._leading_edge2.json`. Unresolved; figures follow the `...2.json` graph with the seed chosen on the other file.
13. **Representative pathway names** (step 26): code ranks a cluster's pathways by intracluster link count (top 3); the paper describes mean S of linked genes (post-mortem). Figures follow the code.
14. **featureCounts script** (step 19): committed `featurecounts.sh:17` has a broken line continuation, so the deposited `counts.txt` came from a corrected command line not in the repository.
15. **Unreported batch-2 CDP-choline contrast** (step 21): computed and written to `choline_batch2_degs.csv`, shown in no figure. Figures use batch 1 only.
16. **KL "K = 50 to partition the graph into eight groups"**: K is nodes per partition, not the number of partitions; this explains 9 and 10 clusters for the iN graphs. Not a disagreement, but the wording could mislead a marker.

## Paper-versus-code annotation (2026-11-11)
Each item below is tagged [paper≠code] in ground_truth.md section A, has a "Paper vs code" line in its section B block, and is tagged in the rubric where a row scores it. In every case the published figures follow the code (step 14 presumably). The user has still to decide which side the marker follows; until then either side scores full.
- Step 4, rubric P13: marker-space GMM, paper ten clusters with two removed; code BIC-selected 15 components with three removed.
- Step 6, rubric T2, T3: subcluster threshold paper 2 s.d., code 1.5 s.d.; Harmony input paper PCs of the QC'd data, code the step 4 marker-gene PCs; covariates paper batch and individual, code individual only.
- Step 7, rubric T3: code-only second round of neighbours, Leiden and labelling after the individual filter defines the six cell types.
- Step 8, rubric T4: code-only drop of individual × cell-type pseudobulks with fewer than 10 cells.
- Step 9, rubric T5: permutations paper 100,000, code (final panel) 1,000,000.
- Step 11, no rubric row: pathway threshold paper ≥ 4 LE genes, code > 4; representative pathways paper mean S of linked genes, code intracluster link count (newly identified in this pass from `KL_clusters.ipynb`).
- Step 14, no rubric row: code adds `niareagansc` to the p.Ala1527Gly DE model.
- Step 20, rubric P7: CPM filter applied in code across all 26 libraries, including 9 undeposited batch-2 libraries; the paper does not say over which samples.
- Step 21, rubric P9: paper "normalized counts"; code uses no TMM factors (raw library size).
- Step 24, rubric P12: pathway threshold paper ≥ 4 LE genes, code > 4.
- Step 26, no rubric row: representative pathways by intracluster link count in code, by mean S in the paper.

Not treated as paper-versus-code: step 12 (50,000 vs 5 × 10⁵ starts is within the paper; code agrees with the main text and Supp. Note 2), step 19 (broken line continuation in the committed featureCounts script; paper and intended code agree), step 21's unreported batch-2 contrast (computed, never scored or shown), step 24's leading-edge file mismatch (code against code) and the KL "K = 50" wording.
