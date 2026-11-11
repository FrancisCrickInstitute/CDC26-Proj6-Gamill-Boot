# Review log: dharshini-2026-layer4-resilience

Authoring agent wrote the first draft (skill steps 2–6). The two reviewers ran as separate agents with fresh contexts; their reports are in `_review_background.md` and `_review_ground_truth.md`. A finishing pass then checked their changes, synced the rubric and ran the leak check (steps 7–8).

## Missing supplements and code

- Code archive not obtained. The paper's only code link is Zenodo DOI 10.5281/zenodo.18113528 (a snapshot of a GitHub repository whose name the paper does not give). zenodo.org was refused by the session's egress policy (403 on CONNECT, 2026-11-11). The ground truth is therefore derived from the text and Supplementary Data alone; every parameter the text omits is UNSPECIFIED. This is the largest single cause of UNSPECIFIED entries (seeds, Leiden resolution of the whole-data graph, hdWGCNA soft power and module settings, scCODA sampler settings, normalisation entering MAST). The CellProfiler pipelines the Methods mention are also in that repository but concern wet-lab image analysis.
- Source Data file (cited by every figure legend) not supplied. It holds per-donor values behind Figs 1, 3, 4, 5 and 7; not needed for parameters.
- Reporting Summary and peer-review file (MOESM13–14 per papers_index.md) not supplied; the Reporting Summary sometimes lists software versions.
- All ten Supplementary Data workbooks (MOESM3–12) and the Supplementary Information PDF (MOESM1) were supplied and used.
- The GSE263468 `.h5ad` was not opened; its description (424,528 × 61,541, counts plus normalised matrix, metadata columns, 7 major / ~51 fine labels) comes from `/home/claude/cdc/data_readme.md`. Whether it holds unspliced or total counts, and whether a pathology-group column exists, was not established.

## Equations typeset as images

None found. The two model formulas (scCODA formula, §Neuronal subtype proportion quantification; MAST `zlm` formula, §Differential gene expression analysis) converted as text.

## Background reviewer

Changes made (as reported):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1 (deliverable 4) | "...separately in BA9 and in BA17, after accounting for donor characteristics and technical factors; which subtypes..." | "...separately in BA9 and in BA17; which subtypes..." | 4 |
| 1 (deliverable 5) | "...in BA9 and in BA17, and a set of changes that are robust to the choice of statistical approach." | "...in BA9 and in BA17." | 3, 4 |
| 1 (deliverable 6) | "Which of those robust changes are shared..." | "Which of those changes are shared..." | 3, 4 |
| 1 (deliverable 7) | "...that distinguish a resilient L4 population from a prototypically vulnerable layer 2/3 population..." | "...that distinguish L4 excitatory populations from a prototypically vulnerable layer 2/3 population..." | 5 |
| 5 (State) | "Its 424,528 nuclei are the nuclei the authors retained after their own quality control, so empty droplets and the nuclei the authors removed for quality reasons are not in it." | "Empty droplets and the nuclei the authors removed for quality reasons are not in it." (the 424,528 dimension stays in the Contents line as a deposit property) | 5 |
| 5 (Cell-type labels) | "the object also carries the authors' labels (7 major types and about 51 finer subtypes and states)" | "the object also carries the authors' cell-type labels" | 5 |
| 5 (data-set table) | "Nuclei with low gene counts that the authors' QC removed" | "Nuclei the authors removed for quality reasons" | 2, 3 |
| 8 | "Cell-type proportions should be computed per donor and per region, not by pooling nuclei." | removed | 4 |
| 8 | "Disease effects on expression should account for nuclei from the same donor not being independent." | removed | 4 |

Gaps reported:

- Section 8 now holds a single line ("Results should be reported separately for BA9 and BA17"). The facts behind the two removed conventions (nuclei from one donor are not independent; proportions are compositional; sorted fractions differ in composition) remain in section 6. If the rubric marks the unit of analysis, consider whether section 8 should exist at all.
- Deliverable 5 no longer signals that the authors wanted a consensus set of changes; deliverable 6 now refers simply to "those changes". If the rubric marks agreement across several statistical approaches, the agent will not be told to seek it (intended).

Action on gaps: none filled. Neither gap stops the agent attempting a section-1 deliverable; every deliverable rests on GSE263468, which section 5 describes. Section 8 is kept as it stands. Rubric rows P9 (unit of composition analysis) and T13 (multi-method consensus) still score these choices; the agent must reach them unprompted.

Possible retrofitted prior knowledge, checked against where paper.md first cites each item:

| Item (background.md) | First cited in paper.md | Decision |
|---|---|---|
| §2 "Neuronal hyperexcitability is an early feature of AD in patients and in animal models (refs 52–54)." | Discussion (refs 52–54 first appear there, interpreting the KCNIP4 finding) | Removed |
| §2 "...is subdivided into 4a, 4b and 4c; L4c receives the main thalamic input from the lateral geniculate nucleus, whose terminals are VGLUT2-positive." | Results, §Identification of layer 4 excitatory neurons (refs 30–33), used to interpret the EYA4/KCNH8 in situ finding | Removed; the line of Gennari (Introduction, refs 17, 19) kept |
| §2 "Small neurons yield fewer transcripts per nucleus than large pyramidal neurons." and §6 "Small neurons (including L4 granule neurons) give fewer genes per nucleus ... quality filters based on gene counts can deplete them selectively." | Results, §Relative preservation of layer 4 ("since Ex5 neurons have smaller cell bodies and lower gene counts"), raised to test the composition finding. The Introduction says only that L4 neurons are small and granular | Both removed; "L4 neurons are small granular neurons" (Introduction) kept |

## Ground-truth reviewer

Additions and corrections (as reported; each checked against the cited source):

1. A, step 32 `[supplement-only]` {branch: Supp. Fig. 6a}: Pearson correlation of Ex5/Ex6/Ex7 across BA9/BA7/BA17, with B block. Source Supp. Fig. 6a legend. Confirmed.
2. A, step 33 `[paper-only]` {branch: Fig. 3c}: Ex5 marker conservation on a public mouse neocortex data set (ref. 28, Yao et al. 2021), with B block. Source Fig. 3c legend and panel text. Confirmed.
3. A, tags note defining `[supplement-only]` and `[paper-only]`. Confirmed.
4. B step 14 (scANVI): elbow-plot choice of epochs; validation by sensitivity/specificity and a Wilcoxon test on predicted labels. Source paper §Cell identity prediction using scANVI. Confirmed.
5. B step 20 (MAST): the Methods covariate sentence omits Assay, which the formula includes; Diagnostic line for the β_logUMI comparison. Sources paper §Differential gene expression analysis and Supp. Fig. 9b legend. Confirmed.
6. B step 25: Metascape ontology sources GO BP, KEGG, Reactome. Source Supp. Data 8 Content sheet (supp_files_index.md). Confirmed.
7. B, Seed lines added to 19 blocks; deterministic steps "not applicable", stochastic steps UNSPECIFIED. Confirmed.
8. C, R10 extended with BA17 subclass GLMM decreases (Pax6 p = 0.009, L6 IT p = 0.018, L5 IT p = 0.040, L6 IT Car3 p = 0.054). Source Supp. Fig. 7b legend. Confirmed against the legend; the reviewer's cross-check against Supp. Data 6 could not be repeated from the local text index.
9. C, new rows R21 (scANVI Ex5 counts in four external data sets; Results §Identification of layer 4), R22 (post-QC composition by group, region, sex, assay; Results, Fig. 1d panel text, Supp. Fig. 1c,d), R23 (subclass high-confidence DE counts; Supp. Fig. 10b panel text, approximate), R24 (Xenium), R25 (Visium QC: 1,336 of 1,383 genes, medians 221 genes and 392 UMIs per spot; paper §Spatial transcriptomics using Visium), R26 (step 32), R27 (step 33). All values confirmed.
10. D, Traceability: every supplement-sourced trunk parameter (steps 2, 9, 15, 20–22, 25) has a pointer from its trunk panel's Results sentence; nothing moved off the trunk. Confirmed.

Reverted: none.

Finishing-pass structural fix: B blocks for steps 10, 12–14, 17–19, 21–29 and 31 lacked an Input and/or Output line; these were added from the step's existing description and section C. Sections A–D are in template order and every A step has a B block.

Items not resolved (as reported):

- Code: Zenodo 10.5281/zenodo.18113528 could not be fetched (egress policy) and the paper names no repository; no code-only steps, code line citations or seeds.
- Counts layer and normalisation entering MAST; pyDESeq2 covariates; whether the deposited `.h5ad` counts are unspliced or total (the `.h5ad` was not opened).
- Minimum-gene filter for trunk composition (300 vs 500): Methods and Results/Supp. Data 5 disagree; left with a marker tolerance.
- How the hdWGCNA top-50 criterion is matched to stage in the high-confidence definition; hdWGCNA soft power, minimum module size and deepSplit.
- Method used to assign BICCN subclass labels (steps 10, 18, 29).
- Fig. 5d UpSet intersection counts: panel text too garbled to transcribe.
- GLMM donor random intercept with one observation per donor per region (identifiability).
- Source Data file, Reporting Summary and peer-review file not available.

Verdict (as reported): sufficient to reproduce. The trunk from the deposited post-QC object through composition, DE, high-confidence integration, enrichment and the Ex2/Ex5 comparison is recorded at decision level with parameters and sources; the open items limit numeric agreement, not the ability to repeat or mark the analysis.

## Leak check

`check_leaks.py` on the final background.md. First run flagged 5 lines; one was a genuine leak and was removed; 4 remain, all accepted.

| Line (first run) | Flag | Decision |
|---|---|---|
| L15 "Genes associated with resilience should be upregulated in resilient neurons, particularly at early stages of pathology and in BA17." | "upregulated" | Removed. The paper states no such prior hypothesis; the sentence restates the direction-of-change results (ground-truth R13, R18). The region-stage hypothesis on the line before it is stated in Results before the DE analysis ("we expect that gene expression changes observed in late-stage BA17 will be concordant with those seen in early-stage BA9") and stays. |
| L68 "...nuclei enriched for neurons (NeuN-positive)" | "enriched for" | Kept: describes the FANS sorting gate (wet lab). |
| L127 "...Donors with large infarcts, haemorrhage, tumour ... were excluded." | "were excluded" | Kept: donor selection at tissue collection, not an analysis step. |
| L141 "one AnnData (`.h5ad`) file of about 28.7 GB..." | tool: AnnData | Kept: the file format of the deposit. |
| L169 "The NeuN-sorted fraction is enriched for neurons; ..." | "enriched for" | Kept: property of the sorted fraction. |

Lines still flagged (accepted): 4.

## UNSPECIFIED parameters

76 UNSPECIFIED markers in the final ground_truth.md (by step, from section B):

- Step 0: whether the deposited counts are unspliced or total.
- Step 1: barcode/technology settings for Drop-seq and 10x v2/v3 in kb.
- Step 2: DropletUtils version; niters, retain; seed.
- Step 3: expected doublet rate, pN, pK, PCs; seed (stated version "4.2" doubtful).
- Step 4: Scanpy version; normalisation target sum and log; HVG flavour and other HVG parameters; whole-data Leiden resolution; covariate regression; seed.
- Step 5: Harmony theta, lambda, iterations; seed.
- Step 6: Scanpy version; seed.
- Step 7: Scanpy version; maximum genes/UMIs (none stated).
- Step 8: Scanpy version; WCSS criterion; subclustering n_neighbors; seed.
- Step 9: Scanpy version; rule for picking the 7–10 genes of each gene set.
- Step 10: method of assigning BICCN subclass labels; all parameters.
- Step 11: Scanpy version; seed.
- Step 12: tool; which sorted fraction underlies major-type fractions.
- Step 13: tool.
- Step 14: final number of epochs; validation thresholds; n_hidden, learning rate; seed.
- Step 15: scCODA sampler, number of samples, burn-in, priors; seed.
- Step 16: FDR method and family; handling of zero fractions.
- Step 17: HMC step size; seed.
- Step 18: label-assignment method for BICCN subclasses; seed.
- Step 19: seed.
- Step 20: counts layer and normalisation; covariate scaling and total_counts transformation.
- Step 21: sampling with or without replacement; seed.
- Step 22: design covariates; log2FC threshold.
- Step 23: Harmony variables on metacells; soft power, network type, minimum module size, deepSplit, merge height; seed.
- Step 24: tool; whether direction agreement across methods was required; how the hdWGCNA criterion maps to stage.
- Step 25: Metascape version; Enrichr libraries; pathway z-score formula.
- Step 26: Cytoscape version.
- Step 27: g:Profiler version; rule defining "candidate resilient module".
- Step 29: seed.
- Step 30: seed.
- Step 31: Space Ranger and Stereoscope versions; seed.
- Step 32: tool and version; gene set and expression summary.
- Step 33: tool and version; all settings other than the genes; seed.

## Paper-versus-code discrepancies

No code was available, so these are internal inconsistencies between the paper text, figure legends and Supplementary Data.

- Nuclei count: Methods says 665,407 after empty-droplet removal; Results and Fig. 1a say 655,407 profiled. The 424,528 post-QC total is consistent throughout.
- Minimum genes for composition (steps 15–16): Methods restricts composition to nuclei with ≥ 500 genes; Results presents the ≥ 500-gene analysis as a separate robustness check with BICCN subclass labels (Supp. Fig. 7), and Supp. Data 5 calls the main sheets "all nuclei". Fig. 4 appears to follow the Results (main data, 300-gene minimum).
- Donor counts in Fig. 4 legend (BA9 17/10/15; BA17 7/5/12) are full cohort counts; Supp. Data 4 lists BA9 15/10/15 and BA17 4/5/12 after excluding donor-regions with < 500 nuclei. Which donors entered Fig. 4 is unclear.
- Supp. Fig. 7b legend quotes BA9 L4 IT p = 0.03, FDR = 0.09 "in advanced AD"; in Supp. Data 6 these numbers belong to the High vs Int coefficient, while High vs Low is p = 0.015, FDR = 0.25. The figure legend follows High vs Int.
- Supp. Data 7, sheet BA17_Late_subclass, duplicates BA9_Late_subclass with reversed signs, identical p-values and "BA9" column headers: apparently a copying error; BA17 late subclass DE results are therefore not available.
- DE covariates: the Discussion says APOE was modelled in DE, but the MAST formula has no APOE term; the Methods sentence after the formula omits Assay, which the formula includes; the KCNIP4 model in Results lists assay, sex, RIN and total counts (no age). The formula is taken as authoritative.
- Pseudobulk: "log normalization" before building a DESeq2 object is inconsistent with DESeq2's count model.
- GLMM: a donor random intercept with one observation per donor per region-specific model is not identifiable.
- Version strings: Scanpy "version 3.9.1" is a Python version; Harmony "v1.2.2769" and DoubletFinder "4.2" do not match known release numbering; scANVI "version 1.0" probably means scvi-tools 1.0.
- scANVI external labelling: Methods lists five public data sets, Results four.
