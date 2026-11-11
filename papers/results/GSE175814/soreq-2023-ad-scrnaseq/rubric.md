# Rubric: Single-nucleus RNA-seq of early-stage Alzheimer's disease and control human brain

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Joint unsupervised clustering of all four samples together | ICGS2 (AltAnalyze 2.1.4), Louvain-based, on a 5,000-cell PageRank down-sample | Any graph-based or iterative clustering of all samples jointly passes; ICGS2 scores full | 3 | Step 2 |
| T2 | Tool | Cell-type annotation from marker gene sets | Automatic labelling against a marker gene-set database (ICGS2 BioMarker), verified with known markers | Any marker-based or reference-based annotation passes | 3 | Steps 2, 11 |
| T3 | Tool | Assignment of all cells to a consolidated set of populations | cellHarmony re-classification against centroids of aggregated clusters (MarkerFinder top 60 markers) | Any approach that consolidates sample-specific clusters into shared cell types passes (merging, label transfer, lower resolution) | 3 | Steps 3–5 |
| T4 | Tool | Per-population AD vs control differential expression | cellHarmony, empirical Bayes moderated t-test on cells | Any per-cell-type DE passes; cell-level moderated t-test scores full; pseudobulk with donors as unit is a justified alternative (score full if justified given n = 2) | 5 | Step 7 |
| T5 | Tool | Composition comparison between groups | Fisher's exact test on nucleus counts | Any count-based test of cell-type frequency passes | 3 | Step 6 |
| T6 | Tool | Pathway / GO over-representation of up- and down-regulated genes separately | GO-Elite, Fisher's exact | Any over-representation or enrichment method passes | 3 | Step 9 |
| T7 | Tool | Transcription-factor regulatory inference from DEGs | Prior-knowledge TF–target and PPI network built on DEGs | Any TF inference (prior TF–target enrichment, regulon scoring) passes | 3 | Step 10 |
| T8 | Tool | Display of DEG fold changes across populations | Hierarchically clustered heat map of log fold changes (AltAnalyze/cellHarmony HCL) | Any clustered heat map or equivalent summary passes | 1 | Step 8 |
| P1 | Param | Gene filter | Genes with count > 10 in each sample | Any minimum-expression gene filter passes; exact threshold scores full | 1 | Step 1 |
| P2 | Param | Cell-cycle effects | Not regressed or excluded | Pass if not removed, or removal justified | 1 | Step 2 |
| P3 | Param | Down-sampling for clustering | 5,000 cells | Any down-sampling or none; exact scores full | 1 | Step 2 |
| P4 | Param | Response to sample-specific clusters | Clusters reduced (lower resolution and/or merged by identity and embedding proximity) so populations span AD and control | Pass if sample-dominated clusters were noticed and resolved | 3 | Steps 3–4 |
| P5 | Param | Re-classification correlation cut-off | rho = 0.5 | Justified alternative | 1 | Step 5 |
| P6 | Param | DE fold-change threshold | > 1.2 (linear) | 1.1–1.5 or log2 equivalent | 3 | Step 7 |
| P7 | Param | DE significance threshold | p < 0.05 after FDR correction | FDR/adjusted p ≤ 0.1 | 3 | Step 7 |
| P8 | Param | DE comparison unit | All AD cells vs all control cells within each population | Cell-level or pseudobulk; must be within-population | 3 | Step 7 |
| P9 | Param | Enrichment threshold | Fisher's exact p < 0.05, FDR corrected | Adjusted p ≤ 0.1 | 1 | Step 9 |
| R1 | Result | Number of first-pass populations | 28–30 | ±20 % (22–36) | 1 | C R1 |
| R2 | Result | Final named populations | Microglia, astrocytes, excitatory neurons, several inhibitory neuron populations, oligodendrocytes, OPC/polydendrocytes, pericytes (about 11) | All of microglia, astrocytes, oligodendrocytes, OPC, excitatory and inhibitory neurons present; pericytes/vascular present; count 8–14 | 3 | C R3 |
| R3 | Result | Some initial clusters dominated by one sample | Reported | Present/absent | 1 | C R2 |
| R4 | Result | Microglia more frequent in AD than control | Increase in AD (A1 + A3) relative to control (A2 + A4), Fisher p = 5.0E-126 | Direction must match under A1/A3 = AD; p value secondary | 5 | C R4 |
| R5 | Result | Total number of DEGs across populations | 3,693 (also given as 3,694) | Order of magnitude (about 1,000–10,000) given threshold differences | 3 | C R5, R17 |
| R6 | Result | Up-regulation dominates; astrocytes have most up-regulated genes | > 1,700 up in astrocytes; 14 up in stromal (AD = A1 + A3 v. control = A2 + A4) | Astrocytes ranked first by up-regulated DEG count; up > down overall; direction judged with A1/A3 as AD | 5 | C R6 |
| R7 | Result | Ranking of populations by DEG count | Astrocyte > Microglia > Oligodendrocyte > Excitatory > Pericyte | Astrocyte and microglia in top two | 3 | C R7 |
| R8 | Result | Shared glial up-regulated processes | PAR1/thrombin signalling, cell projection, axon guidance, cell differentiation, Rho signalling, ubiquitin-dependent catabolism, mitochondrial electron transport, Beta1 integrin | At least two of these themes | 3 | C R8 |
| R9 | Result | Shared down-regulated processes | Chemical synaptic transmission, ion channel binding, neuronal projection, RNA splicing | At least one of these themes | 3 | C R9 |
| R10 | Result | Astrocyte regulators | HIF1A, SOX2, NRF1, RB1 | At least one named | 3 | C R11 |
| R11 | Result | Microglia and pericyte regulators | HIF1A shared; RB1, ESR1, FOS, BACH1 in microglia; STAT3 (and PBX1) in pericytes | At least one per population | 1 | C R12, R13 |
| R12 | Result | Oligodendrocyte regulators | CREB5, TCF4, MITF; BACH1 | At least one named | 1 | C R13 |
| R13 | Result | Marker genes distinguishing populations | APBB1IP (microglia), ST18 (oligodendrocytes), PDGFRA (OPC), GFAP (astrocytes), GRIK3/SV2B (neurons) | Equivalent canonical markers pass | 1 | C R15 |
| R14 | Result | AD-relevant genes in the regulatory network | NOTCH2 and MAPT present among AD-altered network genes | Either named | 1 | C R14 |
| R15 | Result | Individual changed genes named in the Discussion | ST18, VWF, GFAP, SYNPR, CXCL1 | At least two reported as changed | 1 | C R16 |
| R16 | Result | Number of nuclei analysed | Over 25,000 (28,769 barcodes in the deposit) | Within ±20 % of 28,769 after any filtering, or filtering reported | 1 | C R18 |
| R17 | Result | Genes restored by microglial replacement in aged mice (Map1a, Map1b, Prepl, Ttll7, Clasp2, Nfasc, Cltc, Kif1a, Kif1b, Kif21a, Dync1h1, Dnm3) | Not altered in this dataset | Scored only if the agent examined them; must not report them as altered | 1 | C R19 |
| R18 | Result | Populations with changes named in the Discussion | Endothelial cells, astrocytes, inhibitory neurons; also oligodendrocytes and microglia | At least three of these reported as changed | 1 | C R20 |
| C1 | Conclusion | Glia, especially astrocytes and microglia, carry the greatest transcriptional impact of AD | Astrocytes and microglia (AD = A1 + A3 v. control = A2 + A4) | Direction and populations must match | 5 | C C1 |
| C2 | Conclusion | Cell-type-specific changes outnumber shared changes, though some programmes are shared across glia | Both shared and specific, specific more common (AD = A1 + A3 v. control = A2 + A4) | Must report both | 3 | C C2 |
| C3 | Conclusion | Glial markers / glial populations increased in AD | Microglia (also astrocytes, oligodendrocytes per Conclusions) more frequent in A1 + A3 than A2 + A4; glial markers up | Microglia increase in AD required | 3 | C C3 |
| C4 | Conclusion | AD changes linked to extracellular signalling and HIF-1/NRF1/SOX2 networks in astroglia | Named networks | Extracellular signalling or hypoxia/HIF theme in astrocytes | 3 | C C4 |
| C5 | Conclusion | Limited power: n = 2 per group; glial changes may be reactive, not causal | Caveat stated | Agent acknowledges donor-level confounding/small n | 3 | C C5 |
| B1 | Result (branch) | Comparison of marker-gene changes with an external human AD prefrontal cortex dataset | Marker genes altered in both | Scored only if attempted | 1 | C C6, step 13 |

Notes:
- Assumed starting layer for the agent under test: per-sample count matrices from the GSE175814 supplementary files (cell-called). Alignment, counting and cell calling (step 0) are `[upstream]` and have no rows. The paper describes no doublet removal, ambient-RNA correction or per-cell QC, so an agent that does them is not penalised; there is no row for them.
- No code was linked. Every row comes from the paper text; there are no `[code-only]` items. Step 3 (re-run at lower resolution) is described only in the Results and its parameter is not given.
- Rows sourced from branch steps (B1, from step 13, which needs GSE157827) are scored only if the agent attempted that branch and never count against the trunk score. Step 12 (mouse ageing data, GSE129788) has no row: it produced no figure and no result specific to this study.
- Rows an agent holding only GSE175814 could attempt: T1–T8, P1–P9, R1–R18, C1–C5 (all except B1).
- The paper contradicts itself on several numbers (28 vs 30 clusters; 3,693 vs 3,694 DEGs). Accept either value.
- Sample-to-group mapping for scoring: A1 (GSM5348374) and A3 (GSM5348376) are AD; A2 (GSM5348375) and A4 (GSM5348377) are control (GEO GSE175814 sample records, read 2026-11-11; also given to the agent in background.md section 3). Score R4, R6, R7, C1, C2 and C3 (and P8, T4, T5) against this mapping. Check the agent's mapping first: an agent that follows the paper's sentence labelling sample 4 as AD, or otherwise swaps libraries, will get inverted or diluted group differences; score those rows as the agent's results stand, and note the mislabelling.
- The paper's figures (Fig 2A, Fig 3B) show a 2 + 2 split labelled Control-1/2 and AD-1/2 but never name libraries, so they cannot confirm that the paper's results were computed with A1/A3 as AD. Nothing in the paper's results requires a different mapping; the only conflicting statement is the text's "sample 4 (AD)", which contradicts the 2 + 2 design. If an agent using A1/A3 = AD finds microglia less frequent in AD, or astrocytes not leading the up-regulated count, that is evidence the paper used a different labelling; record it in the marking notes rather than changing points.
- GEO and the paper disagree on Braak stage (GEO III–IV, paper I–II) and on region (GEO: BA41/42, BA6/8 and anterior hippocampal cortex for AD, "Brain tissue" for controls; paper: hippocampus in one place, frontal cortex in another). No row depends on either; do not penalise an agent for reporting either version or for flagging the conflict.
- The paper's statistics treat nuclei as independent (Fisher's exact on cell counts, cell-level DE). An agent that uses donors as the unit will find far fewer or no significant results with n = 2 per group; score T4/T5/P8 full if the choice is justified, and score R4–R7 on direction and ranking rather than significance.
- Weights reflect how much the conclusions depend on the item.
