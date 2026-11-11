# Review log: jiang-2022-il1rl1-sst2

The first draft was written by the authoring agent (skill steps 2–6). Both reviewer passes were run as separate agents. Their reports are in `_review_background.md` and `_review_ground_truth.md`. The finishing pass (steps 7 and 8) checked their changes, synced the rubric and ran the leak check.

## Missing supplements
- **Source Data files** for Fig. 3, Fig. 6 and Extended Data Fig. 8 were not supplied. They probably hold the per-donor endothelial and microglial summaries, the 1,639-gene list and the GO tables.
- **Per-donor input tables** read by `4_Brain_snRNAseq_analysis.R` are not in the repository:
  - `Brain_snRNAseq_ECs_sST2_CLDN5_expression_proportion_per_ID.txt`
  - `Brain_snRNAseq_Microglial_transcriptome_expression_proportion_per_ID.txt`
  - the bubble-plot and volcano-plot input tables

  How the per-donor summaries were computed is therefore UNSPECIFIED.
- **Supplementary Video 1** is wet-lab and not needed.
- Supplementary Tables 1–9 and Supplementary Data 1–4 were supplied (supplement.md and MOESM3 xlsx). No Supplementary Note covers the snRNA-seq analysis. The paper defers QC and cell-type identification to ref. 44 (Lau et al. 2020), whose Methods are in the sibling directory.

## Equations typeset as images
- None found. The paper has no displayed equations.

## Code
- https://github.com/yjiangah/sST2-in-AD was cloned shallow at the default-branch HEAD, 08b712bf (2026-11-11). The paper does not pin a commit.
- The snRNA-seq script is a template. It loads 3 example samples, uses the undefined `my_data` at line 145, and builds its per-donor tables outside the repository. It cannot reproduce the figures as written. Nothing in `code/` was executed.

## Sample-table linkage (made by the authoring agent; removed 2026-11-11, see "Unverified genotype linkage removed")
- GEO/Lau donor IDs (AD1 … NC18) were linked to the rs1921622 genotypes in this paper's Supplementary Data 1, which uses different IDs (AD1–AD102, HC1–HC11). The link is an exact match on age, sex, PMD and *APOE* genotype.
  - All 12 AD donors matched one row each.
  - NC7 matched HC7 and NC18 matched HC10.
  - NC11 matched both HC5 and HC8, which have the same genotype (2).
  - Six controls matched no row.
- The genotype coding (0/1/2 = number of A alleles) was inferred. It fits the Fig. 6a female counts better than the reverse coding.
- That the GEO sample titles follow the Lau IDs was not checked against the deposit.
- The linkage is in background.md §3 and was kept. Without it, no genotype deliverable can be attempted from GSE157827.

## Background reviewer

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 1, deliverable 3 | "in the cell type that expresses it" | "in the cell type or types that express it" | 5 (singular presupposes the deliverable 2 result: one expressing cell type) |
| 1, deliverable 3 | ", allowing for the donor characteristics in section 3" | removed (donor characteristics still listed in section 3) | 4 (implies covariate adjustment in the model) |
| 8 | "Donors, not nuclei, are the independent units for any comparison between genotypes or diagnoses." | removed | 4 (unit of analysis) |

Gaps reported by the reviewer: none needing a fill. With the unit-of-analysis bullet removed, section 8 still asks for donor and nucleus counts per comparison and for how multiple testing was handled; the choice of unit is left to the agent.

Action on gaps: none. No situation-only facts were added to background.md.

Possible retrofitted prior knowledge, checked against where paper.md first cites each item:

| Item (background §) | First citation in paper.md | Decision |
|---|---|---|
| ST2L expressed by microglia (Yasuoka et al. 2011, ref. 23), §7 | Introduction (paper.md line 40) | Kept |
| Activated/disease-associated microglial programme and homeostatic genes (Keren-Shaul, Mathys, Zhou, Frigerio; refs 55, 53, 54, 4), §7 | Ref. 4 in the Introduction (line 30, refs 3–5). Refs 53–55 first in the Results sentence that motivates the candidate-gene readout before it is done ("Therefore, we investigated whether these genes are associated with rs1921622", line 120) | Kept. The motivating-sentence exception in boundary.md applies. The background list is wider than the paper's headline genes (it adds *AXL*, *TYROBP*, *LPL*, *CST7*), and deliverable 5 depends on it |
| Thrupp et al. 2020 (ref. 56), §6 | The same motivating Results sentence (line 120). Not cited in the Discussion to explain a finding | Kept |
| Data generators' marker set (*AQP4*, *CLDN5*, *CAMK2A*, *GAD1*, *C3*, *MBP*; Lau et al. 2020), §7 | Prior publication of the dataset (ref. 44). The authors' code uses a different marker panel | Kept |
| rs1921622 as the main sST2 determinant and the female *APOE*-ε4 subgroup, §1 | Earlier parts of the same study. Kept by the reviewer as necessary scope; gives no snRNA-seq result | Kept |

## Ground-truth reviewer

Additions and corrections, each checked against its cited source:

1. Steps 1 and 2 retagged from [paper-only] to [upstream]. Confirmed: the script loads per-sample `outs/` (code:13,18,23) and reads the `SOLUBLEST2` feature (code:107,115), which exists only in the modified reference (paper §Methods, line 283). Kept.
2. Step 10b (endothelial dot plot, Fig. 3d) added to A and B. Confirmed: code:128–140, input file at code:130, aesthetics at code:133–136; ggplot2 3.2.1 in the Reporting Summary and Methods (line 337). Kept.
3. Step 10: multiple-testing correction changed to UNSPECIFIED; "FDR < 0.05" significance level and a Discrepancy line added. Confirmed: Methods line 283 says "The level of significance was set at an FDR < 0.05"; code:122–125 applies no correction. Kept.
4. Step 8: `split.by = "orig.ident"` splits by carrier status (code:16,21,26,107). Fig. 3c shows sST2 and *CLDN5* in three genotype groups. Confirmed: the Fig. 3c,d legend (line 124) and the figure text (G/G, G/A, A/A, line 141). Kept.
5. Step 12: volcano-label and covariate Discrepancy lines. Confirmed: the Fig. 6 legend (line 202) says the top five genes each way are labelled and ends "adjusted for age and PMD" after panels a–d; code:182 labels genes with −log10 FDR > 10. Kept.
6. Step 14: the second marker set (#) recorded with its referent UNSPECIFIED. Confirmed in the Fig. 6 legend. Kept.
7. Steps 5 and 6: UNSPECIFIED entries now name the tool default without recording it as a value. Kept.
8. C: R3 and C1 now cite step 10b. Kept.
9. D: record of the check that no trunk parameter is sourced from the supplement or an Extended Data legend. Kept.

No change was reverted.

Changes made in the finishing pass to meet the template: Input and Output lines were added to the B blocks for steps 5–15, and Input, Output, Parameters and Seed lines to the context blocks for steps 16–22. Seed lines were added to steps 4, 7, 9, 11, 13 and 15. Step 7 gained a Parameters line, and its annotation rule is recorded as UNSPECIFIED. Steps 5 and 6 gained version sources. Sections A to D are in order. Every A step has a B block with Tool, Figure, Path, Input, Output, Parameters and Seed lines; Step 0 follows the template's own Input layout. No parameter holds a bare tool default.

Could not resolve (as reported):
- The per-donor summary statistic and positivity threshold for steps 9 and 12, and the SNP coding (additive or carrier) for steps 10 and 12. The aggregation tables are not in the repository or the supplementary files.
- The multiple-testing method for step 12 (FDR named; method not given).
- Whether SoupX (code-only) and the code's QC (< 10 % mitochondrial) or the Lau 2020 QC and integration produced the figures. The 169,496 total matches Lau 2020, but there is no Source Data to confirm.
- The "eight female" individuals against the eight ε4 carriers of both sexes for step 12, and so whether the AD_diagnosis and SEX covariates were estimable.
- The volcano labelling rule and how the Fig. 3c *CLDN5* and three-genotype panels were drawn.
- Versions of SoupX and DAVID; DAVID background and category; base GTF release; Cell Ranger count options; seeds (none set in code).
- Step 15 (ED Fig. 8): no code, and "normalized effect size" is not defined; CSF sST2 per donor is not public.

Verdict (as reported): insufficient. The trunk cannot be repeated to the published numbers. The per-donor aggregation (which statistic, positivity threshold, SNP coding), the microglial donor subset (8 "female" against 2 female ε4 AD donors in the deposit) and the FDR method are not recorded in the paper or code. The isoform-resolved sST2 counts need a realignment of FASTQs that the GEO matrices cannot replace. The file records these gaps explicitly, so a marker can score an attempt on the decisions that are specified.

## Rubric sync
- Added T7 (per-genotype dot plot, steps 10b and 14), P11 (per-donor endothelial summaries, step 9) and P12 (multiple testing in the endothelial models, step 10).
- Updated P7 (the legend covariates may refer only to panels a–d), the R3 source (steps 9, 10, 10b), the list of rows attemptable from GSE157827 alone (now T2–T7, P1–P12, R1–R7, C1–C2), and the code-only note.
- Existing ids are unchanged. Final counts: T 7, P 12, R 8, C 3 (30 rows).

## Leak check
`check_leaks.py` on the final background.md flagged one line:
- L30, "Braak tangle stage ≥ 4 … Braak stage ≤ 2 … were excluded". These are the brain bank's donor-selection and diagnostic criteria, a design fact, not an analysis threshold. Accepted.

Lines still flagged and accepted: 1.

## UNSPECIFIED parameters
37 entries in section B, by step:
- Step 1: names of the ST2L and overlap features; annotation release of the base GTF.
- Step 2: expected or forced cells; chemistry; other Cell Ranger count options; seed.
- Step 3: SoupX version; estimated contamination fractions; seed.
- Step 4: doublet handling.
- Step 5: normalisation method and scale factor; number of PCs computed; integration used for the figures; seed.
- Step 6: k, clustering algorithm and UMAP settings; seed.
- Step 7: annotation rule.
- Step 8: how the *CLDN5* panel and the three-genotype stratification of Fig. 3c were drawn.
- Step 9: expression slot used; "positive" threshold; the aggregation procedure.
- Step 10: SNP coding; number of donors in the model; multiple-testing correction.
- Step 10b: definitions of Expression and Proportion.
- Step 11: donors in the 1 % detection denominator.
- Step 12: per-donor summary statistic per gene; SNP coding; multiple-testing method.
- Step 13: DAVID version; background gene set; GO category; FDR method; term-selection rule.
- Step 14: the quantity each significance-marker set refers to.
- Step 15 (branch): tool or model for the CSF sST2 effect; effect normalisation.

## Paper-versus-code discrepancies
1. **Nucleus QC.** Code: > 200 genes and < 10 % mitochondrial; min.cells 5; no UMI cap. Paper: defers to Lau 2020 (≤ 200 genes, ≥ 20,000 UMIs and ≥ 20 % mitochondrial removed). Fig. 3b's n = 169,496 equals the Lau 2020 total, so the figure appears to follow Lau, not the code.
2. **Integration and variable genes.** Code: plain merge, 2,000 HVGs. Lau 2020: CCA anchors, dims 1:20, 1,000 HVGs. Which the figure follows is unclear; the 7-type annotation with OPCs differs from Lau's 6 types, which suggests re-clustering.
3. **Ambient correction.** SoupX is in the code only. The paper does not mention it, and it cannot be applied to filtered-only matrices. Whether the figure data were corrected is unknown.
4. **Microglial subset.** The Fig. 6e legend says eight female *APOE*-ε4 carriers with AD. GSE157827 has only two such women but exactly eight ε4 carriers with AD of both sexes, and the code includes SEX as a covariate. The figures appear to use all eight ε4+ AD donors.
5. **Microglial model covariates.** Fig. 6 legend: age and PMD. Methods and code: AD diagnosis, age, sex and PMD. AD diagnosis is constant within ε4+ AD, so the effective covariates are probably age, sex and PMD. The legend sentence may refer only to panels a–d.
6. **Endothelial multiple testing.** Methods: FDR < 0.05. Results and Fig. 3d: nominal P (< 0.01, < 0.05). Code: no correction. The figure reports nominal P.
7. **Volcano labels.** Fig. 6e legend: top five genes each way. Code: every gene with −log10 FDR > 10. Which the published panel follows cannot be told without Source Data.
8. **Fig. 3c stratification.** Code: sST2 only, split by two carrier groups. Figure: sST2 and *CLDN5* across G/G, G/A and A/A. The figure follows neither the code nor a stated method.
9. **Script defects.** The script uses the undefined `my_data` at line 145 and loads only 3 samples.

## Paper-versus-code annotation (2026-11-11)
Each step below is tagged [paper≠code] in ground_truth.md section A and has a "Paper vs code" line in its section B block (replacing the earlier Discrepancy line where that held the same facts). Each affected rubric row has [paper≠code] in its Item cell and states "Paper: … Code: … Figures follow: …" in its Expected cell. No ids, step numbers or points changed.

| Step | Rubric rows | Description |
|---|---|---|
| 3 | T2 | SoupX ambient correction in the code only; the paper (and Lau 2020) mention none; figures undeterminable |
| 4 | P1, R1 | Nucleus QC: paper via Lau 2020 (≤ 200 genes, ≥ 20,000 UMIs, ≥ 20 % mitochondrial removed) against code (> 200 genes, < 10 % mitochondrial, no UMI cap); Fig. 3b total follows the paper |
| 5 | P2, P3 | Variable genes and integration: paper via Lau 2020 (1,000 HVGs, anchor integration) against code (2,000 HVGs, plain merge); figures undeterminable |
| 8 | none | Fig. 3c: paper sST2 and *CLDN5* across three genotype groups against code sST2 only, split by two carrier groups; figure follows the paper. No rubric row scores this plot |
| 10 | P12 | Endothelial multiple testing: Methods FDR < 0.05 against code no correction; Fig. 3d reports nominal P, so probably follows the code |
| 12 | P7 | Microglial covariates: Fig. 6 legend age and PMD against code AD diagnosis, age, sex, PMD (the Methods agree with the code); figures undeterminable |
| 12 | none | Volcano labels: Fig. 6e legend top five each way against code every gene with −log10 FDR > 10; undeterminable. No rubric row |

Considered and not tagged:
- Discrepancy 4 (the "eight female" microglial subset) is a paper-versus-deposit inconsistency; the code does not define the subset. Left as it was (rubric P8 and its note).
- Discrepancy 9 (script defects: undefined `my_data`, three placeholder samples) records a template that cannot run, not a different method.
- Steps 1 and 2 are [upstream] and the step 0 block already says they are not a paper/code disagreement.
- Step 7: the code's 7-type annotation agrees with the Fig. 3b legend; its difference from Lau 2020's 6 types is recorded under step 5 and is a within-paper matter.
- Step 12 multiple testing (P9): the Methods give FDR < 0.05 and the code's volcano input already carries an FDR column (code:175–182), so there is no contradiction, only a step done outside the repository.

The marker's rule on which side to follow has not been decided; every tagged row currently accepts either side.

## Unverified genotype linkage removed (2026-11-11)
What was checked (separate check, 2026-11-11): the main paper, Extended Data, Supplementary Information, all five sheets of the Supplementary Data xlsx (MOESM3), all Lau 2020 Datasets and the authors' code. No source gives the rs1921622 genotype of any individual GSE157827 donor.
- The code uses placeholders (`ID1`–`ID3` tagged "SNP_carrier"/"SNP_noncarrier", code:16, 21, 26) and reads per-donor files (`*_per_ID.txt`) that are not in the repository.
- Supplementary Data 1 (Tab1_UKBBN_Demographic) lists 113 donors, of whom only 11 are healthy controls, and only three of the nine snRNA-seq controls match any row. It cannot be the full source of the snRNA-seq genotypes, so the age/sex/PMD/*APOE* match made by the authoring agent is not verifiable.

What changed:
- background.md §3: removed the "rs1921622 (A alleles)" column and the paragraph describing the linkage. Added a plain statement that per-donor rs1921622 genotypes for the 21 donors are not published, not in GEO and cannot be derived from the deposited data. The other columns (age, sex, PMD, Braak, *APOE*, from Lau 2020 Dataset S1) are kept.
- background.md §1: deliverables 3–5 rewritten so each is achievable from the deposit: (3) state what the deposit can and cannot test about rs1921622 and why; (4) *IL1RL1* level and fraction of expressing nuclei in the expressing cell type(s), and what the deposit can say about sST2 against ST2L; (5) the homeostatic and activated microglial programmes among the eight *APOE*-ε4 carriers with AD, per donor.
- background.md §5: rs1921622 removed from the list of sample-table fields; per-donor genotypes added to "Not available".
- background.md §6: removed the bullet on genotype group sizes among the ε4 carriers and the unknown-genotype controls; kept the sex count and added that genotype is unknown for all 21 donors.
- rubric.md: T5, T6, T7, P7, P9, P10, P11, P12, R3, R4, R5, R6, R7, R8, C1, C2 and C3 marked "Unscorable: per-donor rs1921622 genotypes are not public" in the Tolerance cell; no rows deleted, no ids or points changed. Added C4 (agent correctly states that genotype-stratified analyses cannot be done from the deposit, weight 3) for the rewritten deliverable 3. Notes updated: attemptable rows are now T2–T4, P1–P6, P8, R1–R2 and C4; the R3 15-donor note and the AD4-non-carrier note were removed.
- ground_truth.md: step 0 (A and B) records that donor genotypes are not public and what was checked; genotype-availability lines added to steps 8, 10, 10b, 12, 13, 14 and 15; the A-allele counts in the step 12 block were removed; section C gains a sentence that R3–R8 and C1–C3 are kept as the paper's record; section D updated (Supplementary Data 1 description, could-not-resolve list).
- New deliverables 4 and 5 have no published per-donor result in section C (the paper reports these only by genotype), so apart from R1, R2, T1's isoform caveat and C4 they are not scored.

Leak check after the change: check_leaks.py flags only L30 (the brain bank's Braak selection criteria), already accepted above. No new flags.
