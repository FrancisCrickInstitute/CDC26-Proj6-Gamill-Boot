# Review log: diaz-riano-2026-refractory-epilepsy

Authored by one agent (skill steps 2–6); the two reviewers then ran as separate agents with fresh contexts, and their reports were checked and applied in a finishing pass (steps 7–8).

## Missing supplements
No supplementary material was supplied (supp_files_index.md lists none). The text cites, for analysis steps:
- Supplementary Table S1 (patient and sample metadata: age, sex, region, clinical details). Only P024's age (14) and the per-sample regions (from the Fig. 1A bar labels) are known.
- Supplementary Table S2 (per-sample sequencing and QC statistics).
- Supplementary dataset 1 (per-cell HPA classification); the repository's Metadata/RE_FullHPA.csv appears to be the same content and was used instead.
- Supplementary dataset 2 (DEG lists), dataset 3 (enrichment results), dataset 4 (epilepsy-gene overlap; partly in the repository's DEG_EpilepsyPerCategory_*.csv), dataset 5 (genes affected by SVs), dataset 6 (data behind figures).
- Supplementary Figures S1–S10 (QC distributions, DEG UpSet-type counts S2/S4, enrichment S3/S5, variants S6/S7, PCA/clustering S8, marker validation S9, t-SNE by patient S10).
- Supplementary file 1 (RT-qPCR validation; wet lab, not scored).
- data/GSE302285/background.md, the per-series deposit description that /home/claude/cdc/data_readme.md links to, is not present on disk; background §5 describes the deposit from the paper's Data Availability statement and the one-line data_readme row only.
- The Zhang et al. (2024) epilepsy gene list and the accessions of the Pfisterer et al. (2020) and HCA SCNNC datasets are not given in the paper.

## Equations not converted
None. The paper has no typeset equations; the only image content is figures, whose text did not convert (Figs. 1–5). Fig. 1A region labels were read from the PDF page image.

## Background reviewer

### Changes made by the reviewer
| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 5 (external datasets table, Pfisterer row, Notes) | "The paper describes it as about 101,982 neuronal cells." | removed | 5 (likely the present authors' post-filtering count of the control dataset rather than a property of the deposit; the agent can count cells after download) |
| 5 (external datasets table, HCA SCNNC row) | "...H19.30.004), about 108,638 cells, with the original authors' cell-type annotations..." | "...H19.30.004), with the original authors' cell-type annotations..." | 5 (same reason: may be the present authors' post-filtering count) |

### Possible retrofitted prior knowledge, as flagged
- Section 7, Genome interpretation: the ACMG/AMP paragraph lists exactly five evidence codes (PM2, PP3, PM4, PM5, PP5) and then cites the CNV scoring standard (Riggs et al., 2020). A short selected list like this reads as the codes the authors' reported variants met (PM4 in particular implies an in-frame indel, PM5 a missense at a known pathogenic residue), and the CNV citation implies a CNV was reported. Check against the paper; if these come from the Results, replace with a generic description of the ACMG/AMP evidence-code framework.
- Section 7, microglia markers: *C3* is not a usual canonical homeostatic microglia marker; it is more often a reactive/complement marker. If it was taken from the authors' own marker list or results rather than the field atlases, drop it.
- Section 7, Earlier work: the inflammation paragraph (Kumar et al., 2022, microglial activation) and the P-glycoprotein / efflux-transporter paragraph (Tang et al., 2017) are labelled as from the Introduction and are at Introduction breadth, so they look acceptable; confirm they are not the headline findings restated.

### Gaps and other notes, as reported
- Removing the two cell counts leaves the external datasets without a size; the agent will need to check sizes on download. If the counts are in fact the published sizes of the original deposits (not the present authors' post-filtering numbers), they can be restored with that wording.
- Section 5 says the GRCh38-2020-A reference comes from "the paper states" rather than from the deposit. "2020-A" is the name of a 10x reference package and so hints at the quantification tool; it was kept because the reference build is needed and is a property of the deposited matrices, but whoever has the paper should confirm the GEO deposit states it.
- Section 1, deliverable 5 asks "whether any such gene changes in opposite directions in different cell classes". This is phrased as a question, so it stays, but it is pointed enough to hint that such a gene exists. Consider whether it came from the authors' question or their result.
- Section 1, deliverable 1 mentions "the share of nuclei that do not belong to a brain cell class". This is backed by the general caveat in section 6, so it stays, but it hints that such nuclei were found.
- Section 1 says "Neurons and glia are compared against different control datasets". This was kept because the available control data force it (one dataset is neuronal only, the other non-neuronal only). It is not just the authors' choice.
- Sex and ages of patients other than P024 are missing (Supplementary Table S1 not supplied). This is already stated in the file.

No further method or result content found.

### Action taken
- Gaps: none of the listed gaps stops the agent attempting a section 1 deliverable. Every dataset section 1 depends on is described in section 5; the removed cell counts only leave the external datasets without a stated size. No fills were made, and the removed counts were not restored.
- ACMG/AMP paragraph (section 7, "Genome interpretation"): removed in full. The evidence codes and Richards et al. (2015) are first cited in Results (paper l. 302–322, 342–343), where they interpret the *ACADS* and *GPRIN1* findings. Riggs et al. (2020) is cited only in Methods (l. 655), not in the Introduction. The closing sentence on short reads and 50 bp is first cited in the Discussion (l. 387–388), to interpret the *KCNG2* and *KSR2* deletions. Deliverable 6 still names the ACMG/AMP framework as the scope of the genome question.
- *C3* as a microglia marker: kept. paper.md does not mention *C3*, so it was not taken from the authors' marker list or results; it is the authoring agent's field knowledge.
- Inflammation paragraph (Kumar et al., 2022) and P-glycoprotein paragraph (Tang et al., 2017): kept. Both are first cited in the Introduction (paper l. 91–93 and 102–104).
- Not flagged by the reviewer, left in place, raised for the user: the section 7 bullet labelled "from the Introduction" also cites Johansen et al. (2023) for individual variation in cortical cell-type abundance. paper.md first cites Johansen et al. in the Discussion (l. 481–485), to interpret the microglia and neuronal findings.

## Ground-truth reviewer

### Additions and corrections, as reported
1. B Step 0: added the second entry point (scRANGE `correlations` CLI; code/scRANGE/README.md:73, src/scRANGE.py:73-77, src/utils/read_data.py:39-75). Established its input state: the per-sample classification totals (Metadata/RE_FullHPA.csv plus "Others" in Figures/Figure1A.R:9-14) equal the post-QC counts. P018 = 4,043 and P024 = 7,281 match paper l. 121-122. So classification ran on the QC'd and doublet-filtered nuclei (28,889). Also recorded that the per-series deposit description is missing, that `filtered_feature_bc_matrix` is a Cell Ranger-style name, and added Figure:/Path: lines.
2. B Step 1: added the chemistry, capture and depth context (paper l. 560-566).
3. B Step 3 (defaults rule): replaced "package defaults" with UNSPECIFIED (tool default …) for dbr, clusters and samples (00_…R:105-106).
4. B Step 4 (defaults rule): the normalisation method is now UNSPECIFIED (tool default LogNormalize/1e4) because `NormalizeData` is called without arguments (00_…R:138-141). Added Input, Output and Seed.
5. B Step 5: corrected the code line citations. Pearson is at 48-62 and 112-115 (was 51-65 and 120-123). Argmax is at 79-93 (was 85-98). Input reading is at 204-213 (was 194-200). The "Read count" pivot is at 22-27, the chunking at 134-140 and the duplicate-gene drop at 41-44. Recorded that the HPA file is a git-LFS pointer that was not fetched. Recorded that no reliability threshold exists in code and that 29,053 / 83.5 % cannot be reproduced from the repository.
6. B Step 6: added Seed and the display UNSPECIFIED, and marked it [paper-only] because no script makes S9.
7. B Step 7: added parameters with sources: hard-coded counts (Figure1A.R:6-15) and the proportion denominator, which includes "Others" (Figure1A.R:36-42). Verified that R4's percentages use 28,889 as denominator (7,956/28,889 = 27.5 %; 5,509/28,889 = 19.1 %). Added the neuron:glia formula, verified for P020 (0.19) and P010F (0.84).
8. B Step 8 and B Step 11: separated Seed = UNSPECIFIED. Step 11 now cites the plotting scripts' precomputed coordinate files (Figure2A_2-S10B.R:28-34, 121; Figure3A_2.R:27-34).
9. B Step 9 (source error and discrepancy): the claim "code 02_…R:21" for the 9 controls was wrong, because 02_…R:21 lists all 17 Pfisterer samples, TLE included. Added the parameter that the code carries all 17 into the pseudobulk (02_…R:21, 23-26, 105-141). Rewrote the Discrepancy: with 04_…R:40, DE on the code's output would be 6 RE vs 17 "Control". Added the 101,982 starting nuclei (paper l. 161-162). Updated the A-list line 9.
10. B Step 10: added the donor list (paper l. 232-234; 01_…R:19), the selection logic (01_…R:41-78, 97-108), the 108,638 starting nuclei (paper l. 234-235) and Seed.
11. B Step 12: added the cell-selection rule and class names (01_…R:174-178, 206; 02_…R:200-207, 235-238), the neuronal gene-intersection lines (02_…R:151-171), the zero-nuclei skip, the [code-only] "." to "-" gene renaming (01_…R:278-282; 02_…R:309-313), output column naming, Version and Seed.
12. B Step 13: rewrote the block in the B format. It now lists parameters with lines: zero-total filter, log2(x+1), zero-variance filter and prcomp center/scale (04_…R:59-75; 03_…R:91-112), plus Input, Output and Seed.
13. B Step 14: corrected citations. The batch assignment is at 04_…R:42 (was 31-32) and ComBat_seq is at 04_…R:107-112 and 03_…R:144-149 (was 79-83). Added the Group rule (04:40; 03:64-68), the suffix parsing, the Output, shrink and covar_mod as UNSPECIFIED (tool default), and Seed.
14. B Step 15: added the invocation and the metadata requirements (05_…R:20-30, 70-82), the per-class subsetting and the <2-sample skip (05_…R:512-536), and the DESeq() defaults as UNSPECIFIED. Corrected the prefilter citation to 05_…R:41-42 (was 40-41). Gave the exact results/lfcShrink calls (05_…R:592-604). Sourced the contrast direction (05_…R:101-124, 554-560; it relies on control columns coming first). Extended the Discrepancy with the 17-vs-9 control issue, and with the fact that the metadata file 05 needs is not produced by 03/04 as written (04_…R:44-53).
15. B Step 16: added Input, the SharedDEG-AllCelltypes.R overlap-heatmap definition (l. 7-30, 55), Version and Seed.
16. B Step 17 (defaults rule): the universe is now UNSPECIFIED (tool default …). Added minGSSize and maxGSSize as UNSPECIFIED (tool default 10/500). Gave the FigureS3-S5.R selection and display lines (18-23, 41-48, 82-83).
17. B Step 18: added the fgsea version as UNSPECIFIED, plus Figure and Seed (05_…R:46).
18. B Step 19: added the display rules (Figure2B.R:15, 26-30; Figure3B.R:16, 40-41), the [code-only] neuron–glia shared epilepsy-DEG heatmap (shared_epilepsy_DEGS.R:32-80), the Zhang category sizes (paper l. 219-223), Version, Seed, and a note that the matching code is absent.
19. B Steps 20–23: added the E/I ratio definition (paper l. 181-183) and the Figure and Seed lines. Added the lncRNA filter lines (lncRNA_processing.R:39-42). For CellChat, added the input and NormalizeData parameters (06_…R:19-40, 137), seed.use = 1 (06_…R:13, 197), and identifyOverExpressed* as UNSPECIFIED (tool defaults). Added the 07 threshold lines (139, 161).
20. B Steps 24–29, 31, 32: added the missing Figure, Seed and Input lines and the versions as UNSPECIFIED, with paper line sources. Marked them [paper-only] (no genomic code). Added the step 29 UNSPECIFIED items, the step 31 per-gene exonic-variant counting (paper l. 660-661, 366-367) and the step 32 inputs and seed.
21. B Step 30 (new discrepancy): recorded FigureS7A.R's hard-coded bins and counts (l. 6-15, 48-50). Its counts reproduce the deletion and insertion totals and the 89 % at 1–10 bp. They do not reproduce the heterozygous percentages: 47.7 % / 44.9 % against the paper's 23.63 % / 22.67 %. They give 2,477 events at ≥ 1 kbp against the paper's "< 1,000", and they include 36 inversions. The A-list line 30 was updated.
22. C: R3 now records the 28,889 = 28,555 + 334 reconciliation. R4 gains its denominator. R8 gains the 101,982 starting nuclei. R10 gains the 108,638 starting nuclei. R23 gains a cross-reference to the step 30 discrepancy.
23. D: Traceability states that no parameter was moved between trunk and branch (there is no supplement, so no supplement-sourced trunk parameters). A fourth least-certain trunk parameter was added: the neuronal control set. The code-files list and the "could not resolve" list were extended.

Verified against the code (unchanged and correct): 00_…R:13-20, 63, 69-74, 77, 93-98, 103, 105-106, 127-130, 143-148; 01_…R:9, 138-146, 222-270; 02_…R:12; 05_…R:39-40, 46, 129-139, 309-318, 327-352, 367-373, 396-428, 488-585, 544-546, 600-604, 611-618; 06_…R:12-17, 185-205; Figure3B.R:27-32; repository totals of 35,530 / 19,545 control neurons, 24,427 TLE excitatory neurons and 92,032 control glia. More than 30 parameters were checked in total.

### Checked in the finishing pass
Every addition was checked against the source it cites. The paper line numbers (l. 121–122, 136–143, 161–174, 181–183, 201–202, 219–223, 232–237, 330–335, 349–355, 497, 560–570, 576–577, 590–598, 618–626, 652–666, 668–680) and the code lines in 00, 01, 02, 03, 04, 05, 06, 07, Figure1A, Figure1B, Figure2B, Figure3B, FigureS3-S5, FigureS7A and lncRNA_processing, and in scRANGE (README.md:73, src/scRANGE.py:73–77, compute_correlations.py:22–27, 41–62, 79–93, 204–214), support the values given. The per-sample totals in Figure1A.R (4,372 / 4,054 / 4,043 / 5,121 / 7,281 / 4,018; 334 "Others"; 28,889), the 27.5 % and 19.1 % shares, the neuron:glia ratios 0.19 and 0.84, and the FigureS7A.R sums (233,302 / 237,411; 47.7 % / 44.9 % heterozygous; 2,477 at ≥ 1 kbp; 36 inversions; 89.6 % at 1–10 bp) were recomputed and agree.

No change was reverted. Changes made in the finishing pass:
- Step 17: `n_terms` is set to 10 at FigureS3-S5.R:6. The reviewer's text said it was defined somewhere above l. 18; it now gives the value and line.
- A-list step 3: "default settings" now reads "no arguments set (UNSPECIFIED)". This keeps a bare tool default out of the record.
- Missing Input, Output or Parameters lines were added to the B blocks for steps 0, 6, 8, 11, 16–23 and 25–32. The text was taken from facts already in the block or in the cited script (for example, Figure1B.R:9–10 reads `tsne_coordinates_metadata_combined.csv`).
- Structure: sections A to D are in template order. Steps 0–32 each have a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines. Each parameter that is not set in the code reads UNSPECIFIED, with the tool default given in brackets as context only.

### Unresolved, as reported
- The neuronal DE control set: the paper uses 9 controls, and the code as written uses all 17 Pfisterer samples, with TLE labelled Control. No filtered count or metadata file is in the repository. (Looked in 02, 04, 05, README, Metadata/.)
- Whether DESeq2 ran on raw or ComBat-seq counts, which design was used, and whether the DEG cut-off was padj 0.01 or 0.05. The metadata file passed to 05 is not in the repository. (Looked in 03–05, README, lncRNA_processing.R.)
- The HPA reference values (nTPM vs "Read count"), the HPA release, the protein-coding gene restriction (19,217) and the HPA-to-six-class and non-brain mapping. The HPA file is only an LFS pointer, and no mapping code exists in either repository.
- The 29,053 (83.5 %) "reliably assigned" figure and any reliability threshold. The repository shows 28,889 classified with no threshold.
- The input state of the GEO MTX files (filtered vs raw STARsolo output, pre- or post-QC). data/GSE302285/background.md is absent and data_readme.md has only a one-line entry.
- STARsolo settings, and the QC applied to the Pfisterer and SCNNC data before reclassification (paper "quality filtering", l. 235).
- The t-SNE / clustering parameters and seeds (Fig. 1B, Supp. S8, S10). Only precomputed coordinates are plotted.
- Supp. Fig. S9 marker genes. The supplementary tables, figures and datasets 1–6 were not supplied; the supplementary directory holds only the main PDF.
- The whole genomic arm (minimap2 preset, DeepVariant model, NGSEP settings, in-house SV workflow, panel source, SV×DEG overlap rule). There is no code. The step 30 zygosity and > 1 kbp figures conflict between the script and the text.
- The code that matched DEGs to the Zhang et al. 2024 list, and the precomputed inputs to the figure scripts (shared-specific.csv, EnrichmentDownGO.csv, Total_lncRNA_*_DEA.csv).

### Verdict
Insufficient: the trunk DE step cannot be repeated unambiguously. The paper and the code disagree on the neuronal control set (9 vs 17 samples), the DEG padj cut-off (0.01 vs 0.05), the design, and whether ComBat-seq-corrected counts were used. The metadata file that would settle these is not in the repository. The cell-type classifier's HPA reference (values column, release, class mapping, and the "reliable" criterion behind 29,053 cells) is also unrecoverable. The single-cell steps from QC through pseudobulk are otherwise specified well enough to repeat. The genomic arm has no code and only partial parameters.

## Leak check
Final run of check_leaks.py on background.md: one line flagged.
- L50, "PacBio HiFi SMRTbell Prep Kit v3.0 … Binding Kit v3" (flag: version string `v3.0`). Kept. These are wet-lab kit names.

The authoring pass reworded "were excluded" (eligibility criteria), which the earlier run had flagged. Removing the ACMG paragraph in the finishing pass added no flags. "GRCh38-2020-A" in section 5 is not flagged. It is kept as a property of the deposited matrices, as the background reviewer noted.

## UNSPECIFIED parameters
58 values in section B of the final ground_truth.md are marked UNSPECIFIED, on 53 lines (64 occurrences in the whole file). By step:
- Step 1 (STARsolo, upstream): solo features (Gene or GeneFull), cell-calling method, UMI deduplication and whitelist.
- Step 3 (scDblFinder): package version (the paper's "v3.15" looks like a Bioconductor release); expected doublet rate; clusters; samples. No arguments are set in the code.
- Step 4 (code-only): normalisation method (`NormalizeData` called without arguments).
- Step 5 (HPA correlation): mapping of HPA cell types to the six classes and to non-brain; the reliability criterion behind 29,053 (83.5 %); HPA release.
- Step 6 (Supp. Fig. S9): tool; expression layer; marker genes; display.
- Step 7: R and ggplot2 versions.
- Step 8 (t-SNE, Fig. 1B): tool; expression layer; normalisation, features, PCs and perplexity; seed.
- Step 9: QC applied to the Pfisterer data.
- Step 10: the SCNNC "quality filtering".
- Step 11 (joint t-SNE and clustering): tool; normalisation, features, PCs, perplexity and clustering method; seed.
- Step 12: Matrix version.
- Step 13: R version.
- Step 14 (ComBat-seq): sva version; shrink, gene.subset.n and covar_mod.
- Step 15 (DESeq2): DESeq2 and apeglm versions; size-factor and dispersion settings, left to `DESeq()`.
- Step 16: definition of "shared across cell types" for glia; R and pheatmap versions.
- Step 17 (ORA): clusterProfiler, org.Hs.eg.db and msigdbr versions; background universe; minGSSize and maxGSSize.
- Step 18 (code-only GSEA): fgsea version.
- Step 19: R, ggplot2 and ComplexHeatmap versions.
- Step 22 (code-only CellChat): identifyOverExpressedGenes and identifyOverExpressedInteractions thresholds.
- Step 24 (minimap2): version; GRCh38 analysis set; preset.
- Step 25 (DeepVariant): version; model type.
- Step 26 (NGSEP 4.3.1): all SV-calling parameters.
- Step 27: ANNOVAR and VEP versions; the source of the CADD and AlphaMissense scores.
- Step 28: filtering tool; source of the 1,057-gene epilepsy panel.
- Step 29: ClassifyCNV version; in-house SV workflow; minimum CNV size and gene-overlap rule.
- Step 30: ggplot2 version.
- Step 31: tool; SV–DEG overlap definition (exonic only or gene body).
- Step 32: AlphaFold Server and TM-align versions; isoform and transcript IDs; model seed and model selected; seed.

## Paper-versus-code discrepancies
1. DEG threshold: the paper uses padj < 0.01 and |log2FC| > 1. 05_runCellTypeDESeq2.R:39-40 and 611-618 use padj < 0.05 and |shrunken log2FC| ≥ 1. The lncRNA script uses 0.01, as the paper does. Which threshold the published counts follow is unresolved; the paper's 0.01 is the likelier.
2. DE design: the paper says the design included "the group (batch) and cell type". The code fits `~ Group` separately for each cell class. The published per-class counts fit per-class contrasts.
3. ComBat-seq: the paper applies it to neuronal pseudobulk only. The code applies it to neurons and glia, with batch identical to the RE/control factor, and calls it "exploratory"; DE takes "raw or ComBat-seq-corrected" counts. It is unresolved which matrix fed the published DE. Because batch equals group, correction would largely remove the RE effect, yet the paper reports more than 1,000 neuronal DEGs, which suggests raw counts.
4. HPA reference values: the paper says nTPM over 19,217 protein-coding genes. scRANGE reads the "Read count" column of rna_single_cell_type_tissue.tsv and uses all shared genes. The figures cannot tell which was used.
5. Reliably assigned nuclei: the paper reports 29,053 (83.5 %). The repository classifies all 28,889 post-QC nuclei (28,555 brain-class plus 334 non-brain) with no reliability threshold. The paper's composition percentages follow the repository's 28,889.
6. Neuronal controls: the Statistics section says eight; the Results list nine. The repository annotation for the nine sums to exactly the 35,530 excitatory and 19,545 inhibitory control neurons given in the text, so the figures follow nine. The code as written (02_…R:21; 04_…R:40) carries all 17 Pfisterer samples into the pseudobulk and labels the 8 TLE samples "Control"; the paper excludes TLE from DE, and its cell counts follow the paper.
7. The DE metadata file that 05_… requires (one unique Sample per count column) is not what 03 and 04 write. 03_runGlialComBatSeq.R parses "-Microglial.cells", but 01_… writes "-microglial", so microglial columns would be labelled OPC. The published glial results, which report microglia separately, did not come from this code exactly as written.
8. Glial control count: 91,918 (paper) vs 92,032 (repository annotation). TLE excitatory neurons: 22,464 (paper) vs 24,427 (repository). The figures cannot show which count is correct.
9. Supp. Fig. S7A: the counts hard-coded in FigureS7A.R reproduce the deletion and insertion totals and the 89 % at 1–10 bp. They give 47.7 % and 44.9 % heterozygous, against the paper's 23.63 % and 22.67 %, and 2,477 events at ≥ 1 kbp, against the paper's "less than one thousand"; they also include 36 inversions. The figure follows the script; the text disagrees with it.
10. Within the paper: class-specific neuronal epilepsy genes are given as "5 unique to excitatory and 24 to inhibitory" in the Results; the repository table implies 24 excitatory-only and 5 inhibitory-only.
11. Within the paper: *ACADS* p.Arg46Gln is described as an "arginine-to-histidine substitution".
12. QC boundaries: the paper excludes <100 or >10,000 genes; the code keeps strictly >100 and <10,000. The difference is immaterial.
13. Code-only analyses: CellChat (06/07), Hallmark GSEA, lncRNA DE and per-sample normalisation/HVG are in the repository but not in the paper. They are recorded as code-only branches.
14. The genomic-variant pipeline (steps 24–32) has no code in either repository. It is reconstructed from the paper text only.

## Paper-versus-code annotation (2026-11-11)
Each item below is tagged `[paper≠code]` in ground_truth.md section A and carries a "Paper vs code" line in its section B block; the rubric rows named are tagged and state both sides. No row ids, step numbers or points were changed.
- Step 2; P1, P2: QC boundaries, paper keeps 100–10,000 genes inclusive, code strictly > 100 and < 10,000 (immaterial).
- Step 5; P5: HPA reference, paper nTPM over 19,217 protein-coding genes, code "Read count" over all shared genes.
- Step 5; R2: paper 29,053 nuclei (83.5 %) "assigned reliably"; code has no reliability threshold and classifies all 28,889 post-QC nuclei, which the published percentages follow.
- Step 9; P7, P10: neuronal controls, paper 9 non-epileptic samples, code carries all 17 Pfisterer samples with the 8 TLE labelled "Control".
- Step 9; no row: TLE excitatory neurons, paper 22,464, repository table 24,427.
- Step 10; R33: control glia, paper 91,918, repository table 92,032.
- Step 14; T9, P17: ComBat-seq, paper on neurons only, code on neurons and glia with batch identical to group; DE input (raw or corrected) unresolved.
- Step 14; no separate row: the glial ComBat-seq parser would label microglia as OPC, whereas the paper reports microglia separately.
- Step 15; P15: DEG cut-off, paper padj < 0.01, code padj < 0.05.
- Step 15; P13: DE design, paper group and cell type, code `~ Group` per class.
- Step 15; P7, P10, T9, P17: DE input, paper 9 neuronal controls on corrected counts, code 17 "controls" on raw or corrected counts.
- Step 19; no row: class-specific neuronal epilepsy DEGs, paper 5 excitatory-only and 24 inhibitory-only, repository table the reverse (recounted: 24 and 5). Item 10 above calls this "within the paper", but the disagreement is between the paper and the repository table.
- Step 30; R27: Supp. Fig. S7A script gives 47.7 %/44.9 % heterozygous, 2,477 events ≥ 1 kbp and 36 inversions, against the paper's 23.63 %/22.67 % and < 1,000; totals agree.
Not tagged: within-paper items (eight vs nine controls in the Statistics section, *ACADS* amino-acid wording), the code-internal DE metadata gap (kept as a code-internal Discrepancy line at step 15), the code-only branches (steps 4, 18, 21–23, already tagged `[code-only]`), and the genomic steps with no code.
