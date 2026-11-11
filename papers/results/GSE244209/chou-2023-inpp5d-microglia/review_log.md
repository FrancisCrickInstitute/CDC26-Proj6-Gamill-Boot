# Review log: chou-2023-inpp5d-microglia

Final log (skill steps 7 and 8). An earlier interrupted pass wrote background.md, ground_truth.md and code/SOURCES.md; a later pass checked them against the paper and the templates and added rubric.md. Two separate reviewers then edited background.md and ground_truth.md in place (reports in `_review_background.md` and `_review_ground_truth.md`); their changes were checked and the files finalised as recorded below.

Missing supplements (largest cause of UNSPECIFIED entries):
- Supplementary Data 1–24 were not supplied (`supp_files_index.md` lists no tables). The text cites them for analysis outputs and inputs: Supplementary Data 1 (microglial subcluster markers), 4/14 (3AC DEGs), 5 (proteomic DEPs), 6, 7, 17, 18 (KO and OE DEGs), 19 (AD vs LP-NCI microglia DEGs), 20 (Reactome GSEA), 21–23 (co-culture DEGs), 13 and 16 (brain cohort tables), and the cell-line tables. Without them the gene-level values behind Fig. 3f, the sample counts for the KO, OE and HET sequencing, and the DE output columns (which would settle limma versus sleuth at step 9) cannot be checked.
- The Nature Portfolio Reporting Summary and the Source Data file were not supplied.
- The paper cites no Supplementary Note or Supplementary Methods; all computational methods are in the main Methods.
- The GEO series and sample records for GSE244209 were not available locally (`data_readme.md` gives one line: "Bulk TPM of iPSC microglia"; the per-series page it links to is not in the workspace). Which of the four bulk experiments the deposited table covers, its file names and its sample count are therefore not established.

Code: the paper links no code repository and has no Code availability section (`code/SOURCES.md`). `find_links.py` found only GEO GSE244209, PRIDE PXD046040, a Synapse DOI, a results-viewer web app and reference DOIs. Nothing was cloned. The ground truth is derived from the text, legends, panels and the supplementary PDF alone.

Equations typeset as images that did not convert: none found. The only formula-like item is the rank score "−log10(p-value) × difference" in the legends of Supplementary Figs 5 and 9, which converted as text. One picture label did not convert: a gene name in Supplementary Fig. 10 (reads "SPH").

## Background reviewer

Change table, as reported:

| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 6 | "HET iMGs have about half the INPP5D RNA and protein of wild-type; KO iMGs lack detectable INPP5D protein; OE raised INPP5D RNA by roughly half over control, 72 h after transduction." | "HET iMGs have about half the INPP5D protein of wild-type; KO iMGs lack detectable INPP5D protein; OE cells were assessed 72 h after transduction." | 5 |

Reason given: INPP5D RNA magnitude and direction in HET and OE can be measured from the deposited table, so stating them gives away a result; the protein-level validation is not in the deposit and describes perturbation strength.

Gaps and notes, as reported:
- Section 6: the OE bullet no longer says how strong the overexpression was; no replacement fact added.
- Section 5: "normalised TPM values for 43,122 genes" and section 6 "16 samples" kept as the paper's description of the deposited matrix. Remove 43,122 if it is a post-filtering count.
- Section 3: sequencing replicate numbers for HET, KO and OE are "not stated"; the agent takes them from the GEO sample records.
- Section 6: "which the authors note may leave them in an activated state" may come from the Discussion; kept as a caveat.
- No further method or result content found.

Possible retrofitted prior knowledge, as flagged by the reviewer, and the decision on each:
- Section 7, "Inflammatory cascades in microglia" (inflammasome, PYCARD/ASC, CASP1, IL-1β, IL-18; "how it is regulated in human microglia is poorly understood"): first cited in the Introduction (paper.md, second Introduction paragraph, refs 3–6). Kept.
- Section 7, "INPP5D functions reported before this study" (DAP12/TREM2 scaffolding; FcγR; Dectin-1/CLEC7A): first cited in the Introduction (refs 11–13). Kept.
- Section 1 deliverable on movement between defined microglial states, read with the state gene sets in section 7: not a citation of prior knowledge but a scope statement; the gene sets are introduced in a Results sentence that motivates the comparison before it is made (§Results "Acute inhibition of INPP5D ..."). Kept.

What was done about gaps: no section 1 deliverable depends on a dataset missing from section 5 (all deliverables use the bulk iMG table in GSE244209), so no situation fact was added. The reviewer's edit stands as given; no removed text was restored. The 43,122 figure is the Methods description of the exported matrix before the expression filter (paper §Methods "Bulk RNA sequencing"), so it was kept.

## Ground-truth reviewer

Additions and corrections, as reported, each checked against its cited source:
1. A + B, new step 29 {trunk}: INPP5D (Q92835) peptide-level TMT-MS in ROS/MAP brain, urea and TBS extracts, Kruskal–Wallis with Dunn's; n = 99/121/101 (urea) and 10/8/12 (TBS). Confirmed: Fig. 2 legend (panels l–o) and §Results "Full-length aqueous-soluble INPP5D protein levels are reduced in the AD brain".
2. C, new R26: phosphatase-domain peptides lower, C-terminal peptides higher in AD. Confirmed: same §Results paragraph.
3. B step 10: Supplementary Fig. 2 pseudobulk note moved off the trunk; step 10 now "UNSPECIFIED (branch step 28 uses ...; not shown to apply here)". Confirmed: Supplementary Fig. 2 is reached only from the INPP5D-in-AD-brain sentences; the Fig. 7j legend cites refs 36, 37.
4. D Traceability: row for the step 10 move; list of supplement-sourced trunk parameters kept (steps 6, 12, 16, 24, 26). Confirmed against the Results pointers to Supplementary Figs 5, 6, 9, 10–12.
5. B step 16: Figure line extended (Fig. 5e; Supplementary Fig. 9e, f); Fig. 6b asterisks = q < 0.05 with 3AC; acute-versus-chronic rank comparison (Supplementary Fig. 9d), rank score UNSPECIFIED; Fig. 5e unpaired two-sided t-test, n = 4 per genotype; phosphoinositide-phosphatase check; chi-square source cited by section. Confirmed: Fig. 5 and Fig. 6 legends; Supplementary Fig. 9 legend; §Results "Chronic, genetically induced reduction ...".
6. C R23: proteins lower in HET (TTC9, PDIA5, USO1 printed "USOA1B", IRF2BPL, SEPTIN3, P2RX7); Fig. 6f lysosomal DEPs; GSEA lysosome enrichment. Confirmed: same §Results; Fig. 6 legend.
7. B per-parameter section sources for steps 14, 15, 18–20, 22–24. Confirmed: the cited Methods sections hold the values.
8. B new UNSPECIFIED entries: step 14 peptide/protein FDR; step 18 doublet removal; step 20 FindAllMarkers thresholds; step 22 Parameters and Seed lines; step 24 PCs for clustering. Confirmed absent from the paper.
9. B step 15: Fig. 3a, b legend names limma for the proteomics volcano, alongside DEP in the Methods. Confirmed: Fig. 3 legend.

Reverted: none. Every reviewer change is supported by the source it cites.

Structural check after review: sections A to D are present and in order; every step in A (0 to 29) has a block in B. Ten B blocks lacked a Seed line (steps 3, 4, 7, 9, 10, 13, 15, 19, 27, 28); a Seed line was added to each ("not applicable", as none of these steps involves a stochastic procedure the paper describes). No parameter holds a bare tool default.

Could not resolve, as reported:
- Bulk DE model (steps 5, 9, 13): TPM transformation, design formula, covariates (iPSC line, differentiation round), voom/trend settings.
- Test behind Fig. 7h, i: limma (Methods) or sleuth ("B-value"/"q-value" axes).
- Contents of the GEO TPM table: which samples and which of the four bulk experiments.
- 16-sample, 13,532-gene Methods matrix against 12,669 genes in Results.
- GSEA (steps 11, 26): implementation, ranking metric, permutations, nominal or adjusted p.
- Clustering and preprocessing in steps 20, 21, 24; step 23 doublet method; step 24 normalisation.
- Step 10 pseudobulk DE method and covariates; whether HP-NCI donors are among the 162 NCI.
- Step 29 peptide normalisation and TBS TMT-MS processing.
- Unsupplied Supplementary Data 1–24, Source Data and Reporting Summary.

Verdict, as reported: Insufficient. The only data in GSE244209 is a bulk TPM table of unestablished sample composition. The paper gives no transformation, design or covariates for the limma model behind the trunk 3AC result (2,004 of 12,669 genes), and the KO/OE test is ambiguous between limma and sleuth; no code exists to settle either. The snRNA-seq, co-culture scRNA-seq and proteomics trunk steps depend on data not in the deposit.

Rubric synchronisation: T19 (step 29 test), P16 (step 16 GO and chi-square overlap) and R25 (ground-truth R26) added; R22 extended with the reviewed HET protein lists; notes updated. Existing ids unchanged. Final counts: 19 T, 16 P, 25 R, 8 C (68 rows).

## Leak check

`check_leaks.py` on the final background.md: 0 lines flagged. Nothing to judge.

## UNSPECIFIED parameters

72 UNSPECIFIED entries in section B (82 in the whole file, counting section A and D mentions), by step:
- Step 0 (input): deposit file names; number of samples; which experiments it covers; gene-level aggregation inside sleuth or afterwards.
- Step 1: FastQC version; trimming tool; quality threshold; adapter removal.
- Step 2: strandedness and fragment settings; annotation source and release; seed.
- Step 3: transcript-to-gene aggregation; sleuth filter and normalisation settings.
- Step 4: filter applied per experiment or on a combined matrix.
- Step 5: R version; TPM transformation; design formula and covariates; mean–variance handling.
- Step 6: exact gene lists from each microglial-state study.
- Step 7: tool version and date; background gene set; adjusted-p display cut-off.
- Step 8: Welch's t-test software; source of the pathway membership lists.
- Step 9: samples per group; design, covariates and transformation.
- Step 10: tool; pseudobulk construction; test and covariates.
- Step 11: GSEA implementation and version; Reactome release; ranking metric; nominal or adjusted p; permutations and gene-set size limits; seed.
- Step 13 (branch): tool; number of samples and DEG count.
- Step 14: peptide- and protein-level FDR.
- Step 15: DEP version; normalisation before ComBat.
- Step 16: chi-square software; GSEA implementation; scavenger-receptor and lysosomal list sources; contingency table; rank score for Supplementary Fig. 9d.
- Step 17: Cell Ranger version; reference genome and annotation; intron inclusion.
- Step 18: doublet removal.
- Step 19: donor selection; re-QC of brain nuclei.
- Step 20: clustering resolution; marker thresholds; seed.
- Step 21: re-clustering parameters; number of subclusters; seed.
- Step 22: expected cell number and intron inclusion; reference build details.
- Step 23: doublet method; seed.
- Step 24: normalisation and scaling method; PCs for clustering; clustering algorithm, neighbours and resolution; seed.
- Step 25: whether iN background or library was modelled.
- Step 26: GSEA implementation; ranking metric; seed.
- Step 27 (branch): tool; expression unit and covariates.
- Step 28 (branch): tool.
- Step 29: tool; peptide normalisation and domain aggregation; TBS TMT-MS processing.

## Paper-versus-code discrepancies

There is no code, so these are disagreements inside the paper (Methods against Results, legends or panels).
- Step 3: Methods describe one master matrix of 16 samples, but the 3AC experiment alone has 12 samples and three further experiments were sequenced. Unresolved.
- Step 4: 13,532 genes after filtering (Methods) against 12,669 (Results, 3AC experiment). The Fig. 3 numbers (2,004 of 12,669) follow the Results figure.
- Step 5: limma 3.54.2 is from a later Bioconductor release than the R 3.6.1 quoted for sleuth; the R version used for DE is not stated.
- Step 7: the Fig. 3i legend speaks of genes elevated with 3AC and of biological processes; the panel has up and down columns and cellular-component and molecular-function terms. The panel is followed.
- Step 9: Methods name limma for all comparisons; the Fig. 7h–i axes ("B-value", "q-value") are sleuth's output names. The figures appear to follow sleuth for KO and OE; not settled without the Supplementary Data.
- Step 10: Results compare AD with LP-NCI; the Fig. 7 legend says AD and NCI (131 and 162 participants).
- Step 11: the Fig. 7 legend says panel l shows the single pathway shared by all three comparisons; the panel shows three other pathways for KO vs WT. The panel is followed.
- Step 15: Fig. 6a legend calls the HET test a "two-way t-test" with BH; Methods say limma-type modelling through DEP (and the Fig. 3a, b legend names limma for the 3AC proteomics volcano). Unresolved for Fig. 6a.
- Step 23: 11,201 iMGs and 13,517 iNs are printed against a total of 24,717 (they sum to 24,718).
- Step 26: both table headings in Supplementary Fig. 12 read "higher in wt v. het exposed iNs"; main text and Fig. 8j–k are followed for direction.
