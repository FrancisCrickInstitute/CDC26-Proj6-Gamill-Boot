# Review log: zhu-2024-parkinson-pfc

Final log. Authoring pass (skill steps 2 to 6), two independent reviewers (fresh agents, reports in `_review_background.md` and `_review_ground_truth.md`), then the finishing pass (skill steps 7, second half, and 8).

## Missing supplements and code

1. **No analysis code.** The paper has no code-availability statement and links no repository of its own. The supplement mentions "a custom R script" for the proteomic statistics; it is not public. The ground truth is therefore derived from the text, the supplementary PDF and data file S1 alone, and every parameter the text leaves out is UNSPECIFIED. This is the largest cause of UNSPECIFIED entries here (the whole of clustering, most of integration, and all plotting choices).
2. **Third-party tool only.** The one repository linked in the text is the CellPhoneDB tool (https://github.com/Teichlab/cellphonedb, "v2.0.0" in the Methods). It was cloned at tag v2.0.0 (commit 08a187a) into `code/cellphonedb/` and read, not run, to see what "all other parameters were left as default" means at that version. See `code/SOURCES.md`.
3. **Supplements supplied.** The supplementary PDF (Materials and Methods, figs S1 to S10) and data file S1 (tables S1 to S5) were both supplied. No Supplementary Note, Methods section or table that the text cites for an analysis step is missing. The MDAR reproducibility checklist was not supplied; it carries no analysis parameters.
4. **Deposit description is thin.** `data_readme.md` has one summary line for GSE202210 ("Parkinson's PFC, 6 PD vs 6 ctrl (controls usable), raw counts only") and links a per-series note (`data/GSE202210/background.md`) that is not in the workspace. The file format, the per-sample layout, the matrix dimensions, the GEO sample titles and whether the matrices are filtered or raw droplet matrices could not be stated in background section 5 or ground-truth step 0. The GEO record was not opened (no web access was allowed for this step).
5. **External inputs of the paper that are not in GSE202210:** proteomics (PRIDE PXD030142), GWAS summary statistics (dbGaP phs000089.v3.p2), and published tables from Mathys et al. 2019, Sun et al. 2023, Kamath et al. 2022 and Ping et al. 2018, for which the paper gives no accession. Table S5 also has sheets headed "Langston et al." that the text never mentions.
6. `find_links.py` reported no accession and no code URL, because the PDF conversion split the GitHub URL with a space and printed the accession as "GSe202210". Both were found by reading.

## Equations not converted

None. The paper and supplement contain no typeset equations. The one formula (Lewy pathology score = Lewy neurite score + 10 × Lewy body score) is written in running text and converted correctly. The picture text of the figures is garbled in `paper.md` and `supplement.md`, as expected; numbers taken from figures (Fig. 1F counts, Fig. 2E R² values) were readable in the picture text and were cross-checked against the Results text and data file S1 where possible.

## Background reviewer

Changes as reported (the reviewer read only background.md and boundary.md; its edit stands as given):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 5. Data | "It carries no cell-type labels, cluster assignments or embeddings from the authors." | "It carries no cell-type labels or other per-nucleus annotations from the authors." | 3 |

No tool names, analysis thresholds, statistical tests, post-filtering counts or stated findings were found; the file needed only the one rewording above.

Possible retrofitted prior knowledge, as flagged by the reviewer (not removed by it):

- Section 7, Gomez-Tortosa et al. 2001 bullet: cortical Lewy pathology sits mostly in excitatory neurons and neurons expressing calcium-binding proteins (largely inhibitory interneurons) are spared. Combined with deliverable 4 (Lewy score against expression "in excitatory and in inhibitory neurons"), this may be a Discussion citation that explains an excitatory-versus-inhibitory finding. Check that it is cited in the Introduction.
- Section 7, Pappalardo et al. 2020 bullet: the clause "including their ligand-receptor pairings with neurons and glia" plus the T lymphocyte / *CD3E* row of the marker table together point at T cells being found and at T-cell signalling being a result (deliverable 6 also says "in particular between neurons, glia and immune cells"). Check whether the T-cell row and this clause come from the Introduction or from the Results.
- Section 7, marker table: one marker per cell type, headed "the authors treated as established". If these are the genes the authors used to label their populations, the list of rows is the list of populations found. Check that the table reflects field knowledge at Introduction breadth, not the paper's annotation figure.

What the finishing pass did about the flagged items (checked against where paper.md first cites each):

| Item | First citation in paper.md | Decision |
|---|---|---|
| Gómez-Tortosa et al. 2001 (ref. 17) | Results, "Chaperone gene expression patterns...", first paragraph: "we sought to correlate PD brain Lewy body pathology with gene expression in neuronal subpopulations, particularly cortical excitatory neurons, because pathology is largely restricted to these neurons in PD (17)". Not in the Introduction. This sentence motivates the correlation before it is run, which boundary.md allows. The same reference is cited again two paragraphs later to interpret the weaker chaperone change in inhibitory neurons | Kept in part. Original bullet: "In cortical Lewy body disease, the pathology is found mostly in excitatory neurons, and cortical neurons that express calcium-binding proteins (largely inhibitory interneurons) are spared (Gómez-Tortosa et al. 2001, Acta Neuropathol. 101:36)." Replaced by: "Cortical Lewy pathology is largely restricted to excitatory neurons (Gómez-Tortosa et al. 2001, Acta Neuropathol. 101:36)." The clause on spared inhibitory neurons was removed because the paper uses it only to interpret a finding |
| Pappalardo et al. 2020 (ref. 30) | Results, "Cell-cell communications between neurons, glia, and T cells in PD brains": "We previously identified soluble and surface receptor-surface ligand pairs between T cells and neuronal and glial cells in healthy control brains (30)", which opens the paragraph reporting the T-cell interaction findings, after the analysis has been run. (Also cited in the Methods for the nuclei isolation protocol.) Not in the Introduction | Removed. Original bullet: "Small numbers of T cells are present in the human central nervous system outside disease; the same group characterised them previously, including their ligand-receptor pairings with neurons and glia (Pappalardo et al. 2020, Sci. Immunol. 5:eabb8786)." |
| Marker table, T lymphocyte / *CD3E* row | Results, annotation sentence that lists the populations found ("...and brain-resident T cells (T cells, *CD3E*)"). T cells appear in the Introduction only as a finding of the study | Row removed. The other rows (the major neuronal, glial and endothelial types of the cortex, one textbook marker each) were kept: they are field knowledge at Introduction breadth, although the paper states them in the same Results sentence and the fig. S1G legend, uncited |

After these removals background.md still carries the Introduction's statement that glial and adaptive immune pathways have been proposed in PD (Lindestam Arlehamn et al. 2019), and deliverable 6 still names immune cells; neither names T cells.

Gaps and borderline items, as reported by the reviewer (all left in place by it):

- Section 1, out-of-scope paragraph: "nascent-versus-mature transcript dynamics" names a method class for a part of the paper that is not a deliverable. Left, since it only says what is excluded; could be shortened to "further analyses" if stricter wording is wanted.
- Section 5, table of datasets not provided: the row naming "Alzheimer's disease microglia data across brain regions" and "PD substantia nigra dopamine neuron data" shows which cell types the authors took to external comparison. Left, since it describes material not provided.
- Section 6, "nuclei from one donor are not independent observations": a fact about the design, kept, but it leans towards a choice of unit of analysis (rule 4). Left because it states the phenomenon and not what was done about it.
- Section 6, "the score is confounded with diagnosis when all 12 donors are considered together": a design fact, kept, but it hints at which donors a pathology analysis might be restricted to.
- Section 1, deliverable 2 (how far sex, age and post-mortem interval account for differences between samples): phrased as a question, kept; it does imply the authors ran some analysis of this kind.
- Section 4: number of nuclei loaded per channel and read lengths are stated as not reported; the agent cannot infer an expected doublet rate from loading. Not fillable from this file.
- Section 3 / 6: pair and batch membership of samples is not reported, so the agent cannot model the processing batch. Not fillable from this file.
- Section 5: the file format and layout of the deposited matrices and their dimensions are not described ("those of the deposit's own file listing"); the agent will have to discover them from the deposit.

What the finishing pass did about the gaps: nothing was filled. None of the listed gaps stops the agent attempting a deliverable in section 1, and none can be filled from paper.md: the paper does not give the number of nuclei loaded, the read lengths, the pair or batch membership of samples, or the file format of the deposit. Every dataset that the six deliverables depend on (GSE202210 and the donor table with the Lewy pathology score) is described in sections 3 and 5. No removed text was restored.

## Ground-truth reviewer

Verdict: **Insufficient: the paper gives no clustering call, number of principal components, resolution, normalisation method or integration settings (steps 3 to 5), and no authors' code exists, so the 12 clusters and everything downstream cannot be repeated exactly. The file records everything the sources give and is complete enough to mark an attempt against (tools, the stated thresholds, tables S1 to S5 and the reported numbers). The gap is in the sources, not in the file.**

Additions and corrections made by the reviewer:

| Section | Item | Source |
|---|---|---|
| B step 1 | Added library chemistry (10x 3′ v3) and sequencer (NovaSeq 6000 S4) | paper §Methods "Droplet-based single-nucleus RNA sequencing" |
| B step 5 | Added that PCA is run on the integrated data; stated that no clustering function is named at all | paper §Methods "Single-cell quality control, clustering, and cell type annotation" |
| B step 8 | Added that the microglia P = 0.09 is not attributed to count or proportion | paper §Results |
| B step 11 | Added what table S3 holds: row counts per sheet; Endo and T-cell sheets are not filtered on P; minimum abs(avg_logFC) 0.25 and minimum detection 0.10 in every sheet; T cells at abs(avg_logFC) > 0.75 give 17 up / 24 down | data file S1, table S3 (opened) |
| B step 11 Discrepancy (c) | Corrected "more genes than Fig. 1F for every type": true for seven types (all counts now listed), not for T cells, where the table gives 24 down against 27 in the figure | data file S1, table S3; Fig. 1F |
| B step 12 | Source of "hypergeometric, FDR" changed from Fig. 5C (branch) to Fig. 6B legend (trunk, describes this step's GO terms); added P < 0.05 FDR | Fig. 6B legend; paper §Results |
| B step 13 | Added per-donor Lewy pathology scores; added Fig. 2E legend wording on normalised expression; marked expression-axis scaling and GO settings for correlated genes UNSPECIFIED | data file S1, table S1; Fig. 2E legend; supplement |
| B step 15 | Added effect-size split for Fig. 3D/E; added Discrepancy line: Methods/Results say t-test z-scores, Fig. 3C-E legend says normalised average expression | paper §Methods; Fig. 3 legend |
| B step 17 | Replaced the line range 47-74 with exact lines per option (subsampling :47, counts-data :70, threshold :73, precision :74, database :84, debug-seed :96, pvalue :97, iterations :99); added the definition of the per-pair count (A\|B plus B\|A; 77 + 84 = 161); database and seed lines now read UNSPECIFIED (tool default is ...) | code/cellphonedb/cellphonedb/src/api_endpoints/terminal_api/method_terminal_api_endpoints/method_terminal_commands.py; data file S1, table S4 |
| B step 22 | "Parameters: all UNSPECIFIED" expanded into a parameter list; added the counts in table S5; noted that both "Langston et al." sheets hold GO terms | data file S1, table S5 |
| B step 23 | Added Ping et al. set sizes (632 up, 1222 down) | Fig. 6D legend |
| C R7 | Added the fig. S3D statement on T cells | paper §Results |
| C R18 | Added the HC and PD values behind each difference; added that totals count each pair in both orders (3126 HC, 2809 PD when counted once per ordered column) | data file S1, table S4 |
| C R19 | Added the four PD-only pairs; added that SIRPA_CD47 is lost in the ExN\|Astro column only | data file S1, table S4 |
| C R22 | Added the named marker proteins per module and the M3, M4, M8 labels | paper §Results |
| C R23 | Added the microglia turquoise / protein turquoise overlap (KLK6, DLG1) | paper §Results |
| C R25 | Added table S5 counts; noted the Discussion names a different shared term for fig. S10E-F | data file S1, table S5; paper §Discussion |
| C R26 | Added 5143 proteins and the Ping et al. set sizes | paper §Results; Fig. 6D legend |
| C R27 (new) | Lewy score against sequencing QC: no relation; per-donor scores | paper §Results; data file S1, table S1 |
| D Traceability | Step 13 row rewritten: there is no explicit pointer from Results or legend to the supplement; the parameter stays on the trunk because the supplement paragraph repeats the trunk statistic (q = 0.0009) and defines the "normalized gene expression" of the Fig. 2E legend. Step 12 row rewritten to match the new source. Added a review row: no parameter moved off the trunk, and the list of values re-derived from data file S1 | supplement; Fig. 2E and 6B legends |
| D Least certain | Added (4): the step 13 normalisation and gene-selection rule | as above |
| D Files read | Table S5 and code line range updated | - |

Check of each addition against its cited source (finishing pass):

- Paper text and legends: step 1 chemistry and sequencer (Methods, "Droplet-based single-nucleus RNA sequencing"), step 5 PCA wording (Methods), step 8 microglia sentence (Results), step 12 test and correction (Fig. 6B legend; Results "P < 0.05, false discovery rate"), step 13 Fig. 2E legend, step 15 legend wording and effect-size split (Fig. 3C-E legend), step 23 and R26 (632, 1222 in the Fig. 6D legend; 5143 in Results), R7 (fig. S3D sentence), R22 and R23 (Results), R25 (Discussion), R27 (Results). All confirmed.
- Data file S1, opened read-only: table S1 Lewy scores; table S3 row counts (54, 22, 104, 248, 376, 33, 723, 1647), counts at p_val_adj < 0.05, T-cell 17 up and 24 down at |avg_logFC| > 0.75, smallest |avg_logFC| 0.25, p_val_adj = p_val × 33,538; table S4 totals 5821 and 5209, 50 decreases, 13 increases, 1 unchanged, ExN-Astro 77 + 84 = 161 and 54 + 69 = 123, ordered-column totals 3126 and 2809, 39 lost and 4 gained ExN-Astro pairs, SIRPA_CD47 lost in ExN|Astro only; table S5 counts. All confirmed.
- Code: the eight option lines cited in code/cellphonedb/cellphonedb/src/api_endpoints/terminal_api/method_terminal_api_endpoints/method_terminal_commands.py (:47, :70, :73, :74, :84, :96, :97, :99). All confirmed by reading; nothing was run.
- Changes reverted or corrected: none.
- Structure after review: sections A to D in template order; steps 0 to 23 each have a block in B; every block for steps 1 to 23 has Tool, Figure, Path, Input, Output, Parameters and Seed lines. No parameter holds a bare tool default: the CellPhoneDB defaults in step 17 are recorded because the paper says the other parameters were left as default, each with its code line, and the database and seed lines read UNSPECIFIED with the tool default noted.

Items the reviewer could not resolve:

1. Step 0, format and state of the deposit (filtered or raw droplet matrices, file format, per-sample dimensions). data_readme.md gives one line ("6 PD vs 6 ctrl, raw counts only") and links data/GSE202210/background.md, which is not in the workspace (/home/claude/cdc has no data/ directory; searched /home/claude and /mnt/user-data).
2. Steps 3 to 5: normalisation method, integration dimensions and reduction, number of PCs, clustering function and resolution, UMAP settings, seeds. Looked in paper Methods, Results, figure legends and the supplement; not given anywhere.
3. Step 7: how cell-type markers were computed and the size of the marker lists used in step 19.
4. Step 11: Seurat version and log base actually used (Methods 4.0.2 against the Seurat 3 column name avg_logFC); the gene filter behind the Fig. 1F counts; why the T-cell down count (27) exceeds what table S3 supports (24).
5. Steps 13 and 14: which donors entered the correlations (all 12 or the six PD donors); the rule for the negatively correlated gene set; the scaling that gives the reported slopes.
6. Step 15: UTMOST version, weights, number of tests in the Bonferroni correction; whether Fig. 3C-E plots t-test z-scores or normalised mean expression.
7. Step 16: tool used to obtain spliced and unspliced counts; scVelo version and velocity mode.
8. Step 17: CellPhoneDB database release, identifier option, normalisation details; whether labels came from the joint clustering.
9. Steps 20 to 22: all WGCNA settings for the RNA modules; the published contrasts, thresholds, overlap test and background; how "138 common DEGs" was counted; what the "Langston et al." sheets of table S5 refer to (not cited in the text).
10. The MDAR reproducibility checklist and the proteomics "custom R script" are not available.

Rubric sync after review: P8 (test and correction added), R7 (fig. S3D statement), R18 (values behind each difference and the double-counting note) and R19 (pair counts, SIRPA-CD47 direction) were updated; R27 was added as a new row; a note was added that background.md no longer names T cells. No row id changed. The rubric has 62 rows: 16 tool, 16 parameter, 23 result, 7 conclusion.

## Leak check

`check_leaks.py` was run on the final background.md, after the reviewer's edit and the removals above. It flagged 0 lines, so there is no flagged line to judge and none accepted.

For the record, the authoring pass ran the script on its first draft; one line was flagged then (a count of GWAS risk haplotypes from the literature, read as a threshold) and was reworded before review.

## UNSPECIFIED parameters

Recounted from the final ground_truth.md: 76 parameter lines in section B carry UNSPECIFIED (54 on trunk steps including the input, 22 on branch steps). By step, trunk first; the number in brackets is the count of such lines in the block.

- Step 0, input (2): file format and per-file dimensions of the deposit; whether the deposited matrices are cell-called or raw droplets.
- Step 1, alignment [upstream] (2): how the pre-mRNA reference was built; expected-cells, force-cells and chemistry flags.
- Step 2, filtering (3): whether a mitochondrial threshold was applied (table S1 reports under 2 % for every sample); UMI-count filter; gene-level filter. No doublet tool and no ambient RNA correction are mentioned.
- Step 3, normalisation (2): normalisation method and scale factor; variable-gene selection method.
- Step 4, integration (3): exact anchor feature selection; dimensions, reduction (CCA or reciprocal PCA), k.anchor and reference samples; seed.
- Step 5, clustering (6): scaling and regressed variables; number of principal components; neighbour k; clustering function, algorithm and resolution; UMAP parameters; seed.
- Step 6, annotation (1): whether neuronal subclusters came from the first clustering or a second round.
- Step 7, markers (2): tool; test, thresholds and number of genes.
- Step 8, composition test (4): R version; sidedness, exact or approximate P and multiple-testing correction; which cell types were tested beyond T cells and microglia; whether the microglia P = 0.09 is from counts or proportions.
- Step 11, differential expression (1): assay and slot tested and the log base of the fold change. (Whether the Fig. 1F counts are restricted to protein-coding genes is not stated either; see discrepancies.)
- Step 12, GO (4): clusterProfiler version; definition of the "normalized z-score" in Fig. 1G-H; rule for choosing the terms shown; organism database and version. The "default values" relied on are not given.
- Step 13, pathology correlation (7): software; expression cut-off for "genes expressed in ExN"; selection rule for the negatively correlated set; which donors entered the correlation (all 12 or the six PD); scaling of the expression axis behind the reported slopes; GO function and settings for the correlated sets; method of the ExN-versus-InN contrast in Fig. 2D.
- Step 14, PARK genes (3): plotting tool; any statistical test behind the up- and down-regulation statements; donors used in the correlation (fig. S6 labels suggest PD only).
- Step 15, GWAS-derived genes (5): UTMOST version and t-test software; number of tests in the Bonferroni correction; conditional-test settings; imputation weights and covariance files (GTEx release); unit and expression values for the t-test z-scores.
- Step 17, cell-cell communication (4): gene identifier option actually used; normalisation details beyond "library size-normalized"; ligand-receptor database release; seed.
- Step 21, AD comparison (5): software; which AD contrast and thresholds of the published DEGs; whether AD GO terms were recomputed; the over-representation test and its background; how "138 common DEGs" was counted.

Branch steps:

- Step 9, MDS (2): tool (figure keys suggest muscat, not stated); aggregation, normalisation, distance and genes used.
- Step 10, variance partition (2): version; fixed or random effects, normalisation and gene filter.
- Step 16, RNA velocity (5): scVelo version; spliced/unspliced quantification tool; velocity model; GO settings for velocity genes; seed. The default values relied on are not given.
- Step 18, proteome (2): search database and modifications; log transformation, missing values and how triplicate injections were combined.
- Step 19, protein modules (4): WGCNA version; network type, minimum module size, merge height and deep split; definition and size of the cell-type marker lists; seed.
- Step 20, RNA modules (3): WGCNA version; everything else (expression unit, gene selection, power, module settings, overlap test); seed.
- Step 22, other comparisons (2): tool; all settings (published contrasts and thresholds, overlap test, background).
- Step 23, AD proteome (2): which threshold the published set sizes (632 up, 1222 down) belong to; all other settings.

Tool versions not stated anywhere: R, clusterProfiler, variancePartition, WGCNA, scVelo, UTMOST, Python. Stated: Cell Ranger 3.1.0, Seurat 4.0.2, CellPhoneDB v2.0.0, Progenesis QI 4.2, Mascot 2.7.

## Paper-versus-code discrepancies


There is no authors' code, so there are no paper-versus-code discrepancies in the strict sense. The discrepancies below are within the paper: between its text, its figure legends and its own data file S1. Each says which the figures appear to follow.

1. **Seurat version for differential expression (step 11).** Methods: Seurat 4.0.2. Table S3 has the column `avg_logFC`, which is the Seurat 3 name (natural log); Seurat 4.0.2 writes `avg_log2FC`. The fold-change scale behind the 0.25 and 0.75 thresholds is therefore uncertain. The figures follow table S3.
2. **P-value adjustment (step 11).** Fig. 1F legend: "FDR-corrected". Table S3: `p_val_adj` equals `p_val` × 33,538 in every sheet, which is Bonferroni over all features. The figure follows the table.
3. **DEG counts (step 11).** Fig. 1F gives, for example, ExN 10 up and 37 down, MG 178 and 135. Table S3 filtered at `p_val_adj` < 0.05 gives ExN 13 and 40, InN 7 and 12, Oligo 62 and 42, Astro 144 and 89, MG 202 and 162, OPC 24 and 8, Endo 37 and 23; T cells at |logFC| > 0.75 give 17 and 24 against 16 and 27. Dropping symbols that look non-coding brings most counts close to the figure, which suggests an unstated protein-coding filter. Inference only.
4. **"806 unique DEGs".** 806 is the sum of the 16 counts in Fig. 1F across cell types, so genes shared between cell types are counted more than once.
5. **T-cell thresholds (step 11).** One Methods sentence gives a 0.75 fold-change threshold with no other constraint for T cells; the next says "the parameters were set to the default values for all of the cell types". Fig. 1F follows the first.
6. **Microglial DEG direction.** Discussion: "135 up-regulated and 178 down-regulated". Fig. 1F and table S3: more up than down (178 up, 135 down in the figure). The Discussion has them reversed.
7. **APOE in microglia.** Discussion: APOE "was downregulated in both PD and AD in microglia". Fig. 6A lists APOE among shared up-regulated genes and table S3 gives avg_logFC +0.41 in PD microglia. The figure and table agree; the Discussion sentence does not.
8. **Correlation type (step 13).** Results and supplement: Pearson. Fig. 2E legend: "Spearman's correlation coefficient (R²)". Reported slopes imply a linear fit, so Pearson is the likelier.
9. **Nuclei per donor (step 2).** Table S1 "Cell number" sums to 35,267 for HC; table S2 and the text give 35,090 (total 77,384). PD agrees exactly (42,294). The figures follow table S2.
10. **Sequencing depth.** Results: average 100,000 reads per nucleus. Methods: 50,000 to 100,000.
11. **PARK genes (step 14).** Text: "all 23 known PARK genes". Fig. 3A plots 18 loci plus GBA. The up- and down-regulation statements for SNCA, LRRK2, PRKN, PINK1, GBA and PARK7 are not backed by a stated test; in table S3 only SNCA appears, in microglia, with a negative fold change.
12. **Protein modules (step 19).** Results and Fig. 5D: 14 modules. Methods: "the resulting 13 protein modules".
13. **Proteins quantified (step 18).** Results: 2534 gene symbols. Fig. 5A legend: n = 2523 proteins.
14. **Shared AD-PD DEGs (step 21).** Text: 138 common DEGs across six cell types. Fig. 6A names 20 genes, all in oligodendrocytes, astrocytes and microglia.
15. **Over-representation test (step 19).** Described as a one-tailed Fisher's exact test "with the R function phyper", with the background "set as the number of genes in each RNA marker list". Recorded as written; the background as stated is unusual.
16. **CellPhoneDB input labels (step 17).** One Methods sentence could be read as per-condition integration and clustering before the run. Table S4 uses the joint cell-type names of step 6, so the joint labels appear to have been used.
17. **"Age-matched".** The groups are described as sex- and age-matched. Table S1 ages give a mean of 81.8 years for PD and 70.0 years for HC. This is stated as a fact of the design in background section 6 and is not a method discrepancy.
18. **Heatmap quantity (step 15).** Methods and Results: Fig. 3C-E show z-scores from a t-test of PD against HC per cell type. Fig. 3C-E legend: "a normalized average gene expression value". Which is plotted cannot be told from the text. (Added by the ground-truth reviewer.)
19. **Shared term with nigral dopamine neurons (step 22).** Results and table S5: the overlap of prefrontal neurons with CALB1 dopamine neurons is in down-regulated protein folding terms. Discussion: "neuron to neuronal synapse". The table follows the Results. (Added by the ground-truth reviewer.)
