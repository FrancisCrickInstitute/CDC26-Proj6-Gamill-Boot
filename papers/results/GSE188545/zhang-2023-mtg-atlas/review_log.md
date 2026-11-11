# Review log: zhang-2023-mtg-atlas

Authoring agent (skill steps 2–6), then two independent reviewers (background and ground truth), then the orchestrator's verification pass (skill steps 7–8). No analysis code exists, so nothing from code/ was read or run.

## Missing supplements
- **Supplementary Figures 1–6** are cited for analysis results (Supp. Fig. 1: major cell-type annotation markers, cited by the Methods for annotation; Supp. Fig. 3: neuronal composition by sex, and, by the text's numbering, MERTK LocusZoom (3b) and UTMOST (3c), which are probably Supp. Fig. 5b–c; Supp. Fig. 4: astrocyte reactivity by sex; Supp. Fig. 5a: MAGMA for MG0; Supp. Fig. 6: AXL/MERTK expression). The supplied supplement (media-2.pdf) contains Supplementary Tables 1–6 only. No Supplementary Methods or Note exists or is cited.
- **No code.** The Data availability statement says code "is available at github.com" with no repository URL (checked in the PDF text layer). No repository cloned; see code/SOURCES.md. Every analysis parameter not in the text is therefore UNSPECIFIED.
- No other supplementary files (supp_files_index.md lists none).

## Equations not converted
None. The paper contains no typeset equations.

## Background reviewer

Changes made by the reviewer (applied as given):

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1 (hypotheses) | "Sex-specific cellular programmes found in the tissue might point to genes..." | "Any sex-specific cellular programmes in the tissue might point to genes..." | 5 |
| 1 (deliverable 3) | "which of them change in abundance with AD, and the molecular identity of the most affected ones" | "which of them, if any, change in abundance with AD, and the molecular identity of any that do" | 5 |
| 1 (deliverable 6) | "which of them are associated with AD in a sex-dependent way" | "whether any of them are associated with AD and whether that association differs by sex" | 5 |
| 1 (closing paragraph) | "The authors went on to relate the sex-specific microglial gene sets to sex-stratified genome-wide association data and to a published prefrontal cortex dataset" | "The study also related its findings to sex-stratified genome-wide association data and to a published prefrontal cortex dataset" | 3, 5 |
| 7 | "Cell-type annotation of single-nucleus data from human cortex: neuronal nuclei carry..." | "In single-nucleus data from human cortex, neuronal nuclei carry..." | 3 |
| 8 | "Cell-type proportions should be reported per donor, and AD-versus-control comparisons of proportions made across donors." | "Cell-type proportions should be reported per donor." | 4 |

Possible retrofitted prior knowledge, as flagged by the reviewer:

- Section 7, microglia paragraph: "A published single-nucleus study of AD prefrontal cortex (Mathys et al., Nature 2019) reported microglial subpopulations including one enriched in AD and in female donors", together with the Hanamsagar et al. 2017 sentence on male vs female microglial maturity. With deliverable 6 asking for sex-dependent AD-associated microglial subpopulations, this may be the paper's microglial conclusion in disguise if it was cited in Results/Discussion rather than the Introduction.
- Section 7, "Sex and AD genetics": the specific gene lists (BIN1, MS4A6A, DNAJA2, FERMT2; FAM193B, C2orf47, TYW5; GRID1, RIOK3, MCPH1, ZBTB7C). If any of these are the genes the paper links its sex-specific microglial gene sets to, this paragraph leaks the result. Check against where the citations appear in the paper.
- Section 1, deliverable 3 and section 7 RORB paragraph: naming RORB excitatory neurons as the comparison point is reasonable if from the Introduction, but would point at the answer if the paper's affected subpopulation is RORB-expressing and the Leng et al. citation first appears in Results.

Gaps and notes, as reported by the reviewer:

- Section 5 mentions GTEx v8 expression and eQTL resources as "not provided"; this implies the authors performed an eQTL-linked analysis. It belongs to the non-deliverable genetics part, so left in, but the orchestrator may prefer to drop the eQTL mention.
- Section 6 states one AD library has far lower genes/UMIs per nucleus; kept as a property of the deposit (no threshold given).
- Deposit carries no sex; deliverables 5-7 require sex but the file gives no way to link donors to GEO samples beyond "recovered by other means". This is stated, not filled.
- Discrepancy between 17 donors in the table and 18 in the text remains unresolved (as in source).

No further method or result content found

What was done about the flagged prior knowledge (first citation checked in paper.md):
- Mathys et al. 2019 microglial subpopulation enriched in AD and in female donors (ref. 45): first cited in Results ("AD-associated and female-specific cellular subpopulations and gene sets in microglia"), where it is used to support the paper's own female-specific microglial finding. Sentence removed from section 7. The other Mathys 2019 mentions (section 5 data description; section 7 neuronal-vulnerability paragraph, ref. 43) stay.
- Hanamsagar et al. 2017 (ref. 36): first cited in the Introduction. Kept.
- Fan et al. 2020 (ref. 17) and Prokopenko et al. 2020 (ref. 16) gene lists: first cited in the Introduction. Kept.
- Leng et al. 2021 / RORB (refs 42, 43): first cited in Results, in the sentence that sets up the RORB/CDH9 comparison before the finding is reported (boundary.md allows a Results sentence that motivates a step). Kept in section 7 and in deliverable 3. The marker may wish to note that this points the agent at RORB.

What was done about the gaps:
- 17 versus 18 donors: the section 3 note was wrong. Supplementary Table 1 has 18 rows (9 AD: 4 F, 5 M; 9 control: 4 F, 5 M), which matches the text. The note was corrected and now records the Braak mismatch between text and table instead (supplement.md Supplementary Table 1; paper Results ¶1).
- No sex in the deposit (deliverables 5–7): filled with a situation-only fact. Added the per-donor median genes and UMIs per nucleus from Supplementary Table 1 ("Sample Information and Sequencing QC") as two columns of the section 3 sample table, so that deposited libraries can be compared with the donor table. These are per-library descriptive values, not analysis thresholds or results.
- GTEx v8 eQTL mention in section 5: left in (data description of a non-deliverable part).
- Low-quality AD library in section 6: left as written.

## Ground-truth reviewer

Additions and corrections, as reported:

| Section | Item | Source |
|---|---|---|
| B Step 0 | Corrected "17 (Supplementary Table 1 rows)": the table has 18 rows (HCF1–4, ADF1–4, HCM1–5, ADM1–5 = 9 AD / 9 HC, 8 F / 10 M), which matches the text | supplement.md Supplementary Table 1 (18 rows counted) |
| B Step 0 | Added the low-quality AD sample flagged in the deposit, possibly ADF1 (the mapping is not stated), and noted that the 81,975 barcodes are pre-QC | data_readme.md (GSE188545 row; Practical caveats) |
| B Step 0 | Added the Braak inconsistency: the text says AD donors are V/VI, but the table lists ADF1 and ADF2 at IV+ and ADM2 at IV | paper Results ¶1; Supplementary Table 1 |
| B Step 0 | Added the Figure: and Path: lines | template |
| B Step 3 | Trunk/branch fix: removed the 2,000-feature inference (from Supplementary Table 6) from integration. It is now UNSPECIFIED, pointing to step 19 | Table 6 is cited only from the microglia Results paragraph |
| B Step 6 | Added Seurat version UNSPECIFIED with its version source, the top-3 ranking UNSPECIFIED, and Seed | paper §Methods "Single cell data analysis" |
| B Step 7 | Noted that the parsed table rows sum to 3,013 against 3,015 in the text | Supplementary Table 2 (re-parsed: Astro 694, MG 743, Oligo 714, OPC 289, ExN 385, InN 188) |
| B Step 8 | Pathway ranking is −log(p), inferred from table order. Added Seed | Supplementary Table 3 |
| B Step 9 | Added the unit: per-donor percentage of all nuclei. Added Seed | Fig. 3c and Fig. 4c legends |
| B Step 11 | Added Tool (UNSPECIFIED), Input and Seed | Fig. 2c; Results |
| B Step 12 | New inferred parameter: Bonferroni over ~38,200 features, so the neuronal markers were run on the RNA assay (unlike the 2,000-feature microglial markers). Sampled rows have p_adj/p ≈ 38,150–38,300 (PNCK, PRB2, DSCAM, DOK6). The logFC floor could not be confirmed because the table was garbled in conversion. Added Seed | Supplementary Table 4, cited by the Fig. 2d Results sentence |
| B Step 14 | df = 4 implies nknots = 5 if associationTest was used on one lineage (df = nknots − 1; the default is 6). Recorded as an inference. The table holds 2,535 genes with p up to 0.58, so it is not significance-filtered | Supplementary Table 5 (parsed) |
| B Step 15 | Added Tool, Input, Parameters (UNSPECIFIED) and Seed | Fig. 2h legend |
| B Step 16 | Added the tool/route UNSPECIFIED and Seed | Fig. 2i legend |
| B Step 17 | Added re-integration UNSPECIFIED, the "ns" source and Seed | Fig. 3c legend |
| B Step 18 | Added Tool, Input, Model/reference (Liddelow 2017, ref. 44) and Seed | Fig. 3d–f legends; Results |
| B Step 19 | Noted that the 0.25 log2FC floor equals Seurat's FindAllMarkers default (it may be a default rather than a choice) | Supplementary Table 6 (min avg_log2FC 0.2501; p_adj/p = 2000.0 across 1,043 rows; cluster counts confirmed) |
| B Step 20 | Added Tool, Input (four sex × diagnosis groups), gene selection, test UNSPECIFIED and Seed | Fig. 4f legend; Results |
| B Step 21 | Added Input (Mathys 2019, ref. 45), parameter list and Seed | Results; Fig. 4g legend |
| B Step 22 | Added Input (Fig. 4h panel title from OCR) and Seed | Fig. 4h |
| B Step 23 | Added Tool version UNSPECIFIED, the observed-PFC-proportion comparison and Seed | Results |
| B Step 24 | Added Output, sex covariate in the overall GWAS UNSPECIFIED, Model/reference [ADGC] and Seed | Results (MERTK section) |
| B Step 25 | Added the MG0 result location (Supp. Fig. 5a) and Seed | Results |
| B Step 26 | Added Tool (LocusZoom, version UNSPECIFIED), Input, Parameters and Seed | Results |
| B Step 27 | Added Tool version (GTEx v8 models; UTMOST version UNSPECIFIED), Input, Bonferroni denominator UNSPECIFIED and Seed | paper §Methods "GWAS analysis"; Results |
| B Step 28 | Added Tool (UNSPECIFIED), eQTL set, brain-vs-other grouping, Model/reference (GTEx v8) and Seed | Results; Fig. 5c–f legends |
| B Step 29 | Added Tool, Input, test UNSPECIFIED and Seed | Discussion |
| C | Added R22 (donor cohort), R23 (MG subcluster marker counts), R24 (tradeSeq gene count and top Wald statistics) and R25 (GWAS cohort sizes) | Supplementary Tables 1, 5, 6; Results |
| D | Traceability: recorded the step 3 move and the step 12 addition | — |

Unresolved items, as reported:

- **QC thresholds, integration parameters, PCs, clustering resolutions, DE test and the GSEA and CIBERSORTx settings.** None of these is in the paper or the Supplementary Tables, and there is no code. Data availability says only "github.com", with no URL.
- **Supplementary Figures 1–6** (annotation, by-sex composition, LocusZoom/UTMOST, MAGMA MG0, AXL/MERTK). They are cited but not supplied.
- **Which 12 of the 18 donors are on GEO, and why the deposit has 33,538 features against the ~38,200 implied by the analysis.** Nothing in the deposit or the paper states either.
- **The DE correction.** The Fig. 1e legend says FDR, but the tables are Bonferroni. Both are recorded, and the tables follow Bonferroni.
- **The PFC female-specific cluster.** The text says Mic1 and the Fig. 4h legend says Mic3.
- **The criterion for calling MG0/MG4/MG7 "female-specific".** It appears to be visual only.
- **The Supplementary Table 4 logFC cut-off.** The table was too garbled in conversion to confirm it.

Verdict, as reported: **Insufficient: no code.** The paper does not report the nucleus QC thresholds, the integration, PCA and clustering parameters, the subclustering resolutions or the DE test, and the GEO deposit holds only 12 of the 18 donors with a different feature set from the one analysed. An analyst can follow the decision-level workflow and be scored on the qualitative and count results in C, but cannot rebuild the same clusters or DEG counts.

Verification of the additions against their sources:
- Supplementary Table 1: 18 rows confirmed; Braak values confirmed (ADF1, ADF2 IV+; ADM2 IV). Also found that two controls (HCF1 II/III, HCM2 III) sit outside the text's 0–I/II range; added to step 0.
- Supplementary Table 2: per-type counts re-parsed and confirmed (Astro 694, MG 743, Oligo 714, OPC 289, ExN 385, InN 188; 3,013 in total).
- Supplementary Table 4: Bonferroni ratios confirmed for PNCK, PRB2, DSCAM and DOK6; the range is about 38,150–38,330 (DOK6 InN3 gives about 38,330), so the step 12 range was widened from 38,300.
- Supplementary Table 5: 2,535 rows with df = 4, maximum p 0.58, confirmed.
- Supplementary Table 6: per-cluster counts, minimum avg_log2FC 0.2501, no negative values and a ratio of about 2,000 confirmed. The report's total of 1,043 rows is an arithmetic slip: the per-cluster counts sum to 1,143. Not carried into ground_truth.md.
- Paper text: Mic1 (Results) vs Mic3 (Fig. 4h legend); covariates age + first 10 genetic PCs; "UTMOST v8"; GTEx v8; Bonferroni 0.05 / genes per cluster (Fig. 5 legend); Fig. 3c and 4c legends "in all brain cells in each individual"; ADGC sample sizes; "github.com" with no URL. All confirmed.
- data_readme.md (collection-level file, /home/claude/cdc/data_readme.md): GSE188545 row ("One low-quality AD sample") and the pre-QC caveat confirmed.

Reverted changes: none.

Structural fixes after the review: Tool, Input, Output, Parameters and Seed lines added to step 0; Input lines added to steps 6, 12 and 16; Input and Output lines added to step 23; the step 0 inconsistency list put in (a)–(c) order. Sections A–D are in template order and every A step has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines. No parameter holds a bare tool default (the 0.25 marker floor at step 19 is a table-derived value, noted as equal to the Seurat default).

## Leak check

Final run of check_leaks.py on background.md (after all edits): 0 lines flagged. No line needed a decision. The author's pre-review run also flagged 0 lines.

## UNSPECIFIED parameters

102 UNSPECIFIED markers in section B of the final ground_truth.md (some lines group several parameters). By step:
- Step 1 (Cell Ranger, upstream; 2): annotation release behind the custom pre-mRNA reference; expected/forced cells.
- Step 2 (QC; 6): Seurat version; min genes; max genes/UMIs; max mitochondrial fraction; min cells per gene; doublet handling.
- Step 3 (integration; 6): version; normalisation method; number of integration features; dims; k.anchor, k.filter, reference donors; seed.
- Step 4 (joint clustering; 6): version; PCs; neighbours; algorithm and resolution; UMAP parameters; seed.
- Step 5 (annotation; 1): criterion for "Undef".
- Step 6 (major-type markers; 4): function and test; version; test, logFC threshold, min.pct; top-three ranking.
- Step 7 (DE; 4): version; statistical test; covariates; min.pct.
- Step 8 (IPA; 2): version; background gene set.
- Step 9 (proportions; 3): test for other types; sidedness; correction.
- Step 10 (neuron re-clustering; 4): version; re-integration; PCs, k, resolution; seed.
- Step 11 (neuron composition; 4): tool; version; denominator; test.
- Step 12 (neuron markers; 3): test; logFC threshold; min.pct.
- Step 13 (Slingshot; 5): version; reduced dimensions; start cluster; end cluster; seed.
- Step 14 (tradeSeq; 5): version; number of knots; genes tested; threshold and correction; seed.
- Step 15 (RORB/CDH9; 3): package and version; expression slot; "RORB-negative" threshold.
- Step 16 (Allen alignment; 4): method; number of top markers; atlas release; tool.
- Step 17 (astrocyte re-clustering; 5): version; PCs and resolution; re-integration; proportion test; seed.
- Step 18 (reactive markers; 2): version; test.
- Step 19 (microglia re-clustering; 5): version; resolution; female-specific criterion and test; marker test; seed.
- Step 20 (dot plot; 2): package and version; test.
- Step 21 (PFC reanalysis, branch; 4): tool; annotation source; all parameters; seed.
- Step 22 (GSEA, branch; 3): implementation and version; ranking metric, set size, permutations; seed.
- Step 23 (CIBERSORTx, branch; 4): bulk dataset (input); version; bulk dataset, signature matrix, test; seed.
- Step 24 (BOLT-LMM; 4): version; sex covariate in overall GWAS; imputation panel and genotype QC; seed.
- Step 25 (MAGMA; 3): version; marker genes per set; gene window and LD reference.
- Step 26 (LocusZoom, branch; 2): version; LD population and window.
- Step 27 (UTMOST, branch; 2): UTMOST version; Bonferroni denominator.
- Step 28 (eQTL concordance; 2): tool; correlation statistic and test.
- Step 29 (AXL/MERTK, branch; 2): tool; test.

## Paper-versus-code discrepancies
No code, so no paper-versus-code comparison is possible. Internal and paper-versus-deposit inconsistencies instead:
- **Donor numbers.** Text and Supplementary Table 1 agree: 18 donors (9 AD, 9 control; 8 F, 10 M). GEO GSE188545 has 12 samples (6 AD, 6 control), with no mapping to Supp. Table 1 donors and no sex. Figures report "18 individuals". Figures follow the 18 donors.
- **Feature set.** GEO matrices have 33,538 genes (the standard 10x GRCh38 gene set), but the paper says a custom GRCh38 pre-mRNA reference was used, and the Bonferroni denominator in Supp. Table 2 implies ~38,224 features in the analysed matrix. The deposited matrices may not be the exact matrices analysed.
- **DE correction.** Fig. 1e legend says "FDR corrected"; Supp. Table 2 adjusted p-values are p × ~38,224 (Bonferroni). Tables follow Bonferroni; the text total of 3,015 DEGs matches the table rows (3,013 parsed).
- **PFC female-specific cluster.** Text names Mic1 as the AD- and female-specific PFC cluster; Fig. 4h legend says MG4 correlates with Mic3. Fig. 4g legend copies the MTG microglia count (7,874 from 18 individuals) for the PFC data.
- **Supplementary figure numbering.** Text cites Supp. Fig. 3b–c for MERTK LocusZoom and UTMOST, though Supp. Fig. 3 is neuronal composition by sex; probably Supp. Fig. 5b–c.
- **Braak stage.** Text says AD donors are Braak V/VI and controls 0–I/II; Supp. Table 1 lists ADF1 and ADF2 at IV+, ADM2 at IV, HCF1 at II/III and HCM2 at III.
- **Microglial subcluster composition.** Supp. Table 6 shows MG6 and MG9 with oligodendrocyte markers and MG8 with neuronal markers; the paper does not discuss contamination or doublets.

## GEO sample records (2026-11-11)
Source: GEO GSE188545 sample records (SOFT text), read 2026-11-11. Prompted by the user's question whether the GEO library IDs or column values could replace the per-donor sequencing QC values for matching libraries to donors.
- Findings: 12 samples, GSM5685287–GSM5685298, titled AD02MTG, AD12MTG, AD30MTG, AD04MTG, AD16MTG, AD17MTG, HC14MTG, HC19MTG, HC35MTG, HC03MTG, HC07MTG, HC37MTG. All share "sample type: total brain nuclei", "tissue: middle temporal gyrus", "state: postmortem" and the description "single nucleus RNA sequencing". No sex, age, Braak or donor field. The GEO numbering does not match the paper's donor IDs (HCF1–4, ADF1–4, HCM1–5, ADM1–5), and neither paper.md nor supplement.md contains any GEO-style ID or GSM accession (searched), so the libraries cannot be linked to Supplementary Table 1 rows. Answer to the user's question: the GEO IDs give diagnosis per library but cannot be used to identify donors or sex.
- background.md: removed the per-donor median genes and median UMIs columns from the section 3 donor table (they partly revealed per-donor sequencing quality and were the only route to a guessed donor match); kept the rest of the 18-donor table and relabelled it as the paper's donors. Added a GEO sample table (GSM, title, group from the AD/HC prefix) to section 5, stating that diagnosis comes from the title, GEO has no sex, age or donor link, the numbering differs from the paper's, and which six donors are undeposited is unknown. Section 6: the low-quality AD library is now described only as a property of the deposit (from inspection, data_readme.md), with the Supp. Table 1-derived numbers removed; the sex note no longer hints at how to recover sex.
- ground_truth.md: step 0 workflow line and parameter record now carry the GEO sample records; added a step 0 Discrepancy line (paper versus deposit; no code exists, so no paper-versus-code comparison).
- rubric.md: added rule S for rows needing per-library sex (T10, R15, R16, R22, C3, and the sex parts of C1 and C2): full for inferring sex from the data with justification, half for declining with the correct reason, zero for an assumed mapping to Supp. Table 1 or an unjustified assignment. T10's tolerance rewritten to match. Added notes that 18-donor results can be compared only in direction with a 12-library reanalysis, that donor covariates are not attachable and not required, and that there is no code. Points and row ids unchanged.
- Leak check re-run on background.md after the edits: 0 lines flagged.
