# Review log: feleke-2025-tau-multimers

Authored by one agent (skill steps 2 to 6), then reviewed by two independent agents with fresh contexts (background reviewer, ground-truth reviewer). This log is the final record after their changes were checked, the rubric was synchronised and the leak check was run. The reviewers' own reports are kept as `_review_background.md` and `_review_ground_truth.md`.

## Missing supplements

- None of the supplements the text cites for an analysis step is missing. Supplementary Figures 1–11 (MOESM1, PDF) and Supplementary Tables 1a, 1b, 2, 3, 4a, 4b (MOESM2), 5 (MOESM3), 6 (MOESM4) and 7 (MOESM5) were all supplied. The journal files carry no table numbers; Tables 5, 6 and 7 were matched to MOESM3, MOESM4 and MOESM5 by content.
- The paper has no Supplementary Note or Supplementary Methods. The supplement PDF holds figures and legends only; Supplementary Fig. 2 ("overview of pre-processing steps and downstream analysis") is a three-box diagram with no parameters.
- What is missing is code, not a supplement. The paper says "All scripts used in this study can be found in GitHub"; the repository holds one script with the Cell Ranger and CellBender commands. There is no script for filtering, doublet removal, normalisation, integration, clustering, annotation, differential expression, enrichment or pseudotime. This is the largest cause of the UNSPECIFIED entries below.
- The per-series deposit description that `data_readme.md` links to (`data/GSE293791/background.md`) was not available. Background section 5 and ground-truth step 0 rest on the single readme row ("unfiltered droplet matrices", "reduced 20.6k gene reference", "~50–100k est.", no cell metadata or labels). File format (HDF5 or MEX), file names and the GEO sample metadata fields are therefore not described. A reviewer with the downloaded files should fill these in.
- Supplementary Table 3 (per-library sequencing metrics) has 15 rows; PDC5 is absent although it is in Tables 1b and 4a.

## Equations typeset as images

- Main text, Results, "Characterization of samples for seeding amplification assays and transcriptomic analyses" (PDF p. 11): the confidence-interval formula CI = x̄ ± t(σ/√n), printed twice (tau-PLA and AT8 thresholds for group assignment). It converted as broken glyphs and was patched by hand in `paper.md`. It is a wet-lab classification rule, not an analysis step; its variables are defined in the surrounding text.
- Main text, Methods, "Quantification of astrocytes": the GFAP burden formula converted as running text split over two lines (area occupied by GFAP staining ÷ total area × 100). Wet-lab; readable.
- No equation belonging to the sequencing analysis is typeset as an image. The supplement contains no equations.
- Figure text that did not convert and was transcribed by hand into `paper.md` from the page images: the Fig. 7A table of DEG counts, the Fig. 7B and 7C gene totals, and the Fig. 8 gene labels.

## Code and links

- `find_links.py` found only the DOI and the licence URL, because the PDF conversion puts spaces inside the GitHub URLs ("https:// github. com/ rahfel/ tauPLA"). The repository link was taken from the Code and data availability statement by reading it.
- https://github.com/rahfel/tauPLA cloned at cf412c9 (default-branch HEAD on 2026-11-11; not pinned by the paper; no tags).
- https://github.com/rahfel/VPA cloned at 1ab5f6a. It is linked from the `tauPLA` README (a permalink to `Codes/LDSC_ANALYSIS.R`), not from the paper, and belongs to a different study. Only the LDSC script was used, and its parameters are marked `[code-only]` with that caveat.
- Both repositories were reachable. Nothing was executed. Details in `code/SOURCES.md`.
- The paper states the sequencing data "have not yet been deposited"; the repository README gives GSE293791.

## Background reviewer

The reviewer read only `background.md` and the boundary rules. Its edits stand as given; no removed text was restored.

### Changes

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 4 | "The authors report that no adapter sequence was detected in the reads." | removed | 3, 5 (implies a read-level QC step and gives its outcome) |
| 5 (Size) | "Judged from the distribution of counts per barcode, the series holds very roughly 50,000 to 100,000 nucleus-containing droplets; this is an estimate from inspecting the files, not an author figure." | removed (the preceding sentence, that the number of nuclei is not a property of the deposit, stays) | 5 (anchors the nucleus-calling outcome; not a dimension of the deposited matrices) |
| 5 (Not in the deposit) | "per-nucleus metadata, cell-type labels, cluster assignments, normalised matrices or processed objects. Nothing of the authors' downstream output ships with the data, so there are no author labels to use or avoid" | "per-nucleus metadata, cell-type labels or processed objects of any kind. Only the raw count matrices ship, so there are no author labels to use or avoid" | 3 ("cluster assignments", "normalised matrices", "downstream output" presuppose steps) |
| 6 | "Read depth per library is similar but the number of nuclei captured per library differs several-fold, so depth per nucleus varies between donors." | "Read depth per library is similar; depth per nucleus depends on how many nuclei each library captured and can vary between donors." | 5 (per-library nuclei yield is an outcome of nucleus calling) |

### Left in place by the reviewer and flagged

Possible retrofitted prior knowledge (rule 6, not removed):

- Section 7, tau oligomers bullet: "oligomers but not monomers cause synapse loss, raise calcium levels and disturb neurotransmitter release (Usenovic et al. 2015)" and "more severe mitochondrial abnormalities and synaptic dysfunction than tangles do (Lagarde et al. 2022, as cited by the authors)". If the paper's pathway findings are synaptic, calcium or mitochondrial, this is the conclusion with a citation attached. Check that both are cited in the Introduction and not first in Results/Discussion.
- Section 6: "Double-Negative and Intermediate cases ... could correspond to early primary age-related tauopathy rather than AD, and that Double-Positive cases could include resilient individuals." This reads as a Discussion caveat. It concerns the design rather than a transcriptomic finding, so it was kept, but confirm it does not interpret a result.

Other borderline items kept:

- Section 2: the 67-case histology statement (diffuse tau-PLA from Braak II, AT8 perikaryal lesions significant only from Braak IV) is a result of the paper. Kept because it is the stated rationale for the tissue choice and the group definition, and is not among the snRNA-seq deliverables; remove if the rubric marks any histology finding.
- Section 1, deliverable 3: "how much of the change seen with tangles is already present with multimers alone" is a question but leans toward the answer that some is. Kept as a question.
- Section 1, deliverable 6: "shifts progressively along the ordered pathology categories ... which genes change along that progression". Biological phrasing with no method word; kept. If the authors' ordering was supervised by the categories, the parenthesised ordering may count as a description of the method's input (boundary.md, "When the question itself leaks the method").
- Section 5, public resources: naming Jansen 2019 and Kunkle 2019 as the summary statistics, and "European-ancestry linkage disequilibrium reference panels distributed for heritability analyses", narrows the method class for deliverable 5 to a specific family without naming a tool. Kept as resources that exist; the choice of GWAS may itself be a marked decision.
- Section 5, Features: "According to the paper the reads were counted against the human GRCh38 genome with intronic as well as exonic reads included." Intron inclusion is a quantification setting, but it is a property of the matrices the agent holds and cannot change. Kept; the source is the paper, not the deposit, which the boundary's rule ("if the deposit states it") does not strictly cover.
- Section 7: PsychENCODE marker lists (Wang et al. 2018) named as an existing reference; allowed under the Tabula Muris hard case, but it is the only marker source offered.

### Decisions on the flagged items (final pass)

- Section 7, tau oligomers bullet (Usenovic et al. 2015; Lagarde et al. 2022). Both are first cited in the Introduction of `paper.md` (the paragraph on tau oligomers, references [65] and [44]), before any result. Kept.
- Section 6, the sentence that Double-Negative and Intermediate cases could correspond to early primary age-related tauopathy and that Double-Positive cases could include resilient individuals. It appears only in the limitations paragraph of the Discussion, not in the Introduction. Removed from `background.md`. The facts it rested on (Thal phase per group, PDC59 being Thal phase 0 and Braak II) remain in section 6 and in the sample table.
- The other borderline items the reviewer kept (the 67-case histology statement in section 2, deliverables 3 and 6, the named GWAS and LD resources, the intron statement, the single marker source) were left as the reviewer left them. No rubric row marks a histology finding.

### Gaps listed by the reviewer

- Section 5 no longer gives any indication of the expected number of nuclei. The wet-lab target (minimum 5000 nuclei per sample, section 4) is the only remaining guide.
- Section 6 no longer says that nuclei yield differs several-fold between donors; the agent will discover this itself. If this is something the authors knew from the wet lab (loading counts) rather than from analysis, a wet-lab statement of it could be restored by someone who has read the paper.
- Batch or date of nuclei isolation and library preparation is not reported (already stated in the file); post-mortem interval is absent for the 16 sequenced donors; PDC5 has no sequencing metrics; genotypes are missing for 3 donors. None of these can be filled from here.
- Section 5 tells the agent to take the exact build and annotation from the deposit's description but does not say what it is; the reduced gene list (about 20,600) is unexplained.
- The file does not say how GEO sample names map to case identifiers beyond "match by case identifier" (and the leading-zero note in section 3).

No further method or result content found.

### What was done about the gaps

- No gap stops the agent attempting a deliverable in section 1: the only dataset the deliverables depend on is GSE293791, which section 5 describes, and the public genetic resources for deliverable 5 are named there. No fact was added to `background.md`.
- Expected nuclei and per-donor yield: the paper gives no nuclei-loading counts per sample, so there is no wet-lab statement to restore. The stated target (minimum 5000 nuclei per sample, section 4) remains.
- Deposit build, annotation, file format and the mapping of GEO sample names to case identifiers cannot be filled from `paper.md`; the per-series deposit description was not available (see "Missing supplements"). Left open.

## Ground-truth reviewer

The reviewer read `ground_truth.md`, `paper.md`, the supplementary tables and `code/`, and edited `ground_truth.md` in place.

### Additions and corrections

| Section | Item | Change | Source |
|---|---|---|---|
| A, step 16 | LDSC workflow line | Added the sequence a person could follow (convert summary statistics, build one annotation per DEG set, LD scores, partitioned heritability, adjust p-values) | paper §Enrichment of heritability analysis; `code/VPA/Codes/LDSC_ANALYSIS.R:4–48` |
| A, tag-usage paragraph | Step 16 sentence | Reworded to match the change below (script-only values are no longer trunk values) | check 8 |
| B, step 1 | `--id`, `--sample` | Added | `code/tauPLA/Codes/Mapping_Count_Generation.R:18–19,24` |
| B, step 11 | FDR method | Was UNSPECIFIED. Now: UNSPECIFIED in the paper, with the inference that it is Benjamini-Hochberg over 17,483 tests per cell type and comparison, applied before the fold-change filter. In 11 result sets the top row has fdr = p × 17,483; in five it is p × 17,483 / k (k = 2, 3, 5, 8); two sets have p = 0 and cannot be checked | Supplementary Table 5 (MOESM3), reached from the Fig. 7 legend |
| B, step 11 | Gene pre-filter | Added the inference that all 17,483 genes were tested in every cell type (no per-cell-type filter) | same |
| B, step 14 | Model / reference | Added the citation slip: Results cite "[69]" (ggplot2) for WebGestaltR; Methods cite [47] | paper §Results, reference list |
| B, step 16 | Gene window (100 kb) | Trunk value restored to UNSPECIFIED; the script value is kept in brackets as "not shown to apply here" | `LDSC_ANALYSIS.R:10`; check 8 |
| B, step 16 | Gene coordinate and bim files | Same treatment | `LDSC_ANALYSIS.R:9,11` |
| B, step 16 | LD reference panel | Added as UNSPECIFIED with the script value in brackets (was implicit) | `LDSC_ANALYSIS.R:25` |
| B, step 16 | Baseline directory | Script path moved into the bracket of the existing "baseline version UNSPECIFIED" | `LDSC_ANALYSIS.R:42` |
| B, step 16 | Regression weights | Trunk value restored to UNSPECIFIED, script value in brackets | `LDSC_ANALYSIS.R:41` |
| B, step 16 | `--overlap-annot`, `--frqfile-chr`, `--print-coefficients` | Same treatment; added that Supplementary Table 7 has the Coefficient and Prop._h2 columns these options produce | `LDSC_ANALYSIS.R:43–46`; MOESM5 |
| B, step 16 | LD score line | Citation corrected to lines 26–27,30 (`--thin-annot` is line 27) | `LDSC_ANALYSIS.R:26–27,30` |
| B, step 16 | Discrepancy line | Last sentence extended to say the script values are not carried onto the step | check 8 |
| C, R13 | GO child-term counts | Added that 472 / 594 / 162 equal the distinct GO ids per comparison in Supplementary Table 6 (934 distinct overall; 501 / 790 / 196 rows) | MOESM4 |
| C, R17 (new) | Read mapping and sequencing quality | New row with the per-library ranges behind the Results sentence "quality measures … were high" | paper §Transcriptomic profiling; Supplementary Table 3 (MOESM2) |
| D, Traceability | Step 16 moves | Six moves listed (parameter, value, source line, reason); note that there is no branch step to receive them | check 8 |
| D, Traceability | Pointer check | Added the list of supplement-sourced trunk values and the legend or Results sentence that points at each (steps 1, 10, 11, 15, 16); all stay | paper legends for Figs 7, 9, 10; Results |
| D | "Inferred from the table" list; least-certain item (3) | Updated to match | — |

Checks that needed no change

- Coverage: every snRNA-seq Methods subsection, the legends of Figs 7 to 10 and Supplementary Figs 8 to 10, and both commands in the only script are in section A. The README sections with no script behind them add no step.
- Structure: all 18 blocks have Tool, Figure, Path, Parameters, Model / reference and Seed lines.
- Sources: 14 code-cited values opened and confirmed (`Mapping_Count_Generation.R` lines 8, 10, 12, 18, 21–22, 24, 32; `LDSC_ANALYSIS.R` lines 9, 10, 11, 26, 30, 41, 42, 43–46). Twelve paper-cited values confirmed against the Methods text (CellBender 0.01 / 10,000 / 15,000; 5 nuclei, 200 genes, 10 % mitochondrial; DoubletFinder 10 PCs, pN 0.25, pK 0.09; 3000 integration features; MAST covariates; FDR 0.05 and log2(1.5); WebGestaltR 0.4.4, 10 to 500, BH; rrvgo Wang, 0.7; 1 cM, HapMap3).
- Supplementary-table values recomputed and confirmed: DEG counts per set and direction, unique DEGs per comparison, minimum absolute coefficient 0.58497, SP1 present and SPI1 absent, Holm-type adjustment in Table 7, Table 4a totals matching an exchange of PDC7 and PDC59, Table 3 with 15 libraries and zero intronic reads.
- Defaults: no parameter is recorded with a value that is only a tool default. Values that happen to equal defaults (WebGestaltR 10 and 500, rrvgo 0.7, DoubletFinder pN 0.25) are stated in the paper.
- Input state: step 0 is consistent with the script (FASTQ) and the data readme (unfiltered matrices). No discrepancy line turned out to be an upstream step.

### Check of the reviewer's changes against their sources (final pass)

- Code citations opened and confirmed: `Mapping_Count_Generation.R` lines 18–19 and 24 (`--id`, `--sample`); `LDSC_ANALYSIS.R` lines 9–11 (gene coordinate file, 100 kb window, bim file), 25 (LD reference), 26–27 and 30 (`--ld-wind-cm 1`, `--thin-annot`, `--print-snps`), 41 (weights), 42 (baseline directory), 43–46 (`--overlap-annot`, `--frqfile-chr`, `--print-coefficients`), 40 (`SavageJansen_2018.sumstats.gz`).
- Paper citations confirmed: WebGestaltR is cited as [47] in the Methods and as [69] in the Results; reference 69 is ggplot2. The Results sentence on read-mapping quality points to Supplementary Table 3.
- Supplementary tables recomputed: Table 6 has 472 / 594 / 162 distinct GO ids per comparison, 934 overall, and 501 / 790 / 196 rows; Table 3 has 15 libraries and the ranges given in row R17 (estimated cells sum 41,741; intronic fraction 0 in every library); Table 7 has the Coefficient and Prop._h2 columns; Table 5 has a minimum absolute coefficient of 0.58497 and a range of −162 to +106.
- One correction. Step 11, FDR method: the reviewer wrote that the top row has fdr = p × 17,483 in 11 result sets and p × 17,483 / k in five. Supplementary Table 5 gives 12 sets and four sets (astrocytes k = 2, OPC k = 3, microglia k = 5, oligodendrocytes k = 8, all in DN vs Int); two sets have p = 0. The counts in `ground_truth.md` were corrected. The inference (Benjamini-Hochberg over 17,483 tests) is unchanged.
- Nothing was reverted. The removal of the script's LDSC values from the trunk record follows the skill's traceability rule (neither the Results nor the Fig. 10 legend points at the script) and stands.
- Structure after review: sections A to D in order; 18 lines in section A (step 0 and steps 1 to 17), each with a block in B; blocks 1 to 17 each have Tool, Figure, Path, Input, Output, Parameters and Seed lines, and step 0 follows the template's input block; no parameter is recorded with a bare tool default ("default parameters" for SCTransform and for LDSC annotation are quoted from the paper and their values left UNSPECIFIED).

### Items the reviewer could not resolve

1. Deposit description. `data/GSE293791/background.md`, which `data_readme.md` links to, does not exist under `/home/claude/cdc` or `/mnt/user-data/uploads/cdc/data` (only `readme.md` is there). File format, file names, GEO sample fields and the origin of the 20.6k-gene feature list remain UNSPECIFIED. No GEO data are in the workspace to inspect.
2. Reference annotation for step 1. Paper says Ensembl 93, the script's directory name says ens99, the deposit has about 20.6k genes. No file decides between them.
3. Group membership of PDC7 and PDC59 in steps 11 to 17. Supplementary Table 4a totals imply the two donors were exchanged; Table 1b says otherwise; Table 5 has no per-donor information.
4. Steps 3 to 15 and 17 have no code. Clustering resolution, number of PCs, the form of the MAST model (how individual ID entered alongside group, age and sex), the Fisher decision rule and marker table, the ORA background list, and every Monocle 3 setting cannot be recovered from the paper, supplement or repository.
5. LDSC settings for this paper's run. Only another study's script exists; gene window, reference files, weights and baseline version are UNSPECIFIED.
6. Direction labels in Supplementary Table 6 against the Results text (down-regulated rows exist for DN vs DP and Int vs DP; excitatory DN vs Int has 480 down-regulated rows against 4,122 up-regulated DEGs). Already listed in section D; no source explains it.
7. `[upstream]` on step 1. The step is in the authors' code and in the paper, so by the template's definition it carries no tag. The author tagged it `[upstream]` relative to the GEO deposit and explained this under "Use of tags here". I left it, because the deposit is what the agent receives; a marker who follows the template literally should read step 1 as an untagged trunk step.
8. Step 17 is recorded as trunk although its only display is Supplementary Fig. 10. The author's reasoning is in section D; I left it. Its parameters come from the main Methods and Results text, not from the supplement, so check 8 does not move anything.

For the main session: `rubric.md` row P17 still gives the 100 kb window, 1000 Genomes reference and no-HLA weights as expected values tagged `[code-only]`. After this review those are UNSPECIFIED in the ground truth. I did not edit the rubric (out of scope for this step).

### Verdict

Insufficient: steps 1 and 2 can be repeated exactly, but from step 3 onward there is no code, and the parameters that decide the reported numbers are not stated anywhere: clustering resolution and PCs, the MAST model formula and expression input, the group assignment of PDC7 and PDC59, the ORA background, the LDSC gene window and reference files, and all Monocle 3 settings. A different analyst can repeat the analysis at decision level (same tools, same stated thresholds) and a marker can score an attempt against the file, including gene-level comparison with Supplementary Tables 5 to 7, but the exact DEG counts and downstream numbers cannot be expected to reproduce.

## Rubric synchronisation

- P17 (LDSC gene window and reference files): expected value changed to UNSPECIFIED for this run with the other study's script values given for information; the `[code-only]` tag was dropped and the Notes block updated.
- P13 (DEG thresholds): the inferred FDR method from step 11 added to the expected value.
- R12 (new): read mapping and sequencing quality per library, from ground-truth row R17, tagged `[upstream]`; added to the unscorable-if-downstream list in the Notes.
- All existing row ids are unchanged. Final counts: 12 tool, 20 parameter, 12 result and 5 conclusion rows (49).

## Leak check

`check_leaks.py` on the final `background.md` flagged one line.

| Line | Flagged text | Decision |
|---|---|---|
| L40 | "A sample was called tau-PLA positive when it had more than 30 diffuse tau-PLA particles, and AT8 positive when it had more than 1 AT8 particle." (two threshold patterns) | Kept. These are the histological rules that define the three donor groups, a wet-lab design fact, not an analysis threshold. |

No other line was flagged, so no rewording was needed and the check was not re-run after this judgement.

## UNSPECIFIED parameters

Recounted from the final `ground_truth.md`: 73 occurrences in section B, on 71 lines (77 occurrences in the whole file, the other four being prose in the preamble, section A notes and section D).

Step 0 (input and deposit)
- File format (HDF5 or MEX) and GEO sample metadata fields of the deposit; the reference that produced the deposit's reduced gene list of about 20.6k genes is not established.

Step 1 (alignment, `[upstream]`)
- Chemistry argument; how the pre-mRNA reference was built.

Step 2 (CellBender)
- Version; epochs, learning rate, low-count threshold, model type; which output matrix was taken forward; seed.

Step 3 (object creation and filtering)
- Seurat and R versions; any upper bound on genes or UMIs per nucleus; pattern defining mitochondrial genes.

Step 4 (DoubletFinder)
- Version; assumed doublet rate behind the per-sample nExp; homotypic adjustment; pre-processing used for the doublet call; seed. Nuclei removed per sample are not reported.

Step 5 (SCTransform)
- Version; the values behind "default parameters"; regressed covariates; number of variable features, method and flavour; seed.

Step 6 (integration)
- Version; anchor reduction (CCA or reciprocal PCA); dims, k.anchor, k.filter, k.weight, reference samples; seed.

Step 7 (clustering and UMAP)
- Version; number of PCs; neighbours k; clustering resolution; UMAP parameters; seed. The number of clusters is not reported.

Step 8 (cluster markers)
- Version; test; assay and slot; only.pos, min.pct, logfc.threshold and significance cut-off.

Step 9 (annotation)
- Implementation of Fisher's exact test; which Wang et al. marker table and how many genes per type; gene universe; decision rule for assigning a class.

Step 10 (summary)
- Implementation; which group PDC7 and PDC59 were counted in for steps 11 to 17.

Step 11 (MAST)
- Version; how individual ID entered the model; whether cellular detection rate was a covariate; expression values and assay used; gene pre-filter (inferred: none beyond the 17,483-gene list); whether run through Seurat or MAST directly; FDR method (inferred from Supplementary Table 5: Benjamini-Hochberg over 17,483 tests).

Step 12 (DEG set comparison)
- Implementation; denominator of the overlap percentage in Supplementary Fig. 9.

Step 13 (GWAS locus look-up)
- Implementation; which gene was taken for each of the 25 loci.

Step 14 (WebGestaltR)
- Redundant or non-redundant GO BP database and its release date; background gene list; gene identifier type.

Step 15 (rrvgo)
- Versions of rrvgo and org.Hs.eg.db; which parent terms were selected for Fig. 9.

Step 16 (LDSC)
- LDSC version; munge_sumstats options; gene window; gene coordinate and bim files; LD reference panel; baseline model version; regression weights; overlapping-annotation, allele-frequency and coefficient options. For all but the first two, another study's script gives a value that is recorded in brackets and not carried onto the step.

Step 17 (Monocle 3)
- Version; root selection within the Double-Negative nuclei; pre-processing, dimensions, reduction, batch alignment and graph-learning settings; source of the reactive-astrocyte marker list; test for change along pseudotime; seed.

## Paper-versus-code discrepancies

1. Reference annotation (step 1). Paper: GRCh38 with Ensembl release 93. Code: a custom reference directory `GRCh38-3.1.0_premrna_ens99`. The deposit, per the data readme, has about 20.6k genes, which neither a standard Ensembl 93 nor Ensembl 99 10x reference gives. Which the figures follow cannot be decided from the available files; the per-library gene totals in Supplementary Table 3 (about 16k to 18k) fit the reduced gene list.
2. Differential expression threshold (step 11). Paper (Methods, Fig. 7 legend, Fig. 8 title): absolute log2 fold change > log2(1.5). Repository README: "log fold change > 0.25". Supplementary Table 5 has a minimum absolute coefficient of 0.585 and its counts equal Fig. 7A, so the figures follow the paper.
3. Cell Ranger expected cells (step 1). The code passes `--expect-cells=10000`; the paper mentions 10,000 expected cells only for CellBender. Code-only for Cell Ranger; of little consequence because the raw matrix, not the Cell Ranger filtered matrix, is taken forward.
4. LDSC (step 16). The paper's GWAS is Jansen et al. 2019; the linked script runs on `SavageJansen_2018.sumstats.gz` with another project's gene sets. The paper describes mapping SNPs to genes with a dbSNP build 147 file; the script uses `make_annot.py` with a gene coordinate file and a 100 kb window. The figure and table follow the paper for the GWAS; the window and reference files are known only from the script; after review they are recorded as UNSPECIFIED for this run, with the script's values in brackets.
5. Repository coverage. The README has headings for quality control, pathway enrichment and pseudotime with no script or an empty link behind them. Steps 3 to 15 and 17 are paper-only.
6. Job template. The script's `#PBS -J 1-2` (two array jobs), 10-minute walltime and single hard-coded CellBender sample (C41) show it is an example, not the exact commands run for all 16 samples.

Inconsistencies inside the paper and its tables (not paper versus code, but a marker will meet them)

- Abstract: AD heritability enrichment "in up-regulated genes within excitatory neurons, astrocytes, and oligodendrocytes". Results and Supplementary Table 7: the excitatory-neuron set is the down-regulated one (DN vs DP). Ground truth and rubric follow the table.
- Results: "none of the down-regulated genes appeared among the significantly enriched pathways" for DN vs DP and Int vs DP. Supplementary Table 6 has 68 and 123 down-regulated rows for those comparisons. Also, the direction labels for excitatory neurons in DN vs Int in Table 6 (480 down rows, 5 up) sit oddly with 4,122 up and 552 down DEGs. Unresolved.
- Methods: "14 gene sets per pairwise comparison" for enrichment; six cell types by two directions is 12.
- Methods: "minimum gene overlap of 10"; Supplementary Table 6 has overlaps down to 2, so 10 is read as the minimum gene-set size.
- Methods call DoubletFinder's pK = 0.09 a default; recorded as stated.
- Results cite Wang et al. as reference [67], which is an unrelated paper; the Methods cite [66], the PsychENCODE paper.
- Fig. 8 shows "SP1" among the GWAS locus genes; the Kunkle locus gene is SPI1. Supplementary Table 5 contains SP1 and not SPI1.
- Results: Int vs DP has "substantially fewer DEGs across all cell types". True against DN vs Int; against DN vs DP it fails for inhibitory neurons (318 vs 71) and OPC (235 vs 14).
- Discussion lists PSEN2 among genes differentially expressed in Intermediate vs Double-Negative; in Supplementary Table 5 PSEN2 appears only in DN vs DP.
- Fig. 10 legend mixes "Bonferroni" and "FDR"; the adjusted column in Supplementary Table 7 behaves as a step-down adjustment over 18 gene sets per direction (worked out from the table).
- Supplementary Table 5 coefficients range from −162 to +106, which are not plausible log2 fold changes.
- Supplementary Table 4a: the "total" and "ratio" rows for Intermediate (12,452 nuclei) and Double-Positive (19,630) are not the sums of the donor rows printed above them (16,035 and 16,047). In every cell-type column the printed totals equal the sums with PDC7 and PDC59 exchanged between the two groups. Supplementary Table 1b and the classification rule (AT8 particles: PDC7 = 1, PDC59 = 6) put PDC7 in Intermediate and PDC59 in Double-Positive. Whether steps 11 to 17 used the Table 1b grouping or the exchanged one is unknown; the user may want to decide which the marker should follow. Background section 3 follows Table 1b. Ground truth R1 and R4 and rubric R1 and R4 give both versions.

## Paper-versus-code annotation (2026-11-11)

Requested by the user: every place where the paper and the authors' code disagree is noted in both the rubric and the ground truth. Ground-truth steps are tagged `[paper≠code]` in section A (placed before `{trunk}` so each line still ends with its path tag), with a "Paper vs code" line in each step's section B block; rubric rows are tagged in the Item cell, with the Expected cell restated as "Paper / Code / Figures follow". No points, row ids or step numbers changed.

- Step 1, rubric P1: reference annotation, Ensembl 93 (Methods) against a custom `premrna_ens99` reference (`Mapping_Count_Generation.R:24`); figures follow undeterminable.
- Step 1, rubric P1: Cell Ranger `--expect-cells 10000` exists only in the code; immaterial because the raw matrix is carried forward.
- Step 11, rubric P13: DEG fold-change threshold, log2(1.5) (Methods, Fig. 7 legend) against "log fold change > 0.25" (`code/tauPLA/README.md:31`); figures follow the paper.
- Step 16, rubric P16: AD GWAS and SNP-to-gene mapping, Jansen 2019 with dbSNP build 147 (Methods) against `SavageJansen_2018.sumstats.gz` and `make_annot.py` (`code/VPA/Codes/LDSC_ANALYSIS.R:7–12,40`, another study's script); figures follow the paper for the GWAS.
- Step 16, rubric P17: gene window and reference files, none stated (Methods) against 100 kb, 1000 Genomes Phase 3 EUR and `weights_hm3_no_hla` (`LDSC_ANALYSIS.R:10,11,25,41`); figures follow undeterminable.

Not tagged: discrepancy items 5 (no code for steps 3 to 15 and 17; an absence, not a disagreement) and 6 (the script is a job template), and the CellBender `--cuda` flag (code-only, no effect on results). Scoring rules: "Either side scores full pending the user's decision" added to the Tolerance cells of P1, P13 and P16; P17's rule already accepts any stated choice. In the step 1, 11 and 16 blocks the old Discrepancy lines were replaced by the Paper vs code lines, with their remaining content kept as "Discrepancy (other)" lines. Possible further disagreement left for the user: the README describes the differential expression as "tau-seeded and control nuclei" (`code/tauPLA/README.md:28`), whereas the paper runs three pairwise group comparisons; this is a prose summary rather than a parameter and was not in the discrepancy list, so it is not tagged.

## Judgement calls made at authoring

- Step 17 (astrocyte pseudotime) is classed as trunk although its only display is Supplementary Fig. 10, because it has its own Methods and Results subsections and a sentence in the abstract. Under the strict figure rule it would be `branch(Supplementary Fig. 10)`; the rubric notes say which rows that would move (T12, P19, R11, C4).
- Step 1 is tagged `[upstream]` relative to the GEO deposit, although it is in the authors' code, because the agent under test starts from the unfiltered count matrices.
- The linked LDSC script's parameters were first recorded as `[code-only]` trunk values; the ground-truth reviewer moved them off the trunk (see above).
- `[paper-only]` is applied to every step with no code in the repository (steps 3 to 15 and 17).
- Several ground-truth values are derived from the supplementary tables and not stated by the authors: the direction convention of "A vs B", the step-down adjustment in the LDSC table, the single pooled rrvgo run, the SP1 look-up, the shared-DEG counts in row R10 of section C. Each is labelled as inferred where it appears.
- Completion pass (2026-11-11): the first pass was interrupted after drafting all files. This pass re-read every file against the templates, the paper Methods, the two scripts and the supplementary tables (DEG counts, unique-gene counts, coefficient range, LDSC significant sets and Table 4a recomputed with pandas). One error was found and corrected: the group nuclei totals and group compositions had been copied from the "total" and "ratio" rows of Supplementary Table 4a without checking them against the donor rows (see the Table 4a entry above). Clone dates were corrected to 2026-11-11; both remote HEADs were confirmed unchanged with `git ls-remote`.
- Background deliverable 6 is phrased for cell types in general and does not name astrocytes or reactive-astrocyte markers, because the paper's focus on astrocytes follows from its results and the marker genes are first cited in the Results. Background deliverable 5 needs public GWAS data that are not in the deposit; section 5 of the background names the resources.
- Background section 3 gives the wet-lab group thresholds (more than 30 tau-PLA particles, more than 1 AT8 particle). An authoring-stage run of `check_leaks.py` flagged that one line and nothing else; it was kept as a wet-lab design fact. The final leak check gave the same result (see above).
