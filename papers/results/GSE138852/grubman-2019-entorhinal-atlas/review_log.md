# Review log: grubman-2019-entorhinal-atlas

GEO series: GSE138852. Final log, written after both reviewers ran as separate agents and their changes were checked. The opening sections are the authoring agent's and are kept as drafted; later sections record the reviews.

## Missing supplements

1. **Supplementary Information PDF (Supplementary Fig. 1).** The Methods ("Cell type identification") cite Supplementary Fig. 1 for the distributions of the cell-type scores on which the "unidentified" rule works. No Supplementary Information PDF was supplied; only the main PDF and the supplementary tables workbook (41593_2019_539_MOESM3_ESM.xlsx) were. This figure might show the population over which the 5th percentile is taken, which is one of the least certain trunk parameters (ground-truth step 7).
2. **The authors' analysis code.** The Code availability statement says code is available on request. Nothing is public, so every parameter not in the text is UNSPECIFIED. This, not a missing supplement, is the main cause of the UNSPECIFIED count: the computational methods are all in the Online Methods of the supplied PDF (pp. 12–14), and no Supplementary Note or Supplementary Methods is cited.
3. Supplementary Tables 1–9 were all supplied (one workbook) and were read. No cited table is missing.

## Equations that did not convert

- Methods, "Cell type identification": the displayed hybrid-cell rule converted as "ðx1 � x2Þ = x1 < 0 : 2". It is a glyph-mapping failure, not an image. It reads (x1 − x2) / x1 < 0.2, which agrees with the sentence before it ("within 20 % of the highest cell type score") and with PDF p. 12. paper.md was patched by hand at that line, with an HTML comment recording the patch.
- No equation in this paper is typeset as an image.

## Code

- The paper links no code of its own. `find_links.py` found two code URLs, both third-party tools named in the Methods: https://github.com/edroaldo/CellRouter and https://github.com/huangyh09/vireo-manual. Both were cloned (see code/SOURCES.md) and read, not run.
- CellRouter is pinned by the paper by date ("as of 14 December 2018"). The repository's last commit is e6fabdd, dated 2018-12-14, so the default-branch HEAD is the pinned state.
- vireo-manual is not pinned; HEAD 0e40ea5 (2019-07-15) was recorded.
- The clones were used only to map the paper's wording to function arguments (for example "minimum number of cells in a trajectory and neighbors to 2 and 3" to `processTrajectories(num.cells, neighs)`), and to record what CellRouter's built-in normalisation does. No value was taken from a tutorial script or from a function default.
- Other links found: the 10x reference-building instructions, the cellSNP SNP list on SourceForge, the Lake et al. processed data page, the GWAS Catalog, and the authors' web application. None is a code repository and none was fetched.

## Drafting notes for reviewers and the user

- **Starting layer.** The GEO deposit is the authors' post-QC count table (13,214 nuclei by 10,850 genes) with their cell-type and subcluster labels. Ground-truth steps 1 to 5 (alignment, donor demultiplexing, library exclusion, gene and cell filtering) are therefore `[upstream]` and their rubric rows (T1, T2, P1–P4, R1, R2) are unscorable for any agent given this deposit. background.md tells the agent that the labels are the authors' output and are not to be used.
- **The deposit was not opened by this agent.** Its description comes from the GSE138852 row of /home/claude/cdc/data_readme.md. File names and covariate column names are not recorded in the benchmark files. Two points were left open because that row does not settle them: whether cells that donor demultiplexing left unassigned are in the table, and whether the cell identifiers carry the library name. The second decides whether an agent can recover sex per nucleus (sex is constant within a library).
- **Donor identity.** data_readme.md lists disease group, cell type and subcluster as the per-cell metadata, with no donor column. The individual-level and sex-level analyses (ground-truth steps 17 and 18, a branch ending at Extended Data Fig. 5) are therefore not reproducible from the deposit and were left out of the deliverables in background section 1.
- **External resources.** Deliverables 5 and 6 in background section 1 need public resources that are not in GSE138852 (GWAS Catalog; Mathys et al., Lake et al., John Lin et al., Liddelow et al., Blalock et al. and Tan et al.). Background section 5 lists each and says it is not handed over. The rubric notes list which rows need them. If the user wants a background that contains only deliverables reachable from the deposit, delete deliverables 5 and 6 and the matching rows of the section 5 table.
- **Prior knowledge left out on purpose.** References the paper cites only to interpret a finding were kept out of background section 7: disease-associated microglia losing homeostatic genes and gaining Apoe (Keren-Shaul 2017, Krasemann 2017), BIN1 as the second strongest risk locus (Chapuis 2013), TFEB in astrocytes (Martini-Stoica 2018), AEBP1, HIF3A, LINGO1, NEAT1, the extracellular-amyloid argument (De Strooper and Karran 2016) and the cortical-layer resistance argument (Romito-DiGiacomo 2007).
- **Borderline items kept in the background**, for the background reviewer to judge: (a) the sentence that two sequenced libraries were set aside for being neuron-rich (section 6; a property of the deposit, but also an authors' decision); (b) the Wilhelmsson et al. sentence that mixed microglia–astrocyte characteristics are biologically possible (section 6; cited by the authors when deciding to keep hybrid cells); (c) the statement that the covariate table carries a finer within-type grouping (section 5; needed to tell the agent not to use it).
- **Figure lettering.** The Results text cites Fig. 1 panels with letters shifted relative to the legend and the printed figure. The ground truth uses the legend's letters (checked against PDF p. 3).
- **Subcluster designations** (AD, control, undetermined) were read from the colour bars of Fig. 4b–g (PDF p. 7) and agree with the header of Supplementary Table 7.
- **Excluded libraries.** The text does not name the two excluded libraries. AD7_AD8 and Ct7_Ct8 were identified from Extended Data Fig. 2a (PDF p. 16) and from the retained individual labels AD1–6 and Ct1–6.
- A draft-stage run of `check_leaks.py` on background.md flagged 0 lines. The final run is recorded under "Leak check" below.

## Background reviewer

Changes made by the reviewer (applied as given; nothing was restored):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 6 | "Two libraries, AD7_AD8 and Ct7_Ct8, were sequenced but are not in the dataset. The authors set them aside because they judged their cell-type make-up to be abnormally rich in neurons, which they took to indicate neuronal contamination or a technical artefact." | "Two libraries, AD7_AD8 and Ct7_Ct8, were sequenced but are not in the dataset or the deposit." | 3, 5 (a composition-based exclusion step and its outcome) |
| 5 | "They are not to be used as input, as a reference for label transfer, or to tune any choice" | "They are not to be used as input, as a reference for annotating nuclei, or to tune any choice" | 1 (names a method class) |
| 8 | "because the groups differ in how many nuclei each library contributed." | "because libraries need not contribute equal numbers of nuclei." | 5 (post-filtering per-library nuclei counts stated as a finding) |

Possible retrofitted prior knowledge, as the reviewer flagged it:

- Section 6: "cells with characteristics of both microglia and astrocytes have been reported after injury in mouse and human brain (Wilhelmsson et al. 2017), so a mixed signature is not proof of a doublet." This reads like a citation retrieved to interpret a population the authors found (nuclei with a mixed microglia/astrocyte signature). If it is first cited in Results or Discussion, it should go.
- Section 7, canonical markers: the list is unusually specific for "canonical" (HLA-DRA for microglia; GRIK2, GRIA1, GRIN2B for neurons; PCDH15, MEGF11 for OPCs; MOBP; FLT1). These may be the paper's own cell-type marker results attributed to Zeisel/Darmanis. Check that each gene is in the cited marker sets rather than in the paper's marker figure.
- Section 6 and 7: the Zhu et al. (2017) post-mortem-interval gene list appears twice. If the paper cites it only to check or defend its differential-expression results after the fact, its presence hints at that step; it is legitimate if cited as a known confound.
- Section 7: Zhong et al. (2018), developing human prefrontal cortex. Nothing in the questions or deliverables uses a developmental reference, so it may have been cited to interpret a finding.
- Section 5 and 7: the Lake neuronal subtypes, John Lin astrocyte populations and Liddelow A1/A2 sets are named as comparison resources (deliverable 6). They are acceptable as scope, but they do tell the agent which within-type comparisons the authors made.

What was done about each flagged item (checked against where paper.md first cites it):

| Item | First cited in paper.md | Decision |
|---|---|---|
| Wilhelmsson et al. 2017 (ref. 8), mixed microglia–astrocyte cells | Results, to interpret the hybrid cells the authors found | Removed: the whole bullet in section 6 was deleted |
| Canonical marker list attributed to Zeisel and Darmanis (refs 9, 10) | Results, as the marker genes the authors recovered (Fig. 1 marker panel); the list is the same as ground-truth row R7 | Removed: the bullet in section 7 was deleted. The six lineages and the McKenzie et al. marker resource remain |
| Zhu et al. 2017 (ref. 54), post-mortem-interval genes | Methods only, as a known confound; not cited in Results or Discussion to interpret a finding | Kept in sections 6 and 7 |
| Zhong et al. 2018 (ref. 6), developing prefrontal cortex | Introduction | Kept |
| Lake et al. (ref. 24), John Lin et al. (ref. 25), Liddelow et al. (ref. 17) | Results and Methods, as published reference sets that deliverable 6 is compared against | Kept: they are the external datasets of section 5 on which deliverable 6 depends, described as resources that exist, without the outcome of the comparison |

Gaps and borderline items, as the reviewer listed them:

- Section 5 says the count table (13,214 nuclei by 10,850 genes) is already restricted to the nuclei and genes the authors kept. These are deposit dimensions and are allowed by the section 5 exception, but they are also the authors' post-filtering numbers; the agent cannot reproduce or be marked on nucleus or gene filtering, so rubric items on QC thresholds are unreachable from this deposit.
- Section 5 says the covariate table carries no library or donor identity (only disease group), while sections 6 and 8 ask the agent to reason and report per library ("where the library of a nucleus is known", "per library within each cell type"). The file does not say whether library can be recovered (for example from barcode names). The agent needs this stated one way or the other.
- Section 6: after the edit, the file gives no reason for the absence of AD7_AD8 and Ct7_Ct8. This is intended, but the agent now cannot tell whether the absence was by design or by exclusion.
- Section 6: "the authors note that this library [AD1_AD2] has lower gene detection per nucleus than the others" is a QC observation by the authors. Kept as known structure in the data (comparable to "one sample had low viability"), but it is only usable if library identity is available.
- Section 1, question 4 and deliverable 4, and section 8 final bullet, speak of "control-associated" and "AD-associated" states. Kept because this is the authors' starting hypothesis (a healthy-to-diseased transition), but it does lean towards the outcome that states separate by disease status; question 2 asks this openly.
- Section 1, deliverable 1: "including genes not already in established marker sets" hints that such genes were reported. Kept as a deliverable statement.
- Section 4: sequencing saturation (83.2 % to 97.4 %) is a read-processing output metric; kept as a description of library depth.
- Section 4: read lengths, depth per nucleus and nuclei loaded are stated as not reported; the reference genome build and annotation of the deposited counts are not stated anywhere in the file.

What was done about the gaps: none was filled. No listed gap stops an agent attempting a deliverable in section 1; every dataset the deliverables depend on is described in section 5. Whether the library of a nucleus can be recovered from the deposit, and the reference build of the deposited counts, are not stated in paper.md or in the data_readme.md row, and the deposit was not available to open, so they stay open (see the notes for the user at the end of this section).

For the user: if the deposit's cell identifiers do carry the library name, add one sentence to background section 5 saying so; sections 6 and 8 ask for per-library reporting and currently say only "where the library of a nucleus is known".

## Ground-truth reviewer

Additions and corrections made by the reviewer:

| Section | Item | Change | Source |
|---|---|---|---|
| A, step 17 | Individual- and sex-associated genes | Added the overlap computation (AD-versus-control DEGs counted as also individual-associated, also sex-associated, or neither) | ED Fig. 5b,c legend; Supplementary Table 6 headings |
| B, step 3 | Library exclusion | Added the comparison with the cell-type proportions of two other single-nucleus studies; how obtained UNSPECIFIED | ED Fig. 2a legend |
| B, step 7 | Cell-type identification | Added the hybrid-cell top-two-pair tally by AD/control library and the per-group UMI and gene histograms | ED Fig. 2b–d legends |
| B, step 10 | Multiple-testing correction | Trunk value restored to UNSPECIFIED (Benjamini–Hochberg came only from the Supplementary Table 2 legend, a branch source) | check 8; Supplementary Table 2 legend |
| B, step 11 | Multiple-testing correction | Benjamini–Hochberg added on the branch | Supplementary Table 2 legend |
| B, step 12 | Multiple-testing correction | Split from the significance line and restored to UNSPECIFIED (Benjamini–Hochberg is stated only in Supplementary Table 6 legend and the Mathys Methods paragraph, both branch sources) | check 8; Supplementary Table 6 legend; paper §Methods "Comparison with Mathys et al." |
| B, step 15 | Multiple-testing correction | Added: Benjamini–Hochberg for comparison (b); (a) and (c) UNSPECIFIED | Supplementary Table 9 legend (cited in Results with Fig. 4b–g) |
| B, step 16 | Multiple-testing correction | Narrowed to the subcluster-level enrichment; Fig. 1g,i UNSPECIFIED | Supplementary Table 7 legend |
| B, step 17 | Overlap with disease DEGs | Two parameter lines added (the overlap; which gene sets are pooled = UNSPECIFIED) | ED Fig. 5 legend; Supplementary Table 6 |
| B, step 23 | CellRouter arguments | Code line references added for `scaleData` (:194), `computePCA` (:246), `computeTSNE` (:283), `buildKNN` (:561), `buildGRN` (:1078–1086), `findPaths` (:1492–1509), `processTrajectories` `path.rank = "path_cost"` (:1603–1604), `clusterGenesPseudotime` (:2261), `correlationPseudotime` (:2358); unset arguments now read UNSPECIFIED (tool default is ...) for scaleData/computePCA arguments, `genes.use`, `dir.targets` and the seeds (1 and 7) | code/CellRouter/CellRouter_Class.R at e6fabdd |
| B, step 29 | Discrepancy line | Added: the Methods print the `simplify` arguments in the reverse pairing (select_fun = 'p.adjust', by = 'min'); the file records select_fun = min, by = "p.adjust" | paper §Methods "Comparison with Mathys et al." |
| C | R38 | Sequencing saturation 83.2–97.4 % | paper §Methods "Nuclei isolation" |
| C | R39 | Counts and percentages of AD-versus-control DEGs also individual-/sex-associated or neither, five cell types | Supplementary Table 6 (opened) |
| C | R40 | Venn counts and hypergeometric P per cell type for the Mathys comparison | ED Fig. 3 and 4, read from PDF pp. 17–18 |
| C | R41 | The 26 transitions shown in Fig. 5a | Fig. 5a column labels |
| C | R42 | Gene counts of the ten networks in ED Fig. 9c | ED Fig. 9 legend |
| C | R43 | Cell types with the most coordinated changes | Results |
| D | Traceability | Listed the two moves (steps 10 and 12), the two narrowed parameters (15, 16) and every supplement-sourced trunk parameter checked and kept | check 8 |
| D | Code files read; could-not-resolve | Updated | — |

Check of each change against its source. All were confirmed; none was reverted or altered.

- ED Fig. 2a–d and ED Fig. 5b,c legends (paper.md): wording matches the additions to steps 3, 7 and 17.
- Supplementary workbook, opened: Table 2 legend (Benjamini–Hochberg, log fold change > 2, FDR < 0.01); Table 6 legend and every count in row R39; Table 7 legend (100,000 permutations, Benjamini–Hochberg, KEGG_ALZHEIMERS_DISEASE, 165 genes); Table 9 legend (Benjamini–Hochberg, FDR < 0.05).
- paper.md Methods: sequencing saturation 83.2 % to 97.4 % (R38); the `simplify` sentence and the Benjamini–Hochberg sentence in "Comparison with Mathys et al."; the Results sentence behind R43; the ED Fig. 9 legend gene counts (R42).
- code/CellRouter/CellRouter_Class.R at e6fabdd, read not run: lines 194, 246, 283, 347–358, 561, 1078–1086, 1492–1509, 1589, 1603–1604, 1957, 2261, 2358 and 2404 hold the signatures and defaults as recorded.
- PDF pp. 17–18 rendered and read: every Venn count and P value of R40 as recorded (the exponents of the three smallest P values are small print). PDF p. 9 text layer: the 26 transitions of R41.

Structure after review: sections A to D in order; 30 lines in A (steps 0 to 29; 24 trunk, 6 branch) and 30 blocks in B; every analysis block has Tool, Figure, Path, Input, Output, Parameters and Seed lines (step 0 uses the template's input fields); no parameter holds a bare tool default. Where a CellRouter default is quoted, the entry is UNSPECIFIED with the default given for information; the one "package default" value (EWCE filter, 0.00001) is stated by the paper.

Items the reviewer could not resolve:

1. The authors' analysis code: not public ("available on request"). Looked in the paper's Code availability statement and code/SOURCES.md. Every edgeR design, the fgsea ranking statistic and gene-set collection, the clustering settings for DEG1–9, and all unstated Seurat and CellRouter arguments remain UNSPECIFIED for this reason.
2. Supplementary Fig. 1 (cell-type score distributions): cited in the Methods; no Supplementary Information PDF in /mnt/user-data/uploads/cdc/papers/papers_and_sup/GSE138852/. The population over which the 5th percentile "unidentified" rule is taken, and its precedence against the hybrid rule, stay UNSPECIFIED.
3. The GEO deposit was not available to open (no data/GSE138852 directory in this environment; only the data_readme.md row). Not established: file names and covariate column names; whether donor-unassigned cells are present; whether cell identifiers carry the library name (which decides whether sex and library can be recovered per nucleus); whether any vireo doublet remains.
4. Which two libraries were excluded is inferred (AD7_AD8, Ct7_Ct8) from ED Fig. 2a and the retained labels; the text does not name them and gives no numeric threshold.
5. Whether 14,876 cells counts six or eight libraries, and how libraries were combined.
6. Which individual- and sex-associated gene sets are pooled for the Supplementary Table 6 overlap.
7. Exponents of three hypergeometric P values in ED Fig. 3a, 3g and 4a (R40) are at the limit of legibility in the rendered PDF; the Venn counts are secure (the Mathys totals sum to the 1,115 in the Results).
8. The `simplify` argument pairing and the paired-versus-unpaired form of the Wilcoxon test in step 24: the text is internally inconsistent and cannot be settled without code.
9. Mathys et al. DEG criteria and the hypergeometric universe (step 29); the vireo-manual commit the authors followed.

Verdict: Insufficient: with no author code, the choices that determine the headline results are not recorded anywhere — the edgeR design and normalisation behind every DEG list (steps 10, 12, 15), the fgsea ranking statistic and gene-set collection (step 16), the distance, linkage and tree cut that define DEG1–9 (step 13), the population for the "unidentified" 5th-percentile rule (step 7), and most CellRouter arguments (step 23). The file is complete as a record of what the paper states and is sufficient for a marker to score an attempt on stated decisions and on results (section C), but a different analyst could not repeat the analysis exactly from it. Steps 1–5, 17 and 18 are additionally not reproducible from the GEO deposit (upstream of it, or needing per-cell donor identity that the deposit is not known to carry).

Rubric after sync with the final ground truth: 92 rows (16 tool, 31 parameter, 36 result, 9 conclusion). Existing ids unchanged. New rows R32 to R36 for ground-truth rows R39 to R43. P14, P18, P26 and P30 updated for the multiple-testing changes, the overlap count of step 17 and the `simplify` note. Ground-truth R38 and the step 3 comparison plot have no rubric row (stated in the rubric notes).

## Leak check

`check_leaks.py` was run on the final background.md, after the two removals above: 0 lines flagged, so there was no line to decide on. Lines accepted as flagged: none.

## UNSPECIFIED parameters

77 lines in ground_truth.md section B carry UNSPECIFIED (78 occurrences; some lines cover several arguments of one call). The draft had 71. Count per step in brackets.

- **Step 0, input (1):** whether any demultiplexing doublet remains in the deposited table.
- **Step 1, alignment, upstream (5):** expected or forced cell number; chemistry setting; filtered or unfiltered barcodes taken forward; how libraries were combined; whether the 14,876 cells are from six or eight libraries.
- **Step 2, demultiplexing, upstream (3):** vireo assignment and doublet thresholds; the point at which doublets were removed; seed.
- **Step 3, library exclusion, upstream (4):** how per-library cell-type proportions were obtained; numeric threshold for "high neuronal enrichment"; order relative to filtering; how the other studies' proportions were obtained.
- **Step 4, gene filter, upstream (3):** tool; how many of the 100 post-mortem-interval genes were detected and removed; order relative to the cell filter.
- **Step 5, cell filter, upstream (2):** tool; whether percentiles were pooled or per library.
- **Step 6, normalisation (4):** normalisation method; mean and dispersion functions for variable genes; number of variable genes; variables regressed in scaling.
- **Step 7, cell-type identification (6):** species of marker sets used for scoring; markers per set (text silent; ED Fig. 2e shows 1,000 per type); `AddModuleScore` control size, bins and seed; population for the 5th percentile; precedence between hybrid and unidentified; seed.
- **Step 8, global embedding (3):** UMAP implementation; neighbours, minimum distance, metric; seed.
- **Step 9, subclustering (3):** `FindClusters` neighbours, algorithm, starts; UMAP parameters; seed.
- **Step 10, cell-type genes (4):** design matrix; library-size normalisation, dispersion options and gene pre-filter; multiple-testing correction; rule for genes shown in Fig. 1f.
- **Step 12, AD versus control (3):** design matrix and covariates; normalisation, dispersion options and gene pre-filter; multiple-testing correction.
- **Step 13, DEG1–9 (5):** package; in how many cell types a gene must pass; distance and linkage; rule for cutting into nine groups; ranking for ED Fig. 6.
- **Step 15, subcluster differential expression (3):** heatmap clustering settings; multiple-testing correction for comparisons (a) and (c); design, normalisation and dispersion options.
- **Step 16, enrichment (6):** gene ranking statistic; gene set collection; gene set size limits; multiple-testing correction for Fig. 1g,i; rule for the terms shown; seed.
- **Step 17, individual and sex, branch (2):** which gene sets are pooled for the overlap with disease DEGs; handling of cells not assigned to a donor.
- **Step 18, variance explained, branch (1):** expression values used.
- **Step 20, specificity (4):** EWCE version; cell-type levels used; raw or normalised input; seed.
- **Step 23, CellRouter (7):** `scaleData` and `computePCA` arguments; `findPaths` method; `processTrajectories` gene list; number of clusters for `clusterGenesPseudotime`; `buildGRN` gene universe; `grnscores` `direction` and `dir.targets`; seeds.
- **Step 24, pruning (2):** P threshold and multiple-testing correction for the Wilcoxon test; paired or unpaired form.
- **Step 26, network annotation (1):** gene universe, ontology branches and P cut-off.
- **Step 27, neuronal projection, branch (2):** genes used; rule assigning neurons to excitatory or inhibitory.
- **Step 28, astrocyte signatures, branch (1):** test behind "overlapped significantly".
- **Step 29, Mathys comparison, branch (2):** DEG criteria applied to the Mathys table; universe for the hypergeometric test.

Steps 11, 14, 19, 21, 22 and 25 have no UNSPECIFIED entry.

## Paper-versus-code discrepancies

There is no author code, so there is no paper-versus-code discrepancy to report. The discrepancies below are within the paper (text against legend, table or figure), each with what the figures or tables appear to follow.

1. **Number of comparison groups for cell-type markers (step 10).** The Methods say "the average of the remaining five other cell types" and, in the next sentence, give a contrast over seven other groups "including unidentified and hybrid cells". The novel-marker paragraph also says seven. Fig. 1f–i show eight groups. The seven-group version is followed.
2. **Novel marker FDR (step 11).** Methods: FDR < 0.05. Supplementary Table 2 legend: FDR < 0.01. The largest FDR in the table is about 2 × 10^-40, so the table fits either.
3. **DEG fold-change cut-off (steps 12, 13).** Methods: absolute log fold change > 0.5. Fig. 1h legend: > 1. The DEG counts (Supplementary Table 6, 1,726 genes) follow 0.5; the heatmap and DEG1–9 follow 1.
4. **Subcluster DEG cut-off (steps 15, 22).** Methods give FDR < 0.01 and > 0.5 for "all" comparisons; Fig. 4b–g and Supplementary Table 9 use FDR < 0.05 with no fold-change bound; Fig. 4a right uses FDR < 0.10. Each panel follows its own legend.
5. **Individual-gene fold change (step 17).** Methods: absolute log fold change > 0.5. Supplementary Table 4 legend: "log fold change > 0.5". Tables 4a–e list genes of both signs with a smallest absolute value of 0.5, so the tables follow the Methods (absolute).
6. **Figure reference for the GRN heatmap (step 25).** Methods say "For Fig. 4a, pheatmap was used to plot up to the top five GRN scores"; the panel is Fig. 5a.
7. **Fig. 1 panel letters.** Results text against legend, as noted above; the legend is followed.
8. **Wilcoxon test description (step 24).** Described with paired-test assumptions but applied to two unpaired gene sets. Not resolvable from the text.
9. **Sorter.** Methods and Extended Data Fig. 1 legend: BD Influx. Reporting Summary sample-preparation text: FACSAria III, with "BD Influx" under Instrument. Wet-lab only; background.md follows the Methods.
10. **Donor counts in the Reporting Summary.** "8 AD and 8 control patients ... mean age 77.6": the mean of 77.6 matches the twelve donors of the six retained libraries (Supplementary Table 1), not all sixteen.
11. **Doublet removal (step 2).** Results say doublets were excluded during filtering and quality control; the QC subsection of the Methods lists no doublet step, and Fig. 1c keeps cells unassigned to a donor. Where demultiplexing doublets were dropped is not stated.
12. **Neuron overlap with Mathys et al.** Text: 24 genes. Supplementary Table 3: 21 excitatory and 4 inhibitory rows. Resolved: DHFR is in both lists, so 24 unique genes.
13. **`simplify` arguments (step 29, branch).** The Methods print 'p.adjust' and 'min' for 'select_fun' and 'by' "respectively", which is the reverse of the only pairing that works (select_fun = min, by = "p.adjust"). Added by the ground-truth reviewer; not resolvable without the code, and ground_truth.md records the working pairing.

One observation from the tool code, not a discrepancy: the paper says CellRouter's "built-in normalization" was used. In the pinned code that is library-size scaling to 10,000 followed by log1p (code/CellRouter/CellRouter_Class.R:347–358), recorded in step 23 as a property of the named function rather than a default filled in.
