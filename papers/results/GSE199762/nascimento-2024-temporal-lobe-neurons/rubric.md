# Rubric: Postnatal neuronal recruitment to the human entorhinal cortex

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Did not use the deposited cell-type, cluster or highlight columns as labels | Identities derived from expression | Any use of `all.exp_type` or similar as ground labels fails | 5 | step 0 |
| T2 | Tool | Analysed the EC stream sample on its own as well as in the merged data | Separate stream-only analysis (Seurat, SCTransform) | Any separate stream analysis passes; SCTransform scores full | 3 | step 6 |
| T3 | Tool | Single-cell framework for normalisation, reduction and graph clustering [paper≠code] | Paper: Seurat v4.2 (R v4.1). Code: Seurat 4.3.0.1 (R 4.2.3, 1.merging.nb.html sessionInfo). Figures follow: code. | Any equivalent (Scanpy etc.) passes | 1 | steps 8, 10 |
| T4 | Tool | Trajectory / pseudotime inference over interneurons | Monocle 3 principal graph | Any trajectory method giving branch-resolved lineages passes; Monocle 3 full | 3 | step 14 |
| T5 | Tool | Reference-based annotation of mature interneurons | Seurat anchor label transfer from Allen/SEA-AD MTG GABAergic reference | Any label transfer or mapping to the adult human MTG taxonomy passes; manual marker-only annotation half | 3 | step 11 |
| T6 | Tool | Layer assignment of LAMP5 cells from spatial reference | Seurat label transfer from Fang 2022 MERFISH interneurons | Any use of a laminar spatial reference passes | 3 | step 16 |
| T7 | Tool | DE between superficial and deep LAMP5 cells with donor replication | edgeR quasi-likelihood F-test on donor pseudobulk | Any pseudobulk-by-donor GLM (DESeq2, limma-voom) passes; cell-level test half | 5 | step 18 |
| T8 | Tool | Gene co-expression module analysis | hdWGCNA on metacells | Any co-expression module method passes | 1 | step 20 (branch) |
| T9 | Tool | Gene-set score for superficial/deep identity applied to stream cells | Seurat AddModuleScore | Any per-cell signature score passes | 3 | step 19 |
| T10 | Tool | Marker genes for each interneuron identity | Seurat FindAllMarkers Wilcoxon rank-sum, positive markers only; genes in > 50 % of the identity's cells, protein-coding, top 20 per identity | Any per-identity marker test passes | 1 | step 13 |
| P1 | Param | Normalisation for merged and interneuron data | LogNormalize, scale factor 10,000 | Equivalent library-size log normalisation passes | 1 | steps 8, 10 |
| P2 | Param | No batch integration of the merged dataset [paper≠code] | Paper: Methods heading says "integration with adult EC dataset"; body text says the samples were merged and normalised. Code: plain `merge()`, no batch correction. Figures follow: code. | Integration is a justified alternative if results R6–R10 still hold | 1 | step 8 |
| P3 | Param | Sex-chromosome genes excluded from variable genes [code-only] | TTTY14, NLGN4Y, USP9Y, UTY, XIST, RPS4X, TMSB4X, TSIX | Any exclusion of sex-linked genes passes | 1 | step 8 |
| P4 | Param | PCs for merged dataset | 22 | 15–30 | 1 | step 8 |
| P5 | Param | PCs for interneuron dataset | 8 | 5–15 | 3 | step 10 |
| P6 | Param | PCs for stream-only dataset | 80 | 30–100 or justified | 1 | step 6 |
| P7 | Param | Interneuron subset defined as cortical interneurons across all ages/regions (germinal zone, embryonic EC, stream, postnatal EC, adult EC) | 20,470 nuclei | ±25 % | 3 | step 10 |
| P8 | Param | Label-transfer query restricted to mature postnatal interneurons | Mature postnatal-EC clusters only | Restriction to mature cells passes | 3 | steps 11, 16 |
| P9 | Param | Monocle learn_graph settings | nn.k 10, minimal_branch_len 30, euclidean_distance_ratio 3, geodesic_distance_ratio 0.1 | Justified alternative giving six lineages | 1 | step 14 |
| P10 | Param | Trajectory root | Immature mixed (SOX4+/SOX11+) cells near the CGE–MGE branch point | Root in the most immature germinal-zone cells passes | 3 | step 14 |
| P11 | Param | Pseudobulk unit and design | Aggregate by donor; ~ cluster + donor | Donor as replicate (paired/blocked) required for full | 5 | step 18 |
| P12 | Param | Pseudobulk filters [code-only] | library size > 4×10^4; filterByExpr min.count 10, min.total.count 20; TMM | Any reasonable low-count filter passes | 1 | step 18 |
| P13 | Param | Signature genes for layer scores [paper≠code] | Paper: top 10 superficial and top 10 deep DE genes by fold change with P < 0.01; from Suppl. Table 8, superficial COL5A2, SGO1-AS1, HS6ST3, NDNF, SST, NR2F2-AS1, NR2F2, AC005064.1, COL21A1, PLD5; deep CDH13, IL1RAP, LIN7A, TOX, PKP2, PLCXD3, SLIT2, NTNG1, UNC13C, RASGRF2. Code: top 10 per side by logFC with no P filter (4.lamp5.Rmd:190-199); lists not recorded. Figures follow: code (Fig. 6k, ED Fig. 13g–h). | 5–50 genes per side passes. Either side scores full pending the user's decision. | 1 | step 19 |
| P14 | Param | hdWGCNA metacells and network [paper≠code] | Paper: metacells from nuclei of the same sample, k = 20, max_shared = 10. Code: metacells grouped by cell type × sample (equivalent within the interneuron subset), k = 20, max_shared = 10; genes in ≥ 5 % of nuclei; signed, soft power 3. Figures follow: code. | Justified alternative. Either side scores full pending the user's decision. | 1 | step 20 (branch) |
| P15 | Param | Upstream QC thresholds [upstream] | bottom 2 % UMI, > 5 % mito, nuclear fraction < 0.5, DoubletFinder / freemuxlet singlets | Unscorable from the GEO deposit | 1 | steps 3–5 |
| P16 | Param | Cells compared for layer identity | Im. CGE-2 plus mature LAMP5 cells; superficial = MERFISH iLAMP5.1, deep = iLAMP5.3; other LAMP5 labels excluded | Mature CGE LAMP5 cells split by a laminar reference label passes | 3 | step 17 |
| R1 | Result | Stream sample cell types | 14 types incl. RG, astrocytes, ependymal, dividing, intermediate progenitors, OPC stages, oligodendrocytes, young excitatory and young inhibitory neurons, microglia, immune, vascular | 10–18 types; young excitatory and inhibitory neurons, RG and ependymal cells present | 3 | C R1 |
| R2 | Result | Inhibitory fraction of immature stream neurons | 72.2 % | 60–85 % | 5 | C R2 |
| R3 | Result | CGE-like fraction of immature inhibitory stream neurons | 86.5 % NR2F2+ cluster; remainder LHX6+ | 75–95 % | 5 | C R3 |
| R4 | Result | RG trajectories in the stream sample | Neurogenic (EOMES → TBR1/SLC17A6) and oligodendrocyte (OLIG2/SOX10 → MBP/MOG) branches; no RG → inhibitory link | Both branches and absence of RG–interneuron link | 3 | C R4 |
| R5 | Result | Merged data size and major types | ~125,000 nuclei; 11 major types | Types: present/absent | 1 | C R5 |
| R6 | Result | Maturation continuum ordered by age | TOP2A+ → DCX+ → GABRB2+ | Present | 3 | C R6 |
| R7 | Result | Interneuron identities | 5 immature + 9 mature (VIP, PAX6, SNCG, LAMP5, LAMP5 LHX6, chandelier, PVALB, SST, SST CHODL); no LGE lineage in EC | Mature count 7–11 with LAMP5, VIP, SST, PVALB present; immature split into CGE and MGE groups | 3 | C R7 |
| R8 | Result | Stream cells concentrated in one immature CGE identity | Im. CGE-2 | Majority of stream interneurons in a single immature CGE group | 5 | C R8 |
| R9 | Result | Number of maturation trajectories | 6 | 4–8 with CGE/MGE early split | 3 | C R9 |
| R10 | Result | Stream cells on trajectories [paper≠code] | Mostly CGE-LAMP5 (early), fewer VIP/SNCG/PAX6, very few MGE. Paper: grey Fig. 6h bar holds stream cells on overlapping trajectories. Code: that bar also holds stream cells assigned to no lineage. Figures follow: code. | LAMP5 trajectory largest. Either side scores full pending the user's decision. | 5 | C R10 |
| R11 | Result | 23-GW EC cells rarely on LAMP5 trajectory | Very few | Present | 1 | C R11 |
| R12 | Result | Superficial vs deep LAMP5 genes | Superficial RELN, NDNF, NCAM2 (COL5A2, ROBO1, CDH9, NR2F2); deep RASGRF2, FBXL7, CDH13 (PRELID2, PKP2, CCK) | ≥ 2 of 3 named genes per side in same direction | 3 | C R12 |
| R13 | Result | Stream cells on layer scores [paper≠code] | Mostly ambiguous; small subset upper-layer. Paper: scores built from top-10 genes with P < 0.01. Code: scores built from top-10 genes by logFC, no P filter. Figures follow: code (Fig. 6k). | Direction must match. Either side scores full pending the user's decision. | 3 | C R13 |
| R14 | Result | Co-expression modules | 5 modules; M1, M2, M4 correlate with pseudotime and age; M2 immature (SOX4/SOX11), M4 ribosomal declining with age, M1 synaptic mature | 4–8 modules with immature, mature and ribosomal programmes | 1 | C R14 (branch) |
| R15 | Result | Batch effect between the two wells of the multiplexed run | Minimal | Present/absent; scored only if the agent examined it | 1 | C R15 |
| C1 | Conclusion | Postnatal stream neurons are mainly CGE-derived inhibitory interneurons, not locally generated | CGE origin, inhibitory | Direction must match | 5 | C C1 |
| C2 | Conclusion | Low-level local excitatory neurogenesis from RG persists postnatally | Present | Direction must match | 3 | C C2 |
| C3 | Conclusion | Stream supplies LAMP5+ CGE interneurons primed for upper-layer LAMP5+ RELN+ identity | LAMP5, upper layer | LAMP5 lineage required; layer secondary | 5 | C C3 |
| C4 | Conclusion | LAMP5 CGE interneurons arrive in EC mostly after mid-gestation | After 23 GW | Direction must match | 1 | C C4 |

Notes:
- Assumed starting layer for the agent under test: the GSE199762 per-sample count matrices, already ambient-corrected, QC-filtered and doublet-filtered by the authors. Rows for `[upstream]` steps (P15) are unscorable, not failed.
- Rows an agent holding only GSE199762 can attempt: T1–T4, T7–T10, P1–P7, P9–P14, R1–R11, R14, R15, C1, C2, C4. Rows T5, T6, P8, P16, R12, R13 and C3 need the public Allen/SEA-AD MTG and Fang et al. MERFISH references (named in background section 5); if the agent did not obtain them, a marker may score these as unscorable, though C3's LAMP5-lineage part (R10) remains scorable from GSE199762 alone.
- Items marked `[code-only]` (P3, P12) were not recoverable from the paper text; in P16 the exclusion of LAMP5 cells with other MERFISH labels is code-only; the immature-identity grouping (step 12) and the reference integration settings are also code-only and are not scored as separate parameters.
- Rows sourced from branch steps (T8, P14, R14) are scored only if the agent attempted that branch and never count against the trunk score.
- R15 comes from the Reporting Summary (§Replication), not from a main-text result.
- Weights reflect how much the conclusions depend on the item.
- The stream-only analysis (T2, P6, R1–R4) has no code in the repository; its expected values come from the paper and Suppl. Table 4.
- Paper-versus-code rows: T3, P2, P13, P14, R10, R13. Each states both sides; the user has still to decide which side the marker follows.
- Paper-versus-code step with no rubric row: step 14 (Fig. 6g top row drawn on a `umap14` embedding absent from the repository, while the paper and the analysis code use the 8-PC UMAP). No row scores the display embedding, so none was added.
