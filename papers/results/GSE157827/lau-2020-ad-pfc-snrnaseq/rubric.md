# Rubric: Single-nucleus transcriptomes of prefrontal cortex in Alzheimer's disease

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Alignment and cell calling with a pre-mRNA (intron-counting) reference | Cell Ranger 3.0.1, GRCh38 pre-mRNA, default cell calling | [upstream]: scorable only if the agent started from reads; any splice-aware single-cell quantifier that counts introns passes | 1 | Step 1–2 |
| T2 | Tool | Nucleus-level QC on genes, UMIs and mitochondrial fraction | Seurat 3.0 filtering on all three metrics | Any toolkit; all three metrics used scores full, two scores half | 3 | Step 3 |
| T3 | Tool | Normalisation | Log-normalisation (Seurat LogNormalize) | Any library-size normalisation with log transform passes; SCTransform or similar passes at 0.5 | 1 | Step 4 |
| T4 | Tool | Integration across donors | Seurat 3 anchor integration (FindIntegrationAnchors/IntegrateData) | Any batch-integration method treating donor/sample as batch passes; Seurat anchors scores full; no integration scores 0 | 3 | Step 6 |
| T5 | Tool | Graph-based clustering on reduced dimensions with a 2D embedding | Seurat KNN graph + FindClusters, UMAP | Any graph community-detection clustering passes | 3 | Step 8 |
| T6 | Tool | Cell-type annotation from canonical markers | Manual annotation of clusters by known markers | Marker-based or reference-based annotation passes | 3 | Step 9 |
| T7 | Tool | AD against NC DE test within each cell type | Wilcoxon rank-sum on individual nuclei (Seurat FindMarkers) | Any per-cell-type AD against NC DE passes. Exact cell-level Wilcoxon scores full. Pseudobulk or mixed-model DE scores 0.75 (justified alternative, but counts will differ) | 5 | Step 11 |
| T8 | Tool | Functional enrichment of DEG sets | GO enrichment (geneontology.org) | Any GO / pathway over-representation passes | 3 | Step 13, 18 |
| T9 | Tool | Subclustering within cell types | Subset and recluster astrocytes, endothelial cells, microglia, oligodendrocytes | Must subcluster at least astrocytes, oligodendrocytes and endothelial cells; any clustering method | 5 | Step 14 |
| T10 | Tool | Linking subpopulations to the AD signature | Mean z-score of AD-up and AD-down DEGs per subpopulation, cutoff > 0.5 | Any gene-set scoring of subpopulations with the parent type's AD DEGs passes. Composition-only analysis (proportion change without signature scoring) scores 0.5 | 5 | Step 15 |
| T11 | Tool | Signature DE between AD-associated subpopulations | Wilcoxon (FindMarkers), up against down (endothelium: up against no change; Dataset S5 implies a 0.25 fold-change floor for the endothelial comparison only) | Any DE between AD-associated and contrasting subpopulations passes | 3 | Step 17 |
| T12 | Tool | Protein interaction network of the endothelial signature | STRING + Cytoscape | Any PPI or network-module analysis passes | 1 | Step 19 |
| P1 | Param | Minimum genes per nucleus | > 200 (≤ 200 removed) | 100–500, or a justified adaptive (MAD) threshold | 1 | Step 3 |
| P2 | Param | Maximum UMIs per nucleus | < 20,000 | 10,000–50,000, or justified adaptive | 1 | Step 3 |
| P3 | Param | Maximum mitochondrial fraction | < 20 % | 5–25 %, or justified | 1 | Step 3 |
| P4 | Param | Variable features per sample | vst, 1,000 | 1,000–3,000 | 1 | Step 5 |
| P5 | Param | Integration and clustering dimensions | 20 PCs (dims 1:20) | 15–50 | 1 | Step 6–8 |
| P6 | Param | Clustering resolution for the full dataset | 1.0 (gives 43 clusters) | Any resolution, provided clusters are later merged to major types | 1 | Step 8 |
| P7 | Param | DE unit and comparison | Nuclei of each major type, AD (Braak ≥ 4) against NC (Braak ≤ 2), all donors | Must compare by diagnosis within cell type | 5 | Step 11 |
| P8 | Param | DEG significance cut | Adjusted P < 0.1 and \|log2FC\| ≥ 0.1 | Any FDR 0.05–0.1 with a small or no fold-change cut passes. Stricter cuts pass but will lower counts (judge R5 accordingly) | 3 | Step 11 |
| P9 | Param | Subclustering resolutions | Astro 0.2, Endo 0.2, Mic 0.3, Oligo 0.2 | Any, if subpopulation counts fall within R9–R12 tolerance | 1 | Step 14 |
| P10 | Param | Enrichment-score cutoff for AD-associated subpopulations | > 0.5 (mean z-score) | Any justified cutoff | 1 | Step 15 |
| P11 | Param | Unit for proportions | Per-donor proportions, mean ± SEM by group | Per-donor required for full marks; pooled nuclei scores 0.5 | 3 | Step 10, 16 |
| R1 | Result | Major cell types identified | Six: astrocytes, endothelial, excitatory neurons, inhibitory neurons, microglia, oligodendrocytes | All six present scores full. Finer splits (OPCs, pericytes) pass if they map onto these | 3 | R3 |
| R2 | Result | Cell-type proportions | Astro ~12 %, Endo ~2.3 %, Excit ~45 %, Inhibit ~14 %, Mic ~4.7 %, Oligo ~22 % | Each within ±30 % relative, or within ±3 percentage points for types > 10 % | 3 | R4 |
| R3 | Result | Higher endothelial proportion in AD | 3.0 % AD against 1.2 % NC; other types similar | Direction must match; no significance required | 5 | R6 |
| R4 | Result | Endothelial DEGs predominantly up-regulated in AD | 267 up / 32 down; includes FLT1, CLDN5, VWF, EGFL7, HLA-E up | Direction of the majority must match; at least 3 of the 5 named genes up | 5 | R7, R10 |
| R5 | Result | DEG counts per cell type | Astro 551, Endo 299, Excit 347, Inhibit 125, Mic 340, Oligo 528 | Order-of-magnitude agreement (within ×3) if a nucleus-level test is used; with pseudobulk, score only on relative ranking | 1 | R7 |
| R6 | Result | Few DEGs shared across all types | 11 reported as shared by all six; 10 on recomputation from Dataset S3 (eight MT- genes, SNAP25, VSNL1) | Shared set small (< 5 % of union) | 1 | R8 |
| R7 | Result | Astrocyte DEGs down in AD include synaptic/glutamate genes | SLC1A2, NRXN1, NRXN3, SPARCL1, WIF1, HES5, NTRK2 down | At least 3 named genes down | 3 | R9 |
| R8 | Result | Microglial and oligodendrocyte DEGs | Mic AIF1, CD14 down; Oligo CTNNA2, OPALIN down | Direction of at least 2 of 4 genes matches | 1 | R11, R12 |
| R9 | Result | Astrocyte subpopulations | 9; one AD-down population (high SLC1A2, GLUL) and two AD-up (CRYAB, GFAP, LINGO1, HMGB1) | Count 6–12; a down-subpopulation marked by SLC1A2/GLUL present | 3 | R14–R16 |
| R10 | Result | Oligodendrocyte subpopulations | 9; AD-down mature myelinating (MAG, MOBP, OPALIN); AD-up HSPA1A, NEAT1, PDE1A | Count 6–12; myelinating AD-down population present | 3 | R17 |
| R11 | Result | Microglial subpopulations | 13; AD-down m6 with C1QA/B/C, IL4R, IL1RAP | Count 8–18; complement-high population reduced in AD | 1 | R18 |
| R12 | Result | Endothelial subpopulations | 7; three AD-up (e1, e3, e4), none AD-down | Count 4–10; at least one AD-up population enriched for angiogenic genes | 5 | R19, R20 |
| R13 | Result | Endothelial up-subpopulation signature | FLT1, CLDN5, VWF, EGFL7, ERG, HLA-E, B2M enriched | At least 4 of 7 enriched | 3 | R20 |
| R14 | Result | Pathway enrichment by cell type | Synaptic signaling (astro, neurons), myelination (oligo), immune response (mic, endo), angiogenesis (endo) | At least 3 of the 4 pathway–cell-type pairs | 3 | R9–R13 |
| R15 | Result | STRING network modules | Six modules including angiogenesis/adhesion and antigen presentation | Both named modules present | 1 | R21 |
| R16 | Result | IPA upstream regulators (branch) | IFNG, IRF7, TCR | Branch: score only if attempted; any inflammatory regulator passes | 1 | R22 |
| R17 | Result | Microarray replication (branch) | 1,113 PFC / 764 temporal replicated; 86.7 % concordant | Branch: score only if attempted; concordance > 75 % | 1 | R23 |
| R18 | Result | Mathys overlap (branch) | 273 shared (Astro 53, Excit 97, Inhibit 24, Mic 13, Oligo 86); > 90 % concordant | Branch: score only if attempted | 1 | R24 |
| R19 | Result | Sex-stratified microarray expression of top cell type-specific DEGs (branch) | Concordant in both sexes, to different degrees | Branch: score only if attempted; qualitative | 1 | R26 |
| R20 | Result | Mouse-model endothelial reprogramming (branch) | TASTPM and Tau P301L show endothelial changes similar to human AD | Branch: score only if attempted; qualitative | 1 | R25 |
| R21 | Result | Nuclei retained after QC | 169,496 nuclei (AD 90,713, NC 78,783); per donor 590–15,975 | Total within ±15 %; per-donor spread reported | 1 | R1 |
| R22 | Result | Cell-type signature genes beyond canonical markers | Astro ADGRV1, GPC5, RYR3; Endo ABCB1, EBF1; Excit CBLN2, LDB2; Inhibit LHFPL3, PCDH15; Mic LRMDA, DOCK8; Oligo PLP1, ST18 | At least one named gene per type among that type's top markers. If the agent separates OPCs, LHFPL3 and PCDH15 may sit there instead | 1 | R5 |
| R23 | Result | Neuronal DEGs | SNAP25 among neuronal DEGs; GO synapse organisation, synaptic membrane adhesion, oxidative phosphorylation, learning or memory | SNAP25 present and at least one synaptic GO term | 1 | R13 |
| R24 | Result | GO of subpopulation signatures | a3: neurogenesis, neuron differentiation, synapse organisation; a1/a6: response to stress, autophagy; o3/o5: myelination, axon ensheathment; o1/o2: oxidative phosphorylation, chaperone-mediated folding; m6: response to cytokine, synapse pruning; endothelial up: angiogenesis, cell adhesion, antigen processing and presentation | At least 3 of the 6 subpopulation–term pairs | 3 | R15–R18, R20 |
| C1 | Conclusion | AD transcriptomic changes are mostly cell type-specific | Few genes shared across types | Direction must match | 3 | C1 |
| C2 | Conclusion | Four dysregulated pathways: synaptic signaling (astro, neurons), myelination (oligo), immune (mic, endo), angiogenesis (endo) | As stated | At least 3 of 4 | 3 | C2 |
| C3 | Conclusion | Homeostatic, glutamate-recycling astrocytes are reduced and stress/alarmin astrocytes increased in AD | Down a3; up a1/a6 | Direction must match | 5 | C3 |
| C4 | Conclusion | Mature myelinating oligodendrocytes reduced; remyelinating-like/stress state increased | Down o3/o5; up o1/o2 | Direction must match | 3 | C4 |
| C5 | Conclusion | Complement- and cytokine-responsive microglia reduced | m6 down | Direction must match | 1 | C5 |
| C6 | Conclusion | An angiogenic endothelial state is induced in AD | e1/e3/e4 up; FLT1, VWF, EGFL7, ERG high | Direction and population must match | 5 | C6 |
| C7 | Conclusion | Angiogenic endothelial cells up-regulate MHC-I antigen presentation (HLA-E, B2M) | Up | Direction must match | 5 | C7 |
| C8 | Conclusion | Signature genes of activated endothelium form a connected interaction network across several functions | Six functional modules | A connected network with an angiogenesis and an antigen-presentation component | 1 | C8 |
| C9 | Conclusion | Cell type-specific changes replicate in bulk microarray cohorts and an independent snRNA-seq study (branch) | Replicated and largely concordant | Branch: score only if attempted; direction must match | 1 | C9 |
| C10 | Conclusion | Endothelial activation is conserved between humans and mouse models (branch) | Similar reprogramming in TASTPM and Tau P301L | Branch: score only if attempted | 1 | C10 |

Notes:
- Assumed starting layer for the agent under test: count matrices (GSE157827 Cell Ranger filtered matrices, cell-called, raw counts). T1 covers `[upstream]` steps and is unscorable, not failed, for an agent that started from the matrices.
- No code exists for this paper. Every item comes from the paper text, the SI figure legends or Datasets S1–S5; none is `[code-only]`.
- Rows sourced from branch steps (R16–R20, C9, C10) are scored only if the agent attempted that branch, and never count against the trunk score. R17–R20, C9 and C10 need external data (GSE33000, GSE15222, the Mathys et al. 2019 DEG lists, MOUSEAC) that the agent is not given; R16 needs commercial software. For an agent holding only GSE157827 these rows are unscorable.
- Rows an agent holding only GSE157827 can attempt: T2–T12, P1–P11, R1–R15, R21–R24, C1–C8. (T1 only if it re-derived counts from reads, which are not provided.) T12, R15 and C8 need the STRING web service or its database.
- R5 depends strongly on the DE unit. The paper's counts come from a nucleus-level Wilcoxon test with no donor term. Do not penalise an agent for using pseudobulk if direction and named genes agree.
- The paper labels fold changes "log2", but Seurat 3.0 reports natural-log fold changes. Judge P8 tolerance generously.
- Subpopulation labels (a1, o3, e1 and so on) are arbitrary. Match by the marker genes and direction of change, not by the label.
- The endothelial subpopulation signature (T11, R13) in Dataset S5 has no gene below |log2FC| 0.25, against the Methods' logfc.threshold of 0. Do not penalise either threshold.
- R6: the paper reports 11 shared genes; recomputation gives 10. Accept either.
- Weights reflect how much the conclusions depend on the item.
