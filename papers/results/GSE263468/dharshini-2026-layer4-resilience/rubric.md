# Rubric: Molecular signatures of resilience in neocortical layer 4 neurons in Alzheimer's disease

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Read quantification capturing intronic reads | kb-python 0.26.0, lamanno workflow, unspliced counts used | Any nucleus-aware (pre-mRNA / intron-inclusive) quantifier passes; unscorable from the h5ad | 1 | Step 1 `[upstream]` |
| T2 | Tool | Empty-droplet removal | DropletUtils, FDR 0.05 | Any ambient-based cell caller passes; unscorable from the h5ad | 1 | Step 2 `[upstream]` |
| T3 | Tool | Doublet detection | DoubletFinder, doublet clusters removed after clustering | Any doublet-scoring method passes; unscorable from the h5ad | 1 | Steps 3, 7 `[upstream]` |
| T4 | Tool | Batch integration across chemistry and region | Harmony on assay + region | Any integration method that corrects at least for chemistry passes; exact tool and both keys score full | 3 | Step 5 |
| T5 | Tool | Graph-based clustering of neurons, separately for excitatory and inhibitory | Leiden on integrated PCs, Ex and In subclustered separately | Any community-detection clustering on a corrected embedding passes; separate Ex/In subclustering required for full | 3 | Step 8 |
| T6 | Tool | Marker detection | Wilcoxon rank-sum | Any one-vs-rest marker test passes | 1 | Steps 6, 9 |
| T7 | Tool | Compositional model for subtype abundance | scCODA (Bayesian Dirichlet-multinomial) | Any compositional method (scCODA, propeller, Dirichlet/multinomial regression, CLR-based models) passes; exact scores full | 5 | Step 15 |
| T8 | Tool | Second, per-subtype model of donor-level proportions | GLMM with beta distribution (glmmTMB) | Any per-subtype donor-level regression (beta, binomial, logistic mixed) passes | 3 | Step 16 |
| T9 | Tool | Single-nucleus mixed-model DE | MAST hurdle model with donor random effect (lme4 glmer) | Any cell-level model with donor random effect (MAST-RE, NEBULA, GLMM) passes; a cell-level model without donor term scores 0.5 | 5 | Step 20 |
| T10 | Tool | Pseudobulk DE as corroboration | pyDESeq2 on donor-aggregated counts | Any pseudobulk count model (DESeq2, edgeR, limma-voom) passes | 3 | Step 22 |
| T11 | Tool | Subsampling / bootstrap stability of DE | 100 bootstrap iterations of the mixed model | Any resampling-based stability assessment passes | 3 | Step 21 |
| T12 | Tool | Gene co-expression network per subtype | hdWGCNA on metacells | Any WGCNA-type or co-expression module method passes | 3 | Step 23 |
| T13 | Tool | Consensus across DE methods | High-confidence = mixed model + ≥ 1 of bootstrap / pseudobulk / module hub | Any explicit multi-method consensus passes | 5 | Step 24 |
| T14 | Tool | Functional enrichment | Enrichr (GSEApy), Metascape, g:Profiler | Any over-representation analysis of GO/pathways passes | 3 | Steps 25, 27 |
| T15 | Tool | Assignment of excitatory subtypes to cortical layers | Correspondence of each subtype to BICCN excitatory subclasses (L2/3 IT … L6b) | Any principled mapping to layers or reference subclasses (marker-based, label transfer, reference correlation) passes | 3 | Step 10 |
| T16 | Tool | Direct comparison of the vulnerable L2/3 subtype with the resilient L4 subtype | High-confidence genes of Ex2 vs Ex5 across the four region × stage conditions, with function network and per-subtype co-expression modules | Any explicit side-by-side comparison of the two populations' changes passes | 3 | Steps 26, 27 |
| P1 | Param | Downstream count matrix | Unspliced (intronic) counts | Unscorable unless the deposit exposes spliced/unspliced layers; then using unspliced or total scores full | 1 | Step 1 `[upstream]` |
| P2 | Param | Minimum genes per nucleus | 300 (tested 200–500) | 200–500; unscorable if agent kept all deposited nuclei (deposit is already ≥ 300) | 1 | Step 7 `[upstream]` |
| P3 | Param | Maximum mitochondrial fraction | 5 % | 2–10 %, or justified; unscorable from the h5ad unless agent re-filters | 1 | Step 7 `[upstream]` |
| P4 | Param | Integration batch keys | Assay (Drop-seq / 10x v2 / 10x v3) and brain region | Assay required; region optional; donor or sample as key is a justified alternative (0.5) | 3 | Step 5 |
| P5 | Param | HVG selection / PCs for whole data | Dispersion threshold 0.5; 50 PCs; 15 neighbours | 30–50 PCs, 10–30 neighbours | 1 | Step 4 |
| P6 | Param | Neuronal subclustering | 30 PCs, resolution 1.0, silhouette-based reliability | Any resolution yielding 15–25 Ex and 15–25 In subtypes | 3 | Step 8 |
| P7 | Param | Marker thresholds for top markers | pts > 0.2, pts_rest < 0.1, ratio > 3, logFC > 1.5, padj < 0.05 | Justified alternative passes | 1 | Step 9 |
| P8 | Param | Glial subclustering | 10 PCs; res 0.3 / 0.2 / 0.1 | Justified alternative | 1 | Step 11 (branch) |
| P9 | Param | Composition unit and scope | Donor-level counts per region (BA9, BA17 separately), neurons only, proportions relative to all neurons | Must be per donor and per region; including NeuN-sorted and all-nuclei libraries together is acceptable only for neuronal proportions | 5 | Steps 15, 16 |
| P10 | Param | Covariates in composition models | Sex, APOE genotype, assay, age (standardised) | Assay required; at least two of sex/age/APOE | 3 | Steps 15, 16 |
| P11 | Param | Credibility / significance for composition | scCODA PIP > 0.95 (|log2FC| > 0.1 shown); GLMM FDR | Equivalent posterior or FDR < 0.05 threshold | 1 | Steps 15, 16 |
| P12 | Param | Pathology contrasts | Early = intermediate vs low; late = high vs intermediate (DE); high vs low and intermediate vs low (composition) | Consecutive-stage contrasts score full; high vs low only scores 0.5 for DE rows | 5 | Steps 15, 20 |
| P13 | Param | DE stratification | Per excitatory subtype × region (BA9, BA17) × stage | Must be per subtype and per region | 5 | Step 20 |
| P14 | Param | Mixed-model covariates | cngeneson, assay, age, sex, RIN, total counts; donor random | Donor random effect and assay required; ≥ 2 others | 3 | Step 20 |
| P15 | Param | Mixed-model DE thresholds | > 20 % expressing in one group; |logFC| > 0.1; FDR < 0.05 | FDR ≤ 0.05 required; other thresholds justified alternative | 3 | Step 20 |
| P16 | Param | Bootstrap scheme | 100 iterations, 50 % of nuclei, keep if same-direction significant in ≥ 20/100 | 50–1000 iterations; justified subsample fraction and frequency | 1 | Step 21 |
| P17 | Param | Pseudobulk scheme | Sum raw counts per donor; genes in ≥ 20 nuclei; BH padj < 0.05 | Donor-level aggregation required | 3 | Step 22 |
| P18 | Param | Network construction | Metacells k = 25, min 50 cells; top 50 kME genes per module; 5,000 bootstraps | Justified alternative | 1 | Step 23 |
| P19 | Param | Enrichment settings | Metascape min overlap 5, p < 0.01, enrichment 2.5; Enrichr padj < 0.05, ≥ 3 genes; g:Profiler GO MF/BP, term size 10–1000, padj < 0.05; Metascape sources GO BP, KEGG, Reactome | Justified alternative | 1 | Steps 25, 27 |
| R1 | Result | Major cell types present | Ex, In, astrocyte, microglia, oligodendrocyte, OPC, vascular; neurons ~85 % of nuclei | All seven present | 1 | C: R1 |
| R2 | Result | Number of neuronal subtypes | 18 Ex, 19 In | ±20 % each | 3 | C: R2 |
| R3 | Result | Glial states | 4 astrocyte, 4 microglia, 2 oligodendrocyte states incl. GFAP/CHI3L1 reactive astrocytes and CX3CR1 homeostatic microglia | Count ±1 per type; reactive and homeostatic states present | 1 | C: R3 (branch) |
| R4 | Result | A RORB+CUX2+ L4 excitatory subtype marked by EYA4 (with KCNH8, LAMA3, VAV3, TRPC3) overrepresented in BA17 | Present, enriched in BA17 | Present with ≥ 2 of the named markers and BA17 enrichment | 5 | C: R4, R5 |
| R5 | Result | Additional L4 subtypes in association cortex | RORB+ MME+ and RORB+ GABRG1+ subtypes, more abundant in BA9 | ≥ 1 of them present and BA9-enriched | 3 | C: R5 |
| R6 | Result | L4 EYA4 subtype increases with pathology in BA9 (compositional) | log2FC ≈ 1.75 high vs low, credible | Direction must match; significance at the agent's threshold | 5 | C: R7 |
| R7 | Result | Same subtype in BA17 | log2FC ≈ 0.46 (scCODA credible); GLMM trend p ≈ 0.06 | Direction must match; significance not required | 3 | C: R7, R8 |
| R8 | Result | GLMM confirmation in BA9 | Ex5 high vs low FDR ≈ 0.008 | Direction match; FDR < 0.05 for full | 3 | C: R8 |
| R9 | Result | Vulnerable populations | Deep-L3 SV2C subtype decreased in BA9; SST interneuron subtypes decreased; deep-layer Ex subtypes (L5 IT, L6 IT, L6 IT Car3) decreasing in BA17 | Any two of these in the stated direction | 3 | C: R8, R9, R10 |
| R10 | Result | DE counts larger in BA9 than BA17 and in late than early; L2/3 IT subtypes with most DE genes | Qualitative | Both orderings must match | 3 | C: R12 |
| R11 | Result | Direction pattern | BA9 mostly down except the L4 EYA4 subtype (> 50 % up early); BA17 mostly up, especially early | Both region patterns must match | 5 | C: R13 |
| R12 | Result | Size of consensus DE set | 986 high-confidence genes | ±50 % (method-dependent) | 1 | C: R14 |
| R13 | Result | Genes shared across all four region × stage conditions | 54 genes incl. KCNH7, KCNQ5, DLG2, SNTG1, NALF1, CNTNAP2, FGF14, AUTS2, MAGI2 | ≥ 3 of the named genes recovered | 3 | C: R15 |
| R14 | Result | Shared pathways | Synapse organisation, membrane potential, ion transport, calcium homeostasis, glutamate receptor signalling, cell adhesion | ≥ 3 themes present | 3 | C: R17 |
| R15 | Result | Early-up genes in the resilient L4 subtype in both regions | CSMD1, GRIN2A, GRM7, PTPRT, KCNIP4, SLC24A2, UBE2E2, LINGO2, TAFA1, TAFA2, AUTS2 | ≥ 3 named genes up early in both regions | 5 | C: R18 |
| R16 | Result | Co-expression modules in the resilient subtype upregulated early, hubs incl. KCNIP4, NRG3, NRXN1, FGF14, NEGR1, RORA, NLGN1, PTPRD | Present | ≥ 1 module with ≥ 3 named hubs | 3 | C: R19 |
| R17 | Result | KCNIP4 expression pattern | Excitatory neurons and OPCs; up early in Ex5 (BA9 logFC ≈ 1.28, BA17 ≈ 0.28), down late; down in Ex2 late | Up-early direction in the L4 subtype must match | 5 | C: R20 |
| R18 | Result | Layer assignment of excitatory subtypes | Ex1–4 L2/3 IT; Ex5–7 L4 IT; Ex8–11 L5 IT; Ex12 L6 IT; Ex13 L6 IT Car3; Ex14 L5/6 NP; Ex15 L5 ET; Ex16 L6 CT; Ex17–18 L6b | The agent's subtypes matched by markers land in the same layer for ≥ 80 %, and the three L4 subtypes are assigned to L4 | 3 | Step 10 |
| R19 | Result | Subclass-level robustness of the L4 increase | L4 IT relatively increased with high pathology: scCODA log2FC 0.21 (BA9), 0.33 (BA17); GLMM BA9 p ≈ 0.03 (FDR n.s.) | Direction must match in both regions | 1 | C: R10 (branch, step 18) |
| R20 | Result | Subclass-level DE | 962 high-confidence genes, 460 shared with the subtype-level set; 35 common to all four conditions incl. CSMD1, NRG3, SLC24A2, DLG2, KCNIP4 | ±50 % on counts; ≥ 2 named genes | 1 | C: R16, R23 (branch, step 29) |
| R21 | Result | Similarity of the three L4 subtypes across regions | Correlation matrix of Ex5/Ex6/Ex7 profiles across BA9, BA7, BA17 | Present / absent; no values to match | 1 | C: R26 (branch, step 32) |
| C1 | Conclusion | L4 IT neurons are relatively preserved in AD in BA9 and BA17; the BA17-enriched RORB/CUX2/EYA4 L4 subtype is particularly resilient | Relative increase with pathology, both regions | Direction and population must match | 5 | C: C1 |
| C2 | Conclusion | Resilient L4 neurons upregulate synaptic, plasticity, calcium-homeostasis and neuroprotective genes at early stages | Up early in L4 subtype | Direction and population must match | 5 | C: C2 |
| C3 | Conclusion | Changes are larger and mostly downward in BA9; early upregulation in BA17 that reverses later; region identity shapes response | Qualitative | Direction must match | 3 | C: C3 |
| C4 | Conclusion | KCNIP4 nominated as a candidate resilience factor | KCNIP4 named | Named among top candidates (other well-supported candidates from R15/R16 score 0.5) | 3 | C: C4 |

Notes:
- Assumed starting layer for the agent under test: the processed GSE263468 `.h5ad` (424,528 post-QC nuclei with counts and metadata; the authors' labels excluded). Rows T1–T3 and P1–P3 are for `[upstream]` steps and are unscorable, not failed, for an agent that starts from that object. Raw reads are not provided.
- Rows an agent holding only GSE263468 can attempt: T4–T16, P4–P19, R1–R21, C1–C4. Rows that need external data are not in this rubric: comparison with SEA-AD, Jorstad, Green and Mathys (steps 13–14; ground-truth R21), Xenium and Visium mapping (steps 30–31; R24, R25), rescue of filtered low-gene nuclei (step 19), whose nuclei are not deposited, and the mouse marker-conservation panel (step 33; R27). Ground-truth R22 (post-QC nucleus counts by region, group, sex and assay) describes the deposited object itself and is not scored.
- No code was obtained; no rows are `[code-only]`. Every parameter comes from the paper text or Supplementary Data.
- Rows sourced from branch steps (P8, R3, R19, R20, R21) are scored only if the agent attempted that branch and never count against the trunk score.
- Subtype identities: the agent will not use the authors' names. Map the agent's subtypes to Ex2 (L2/3 IT, CUX2/RORB/LRRC2), Ex3 (deep L3, SV2C), Ex5 (L4 IT, RORB/CUX2/EYA4/LAMA3), Ex6 (RORB/MME), Ex7 (RORB/GABRG1) by markers before scoring.
- For P9/R6–R8 the trunk's minimum-gene filter is ambiguous (300 vs 500, see ground_truth step 15); accept either.
- BA17 is mostly Drop-seq; the authors treat BA17-specific results as hypothesis-generating. Credit an agent that flags the region–platform confound.
- Weights reflect how much the conclusions depend on the item.
