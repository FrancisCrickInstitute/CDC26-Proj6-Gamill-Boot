# Review log: nguyen-2020-amyloid-responsive-microglia

Authoring pass (skill steps 2–6), two independent reviewer passes (fresh agents; reports kept in `_review_background.md` and `_review_ground_truth.md`), then a finishing pass that checked the ground-truth reviewer's changes against their sources, synchronised the rubric and ran the leak check.

## Missing supplements

Listed first because they are the main cause of open items.

1. **Data S1–S5 (spreadsheets) were not supplied.** `supp_files_index.md` is empty and the upload folder holds only the three PDFs. The paper cites them for analysis output that the text only summarises:
   - Data S1: gene lists for ARM, motile and dystrophic versus homeostatic (step 13). The text gives counts and about twenty named genes only.
   - Data S2: gene lists for each subpopulation versus the rest (step 14).
   - Data S3 and S4: enrichment terms (step 15). The supplement's two caption lists contradict each other on which file holds Biological Process terms and which holds "Reactome pathways"; without the files this cannot be settled.
   - Data S5: the 477 ANOVA-selected genes used for the co-expression networks, and gene lists from the metacell data (steps 18–21).
   A marker therefore cannot check an agent's gene lists beyond the genes named in the text and figures.
2. **The original 2020 supplementary PDF was not supplied**, only the corrected one issued with the 2023 correction. The pre-correction Fig. S1, Fig. S2, Table S2 and Table S4 could not be compared with the corrected versions line by line; the differences recorded below are those visible from the 2020 main text and the correction notice.
3. **The per-series notes for the deposit were not supplied.** `data_readme.md` links to `data/GSE243292/background.md`, which is not in the workspace. The file names of the three `.h5ad` objects, their obs column names, the spelling of the label values, and whether donor identifiers in the deposit follow the corrected sample numbering are therefore unverified. `background.md` and `ground_truth.md` describe the deposit only to the level of the one-row summary in `data_readme.md`.
4. **No code.** The paper links no repository and has no code-availability statement (`code/SOURCES.md`). All parameters come from the text.
5. No Supplementary Note or Supplementary Methods is cited; the computational methods are in the main text.

## Equations and garbled passages

Nothing remained unconverted after patching, but three formulae and one paragraph in `paper.md` were garbled by the conversion and were patched by hand from the PDF page images. Each patch is marked in `paper.md`. A reviewer should check them against the PDF.

- §Batch effect analysis (journal p. 479): the KL divergence formula, typeset inline with sub- and superscripts, came out scrambled. Rewritten as KL = Σ_b p_b log(p_b / q_b).
- §Cell-specific network (CSN) and MetaCell analysis (p. 481): assumptions (A1)–(A3) were extracted as picture text with misplaced symbols. Rewritten.
- §Cell-specific network (CSN) and MetaCell analysis (p. 482): Equation 1, the test statistic Q(X, Y; α), was extracted as picture text and unreadable. Rewritten from the page image.
- §Trajectory analysis (pp. 481–482): the Monocle 3 paragraph was split across the column break, with its second half placed before Equation 1 and the "Neuropathologic validation" heading placed before "Trajectory analysis". Rejoined and reordered.

Figure panels are images and carry numbers that the text does not (Fig. 3b gene names, Fig. S3a marker list, Fig. S6 terms). Those used in `ground_truth.md` were read from the page images and are marked as such.

## Paper versus correction

The 2023 correction says the sample labels 3 and 4, 9 and 13, and 11 and 14 were transposed in Fig. S1, Fig. S2, Table S2 and Table S4, and that no result or conclusion changes. The corrected supplement is followed throughout. Differences found:

- 2020 text, §Quality control: smallest sample before QC is "5526 (Sample 11)". Corrected Table S2: 5,526 is Sample 14 (Sample 11 has 5,658).
- 2020 text, §Quality control: smallest sample after QC is "2838 (Sample 11)" and the median is "10,492 (Sample 4)". Corrected Table S2: 2,838 is Sample 14 and 10,492 is Sample 3.
- Table S3 (not listed in the correction) is consistent with the corrected Table S2 and the corrected Table S4: its per-sample totals plus the "None" row equal the corrected post-QC counts, and its microglia row equals the corrected Table S4 column sums. So the uncorrected Table S3 already carried the right labels.
- Check that the correction changes no result: pooling the corrected Table S4 by the genotypes and AT scores of Table S1 reproduces every published percentage and odds ratio in the Results (7.8 %, 77.5 %, 25.7 %, 61.2 %, 45.5 %, 15.0 %; OR 40.53, 0.101, 0.528, 0.509). The published statistics therefore match the corrected labels.
- Not verified: whether donor identifiers in the GSE243292 objects follow the corrected numbering. `background.md` section 6 and the rubric notes tell the reader to match donors by AT score and genotype.

## Background reviewer

The reviewer read only `background.md` and `boundary.md`. Its edits stand as given; no removed text was restored.

Changes it made:

| Section | Original text | Replacement | Reason |
|---|---|---|---|
| 4. Sample preparation and sequencing | "The profiles are shallow: of the order of a thousand transcripts and under a thousand detected genes per nucleus at the median." | "The profiles are shallow: sequencing depth per nucleus is low." | Per-nucleus medians read as the authors' post-filtering summary statistics; the fact that the data are shallow is kept |
| 5. Data (dataset table) | "Published single-nucleus data from multiple-sclerosis white matter (Jäkel et al. 2019), used by the authors as an outside comparison" | "Published single-nucleus data from multiple-sclerosis white matter (Jäkel et al. 2019), referred to in the paper" | Stated that an external-dataset comparison step was performed |

Gaps and judgement calls it listed (none changed by it):

- Section 5 keeps "122,606 nuclei × 26,423 genes" and says the object holds only the nuclei and genes the authors kept; together these disclose the authors' post-filtering counts. Inherent to the deposit. The rubric should not award marks for matching those counts.
- Section 5 lists a microglia-only and an astrocyte-only object with subtype labels, which discloses that the authors subset and sub-labelled these two cell types. Left as deposit description; the file forbids using the labels.
- Section 1 deliverables 4 and 5 and the section 5 mention of the Gene Ontology and GWAS resources point to method classes without naming tools or settings. Left as biological phrasing.
- After the Jäkel et al. rewording the file no longer says why the multiple-sclerosis dataset matters, and no deliverable mentions it. The data are not in the hand-over.
- Section 4: kit and chemistry version, nuclei loaded per lane, read length and target depth are unknown, so an expected multiplet rate cannot be inferred.
- Section 5: metadata column names and the reference genome build and annotation are not recorded; the agent must inspect the objects.
- Section 6: whether donor identifiers in the deposit follow the corrected sample numbering is unverified; the file tells the agent to cross-check.
- Section 8: "Give compositions per donor as well as per group" was left; it nudges towards donor-level thinking without stating a test.

Action on the gaps (finishing pass):

- No gap stops the agent attempting a deliverable in section 1: every deliverable rests on GSE243292, which section 5 describes, or on the two public resources section 5 names. Nothing was filled from `paper.md`.
- The Jäkel et al. dataset supports only branch rows T14, P24 and R25, which the rubric notes already list as not attemptable from GSE243292. No text added.
- Deposit dimensions: a rubric note now says no row awards marks for matching 122,606 × 26,423.
- The unknown chemistry, loading, column names and annotation release are absent from the paper and from the collection's notes; they stay stated as unknown.

Possible retrofitted prior knowledge it flagged, and what `paper.md` shows:

| Flagged item | First citation in `paper.md` | Decision |
|---|---|---|
| Section 7: plaque-associated reactive microglial states in mouse, named disease-associated microglia (Keren-Shaul 2017), microglial neurodegenerative phenotype (Krasemann 2017) and activated response microglia (Sala Frigerio 2019), and "mice lacking *Trem2* show a limited microglial response to plaques" | The named states, and Krasemann et al. (ref. 46), first appear in Results §Reduced ARM response and in the Discussion, where they are compared with the population the paper found. The Introduction cites Keren-Shaul only for phagocytosis and lipid metabolism in *Trem2*-deficient microglia (kept in section 2). The "limited response to plaques" sentence has no Introduction source | Removed |
| Section 7: "TREM2 has been reported to act as a receptor for beta-amyloid (Zhao et al. 2018)" | Introduction, ref. 23, cited once, for "*APOE* and *TREM2* have been shown to influence microglial phenotype and activation states in mice [21, 23]" | Citation kept; sentence reworded to the Introduction's own claim, because the receptor statement is the reference's title and not in the paper's text |
| Section 7: "*Apoe* deletion reduces microglial reactivity to amyloid (Ulrich 2018; Sala Frigerio 2019)" and section 2: "Deleting *Apoe* in mice blocks the main microglial response to beta-amyloid" | Introduction, refs 21 and 22 | Kept |
| Section 7: "*TREM2* risk variants have been linked to changes in immune activation and in the microenvironment around plaques (Prokop et al. 2019)" | Results §Reduced ARM response (ref. 47), after the sequencing result it parallels; again in the Discussion. Not in the Introduction | Removed |
| Section 1, hypothesis 2: direction "weaken the microglial reaction" attributed to mouse models | Introduction ("deletion of *Apoe* in mice blocks the main response of microglia to beta-amyloid") | Kept |

Section 7's third "Other prior knowledge" bullet now reads: "In mice, *Apoe* and *Trem2* have been shown to influence microglial phenotype and activation states (Ulrich et al. 2018; Zhao et al. 2018), and deleting *Apoe* blocks the main microglial response to beta-amyloid (Ulrich et al. 2018; Sala Frigerio et al. 2019)." The Prokop et al. bullet is gone.

## Ground-truth reviewer

The reviewer read `ground_truth.md`, `paper.md`, `supplement.md` and page images of the corrected supplement PDF (there is no code). It edited `ground_truth.md` only.

Additions and corrections, each checked in the finishing pass against the source cited:

| Where | Change | Source | Check |
|---|---|---|---|
| A, step 20 | Line rewritten as steps: ANOVA selection of 477 genes on metacell FPKM, restrict and vectorise networks, pairwise change-point test | paper §CSN heatmaps and Sankey plots; §CSN and MetaCell analysis | Confirmed |
| A, tag note | With no code every step is paper-only; the tag on step 25 marks that it has no Methods text | — | Consistent with `code/SOURCES.md` |
| B, step 1 | Library and sequencer: 10x Chromium, Illumina HiSeq 2500 | paper §Single-nucleus RNA sequencing | Confirmed |
| B, step 2 | Source added for "33,538 (29,435) genes" | paper §Quality control | Confirmed |
| B, step 3 | Source added for the doublet rationale | paper §Quality control | Confirmed |
| B, step 5 | Maximum assignment probability as a plotted output; resolutions 0.2, 0.4, 0.6, 0.8 shown in Fig. S2a | paper §Clustering; Fig. S2 legend | Confirmed |
| B, step 13 | Direction-of-reporting line: *CX3CR1* "1.8 log2-fold change over ARM" read as ARM versus homeostatic in reverse | Results §Reduced ARM response | Quotation confirmed; the reading is an inference and is marked as one |
| B, step 14 | Comparisons stated explicitly; Figure line records that the Results cite Data S1–S2 and Fig. S6 | paper §Differential expression analysis; Results | Confirmed |
| B, step 15 | Which contrasts Fig. S6a and S6c draw | Fig. S6 legend and page image | Confirmed on the page image (supplement PDF p. 10) |
| B, step 16 | Results pointer "DEGs generated for each subcluster (Fig. S6)"; which design drove marker choice UNSPECIFIED | Results §Reduced ARM response | Confirmed |
| B, step 20 | ANOVA unit (metacells, implied); Data S5 caption; vectorisation | supplement Data S5 caption; paper §CSN sections | Confirmed; the unit stays marked as implied |
| B, step 25 | Sets compared and diagram layout | Fig. S10 legend and page image | Confirmed on the page image (p. 15) |
| C, R7 | Neurons in non-tangle samples 48.7 % → 48.8 % | Table S3 | Recomputed: 29,771 / 61,054 = 48.76 % |
| C, R12 | Genes labelled on the one-versus-rest volcano plots | Fig. S6b page image | Re-read at higher resolution; all listed labels are on the plots |
| C, R13 | *CX3CR1* contrast note | as step 13 | As step 13 |
| C, R18 | "nuclear transcription"; one-versus-rest ontology results, including the two "no statistically significant results" panels | Results; Fig. S6c page image | Confirmed |
| C, R20 | 408/666 = 61.26 %, so the paper's 61.2 % is truncated | corrected Table S4 | Recomputed |
| C, R22 | 7,066 genes, 477 ANOVA genes, about 50 cells per metacell | paper §CSN and MetaCell analysis; Results | Confirmed |
| C, R26 | Remaining Venn overlaps | Fig. S10 page image | Confirmed |
| D | Traceability pointer check for supplement-sourced values on trunk steps 5, 7, 8, 9, 11, 17; *CX3CR1* attribution; alternative reading for steps 18–21; page images re-read | Results sentences and legends | Pointers confirmed for Fig. S2, Fig. S3, Table S3, Fig. S4, Fig. S5, Table S4 |

Changes reverted or corrected: none. Every addition is supported by its source.

Structure of the final `ground_truth.md`: sections A to D in order; steps 1–25 each have a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines, and step 0 has the template's input block; no parameter holds a tool default (the three "default" statements quote the paper without a number).

Items the reviewer could not resolve:

1. Data S1–S5 are not in the upload folder. Gene lists (steps 13, 14), enrichment terms (step 15), the 477 ANOVA genes and the metacell gene lists (step 20) cannot be checked beyond genes named in text and figures. The Data S3/S4 caption conflict stays open.
2. No code anywhere. DESC version and hyperparameters, t-SNE settings, all seeds, the expression layer and fold-change formula for the Wilcoxon test, normalisation of the microglia subset, Monocle 3 version and arguments, the network window multiplier and edge threshold, permutation count and α, and the PisCES cluster number remain UNSPECIFIED.
3. Deposit details: obs column names, file names and donor numbering are unverified.
4. Classification of steps 18–21. Classed as a branch (validation, feeds nothing); the skill's literal definition (main-figure panel that a section-C conclusion rests on) would make steps 18, 19 and 21 trunk. Left as a branch and recorded under Traceability. The rubric notes now say which rows this affects (T13, P22, R23).
5. Which differential-expression design supplied the marker list in step 16.
6. Gene labels added to R12 are not confirmed against Data S2 (the finishing pass re-read them from the page image only).
7. Fig. S10: which published mouse list is behind each circle, the thresholds and the orthologue mapping.
8. The original 2020 supplement was not supplied.

Verdict: sufficient to reproduce, at the level the sources allow. Every step, stated parameter and published number in the paper and corrected supplement is recorded, and a marker can score nucleus counts, cell-type and subpopulation tables, proportions, Fisher tests, numbers of differentially expressed genes, named genes and Table S5 P values. Exact numerical reproduction of the clustering and of full gene lists is not possible from any available source (no code, no seeds, Data S1–S5 absent).

Rubric changes made to follow the final ground truth (ids unchanged; one new row):

- R5: 48.7 % → 48.8 %, with the astrocyte and microglia figures, marked as computed.
- R15: counts behind the percentages added; 61.2 % noted as truncated.
- R21: one-versus-rest enrichment terms added.
- P22: ANOVA unit and vectorisation added.
- R26: remaining overlaps added.
- R27 (new, branch): one-versus-rest differential expression, from ground-truth R12, which had no row.
- Notes: branch list and attemptable list updated for R27; note on steps 18–21; note that deposit dimensions earn no marks; note on rows limited by the missing Data S1–S5.

Final rubric: 75 rows (14 T, 24 P, 27 R, 10 C).

## Leak check

`check_leaks.py` on the final `background.md` flags two lines. Both are kept.

| Line | Flag | Decision |
|---|---|---|
| L37 "Genome-wide association studies have identified more than 30 AD risk loci ..." | threshold: "more than 3" | Kept. A count of risk loci from the Introduction (prior knowledge), not an analysis threshold |
| L76 "Nuclei isolation: ... The myelin layer was removed ..." | method/result phrase: "was removed" | Kept. Wet-lab step of the nuclei preparation |

The same two lines were flagged before and after the finishing-pass edits; nothing else was flagged, so nothing was reworded on the script's account.

## UNSPECIFIED parameters

79 lines of the final `ground_truth.md` carry UNSPECIFIED: 76 in the 26 blocks of section B, 2 in section A (steps 2 and 25) and 1 in section D (which repeats step 10). No value was filled from a tool default.

- Step 0 (input), 1 line: obs column names, file names and donor numbering of the deposit.
- Step 1 (alignment) `[upstream]`, 4: gene annotation release; 10x chemistry version; cell-calling settings; depth and read lengths.
- Step 2 (merge) `[upstream]`, 2: tool; merge method.
- Step 3 (QC) `[upstream]`, 2: mitochondrial gene set; order of nucleus and gene filters. The tool is inferred (SCANPY).
- Step 4 (normalisation), 2: highly-variable-gene flavour and batch key; clipping in scaling.
- Step 5 (all-nuclei clustering), 5: DESC version; neighbours, tolerance, batch size, pre-training epochs, activation; t-SNE settings; which resolution Fig. 1b shows; seed.
- Step 6 (batch mixing, branch), 4: software; distance metric in the embedding; logarithm base; seed.
- Step 7 (annotation), 1: rule for assigning a cluster to a cell type.
- Step 8 (consensus) `[upstream]`, 1: software.
- Step 9 (composition), 2: tool; pooled or per-sample averaging.
- Step 10 (microglia clustering), 5: DESC version; normalisation and scaling of the subset; batch-handling details; t-SNE settings; seed.
- Step 11 (contaminants), 2: software; quantitative criterion for "enriched".
- Step 12 (external joint clustering, branch), 4: DESC version; resolution step; normalisation; seed.
- Step 13 (differential expression), 3: expression layer tested; fold-change calculation; expression filters.
- Step 14 (one versus rest, branch), 1: as step 13.
- Step 15 (enrichment, branch), 3: PANTHER version and date; complete or slim annotation; GO release.
- Step 16 (naming and markers), 2: which design's gene list drove the marker choice; criteria for picking among significant genes.
- Step 17 (proportions), 3: software; sidedness; confidence-interval method. The two E3/E3 cases in Fig. 2e and the unit of the test are reconstructed, not stated.
- Step 18 (metacells, branch), 4: version; rule for splitting mixed metacells; FPKM derivation; seed. "Default" parameter values are not given.
- Step 19 (networks, branch), 3: software; window multiplier; edge significance level.
- Step 20 (network test, branch), 6: software; ANOVA P threshold and correction; method behind the metacell gene lists of Data S5; α; number of permutations; seed.
- Step 21 (gene modules, branch), 3: version; number of clusters and smoothing parameter; seed.
- Step 22 (trajectory), 5: Monocle 3 version; `learn_graph` arguments; root-node choice; genes, normalisation and donor alignment; seed. "Default" values for `reduce_dimension` and `cluster_cells` are not given.
- Step 23 (second trajectory, branch), 3: number of principal components; layout settings; seed.
- Step 24 (risk-gene heat map), 3: tool; GWAS Catalog query, date and the six Kunkle genes; expression layer.
- Step 25 (mouse overlap, branch), 2: tool; source lists, thresholds and orthologue mapping.

## Paper-versus-code discrepancies

There is no code, so there are no paper-versus-code discrepancies. Inconsistencies inside the paper and supplement, with what the figures and tables appear to follow:

1. Sample labels, 2020 text versus corrected supplement (see "Paper versus correction"). Tables and published statistics follow the corrected labels.
2. All-nuclei labelling: Results say seven clusters "emerged at the optimum DESC resolution"; Methods say 8 to 16 clusters over 15 resolutions and a consensus rule across all of them. Table S3 and Fig. 1b (n = 122,606) follow the Methods.
3. Depth: Methods give medians of 845 genes and 1,211 UMIs for the 146,437 unfiltered nuclei; Results give 850 genes and 1,445 transcripts for the 131,239 filtered nuclei. Different sets, so not necessarily a conflict; both recorded.
4. Enrichment data files: Methods say Biological Process only; the supplement's caption lists call one of Data S3/S4 "Reactome pathways" and disagree on which. Fig. S6 shows Biological Process terms.
5. Metacell size: text says about 50 cells per metacell; 126 microglial metacells from 2,773 nuclei is about 22. Possibly the figure of 50 covers all cell types.
6. *CX3CR1* fold change is quoted "over ARM" (1.8 log2), a contrast neither differential-expression design describes (designs are versus homeostatic, and one versus rest).
7. Fig. 2e legend says "matched for pathology (n = 2 for E3/E3 ...)" without naming the cases; four *TREM2* wild-type E3/E3 cases exist. Only samples 3 and 8 reproduce the published 61.2 %.
8. *TREM2* comparison: R47H cases of both AT groups (one A+T−, three A+T+) are pooled and compared with wild-type A+T+ cases only (Results and Fig. 2 legend agree; noted because the two sides are not matched on pathology).
9. Fig. S10 legend pairs the mouse signature names with the citations the other way round from those publications' own usage.
10. Trajectory citations: Monocle 3 is cited with the 2014 Monocle paper among others; version not given.
11. Wet-lab text cites "Table S5" for antibodies; the antibody list is Table S6 (no effect on the analysis).
12. One gene is printed as "*PAG*" in the Results (probably *PAG1*); recorded as printed.
13. The paper's data statement does not mention GEO. GSE243292 is linked to the paper by the collection's index, and the deposit also contains an astrocyte subset with subtype labels that this paper does not describe.
