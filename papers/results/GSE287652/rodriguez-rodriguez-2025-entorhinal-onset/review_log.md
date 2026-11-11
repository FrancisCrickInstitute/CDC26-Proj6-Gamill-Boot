# Review log: rodriguez-rodriguez-2025-entorhinal-onset

Authoring pass (skill steps 2 to 6), then two independent reviewers run as separate agents, then a final pass that checked the ground-truth reviewer's changes against their sources, acted on the background reviewer's flags, brought the rubric into line and ran the leak check.

## Missing supplements and code

Listed first because they are the largest cause of UNSPECIFIED entries.

- **No code.** The preprint links no repository and has no code-availability statement. The only archive link (figshare 10.25452/figshare.plus.28255757) holds raw slide-scanner images. Nothing was cloned; see `code/SOURCES.md`. The ground truth is derived from the text, the figure panels and the two supplementary workbooks.
- **Supplementary Table 1** (donor information: age, sex, post-mortem interval and so on) is cited in Results and Methods and was not supplied. The GEO deposit carries no donor covariates either, so the background file can give ages only approximately, read from Fig. 1a.
- **Supplementary Data 3** (differential expression for the sorted neuronal fractions) is cited for ground-truth steps 19 and 21 and was not supplied. The DEG counts and gene statistics for those steps come from the text alone, and the sign convention of the fraction contrast cannot be checked.
- **Extended Data Figs. 1 to 6**: only the legends are in the PDF. The images were not supplied, so nothing could be read from panels ED Fig. 2 to 5 (pathway bars for glia, subcluster abundance, the excitatory integration check, the RORB comparison, the fraction enrichment tests).
- No Supplementary Note or Supplementary Methods is cited. The Methods section in the PDF is the whole of the computational methods, and it is short: eight sentences for the snRNA-seq analysis.
- Supplied and read: `media-1.xlsx` (Supplementary Data 1) and `media-2.xlsx` (Supplementary Data 2).
- The GEO deposit was not opened in this pass. Its description comes from `/home/claude/cdc/data_readme.md`. Two things about it could not be confirmed and matter to the benchmark: which of the ten donors are among the 27,706 deposited nuclei, and whether the excitatory-neuron subset object contains nuclei from the external Leng et al. dataset.

## Equations not converted

None. The paper has no display equations, and `paper.md` shows no image-only formulae.

Conversion notes on `paper.md`: the Methods and figure legends converted cleanly. Text inside figure panels converted as noise, so panel contents (cluster numbering, DEG counts, Venn numbers, nucleus counts in Fig. 4b) were read from page images of PDF pages 3, 4, 6, 7 and 9. `paper.md` was not patched.

## Background reviewer

Changes made by the reviewer, as reported. They stand as given; no removed text was restored.

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 3 | "The question is defined on verified absence against verified presence of both pathologies." | removed (the histology table and the section 6 note on C5 and ADN1 stay; which donors enter the comparison is the analyst's decision) | 4 |
| 5 | "Data the paper uses that are not supplied:" | "Related data that are not supplied:" | 3 |
| 5 | "- GSE94896: a published mouse microarray dataset of Reelin-pathway knock-outs (Dillon et al. 2017). Not supplied." | removed (reveals that the authors compared their results with a Reelin-pathway perturbation, which is a step and points at the finding) | 3, 5 |
| 6 | "Donor sex and age cannot be modelled from the deposit alone, because they are not in the files." | "Donor sex and age are not in the files." | 4 |
| 7 | "Mathys et al. 2019 give cell-type proportions for human cortex that a new dataset can be compared with." | "Mathys et al. 2019 report cell-type proportions for human cortex." | 3 |

Items the reviewer flagged as possible retrofitted prior knowledge (flagged, not removed by the reviewer):

- Section 1 (third starting point) and section 7 "Reelin pathway": "Reelin ... can inhibit tau kinases through its receptors APOER2 (*LRP8*) and VLDLR, and it is highly expressed in ECII neurons." This has the "X regulates Y, and Y marks the state of interest" shape with named genes. It is presented as an introduction hypothesis and phrased as a possibility, so it was left, but if the paper's headline is a Reelin-pathway change in ECII neurons, the naming of *LRP8* and *VLDLR* hands over the genes to look at. Check against the paper that the receptors are named in the Introduction and not first in Results.
- Section 7 "Inhibitory neurons": the MGE/CGE split with *LHX6*, *SP9*, *SP8*, *NR2F2*, and the sentence "*RELN* is also expressed by several interneuron populations". Specific enough to have been retrieved to interpret an interneuron finding.
- Section 7 "Earlier single-nucleus studies": loss of *SST* and *RELN*-*LAMP5* interneurons (Mathys et al. 2023) and decrease in *NDNF*-*PROX1* interneurons (Gazestani et al. 2023). Could be Discussion citations matched to a result.
- Section 7 "Excitatory neurons of the EC": *RELN*, *CALB1*, *BMPR1B* as layer II markers. Plausibly introductory, but check where they are first cited.
- Section 7 "Glial responses to amyloid": the oligodendrocyte myelination module near plaques (Chen et al. 2020) and the Sun et al. 2023 microglial states. Check they motivate the analysis rather than explain a result.
- Section 5: the Leng et al. 2021 dataset (GSE147528) is still listed as related data not supplied. It is also prior work in section 7, so it was kept, but listing it in section 5 hints that the authors used it.

What the final pass did about each flagged item, by where `paper.md` first cites it:

| Flagged item | First cited in paper.md | Decision |
|---|---|---|
| Reelin inhibits tau kinases through APOER2 and VLDLR; high in ECII neurons (sections 1 and 7) | Introduction, with the RELN-COLBOS case | Kept. The gene symbol gloss "*LRP8*" was removed from both places: the Introduction names the receptor only as APOER2, and *LRP8* first appears in Results as a downregulated gene |
| Interneuron classes by developmental origin, with *LHX6*, *SP9*, *SP8*, *NR2F2* (section 7) | Results, "Transcriptional changes in EC neurons", to interpret the genes enriched in each sorted fraction | Removed. The paragraph now only lists the interneuron types (*SST*, *PVALB*, *VIP*, *NDNF*, *LAMP5*) without the developmental split, the transcription factors or their four citations |
| "*RELN* is also expressed by several interneuron populations" (section 7) | Results, in the sentence that introduces *RELN* as a layer II marker before the excitatory subpopulations are named; the Introduction already states that Reelin is enriched in ECII neurons | Kept |
| Loss of *SST* and *RELN*-*LAMP5* interneurons (Mathys et al. 2023); decrease in *NDNF*-*PROX1* interneurons (Gazestani et al. 2023) (section 7) | Results, "Parvalbumin and Vip interneurons dysfunction", beside the interneuron abundance finding. Mathys et al. 2023 is in the Introduction only as one of a group of earlier studies | Removed (the bullet). Mathys et al. 2023 stays in the list of earlier studies |
| *RELN* as a layer II marker (section 7) | Introduction ("highly enriched in ECII neurons"); the species references are in Results before the finding | Kept |
| *CALB1* and *BMPR1B* as layer II or II/III markers (section 7) | Results, after "Exc_s4 was also enriched in", to interpret that subpopulation | Removed (both sentences, with the Ohara et al. citations). The sentence on the Franjic et al. 2022 taxonomy as a reference stays |
| Chen et al. 2020 plaque-induced genes and oligodendrocyte module (section 7) | Results, in the sentences that motivate the comparison before it is made | Kept, under the boundary rule for a Results sentence that motivates a step before the step is taken |
| Sun et al. 2023 microglial states with gene signatures (section 7) | Results, to interpret the microglial subpopulation already found. Sun et al. 2023 is in the Introduction only as one of a group of earlier studies | Removed (the bullet). Sun et al. 2023 stays in the list of earlier studies |
| Leng et al. 2021 dataset listed in section 5 as related data not supplied | Introduction (earlier EC studies at very early Braak stages) | Kept |

Gaps and borderline items the reviewer left in place, as reported:

- Section 5 names the deposit format as "Seurat". This is an analysis package name, kept because it is the format of the files the agent holds (section 5 exception).
- Section 5 states "27,706 nuclei by 36,601 genes" and that there are six subset objects "split by the authors into cell classes". Kept under the section 5 exception as properties of the deposit; note that the first is in effect the authors' post-filtering nucleus count and the second reveals how many cell classes they analysed separately.
- Section 5 "Check the sample column to see which of the ten donors are present" hints that not all ten donors are in the deposit. Kept as a deposit property; together with the section 3 histology table it lets the agent infer a donor exclusion.
- With the section 3 sentence removed, nothing tells the agent whether the intended comparison is by Braak label or by histologically verified pathology. The remaining sentence "The design was built for one comparison: EC without AD-type pathology against EC with early amyloid and tau pathology" still states the intended contrast. If the marker expects a specific handling of C5 and ADN1, the author of the file must decide whether that is scope (background) or a decision (ground truth).
- Section 8 "significance value corrected for the number of genes tested" and "abundance per donor, not pooled across donors" are generic reporting conventions and were kept; they lean slightly toward a correction and a unit of analysis.
- The sequencing instrument, read length, depth and nuclei loaded per channel are stated as unknown in section 4; the agent cannot infer an expected doublet rate from loading.
- Donor age, sex and post-mortem interval are unavailable (Supplementary Table 1 not supplied).

What the final pass did about the gaps: nothing was added to `background.md`. Every deliverable in section 1 rests on GSE287652 alone, which section 5 describes, so no gap stops the agent attempting a deliverable. The missing sequencing details and donor covariates are not in `paper.md` and cannot be filled. The open point on C5 and ADN1 is listed under "Decisions a user may want to make" at the end of this log.

## Ground-truth reviewer

Verdict, as reported:

Insufficient: the paper gives eight sentences of snRNA-seq methods and no code, so integration, clustering, subclustering, the DESeq2 design and the scCODA settings are all UNSPECIFIED; a second analyst can repeat the workflow at decision level but cannot reproduce cluster numbering or DEG counts. Three further gaps sit outside the file: the deposit was never opened (which samples make up the 27,706 nuclei is unknown), Supplementary Data 3 (FANS-seq) is missing, and steps 16 to 23 need data that are not in GSE287652. The file is complete as a record of what the sources state, and a marker can score tool choice, the stated parameters and the results in section C against it.

Checks the reviewer reported as passed without change:

- Coverage: all computational steps in Methods, Results and legends are in section A (24 steps, 0 to 23), each with a block in B. No wet-lab step was added.
- Structure: every block 1 to 23 has Tool, Figure, Path, Parameters and Seed lines.
- Sources: 30+ values confirmed. Against the paper text: Cell Ranger v5.0.0, hg38, Seurat v4.0.3, 2.5 % mitochondrial, 200 / 7,500 genes, top 1 % UMI, STAR 2.7.1a, 50 bp paired-end, scCODA rule and FDR 0.05, Leng et al. 3 + 4 donors. Against `media-1.xlsx`: all six cell-type DEG counts and up/down splits, all subcluster DEG counts, the 68 shared VIP/PV genes, 260 positive Micro_s1 markers, marker-table thresholds, and the quoted gene statistics (RELN, SNX31, FBN2, SPRY4-AS1, FGF1, AQP4, ENC1, BIN1, CBLN4, NPTX2, GPC5, CALB1, BMPR1B). Against `media-2.xlsx`: every pathway P value in R6, R16, R20. Against PDF page images: Fig. 4a (1,084 / 240), Fig. 4b (8,814 + 4,110 = 12,924), Fig. 2b (eight samples, asterisk on Micro_s1).
- Defaults: no parameter was recorded with a tool default as its value.
- Input state: steps 1 to 3 are already `[upstream]` with evidence (27,706 nuclei in the deposit equals the post-filter count); no Discrepancy line needed removing.
- Trunk and branch: every supplement-sourced trunk value (steps 9, 10, 11, 13, 14, 16) is reached by a "(Supplementary Data 1/2)" call-out in the Results sentence for that step's own trunk panel. No parameter had to be moved.

Additions and corrections made by the reviewer, as reported:

| Section | Item | Source |
|---|---|---|
| B step 8 | Descriptive proportions shown two ways; eight samples in the panels | Fig. 1e, 1f legends and keys |
| B step 9 | "cluster" in the aggregation for whole-cell-type contrasts = UNSPECIFIED | paper §Methods |
| B step 9 | Contrast direction ADN over control; samples C1 to C4 v ADN2 to ADN5 | paper Results; Fig. 3a, 4a keys |
| B step 9 | Discrepancy line: RELN "P" is the adjusted P; BIN1 0.5 v 0.55; FBN2 1.3 v 1.36 | Results v `InhN_DGE`, `Oligo_DGE` |
| B step 10 | Table row names behind the text's short pathway names; z-score column noted | `media-2.xlsx` |
| B step 10 | Discrepancy line: heat stress 7.1e-4 v 7.9e-4; nNOS 0.03 v 0.028 | Results v `media-2.xlsx` |
| B step 11 | Marker function = UNSPECIFIED; table shape matches FindAllMarkers defaults, two sheets show a changed threshold (recorded as observation, not as a parameter) | `media-1.xlsx` marker sheets |
| B step 11 | Microglia dot-plot marker panel; RBFOX1 violin display | Fig. 2a panel; ED Fig. 5b legend |
| B step 11 | Discrepancy line: Astro_s2 markers in text v `Astro_markers` (NRXN1, GPC5 mark cluster 0) | Results v `media-1.xlsx` |
| B step 14 | Gene-set sizes from the Venn panels; gene universe = UNSPECIFIED | Fig. 2c to 2e |
| B step 14 | Discrepancy line: MG3 attributed to ref 14, Sun et al. (legend) and ref 20 | Results, Fig. 2d legend, Discussion |
| B step 15 | ED Fig. 2e legend covers only the oligodendrocyte / OLIG Venn; the microglia / PIG test is text-only | ED Fig. 2e legend |
| B step 16 | Stated reason for integrating; RBFOX1 and LAMP5 violin display | Results; ED Fig. 5d legend |
| B step 16 | Discrepancy line: NPTX2 in Exc_s9 not significant after adjustment | Results v `ExcN_markers` |
| B step 17 | scCODA settings sourced; joint modelling of Leng et al. samples = UNSPECIFIED | paper §Methods, Results |
| B step 18 | RPKM gene length = UNSPECIFIED; library kit, sequencer and read layout | paper §Methods "RNA-sequencing" |
| B step 20 | Cut-off for "pvalue significant" genes and correction across 15 subclusters = UNSPECIFIED | ED Fig. 5e legend |
| B step 21 | Contrast direction; gene pre-filter = UNSPECIFIED | paper Results |
| B step 22 | Direction tested; Venn uses the 32 RBFOX1+ DEGs | Results; Fig. 5h legend |
| C R7 | Noted that 0.55 is the table value and the text rounds to 0.5 | `Oligo_DGE` |
| C R29 | 8 up, 2 down made explicit | Results |
| C R33 (new) | RBFOX1 higher in Inh_s1, s3, s8, s5, s6; table agrees | Results, ED Fig. 5b; `InhN_markers` |
| C R34 (new) | Exc_s0 and Exc_s9 LAMP5-enriched, in the RBFOX1- fraction | Results, ED Fig. 5d-e; `ExcN_markers` |
| C R35 (new) | Astro_s3 reactive markers with values | Results, Fig. 2f; `Astro_markers` |
| C R36 (new) | FGF1 top downregulated gene in the RBFOX1+ fraction | Results, Fig. 5c |
| D | Sheet count corrected from 35 to 36 | `media-1.xlsx` |
| D Traceability | Recorded that no trunk parameter needed moving, the step 17 Methods pointer, and the panel numbers re-read in review | this review |
| D Could not resolve | Deposit files are not in the workspace; pointer to the new Discrepancy lines | workspace listing |

Check of these changes in the final pass. Each was compared with the source it cites: the paper text and legends in `paper.md`, the two workbooks (`media-1.xlsx`, `media-2.xlsx`, re-read by script) and the image of PDF page 4 for Fig. 2a to 2e. All were confirmed except two, which were corrected. None was reverted.

- Step 14, gene-set sizes. The reviewer wrote that Fig. 2c gives "10 shared with DAM only, 17 with ARM only, 7 with both". The panel shows 3 shared with DAM only, 10 with ARM only and 7 with both, so 10 and 17 are the totals shared with each list. Corrected, and the list sizes read from the panel were added (DAM 567, ARM 248, 174 common to both). The wording of R12 in section C was made unambiguous in the same way.
- Step 11, RBFOX1 display. The reviewer attributed "violin plots of RBFOX1 across inhibitory subclusters" to the Extended Data Fig. 5b legend. The legend describes violin plots of the genes that differ between the sorted fractions; the Results cite the panel for RBFOX1. Reworded.

Values confirmed by re-reading include: all six cell-type DEG counts and up/down splits and all 24 subcluster DEG counts; 260 positive Micro_s1 markers at adjusted P < 0.05; the marker-table floors (0.25, 0.20 for inhibitory neurons, 0.10 for oligodendrocytes) and the largest marker P of about 0.01; RELN, BIN1, FBN2 and SNX31 statistics; the Astro_s2, Astro_s3, NPTX2, LAMP5, CBLN4 and RBFOX1 marker rows; every pathway P value quoted (as 10 to the minus the table's -log P); 36 sheets in Supplementary Data 1; the Fig. 2d and 2e Venn counts (188 / 72 / 76 and 246 / 14 / 22).

Structure after the final pass: sections A to D are present in the template order; section A has 24 steps (0 to 23), each ending in a trunk or branch tag; every step from 1 to 23 has a block in B with Tool, Figure, Path, Input, Output, Parameters and Seed lines, and step 0 has the template's input block; no parameter holds a bare tool default. The one place a tool default is mentioned (step 11, marker function) records the value as UNSPECIFIED and the default only as what the table shape is consistent with.

Rubric changes that follow from the reviewer's four new result rows: new row R28 (ground-truth R33, RBFOX1 across interneuron subpopulations); ground-truth R34 added to rubric R22, R35 to R13 and R36 to R25, which already covered those findings; steps 20 and 22 added to the source of T8; the shared-gene counts added to R17. No existing row id changed. The rubric now has 57 rows: 10 tool, 12 parameter, 28 result, 7 conclusion.

Items the reviewer could not resolve, as reported:

- Which samples make up the 27,706 deposited nuclei (all ten, or the eight compared), and whether the excitatory subset object contains Leng et al. nuclei. The deposit is not in the workspace (`/mnt/user-data/uploads/cdc/data` holds only a readme); `/home/claude/cdc/data_readme.md` does not say.
- Supplementary Data 3 (FANS-seq differential expression): not supplied. The sign convention of the fraction contrast (step 19), the up/down split and cut-off of steps 19 and 21, and the fraction in which GPC5 is nominally down cannot be checked.
- Supplementary Table 1 (donor age, sex, post-mortem interval): not supplied, so the DESeq2 and scCODA covariates cannot even be bounded.
- Extended Data Figs. 1 to 6: legends only in the PDF. Nothing could be read from ED Fig. 2e, 3, 4b-c or 5b-e, so R9, R13, R24 and R28 rest on the text alone.
- All integration, clustering and subclustering parameters (steps 5, 6, 11, 16), DESeq2 design, pre-filter and shrinkage (steps 9, 13, 19, 21), scCODA model settings (steps 8, 12, 17), IPA input and background (step 10), which statistic was ranked in each Wilcoxon gene-set test and the source tables of the external gene sets (steps 14, 15, 20, 22), the method for step 23. Looked in: Methods, Results, all legends, both workbooks. No code exists.
- Accession for the Leng et al. data: not in the paper; GSE147528 comes from the collection's index.
- Whether Fig. 2f follows the text or the table for the Astro_s2 markers: the dot plot was not legible enough to settle it.

## Leak check

`check_leaks.py` on the final `background.md` flagged one line.

| Line | Flag | Decision |
|---|---|---|
| L75: "Seven R objects in Seurat format, saved as `.rds.gz`. ..." | tool: Seurat | Kept. It is the file format of the deposit the agent holds, a plain description of the deposited files, and not a statement of what the authors did downstream |

One line remains flagged and is accepted.

## UNSPECIFIED parameters

Recounted from the final `ground_truth.md`: 98 lines in section B carry UNSPECIFIED (the word occurs 109 times in the whole file). By step, with the number of lines. No value was filled from a tool default.

- Step 0 (input), 1: which samples make up the 27,706 nuclei (all ten, or the eight compared).
- Step 1 (Cell Ranger), 5: annotation release; whether intronic reads were counted; expected or forced cell number; cell-calling rule; seed.
- Step 2 (Scrublet), 6: version; expected doublet rate; score threshold; per sample or pooled; order relative to the QC filter; seed.
- Step 3 (QC filter), 2: whether the top 1 % UMI cut is per sample or pooled; any gene-level filter.
- Step 4 (comparison groups), 2: whether C5 and ADN1 nuclei still enter integration, clustering and the 27,706 total; whether any nuclei from the clogged first runs of ADN2 and ADN3 are used.
- Step 5 (integration), 5: variables regressed; integration unit; number of integration features; anchor method and dimensions; seed.
- Step 6 (global clustering), 6: number of principal components; neighbours; algorithm and resolution; UMAP settings; marker test and thresholds; seed.
- Step 7 (annotation), 2: cluster-to-type table; whether any clusters were dropped.
- Step 8 (scCODA, major types), 4: version; covariate formula; MCMC settings; seed.
- Step 9 (pseudobulk DESeq2), 7: version; aggregation function; what "cluster" means for the whole-cell-type contrast; design formula and covariates; gene pre-filter; fold-change shrinkage estimator; whether pericytes and endothelial cells were tested.
- Step 10 (pathways), 4: IPA version; input gene cut-off; reference set; multiple-testing correction.
- Step 11 (subclustering), 6: re-normalisation or re-integration after subsetting; principal components, neighbours and resolution for each cell type; marker test; marker function and its arguments; names for most subclusters; seed.
- Step 12 (scCODA, subclusters), 4: version; whether run within each cell type; MCMC settings; seed.
- Step 13 (subcluster DESeq2), 4: version; design, pre-filter and shrinkage as step 9; minimum nuclei or samples for a subcluster to be tested; whether subclusters without a table were tested.
- Step 14 (Micro_s1 v signatures), 6: software and orthogene version; which ranked statistic for which panel; source table and cut-off for each signature; orthologue mapping for the DAM and ARM sets; definition of "genes enriched in Micro_s1"; gene universe.
- Step 15 (PIG and OLIG sets), 2: which ranked statistic; gene universe.
- Step 16 (excitatory integration), 6: integration method; how the Leng et al. neurons were selected and processed; integration unit; clustering parameters; why 8,814 nuclei; seed. The accession of the Leng et al. data is not in the paper either (taken from the collection index).
- Step 17 (excitatory abundance), 5: method for the between-dataset RORB comparison; scCODA settings beyond the stated rule; whether the Leng et al. samples were modelled jointly; test for the Leng et al. decrease; seed.
- Step 18 (FANS-seq processing), 5: fastp and edgeR versions; fastp settings; STAR annotation and options; counting tool and feature type; gene length used for RPKM.
- Step 19 (fraction contrast), 3: DESeq2 version; pairing by donor; which samples. The direction of the contrast is also unsettled (see the discrepancies).
- Step 20 (subcluster markers in fractions), 3: marker cut-off; cut-off defining the "pvalue significant" genes; correction across the 15 subclusters.
- Step 21 (FANS-seq ADN v control), 5: DESeq2 version; covariates; significance cut-off; shrinkage; gene pre-filter.
- Step 22 (Reelin targets), 2: which ranked statistic; how the gene set was selected from the source paper.
- Step 23 (mouse microarray), 3: software; normalisation and probe choice; statistical test.

Not stated anywhere and affecting section 4 of the background: sequencing instrument, read lengths, depth and nuclei loaded per channel for the snRNA-seq libraries.

## Paper-versus-code discrepancies

There is no code, so there are no paper-versus-code discrepancies. The following are inconsistencies inside the paper, or between the text and the supplied tables and figures, with what the figures and tables appear to follow.

1. **Samples in the dataset.** The text says snRNA-seq was run on C1 to C5 and ADN1 to ADN5 and reports 27,706 nuclei in total. Fig. 1e and 1f and every subcluster abundance panel show eight samples (C1 to C4, AD2 to AD5). Fig. 4b gives 8,814 excitatory nuclei from this study, where 39 % of 27,706 would be about 10,800. Whether C5 and ADN1 are in the 27,706 is not resolved; the abundance and DE analyses follow the eight-sample set.
2. **RELN in inhibitory neurons.** The text gives "log2FC = -0.66, P = 3.5 x 10-2". In Supplementary Data 1 (`InhN_DGE`) the unadjusted P is 1.7e-3 and 0.035 is the adjusted P. The table is taken as correct. In the same tables BIN1 in oligodendrocytes is 0.55 (text 0.5) and FBN2 in inhibitory neurons is 1.36 (text 1.3); rounding only.
3. **Fold changes look shrunken.** In Supplementary Data 1 the `lfcSE` and `pvalue` columns are not consistent with a Wald test on the reported `log2FoldChange`. This is what DESeq2 output looks like after fold-change shrinkage. The Methods do not mention shrinkage. Recorded as observed, estimator UNSPECIFIED.
4. **Pathway tool.** The Methods name no pathway tool. Supplementary Data 2 is headed "Ingenuity Canonical Pathways".
5. **Pathway P values.** Oligodendrocyte heat-stress response: text 7.1e-4, Supplementary Data 2 7.9e-4. Excitatory nNOS signalling: text 0.03, table 0.028. The differences are small; the table values are noted in the ground truth.
6. **Astro_s2 markers.** The text describes Astro_s2 as having higher expression of SLC1A2, NRXN1 and GPC5. In the `Astro_markers` sheet NRXN1 and GPC5 are positive markers of cluster 0, not cluster 2; SLC1A2 is a positive marker of both. The ground truth keeps the text's description of Astro_s2 as homeostatic and its DEG result, which the table supports (320 DEGs, AQP4 top upregulated).
7. **NPTX2 in Exc_s9.** The text says NPTX2 is enriched in Exc_s0 and Exc_s9. In `ExcN_markers` the Exc_s9 enrichment (avg_log2FC 0.52) is not significant after adjustment; the Exc_s0 enrichment is.
8. **Figure call-outs.** AQP4 in Astro_s2 is cited as Fig. 2e but is shown in Fig. 2h. The Astro_s2 marker statement cites Fig. 2h but the markers are in Fig. 2f. OPC and oligodendrocyte abundance is cited as Extended Data Fig. 3a-b; the legend has panels a to d.
9. **MG3.** The human microglial state is called MG3 and attributed to reference 14 (Sun et al. 2023) in Results, labelled "M3-DAM, Sun et al. Cell 2023" in Fig. 2d, and attributed to reference 20 (Mathys et al. 2024) in the Discussion. The ground truth follows the figure label.
10. **Broken citations.** References 23 and 65 print as "INVALID CITATION". From the figure labels they are Chen et al., Cell 2020 and Telese et al., Neuron 2015.
11. **Sign of the fraction contrast.** Genes enriched in the RBFOX1-negative fraction are reported with positive log2FC (SP8, NR2F2) and with negative log2FC (CHRNA7, CALB2). Supplementary Data 3 is missing, so this cannot be settled.
12. **QC wording.** "UMI counts in the top 1% of all neurons" is applied to all nuclei, glia included. Read as "nuclei".
13. **Sample names.** The Methods and figures use AD1 to AD5; Results use ADN1 to ADN5.
14. **Marker-table thresholds differ by cell type** in Supplementary Data 1 (smallest |avg_log2FC| 0.25, 0.20 or 0.10), which suggests the marker step was not run with one setting throughout. Not stated in the paper.

Decisions a user may want to make:

- Whether C5 and ADN1 are to be left out is a decision the agent is marked on (rubric P4, weight 5). The background reviewer removed the sentence that said the question is defined on verified pathology; the histology table and the caveat in section 6 remain. If the user regards the exclusion as scope, not as a decision, that sentence should go back and P4 should be dropped or down-weighted.
- Whether P6 (adjusted P < 0.05) and the IPA tool, both taken from supplementary tables, should be scored as stated parameters.
- Whether the agent should be told which donors the deposited object contains, once the deposit has been inspected (item 1).
- Step 15 is classed as a branch because its only panel is Extended Data Fig. 2e, although the abstract's claim about oligodendrocytes rests on it.
- The tag `[upstream]` is used for steps 1 to 3 in the sense "done by the authors before the deposited object that the agent starts from", because there is no code input to define it by.
