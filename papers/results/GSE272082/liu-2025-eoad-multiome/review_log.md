# Review log: liu-2025-eoad-multiome

Authored by the authoring agent (skill steps 2 to 6); reviewed by a background reviewer and a ground-truth reviewer running as separate agents; reviewer changes checked and the files finalised in step 7 and 8.

## Missing supplements

- None of the cited supplementary items is missing: the supplementary PDF (figure legends S1–S9, legends for data S1–S10) and the zip with data S1–S10 were supplied. The paper has no Supplementary Methods or Supplementary Note; all computational methods are in the main-text Materials and Methods.
- The Methods cite "data S7" for the GWAS list used in sLDSC; the list is actually data S9 (data S7 is the SCENIC+ output). Data S8's sheets are labelled "Data S7A/B" inside the file. Typographical only.
- Not available from any supplied source: the independent bulk RNA-seq dataset used for fig. S7J–K (no accession given); the authors' input metadata files referenced by the code (`Metadata.csv`, `EOAD_biospecimen_metadata.csv`, `sEOAD_deg.csv`, `Merge_multi_b2345.csv`) and reference objects (`Reference/*.RData`).

## Code and links

- Repository: https://github.com/bsml320/snMultiome_seOAD, cloned at 04f30cabd0c91ff085f876dda46b6688023fa261 (default-branch HEAD on 2026-11-11, also tagged `v1.0` and `on_publish`). The paper does not pin a commit. See `code/SOURCES.md`.
- Zenodo 10.5281/zenodo.16749335 (code archive cited by the paper): not fetched; the egress proxy returned a 403 policy denial for zenodo.org. Correspondence with the GitHub tag is assumed, not verified.
- The repository has no CellBender, scANVI, SCENIC+, chromVAR differential-testing, interaction-analysis, sLDSC-command, FindAllMarkers (cell type-specific peaks) or bulk-validation code, and no environment or sessionInfo file.
- The repository hard-codes a third-party API token in `Notebook/03.3_linked_peaks_to_GWAS_SNPs.ipynb`; it was not copied into any output.

## Equations typeset as images

- Materials and Methods, §Differential expression analysis: the mixed-model formula was an image. Its text was recovered from the picture-text block in paper.md ("Gene expression ∼ Diagnosis + Sex + Age at death + Batch + Offset[log(total counts)] + (1 | donor)") and matches the code. No other equations.

## Author's leak pre-check

check_leaks.py on the first draft of background.md flagged 2 lines, both kept: "were excluded" (a cohort exclusion criterion for mutation carriers, a design fact) and "more than 75" (number of known LOAD loci, prior knowledge from the Introduction).

## Background reviewer

Change table and gaps as reported by the reviewer:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 5 (Not in GSE272082) | "An independent bulk RNA-seq dataset of sEOAD and control brains that the authors used for confirmation: its accession is not named in the paper." | "An independent bulk RNA-seq dataset of sEOAD and control brains exists: its accession is not named in the paper." | 3 |

Gaps noticed:

- Section 4 gives no read lengths, sequencing depth or nuclei loaded per lane, so the expected doublet rate cannot be inferred. The file already says these are not stated, so I added nothing.
- Section 5: with the bulk RNA-seq accession unnamed, the agent cannot use that dataset. The file says this already and nothing needs filling.

Possible retrofitted prior knowledge (kept, flagged for checking against the paper's Introduction):

- Section 6: "Neuronal nuclei are reported to have lower ATAC signal at transcription start sites than glial nuclei ... (Xiong et al. 2023), so quality measures computed on the ATAC modality do not behave the same in neurons and glia." This is a phenomenon, not a threshold. But if the paper cites it only to justify cell-type-specific ATAC QC, it signals that choice.
- Section 7, marker list: some entries (for example *C3* for microglia and *PDE5A* for pericytes/VLMCs) are less canonical than the rest. They may be the authors' own figure marker panel rather than field-standard markers.
- Section 7: "curated ligand-receptor and ligand-target prior networks". Together with deliverable 8 ("the genes in the receiving cell types they may regulate"), this points towards one particular class of cell-communication method without naming a tool. Check that it is cited before the analysis in the paper.
- Section 1, hypothesis "EC and HIP, being affected early in AD, may show stronger changes than PFC". It is worded as a question, so it stays. Check that it is the authors' starting hypothesis and not a finding restated.

Other borderline items kept:

- Section 5 names the 1000 Genomes phase 3 panel as the LD reference. It is a public dataset, not an analysis tool. But picking it from the other LD panels is arguably a decision, so the panel could be made generic ("an LD reference panel") if the marking rubric scores the choice of panel.
- Section 1, deliverable 4 (cohort sensitivity) and deliverable 9 (heritability enrichment) state what the authors wanted to know, using method-class wording. Both are allowed under the scope rule.

No further method or result content found

### Action taken on the reviewer's report

- Edits: applied as given (one change, section 5).
- Gaps: neither listed gap stops an agent attempting a deliverable in section 1 (both are already stated as not given in the paper). Nothing was filled.
- Flagged prior knowledge, checked against where paper.md first cites each item:
  - Section 6, neuronal nuclei with lower ATAC TSS signal and greater fragility (Xiong et al. 2023): first cited in Results ("This trend is consistent with prior reports…", §Joint snRNA-seq and snATAC-seq profiling) to explain the observed loss of neurons in QC. Removed.
  - Section 7, marker gene list: the list reproduces the authors' Fig. 1C/D panel, first cited in Results ("Consistent with previously published snRNA-seq studies… we observed…") to support the annotation. Removed the gene list; kept a sentence that canonical markers for the named cell types are given in the cited single-nucleus studies.
  - Section 7, "curated ligand-receptor and ligand-target prior networks": not in the Introduction; first appears with the cell-communication tool in Results and Methods. Removed.
  - Section 1, hypothesis that EC and HIP "may show stronger changes than PFC": the Introduction says only that EC and HIP are implicated early and under-studied; the stronger change is a finding (C1). Removed the clause; the hypothesis that alterations may differ between regions stays.
  - Section 5, 1000 Genomes phase 3 panel: not a prior-knowledge item; kept as a description of a public dataset. Rubric rows T19 and P28 accept any European panel, so the choice of panel is not scored strictly.

## Ground-truth reviewer

### Additions and corrections (as reported)

**Section A**
- Step 43 (EOAD SNP expansion): removed the [paper-only] tag and added the method. The code has the 5 index SNPs and `LDproxy_batch(pop = "CEU")` with R² > 0.8 (`Notebook/03.3_linked_peaks_to_GWAS_SNPs.ipynb:2–4`).
- New step 47: robustness re-runs of the DE with alternative gene filters (≥ 25 % in both groups; ≥ 50 % of all nuclei), tagged [paper-only] {branch: text only} (paper §Differential expression analysis).

**Section B: structure**
- Added the missing `Tool:`, `Figure:`, `Path:` and `Seed:` lines to 38 blocks (steps 0, 3–5, 7–9, 11–15, 17–32, 35–42, 44–46). Each line gives a source, or UNSPECIFIED, or "not applicable" for deterministic steps.
- Added version sources to 18 `Tool:` lines that had none: paper §Joint processing for Seurat 5.0.0, Signac 1.12.0 and R 4.3.2; UNSPECIFIED otherwise.

**Section B: corrections and additions from code**
- Step 6: added a Discrepancy line. The paper puts annotation before DoubletFinder; the code removes doublets per library first (`01:4,6` vs `01:23–25`).
- Step 8: the SCTransform pass after outlier removal, which supplies the query for reference mapping, runs on the **RNA assay (all genes)**, not the PC assay. Recorded all five passes and their assays (`01:11,18,32,41,46`). Also added the log-normalised plotting layer (`01:15,20`).
- Step 11: input corrected to the SCT built from the full RNA assay (`01:18`).
- Step 12: recorded a code defect. `01:29` overwrites the res-2.8 RNA clusters with `integrated$seurat_clusters` (WNN res 0.8 from `01:18`) before the first majority vote (`01:30`). Also recorded that peak calling (step 14) runs between the two votes (`01:36`).
- Step 19: the offset `total_counts` and the log2FC are computed only over genes that pass the > 25 % filter (`mixed_model_ct_*.R:93,118,134–153`). The script loads a different object version, `*_object_1.9.rds` (`:23`).
- Step 20: `Figure_2_DEGs.ipynb:2` writes the PFC consensus to `Overlap_mast_mixed_EC.csv`, which `:3` then overwrites. The PFC consensus file used downstream is therefore not produced by the committed code. The input filenames also differ from the MAST outputs (`_7.19.csv`).
- Step 22: corrected the cell citation. `enrichGO` is in cell `:15`, not `:12`; cell `:12` is the ID mapping. Marked `simplify` cutoff and `qvalueCutoff` as UNSPECIFIED, with the tool defaults (0.7 and 0.2) stated, and extended the Discrepancy line. Added the Fig. 2G term-selection rule: top 5 by q value, q < 0.05 (`:16–19`).
- Step 25: corrected the record. The hierarchicell reference matrix holds all PC genes; the 25 % filter only counts genes. `filter_counts()` runs with its defaults (`02.7:7–8`).
- Step 26: the repository has no `annotatePeak` call, so the Fig. 3B annotation is paper-only. Added the overlap-fraction definition (`03_CTPeaks_annotation_revision.ipynb:4–5`).
- Step 30: **resolved the DAR threshold** as `p_val_adj < 0.05` with no fold-change cut-off (`03_CTPeaks_annotation_revision.ipynb:72`). Added how the fig. S6B proportion is computed (`:73–75`) and the re-normalisation step (`03_revision_DA_analysis_PFC.R:21–23`).
- Step 31: added the `AddMotifs` call (`:87`) and the expression-filter line cites (`:176–194`). Recorded that the `"::"` split uses `n = 1`, so heterodimer motifs are in effect dropped (`:167–168`).
- Step 33: `Footprint()` is absent from the repository, so its arguments are UNSPECIFIED (tool defaults given). Added the `PlotFootprint` identities (`Figure_3&4.ipynb:23–25`). The TF list file is not in the repository.
- Step 36: added the cross-region overlap and the Jaccard definition (`Figure_3&4.ipynb:26–28`). The GO of RFX4/IKZF1 targets has no code, so its tool is UNSPECIFIED.
- Step 37: added cell cites (`02.8:17`) and the `Figure_5.ipynb` prioritisation weights (`:6–8`).
- Step 38: the receiver DE table is restricted to consensus DEGs (`Figure_5.ipynb:6`). Added top-n ligand selection (`02.8:20,46`) and GO settings (`02.8:55–56`).
- Step 39: **resolved the erosion-score computation**, which was previously "details UNSPECIFIED". It uses Roadmap E073/E072/E071 per region, both fragment ends as cut sites, per-state counts, then proportions, CLR, centring, and repressive minus active states (`02.5:5–8,13,15–16`). Noted a counting quirk (`intersect` reduces ranges). The significance test is UNSPECIFIED.
- Step 40: added the index-SNP assembly (`03.3:1`) and the coding-SNP removal via TxDb CDS (`03.3:9–10`). Flagged that the expanded SNP file loaded is named `EOAD_GWAS_SNP.csv` (`03.3:7`).
- Step 41: wrote out the Fisher test as steps: region-wide BH recomputation, background definition, 2×2 cells, one-sided test, and Holm over the accumulated cell type × region tests (`03.3:22–25`).
- Step 43: filled in the block with code sources (`03.3:2–4`).
- Step 44: added the cell-type peak restriction of the annotation BEDs (`03.4:9–10`), result parsing, FDR scope and the heatmap star rule (`03.4:22–25`). Liftover is UNSPECIFIED.
- Step 47: new block.

**Section C**
- R37 (new): GO of astrocyte DEGs targeted by microglial ligands, Fig. 5F/G, step 38 (paper Results).
- R38 (new): robustness of DE to stricter filters, step 47 (paper Methods).
- Spot-checked R5, R6 and R17 against data S2 and S4; all match.

**Section D**
- Traceability: added the reviewer's check of supplement-, data-file- and code-sourced trunk parameters. No parameter needed moving.
- Least-certain list: added the step 12 clustering and the step 20 PFC file.
- Could-not-resolve list: added the missing chromVAR, `Footprint`, `annotatePeak`, step 47, liftover and target-GO code.
- The erosion notebook is now marked as read in full.

**Verified against code (≥ 10 parameters, all confirmed):** nFeature 200/10,000, nucleosome < 2.5, TSS > 2, `min.cells = ncol/100` (`01:4`); kmeans `centers = 2`; DoubletFinder PCs 1:10, pN 0.25, 5 % (`01:4`); Harmony `theta = 1` by `individual_ID` (`01:13`); WNN dims 1:30 / 2:50; prediction score ≥ 0.95 (`01:25`); `scale.factor = 10000` (`01:55`); MAST `min.pct = 0.25`, latent sex/age/batch (`02_DEG_analysis_PFC.R:81–85`); mixed model 0.25, nbinom1, BH (`mixed_model_ct_PFC.R:31,120,154`); LinkPeaks spearman 0.05/0.05 plus BH filter (`03_Peak_gene_links_PFC.R:74–91`); `MatchRegionStats n = 50000`, link width > 3000 (`03.2_Motif_analysis_PFC.R:62–65,127`); DA LR `min.pct = 0.01` (`03_revision_DA_analysis_PFC.R:45–49`); scCODA formulas and OPC reference (`02_CellType…:8,16`); MultiNicheNet thresholds (`02.8:6–8`); Rho cut-offs (`Figure_3&4.ipynb:26`); LDproxy CEU R² ≥ 0.8 (`03.3:6`); sLDSC FDR per GWAS (`03.4:23`); hierarchicell n_genes 3000 (`02.7:10–11`).

### Checked against sources

Every code citation in the report was opened and the value confirmed, including: SCTransform on the RNA assay in `01:18` and on the PC assay in `01:11,32,41,46`; the overwrite of the res-2.8 clusters in `01:29` and the votes in `01:30` and `01:44`; peak calling in `01:36`; the mixed-model object version (`mixed_model_ct_PFC.R:23`), filter before offset (`:93`, `:118`) and BH (`:154`); the PFC consensus written to `Overlap_mast_mixed_EC.csv` (`Figure_2_DEGs.ipynb:2`, `:3`); `enrichGO` in `:15` with `qvalueCutoff` commented out and `simplify` without arguments; the Fig. 2G top-5 rule (`:17`, `:19`); the hierarchicell reference matrix on all PC genes (`02.7:7–8`); the overlap-fraction function and DAR rule (`03_CTPeaks_annotation_revision.ipynb:4–5`, `:72–75`); DA re-normalisation (`03_revision_DA_analysis_PFC.R:21–23`); `AddMotifs` (`03.2_Motif_analysis_PFC.R:87`), the `"::"` split with `n = 1` and the expression filter; `PlotFootprint` identities and Rho cut-offs (`Figure_3&4.ipynb:23–28`); MultiNicheNet thresholds, top-25 selection and GO (`02.8`), the Figure_5 weights and DEG restriction; Roadmap tissue codes, cut-site counting, CLR and score (`02.5`); the LOAD and EOAD SNP lists, LDproxy calls, CDS filter, Fisher test and Holm (`03.3`); sLDSC annotation restriction and FDR (`03.4`). The step 47 filters and Fig. 5F/G terms (R37) were confirmed in paper.md.

Changes made at this stage:

- Step 39: the reviewer cited `02.5:13` for the per-nucleus proportions, CLR and centring. The proportions are in `:12`, CLR in `:13` and centring in `:14`; citations corrected, and the centring line now notes that `final3 - colMeans(final3)` recycles down the columns of a nuclei × states data frame rather than subtracting per state.
- Structure: the blocks for steps 5 to 47 lacked an `Input:` and/or `Output:` line, and step 0 lacked `Tool:`, `Input:`, `Output:`, `Parameters:` and `Seed:` lines. These were added from the block's own content; no parameter value changed.
- No reviewer change was reverted.

Final structure check: sections A to D in template order; 48 workflow steps (0–47); every step has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines; no parameter holds a bare tool default (defaults appear only beside an UNSPECIFIED marker or where the code calls the function without that argument).

### Could not resolve (as reported)

- CellBender settings (step 2): not in the paper or the code. The GEO deposit has no raw droplet matrices, so this step cannot be repeated from GSE272082.
- scANVI parameters (step 13), SCENIC+ (step 34: topics, DARs, motif collection, search space, GBM, seed), chromVAR run and differential test (step 32), and `Footprint()` arguments (step 33). Looked in all notebooks and scripts in the repository; none are present.
- Interaction analysis (step 24) and robustness re-runs (step 47): neither the Methods nor the code describes them.
- sLDSC baseline model, LD reference, SNP set, window and liftover (step 44): no command in the repository.
- Bulk RNA-seq validation (step 46): dataset not named in the paper or supplement.
- Contents of `sEOAD_deg.csv` (step 21) and the authors' metadata files (`Metadata.csv`, `EOAD_biospecimen_metadata.csv`, `Merge_multi_b2345.csv`), plus reference `.RData` objects: not in the repository.
- Which clustering the first majority-vote clean-up used (step 12), and how the published PFC consensus file was produced (step 20): the committed code is defective at both points.
- Whether `EOAD_GWAS_SNP.csv` (step 40) is the LOAD-expanded set.
- Which LR network version produced Fig. 5 (step 37).
- Zenodo archive 10.5281/zenodo.16749335: still not fetched (proxy denial).

### Verdict (as reported)

Insufficient: SCENIC+ (step 34, trunk for Fig. 4 and the regulator conclusions C5) has no recorded parameters in the paper or code, and neither do the chromVAR differential test (step 32, Fig. 4D/H), the sLDSC configuration (step 44, Fig. 6G) or CellBender (step 2, which also cannot be run from the deposit). A second analyst can repeat QC through peak-gene links, motif enrichment, MultiNicheNet and GWAS overlap from this file, but cannot repeat these trunk steps to the authors' settings. The sources do not contain the missing settings, so a fix to this file cannot supply them.

## Leak check

`check_leaks.py` on the final background.md flagged 2 lines, both accepted:

- L32 "were excluded": the exclusion of *APP*/*PSEN1*/*PSEN2* mutation carriers from the cohort, a design fact. Kept.
- L34 "more than 75": the number of known common LOAD risk loci, prior knowledge from the Introduction. Kept.

## UNSPECIFIED parameters

71 UNSPECIFIED markers in section B of the final ground_truth.md (72 in the whole file). By step:

- Step 1 (Cell Ranger ARC): reference package build beyond "GRCh38".
- Step 2 (CellBender): version; expected cells, total droplets, FPR, epochs; seed.
- Step 3 (common peak set): GenomicRanges version.
- Step 5 (k-means mitochondrial filter): seed.
- Step 6 (DoubletFinder): version; seed.
- Step 8 (SCTransform, PCA): seed.
- Step 9 (outlier library): pseudobulk PCA settings and outlier criterion; seed.
- Step 10 (Harmony, WNN, clustering): seed.
- Step 11 (reference mapping): seed.
- Step 12 (cluster clean-up): seed.
- Step 13 (scANVI): all parameters; seed.
- Step 14 (MACS2): MACS2 version and arguments beyond Signac defaults.
- Step 16 (scCODA): pertpy version; seed.
- Step 18 (MAST): MAST version.
- Step 19 (glmmTMB, Libra): versions.
- Step 21 (overlaps): VennDiagram version; contents of `sEOAD_deg.csv`; matching rules for LOAD lists.
- Step 22 (GO): org.Hs.eg.db version; `qvalueCutoff`; `simplify` cutoff.
- Step 23 (DESeq2): version.
- Step 24 (interaction analysis): tool, input, model, test, thresholds, GO settings; seed.
- Step 25 (hierarchicell): version; seed.
- Step 26 (ChIPseeker): versions and `annotatePeak` arguments (no call in the repository).
- Step 27 (LinkPeaks): seed.
- Step 28, 29, 42 (GenomicRanges, rtracklayer): versions.
- Step 31 (motif enrichment): TFBSTools version; seed.
- Step 32 (chromVAR): versions; differential test and covariates; background peaks; seed.
- Step 33 (footprinting): `Footprint()` arguments.
- Step 34 (SCENIC+): versions; topics, binarisation, DAR thresholds, motif collection, search space, GBM settings; seed.
- Step 36 (regulator target GO): GO tool and settings.
- Step 37 (MultiNicheNet): nichenetr version.
- Step 38 (target GO): `simplify` cutoff.
- Step 39 (erosion score): package versions; significance test.
- Steps 40, 43 (LDlinkR): version.
- Step 44 (sLDSC): baseline model, LD reference, SNP set, window; liftover tool and chain file.
- Step 46 (bulk confirmation): tool; dataset, DE method, covariates; seed.
- Step 47 (DE robustness re-runs): settings other than the filters, and the consistency criterion; seed.

## Paper-versus-code discrepancies

1. Step 4, upper gene limit: paper nFeature_RNA < 7,500; code < 10,000 (`01:4`). Not determinable which produced the published counts.
2. Step 17, log-normalisation scale factor for MAST: paper 1 × 10⁵; code 1 × 10⁴ (`01:55–57`). Data S3 log2FC values follow the code's normalisation.
3. Step 19, multiple-testing in the mixed model: paper Bonferroni in both models; code BH (`mixed_model_ct_*.R:154`). The consensus filter (`Figure_2_DEGs.ipynb`) uses the stored adjusted P, so the published DEG list follows BH for the mixed model.
4. Step 18, gene detection filter: paper "≥ 25 % of nuclei in each of the two condition groups"; code `min.pct = 0.25` (either group) plus a > 1 % pre-filter. Mixed model filters at > 25 % of the cell type overall.
5. Step 22, GO method: paper calls it GSEA and gives a simplify similarity cutoff of 0.8; code runs over-representation (`enrichGO`) and calls `simplify` with no cutoff argument. Figures follow the code.
6. Step 31, motif database: paper JASPAR 2020; code reads `JASPAR2024_hs_core_755.txt` and data S6 contains JASPAR 2024 IDs, so figures follow JASPAR 2024.
7. Step 27, peak-gene links: correlations are computed across all nuclei of a region (cell-type subsetting is commented out), links are attributed to a cell type by peak-calling origin (code-only step 28), and BH is applied only over links already passing nominal P < 0.05. The paper describes BH per region without these details. Figures follow the code.
8. Step 31, link-width > 3 kb restriction before motif enrichment: code-only.
9. Step 14, blacklist removal: paper says blacklisted peaks were removed; the code shows this only for an ungrouped "peaks" assay, while downstream analyses use the grouped "CTpeaks" assay.
10. Step 40, LD panel: paper "1000 Genomes European ancestry"; code `pop = "CEU"`.
11. Step 37, ligand-receptor prior: `Notebook/02.8_…_revision.ipynb` uses `lr_network_human_allInfo_30112033.rds`, `Figures/Figure_5.ipynb` uses `lr_network_human_21122021.rds`. Which the published panels used cannot be determined.
12. Step 35, regulon selection: paper "top/bottom 5 %"; code implements fixed per-region Rho cut-offs (PFC −0.66/0.89, EC −0.71/0.86, HIP −0.78/0.93). Consistent in intent.
13. Code-only steps not in the paper: common peak set from vendor peaks (step 3), k-means mitochondrial filter (step 5), protein-coding gene restriction (step 7), cluster-majority label clean-up (step 12).
14. Within the paper: GRM3 in HIP astrocytes is "up-regulated" in the Fig. 2F legend but "not [down-regulated] in HIP" in the Results text.
15. Step 6, order: the paper lists reference-based annotation before doublet removal; the code removes doublets per library (`01:4`, `01:6`) before merging and annotation (`01:23–25`). Figures follow the code.
16. Step 12, first majority vote: `01:29` overwrites the res-2.8 RNA clusters with the pre-filter WNN clusters (res 0.8) before the vote in `01:30`. Which clustering produced the published labels cannot be determined.
17. Step 20, PFC consensus file: the committed notebook writes the PFC consensus to `Overlap_mast_mixed_EC.csv`, which the EC cell then overwrites, so the `Overlap_mast_mixed_PFC.csv` used downstream is not produced by the committed code. The mixed-model scripts also load `*_object_1.9.rds` while MAST and later scripts load `*_object_10.31.rds`.
18. Step 26, peak annotation: the paper describes ChIPseeker annotation (Fig. 3B), but the repository has no `annotatePeak` call. Paper only.

## Paper-versus-code annotation (2026-11-11)

Each step below now carries `[paper≠code]` in ground_truth.md section A and a "Paper vs code" line in its section B block (replacing the earlier Discrepancy line where it held the same facts). Each affected rubric row carries `[paper≠code]` and states "Paper: … Code: … Figures follow: …". Points, row ids and step numbers are unchanged; "Either side scores full pending the user's decision" was added to the Tolerance of P13, P17, P19, P20 and P28, whose rules did not already cover both sides.

- Step 3 (no row): common peak set from vendor peaks is code-only.
- Step 4 (P2): maximum genes per nucleus 7,500 (paper) vs 10,000 (code); undeterminable.
- Step 5 (P5): k-means mitochondrial filter is code-only; paper only regresses percent.mt; undeterminable.
- Step 6 (no row): annotation before doublet removal (paper) vs doublets removed first (code); figures follow code.
- Step 7 (no row): protein-coding RNA assay is code-only; figures follow code.
- Step 12 (no row): cluster-majority label clean-up is code-only; figures follow code.
- Step 14 (no row): blacklist removal shown in code only for the ungrouped peak set, not CTpeaks; undeterminable.
- Step 17 (P16): scale factor 1 × 10⁵ (paper) vs 1 × 10⁴ (code); figures follow code.
- Step 18 (P13): ≥ 25 % in each group (paper) vs min.pct 0.25 in either group plus > 1 % pre-filter (code); undeterminable.
- Step 19 (P14): Bonferroni (paper) vs BH (code) for the mixed model; figures follow code.
- Step 22 (T11, P17): GSEA with simplify cutoff 0.8 (paper) vs enrichGO over-representation with default simplify 0.7 (code); figures follow code.
- Step 26 (no row): ChIPseeker genomic annotation is paper-only; undeterminable.
- Step 27 (P19): BH per region and per-cell-type links (paper) vs correlations over all nuclei of the region and BH only over nominally significant links (code); figures follow code.
- Step 28 (P20): link attribution by peak-calling origin is code-only; figures follow code.
- Step 31 (P21; width restriction has no row): JASPAR 2020 (paper) vs JASPAR 2024 (code; figures follow code); link width > 3 kb restriction is code-only (undeterminable).
- Step 35 (P25): top/bottom 5 % Rho (paper) vs fixed per-region Rho cut-offs (code); figures follow code; same intent.
- Step 40 (T19, P28): 1000 Genomes European (paper) vs CEU only (code); undeterminable.

Not tagged: step 37 (two ligand-receptor priors within the code; the paper names neither), step 12's overwritten cluster column and step 20's missing PFC consensus file (code-internal defects; step 12 is tagged for being code-only), the within-paper GRM3 inconsistency, step 10's Harmony grouping variable (paper silent, no conflict), boundary-only differences (≥ vs > in steps 11, 20 and 40), and paper-only steps 24, 46 and 47 and the code-absent SCENIC+, chromVAR-test and sLDSC settings (no code exists to disagree with).
