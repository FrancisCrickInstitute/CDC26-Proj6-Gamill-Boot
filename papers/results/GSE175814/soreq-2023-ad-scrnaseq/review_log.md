# Review log: soreq-2023-ad-scrnaseq

Both reviewer passes (skill step 7) were run as separate agents; their reports are kept in `_review_background.md` and `_review_ground_truth.md`. This log records the final state after their edits were checked and applied.

## Missing supplements
- No code repository is linked by the paper; nothing was cloned (code/SOURCES.md). The ground truth comes from the paper text alone, with no `[code-only]` items.
- The GO-Elite enrichment results are cited as "(S1 Table)" in the Results (p. 6), but the supplied S1 Table (journal.pone.0277630.s002.xlsx) holds only clinical case information. The enrichment table was not supplied.
- "The organized differentials (ST2)" are cited in the Methods (p. 3) as the per-population DE results; no such table was supplied (s002 and s003 hold clinical data only). papers_index.md lists PMC supplements s002–s007, including a .docx (s006); only s002 and s003 were supplied.
- S1 Graphical abstract (PDF), cited as showing the general experimental set-up, was not supplied.
- No supplementary methods exist; there is no Supplementary Note.
- The GEO sample records (which library is AD and which control) were not available to the author; background.md tells the agent to take the mapping from GEO.

## Equations as images
None. The paper contains no equations.

## Author's leak-check run
Author's own run of check_leaks.py on the first draft of background.md: 0 lines flagged. Before the run, inhibitory-neuron markers RELN and CXCL14 were removed from section 7 because they name or appear in the authors' result populations (Inhibitory_CXCL14) and figure gene lists. The vendor pipeline name for alignment was left out of section 5 deliberately; the deposit is described by its reference and annotation only.

## Background reviewer

### Changes (as reported)
| Section | Original text | Replacement (or "removed") | Rule (1-5) |
|---|---|---|---|
| 4. Sample preparation and sequencing | "paired-end on an Illumina NovaSeq 6000 (S1 flow cell); FASTQ files generated with Illumina bcl-convert v3.7.5." | "paired-end on an Illumina NovaSeq 6000 (S1 flow cell)." | 1 |
| 1. Question and hypotheses (deliverable 3) | "the genes whose expression differs between AD and control nuclei, with direction and fold change" | "the genes whose expression differs between AD and control, with direction and fold change" | 4 (unit of analysis implied: nuclei) |

### Flagged as possible retrofitted prior knowledge (as reported)
Possible retrofitted prior knowledge (flagged, not removed):
- Section 7 marker list includes unusual, non-canonical markers attributed to Lau et al. 2020 that look like they could be the paper's own cluster-marker results: CBLN2, LDB2 (excitatory neurons); LHFPL3, PCDH15 "for inhibitory neurons" (these are more commonly OPC markers, so the pairing is suspicious); ADGRV1, GPC5, RYR3 (astrocytes); DOCK8, LRMDA (microglia); EBF1 (endothelial). Check against the paper's Results/figures; if these came from the paper's own annotation, remove them and keep only the canonical markers.
- Section 7 "Known effects from earlier work" (Lau et al. 2020: angiogenesis in endothelial cells, immune response in microglia, myelination in oligodendrocytes, synaptic signalling in astrocytes and neurons). Check this is cited in the paper's Introduction and not first cited to interpret the paper's own pathway results.
- Section 2 bullet on disease-associated astrocyte programmes (Habib et al. 2020) and the Soreq et al. 2017 glial-shift bullet: plausible Introduction material, but verify they are not cited only in the Discussion.

### Gaps and notes (as reported)
Gaps and notes:
- Section 5: the per-sample barcode counts (6,223; 6,262; 5,332; 10,952) and 33,538 features are kept because they sum to the 28,769 barcodes observed in the deposit, i.e. they describe the deposited matrices, not post-filtering numbers. The statement that intronic reads were counted is kept as a property of the deposited matrices; confirm it is stated in the GEO deposit rather than only in the paper's Methods.
- Section 4: the 63–81 % genome-mapping rate is kept as a reported sequencing-quality property; it is aligner-dependent but names no tool or parameter.
- Section 8: "multiple-testing-corrected significance" kept as a field convention; no specific correction or test is named.

No further method or result content found

### Action taken
- Gaps: none of the reported notes leaves a section 1 deliverable without the data it needs (section 5 describes GSE175814, the only dataset the deliverables use). No text was added to background.md.
- Lau et al. 2020 marker list (CBLN2, LDB2, LHFPL3, PCDH15, ADGRV1, GPC5, RYR3, DOCK8, LRMDA, ABCB1, EBF1): first cited in paper.md §Comparison to external AD single cell RNA-Seq datasets (Results, line 237), not in the Introduction. Removed from section 7 together with the Lau citations on the marker lines. Canonical markers on the same lines were kept (excitatory SLC17A7, SATB2; inhibitory GAD1, GAD2, SST, PVALB, VIP, LAMP5; astrocyte GFAP, AQP4, SLC1A2; oligodendrocyte PLP1, MBP, MOBP; microglia P2RY12, TMEM119, CX3CR1, CSF1R; endothelial CLDN5, FLT1).
- Lau et al. 2020 "known effects" clause (angiogenesis in endothelial cells, immune response in microglia, myelination in oligodendrocytes, synaptic signalling in astrocytes and neurons): first cited in the same Results section (line 237). Removed from section 7.
- Habib et al. 2020 (ref. 5) and Soreq et al. 2017 (ref. 4): both first cited in the Introduction (line 66). Kept.

## Ground-truth reviewer

### Additions and corrections (as reported)
1. B step 0: added the library chemistry (10x 3' v3.1, NovaSeq 6000, ≥200 GB per library), the sequencing QC (68% passing filter, >1.6 billion clusters, 97% >Q30, 63–81% mapping) and the per-library read counts (paper §Materials and methods; §Statistical analyses).
2. B step 0: added the inconsistent sample-to-condition mapping. The text labels samples 1, 3 and 4 as AD, and the figures use Control-1/2 and AD-1/2. Also recorded the garbled barcode sentence (paper §Statistical analyses; Fig 2A, 3B images).
3. B step 0: added the brain-region contradiction, hippocampus (Methods, p. 7) against frontal cortex (Results, Conclusions). It was only mentioned in the header caution before.
4. B step 0: added the donor-age contradiction between §Materials and methods and §Brain samples.
5. B step 2: changed Figure from "none directly" to Fig 3A. The image text shows the first-pass ICGS2 cluster labels (c2, c4, c15, c18, c25, c26, c29, c41, c42).
6. B step 2 Discrepancy: noted that cluster IDs run to at least c46 (§Cluster Analysis, Fig 3A), so ICGS2 numbering is not the population count of 30 or 28.
7. B step 8 / step 10 (Traceability): moved distance = Euclidean from step 8 to step 10. Its only source is the Fig 4 legend, which is the network figure for step 10. No legend for a step 8 panel (Fig 1C, 2B, 3A, 3C) gives a distance. Step 8 distance is now UNSPECIFIED, and the move is listed in D.
8. B step 9: added Fig 2B to Figure (Fig 2 legend: "Relevant gene functional categories are noted").
9. B step 11: added the Fig 5 image to Figure (microglia UMAPs and the APBB1IP/ST18/PDGFRA/GRIK3/SV2B feature plots, from the picture text).
10. C: added four rows:
    - R17: DE in marker genes of stromal, microglia, oligodendrocyte, astrocyte, inhibitory, excitatory and "cerebellum" populations; p values for 3,694 genes (§Results p. 7).
    - R18: "over 25,000 nuclei" (Abstract) against a barcode total of 28,769.
    - R19: genes restored by microglial replacement in mice were not altered in the network analysis (§Introduction).
    - R20: Discussion names changes in endothelial cells, astrocytes and inhibitory neurons.
11. C note: the GSE129788 and GSE157827 numbers (cell and nucleus counts, marker pairs, 1,113/764 DEG overlaps) are restated from Ximerakis 2019 and Lau 2020. They were not produced by this analysis, so they are kept out of the C rows.

### Checks against the cited sources
Each addition was checked against paper.md and all were supported: library chemistry, ≥200 GB per library and bcl-convert 3.7.5 (§Materials and methods, line 82); 68 % passing filter, >1.6 billion clusters, 97 % ≥Q30, 63–81 % mapping and the sample 1/3/4 AD labels (line 84); read counts and the garbled barcode sentence (line 106); hippocampus (line 82) against frontal cortex (Results, line 114); ages 69/63 v. 63/74 (line 82) against 69/63 and 52/77 (Brain samples, line 92); cluster labels c2, c41, c42 in the Fig 3A image text (line 173); c46 (line 110); "Distance method: Euclidian" in the Fig 4 legend only (line 202); "Relevant gene functional categories are noted" in the Fig 2 legend (line 152); APBB1IP/ST18/PDGFRA/GRIK3/SV2B in the Fig 5 image text (line 219); 3,694 genes and "cerebellum" (line 183); "over 25,000 single-nuclei" (Abstract, line 40); microglial-replacement genes "not found ... altered" (Introduction, line 62); endothelial cells, astrocytes and inhibitory neurons (Discussion, line 243). The empirical Bayes moderated t-test in step 7 is at line 156. No change was reverted.

### Structural check after the review
Sections A to D are present and in order; steps 0–13 in A each have a B block. Step 11 lacked a Seed line; added "Seed: UNSPECIFIED (UMAP embedding computed inside ICGS2; no seed given)". No parameter holds an unstated tool default (the ICGS2 "default options" are recorded as UNSPECIFIED).

### Could not resolve (as reported)
- Which library (GSM) is AD and which is control. The paper contradicts itself, and the GEO sample titles were not available. data_readme.md gives only the total of 28,769 cells and no labels.
- Brain region (hippocampus or frontal cortex). The paper contradicts itself, and data_readme.md also records the region as unclear.
- The reduced ICGS2 maximum resolution for the re-run (step 3), and whether the re-run and the manual aggregation (step 4) are the same operation. Looked in Methods and Results.
- The full cluster-to-population aggregation map beyond the two examples (step 4).
- The GO-Elite results table cited as S1 Table. The supplied s002.xlsx holds only clinical data, and s006.docx, listed on PMC, was not supplied.
- Database sources for the TF–target and PPI networks, and the TF selection rule (step 10).
- Whether the gene filter (count > 10 per sample) was applied before clustering or only before DE (step 1).
- The Cell Ranger version (paper: "CellRanger version:" left blank) and the ICGS2 internal parameters, which are given only as "default options".

### Verdict (as reported)
Insufficient: the paper never says which of the four libraries are AD and which are control. It labels three samples as AD, so the AD-versus-control split that every trunk comparison rests on (steps 6–10) cannot be rebuilt from the paper or the GEO inspection. The ICGS2 re-run resolution and the full cluster aggregation map are also not given, so the about 11 final populations cannot be rebuilt exactly. A marker can still score an attempt qualitatively against R4–R13: microglia up in AD; astrocytes have the most DEGs; FC > 1.2 with FDR < 0.05.

### Rubric sync
Added T8 (step 8 heat map), R14 (NOTCH2, MAPT; C R14), R15 (genes named in the Discussion; C R16), R16 (nuclei count; C R18), R17 (microglial-replacement genes unchanged; C R19) and R18 (populations named in the Discussion; C R20). R5 now cites C R5 and R17 and gives 3,694 as an alternative. Existing ids are unchanged. The Notes list of rows attemptable with GSE175814 alone now reads T1–T8, P1–P9, R1–R18, C1–C5.

## Leak check
Final run of check_leaks.py on background.md: 0 lines flagged. No lines needed a judgement.

## UNSPECIFIED parameters
25 parameter, model and seed entries in steps 1–13, plus 3 tool entries and 3 step-0 state items (33 occurrences of the word in the file in all).
- Step 0 (state, not counted as parameters): library-to-diagnosis mapping; brain region; whether the deposited values are integer counts. Cell Ranger version is blank in the paper.
- Step 1: tool; whether the gene filter was applied before ICGS2 or only before DE; per-cell QC thresholds.
- Step 2: values of the ICGS2 "default options"; normalisation; guide genes/HVGs, PCs, k, resolution; BioMarker database version; seed.
- Step 3: reduced maximum resolution; seed.
- Step 4: full cluster-to-population map.
- Step 5: correlation type.
- Step 6: multiple-testing correction across populations.
- Step 7: FDR method.
- Step 8: distance; linkage.
- Step 9: gene-set databases and versions; background set.
- Step 10: TF–target and PPI database names and versions; node-selection rule.
- Step 11: UMAP parameters; seed.
- Step 12 (branch): tool; all parameters other than t-test with FDR; seed.
- Step 13 (branch): tool; all parameters; seed.

## Paper-versus-code discrepancies
No code repository is linked, so there are no paper-versus-code discrepancies. Internal inconsistencies in the paper, with what the figures follow:
- Brain region: hippocampus (Methods, donor tables) v. frontal cortex (Results, Conclusions). The figures do not resolve it.
- Donor ages: three different sets (Methods; Brain samples; S1 Table). Not used by any analysis step.
- Library-to-group mapping: one passage labels samples 1, 3 and 4 as AD; the figures show two of each (Control-1/2, AD-1/2) without naming libraries.
- Feature-barcode matrices: Cell Ranger (Methods) v. "iCell8 software" (Statistical analyses). The libraries are 10x, so Cell Ranger is taken as correct.
- First-pass population count: 30 (Methods) v. 28 (Results).
- DEG total: 3,693 v. 3,694.
- Cluster reduction: manual aggregation (Methods) v. re-run at reduced maximum resolution (Results). The figures show the aggregated named populations.
- APBB1IP, ST18, PDGFRA, GRIK3, SV2B: called DEGs in the Fig 2 legend and marker genes in the Results. Treated as markers.
- The Discussion's statement that cell-type proportions were similar between AD and controls is restated from Lau et al. 2020 and contradicts this study's microglia result (Fig 2A follows the increase).

## GEO sample records (2026-11-11)

Source: GEO SOFT text for GSE175814, read 2026-11-11. The earlier "GEO records not seen" gap and the ground-truth reviewer's "could not resolve" item on the mapping are now closed.

Mapping (source field "Brain" for all four):
| GEO sample | Library | Title | Group | Tissue field | Stage field |
|---|---|---|---|---|---|
| GSM5348374 | A1 | A1_AD Braak stage III/IV | AD | BA41/42, BA 6/8, anterior hippocampal cortex | Braak stage III-IV |
| GSM5348375 | A2 | A2_control brain | Control | Brain tissue | none |
| GSM5348376 | A3 | A3_AD Braak stage III/IV | AD | BA41/42, BA 6/8, anterior hippocampal cortex | Braak stage III-IV |
| GSM5348377 | A4 | A4_control | Control | Brain tissue | none |

GEO gives no donor IDs, sex or age, and does not link brain-bank cases to libraries.

Discrepancies with the paper:
- Braak: GEO III–IV for both AD libraries; paper text and supplementary case tables I and II.
- Region: GEO lists BA41/42, BA6/8 and anterior hippocampal cortex for the AD libraries and only "Brain tissue" for controls. The paper says anterior hippocampus (Methods, Brain samples) and frontal cortex (Results, Conclusions), and says BA41/42, BA6/8 and anterior hippocampal data were profiled but excluded from the manuscript. Whether the AD libraries are single-region or pooled is not stated.
- Library labels: the paper's text labels samples 1, 2, 3 as AD, control, AD (agreeing with GEO) and sample 4 as AD (disagreeing; three AD contradicts the 2 + 2 design). The figures show a 2 + 2 split (Control-1/2, AD-1/2) but never name libraries, so they neither confirm nor contradict A1/A3 = AD.

What changed:
- background.md: section 3 now carries the GEO sample table and states the Braak and region conflicts; section 2 notes the Braak conflict; section 5 lists the per-sample file names and points to the table instead of telling the agent to look the mapping up, and the "other regions are not public" sentence was replaced with what the paper and GEO say; section 6 drops the "use the GEO sample records" instruction, keeps the note that the paper's text is inconsistent, and adds the Braak and GEO region points. No result was added.
- ground_truth.md: A step 0 and B step 0 give the mapping with citation; B step 0 records the agreement check, the Braak and GEO tissue fields; steps 6 and 7 name the AD and control libraries; D notes the GEO records as read.
- rubric.md: Expected for R4, R6, C1, C2 and C3 now states AD = A1 + A3, control = A2 + A4; the notes give the mapping for scoring, say that the figures cannot confirm the paper used it, and say how to record a result that only fits another mapping. No points changed.
