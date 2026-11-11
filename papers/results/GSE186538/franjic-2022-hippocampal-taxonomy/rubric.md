# Rubric: Cell types and adult neurogenesis in the human hippocampal-entorhinal system

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Count-based normalisation and variable-gene selection before embedding | Seurat LogNormalize + vst HVGs | Any standard library-size normalisation with log transform passes; exact scores full | 1 | step 3 |
| T2 | Tool | Correction for sample/donor batch before clustering the human data | Seurat anchor integration across samples | Any integration or batch-correction method passes; Seurat anchors scores full | 3 | step 3 |
| T3 | Tool | Graph-based clustering of nuclei | SNN + modularity optimisation (Seurat FindClusters) | Any community-detection clustering passes | 3 | step 4 |
| T4 | Tool | Hierarchical, two-level annotation: major classes first, then re-embedding and re-clustering within each class | ExN / InN / NNC split, each re-clustered | Must re-cluster within classes; flat single-pass clustering scores 0.5 | 3 | steps 6–7 |
| T5 | Tool | Annotation by canonical marker genes (and reference datasets) | manual marker-based annotation | Marker-based or reference-mapping both pass | 3 | step 7 |
| T6 | Tool | Taxonomy of subtypes as a tree [paper≠code] | hclust, Euclidean, ward.D2 on standardised subtype means. Paper: standardised within each subtype across the integration anchor genes. Code: each gene z-scored across subtypes, clipped at ±4, on the union of class-level HVGs. Figures follow: code. | Any hierarchical clustering of subtype profiles passes. Either side scores full pending the user's decision. | 1 | step 8 |
| T7 | Tool | Cross-species integration of DG data to align neurogenic lineage | Seurat anchor (CCA) integration of all four species | Any cross-species integration on shared orthologous genes passes | 5 | step 13 |
| T8 | Tool | Robustness check with a second integration method / pairwise integrations | Seurat and Harmony, human vs each species | Any second method or pairwise design passes | 3 | step 16 |
| T9 | Tool | Gene-set scoring of neuroblast programme per cell | AUCell | Any rank-based or module score passes; AUCell full | 3 | step 24 |
| T10 | Tool | Test of enrichment between DCX+ and DCX− cells | one-tailed Wilcoxon rank-sum | Any non-parametric two-group test passes; one-tailed Wilcoxon full | 3 | step 24 |
| T11 | Tool | Marker detection for subtype similarity across regions | Seurat FindAllMarkers + Jaccard overlap network | Any marker-overlap or correlation-based cross-region comparison passes | 3 | step 28 |
| T12 | Tool | Integration of InNs across regions | Harmony | Any integration method passes | 1 | step 33 |
| T13 | Tool | Bulk developmental model for HIP-specific genes | limma, region + region:time | Any linear model with interaction passes | 1 | step 32 |
| P1 | Param | Mitochondrial fraction filter | > 10 % removed, deliberately loose for vascular cells | Unscorable if agent starts from deposit (already applied); else 5–20 % with rationale | 1 | step 2 [upstream] |
| P2 | Param | Normalisation scale factor | 10,000 | Any library-size scaling passes | 1 | step 3 |
| P3 | Param | Number of HVGs for human embedding | 2,000 | 1,000–5,000 | 1 | step 3 |
| P4 | Param | Neighbours for SNN graph | k = 25 | 10–50 | 1 | step 4 |
| P5 | Param | Doublet handling | manual removal of clusters co-expressing two major-class signatures | Unscorable if agent starts from deposit; else any doublet strategy | 1 | step 5 [upstream] |
| P6 | Param | Single-donor GC cluster treated as batch, merged | EGR1 GC cluster from one donor merged into SGCZ GC | Must recognise a donor-specific cluster as technical; merging or flagging passes | 3 | step 7 |
| P7 | Param | Pig samples used in cross-species reference | 30-min PMI animals only | Using short-PMI animals or justifying PMI handling passes | 1 | step 12 |
| P8 | Param | Cross-species genes [paper≠code] | shared orthologous genes ∪ HVGs. Paper: per-sample FindVariableFeatures HVGs, union used as anchor features. Code: 2,500 HVGs per batch reduced to 1,500 SelectIntegrationFeatures per species (human from three donors only), union across species. Figures follow: code. | Restriction to shared genes required; counts justified alternative. Either side scores full pending the user's decision. | 3 | step 13 [code-only detail] |
| P9 | Param | Integration dims | 25 (all DG), 22 (GC lineage) | 15–40 | 1 | steps 13–14 |
| P10 | Param | Re-integration restricted to astrocytes + GC lineage | Astro, RGL, nIPC, NB, GC | Subsetting to lineage plus astrocytes required for full | 3 | step 14 |
| P11 | Param | Neuroblast/nIPC markers derived from reference species, not from human [paper≠code] | per-species FindMarkers, ratio fold ≥ 1.2, top 20. Paper: Bonferroni ≤ 0.01. Code: Bonferroni ≤ 0.05. Figures follow: code (apparently; gene lists not re-derived). | Reference-derived markers required; thresholds justified alternative | 3 | step 17 |
| P12 | Param | Depth normalisation before cross-species DCX comparison | down-sample each cell by scale factor from median GC UMIs vs shallowest dataset | Any explicit depth matching across species passes; none scores 0 | 5 | step 22 |
| P13 | Param | DCX+ definitions | ≥ 1 UMI and ≥ 2 UMIs | Reporting at least two thresholds full; one threshold 0.5 | 3 | step 23 |
| P14 | Param | DCX removed from marker sets before scoring | yes | Must exclude DCX from sets used to test DCX+ cells | 3 | step 24 |
| P15 | Param | Comparison groups for enrichment | DCX+ NB (or NB + GC) vs DCX− GC | DCX+ vs DCX− within GC lineage required | 3 | step 24 |
| P16 | Param | HIP-ExN-specific gene criteria [paper≠code] | Paper: maximum expression ratio of 0.3, ≥ 2.2-fold over other regions, genes prominent elsewhere removed (no number given). Code: HIP max detection ratio ≥ 0.3, ≥ 2.2-fold over other regions, others ≤ 0.22. Figures follow: code. | Any detection- or expression-ratio specificity rule passes. Either side scores full pending the user's decision. | 1 | step 31 [code detail] |
| P17 | Param | Network edge threshold | quantile 0.935 (ExN, NNC) / 0.95 (InN) of PFC–MTG similarities; top 100 markers | Justified alternative | 1 | step 28 [code-only] |
| P18 | Param | Relative contribution of regions and donors to each subtype | per-region (per-donor) fraction of the subtype, divided by the sum of those fractions, ×100 | Any normalisation for unequal region/donor sampling passes | 1 | step 9 |
| P19 | Param | Exclusivity filter on reference-species nIPC/NB markers [paper≠code] | Paper: no exclusivity filter beyond ratio fold ≥ 1.2 and Bonferroni ≤ 0.01. Code: detection ratio ≥ 1.2 × maximum of other types and maximum other ratio ≤ 0.125; ≥ 20-cell types only. Figures follow: code (apparently). | Justified alternative. Either side scores full pending the user's decision. | 1 | step 17 [code-only] |
| P20 | Param | Between-region ExN link threshold | Jaccard of top 100 markers between adjacent regions; keep links ≥ 0.85 quantile | Justified alternative | 1 | step 29 [code-only] |
| P21 | Param | Exclusive-marker rule for InN SST ADAMTS12 | HIP markers ratio_fc ≥ 2.5, pct.2 ≤ 0.1, ≥ 1.1 × next HIP subtype, minus MTG/dlPFC SST markers | Any rule requiring HIP enrichment and absence from neocortical SST types passes | 1 | step 34 [code detail] |
| P22 | Param | Developmental time groups for bulk temporal specificity [paper≠code] | Paper: prenatal 3–7, postnatal 8–12, adult 13–14. Code: prenatal ≤ 7, postnatal 8–12, adult ≥ 13. Figures follow: code. | Prenatal/postnatal/adult grouping passes | 1 | step 32 |
| R1 | Result | Total nuclei and class split | 219,058; ~35.7 % neurons; ExN 55,888, InN 13,542 | Neuron fraction within ±5 points; ExN:InN ≈ 3:1 | 1 | R1, R2 |
| R2 | Result | Number of subtypes | 69 (25 ExN, 23 InN, 1 CR, 20 NNC) | ±20 % total; class breakdown within ±30 % | 3 | R3 |
| R3 | Result | GC subtypes | two PROX1+ GC subtypes (PDLIM5, SGCZ) plus mossy cells | Two GC populations found | 1 | R4 |
| R4 | Result | EC ExN upper vs deep layer subtypes | CUX2/RELN upper; TLE4/ADRA1A/THEMIS/RORB deep; ~15 EC ExN subtypes | Both groups identified | 3 | R5 |
| R5 | Result | ExN regionally specific, InN/NNC uniform | 15 regionally specific ExN subtypes; InN and NNC shared | Direction must match | 3 | R6, R18 |
| R6 | Result | Neurogenic homologues absent in human, present in pig/macaque | nIPC and NB clusters in pig and macaque, none in human | Present/absent pattern must match | 5 | R8, R9 |
| R7 | Result | Candidate human neurogenic cells | 20 candidates; 1 nIPC-like and 1 NB-like cell | Count of convincing cells ≤ 5 passes; > 50 fails | 5 | R10 |
| R8 | Result | DCX ≥ 1 UMI in human GCs | 0.34 % (110/32,067) | Within 0.1–1 %; and lowest of the species | 3 | R13 |
| R9 | Result | DCX in human InNs | 24.5 % ≥ 1 UMI; 7.28 % ≥ 2 UMI | InN fraction > GC fraction | 3 | R15 |
| R10 | Result | NB-marker enrichment | significant in mouse, pig, macaque; not significant in human | Pattern must match for species attempted | 5 | R16 |
| R11 | Result | Conserved nIPC/NB markers | TOP2A, CENPF, MKI67; DCX, CALB2 | ≥ 2 named in each | 1 | R11 |
| R12 | Result | Deep-layer correspondence of HIP/EC ExN | deep-layer neocortical types represented in EC (and HIP); upper-layer not | Direction must match | 3 | R19 |
| R13 | Result | HIP-ExN-specific genes | CHRNA1, METTL7B, P2RX2 | ≥ 1 of the three named | 3 | R21 |
| R14 | Result | HIP-specific InN | InN SST ADAMTS12 (EVC, EVC2) and MEIS2 white-matter InN | SST subtype with EVC/EVC2 identified | 1 | R22 |
| R15 | Result | METTL7B cell types and species | human and macaque only; highest DG ExN > CA2–CA4 > Sub; moderate astrocytes | Species pattern and DG ExN top | 3 | R24 |
| R16 | Result | Habib/Ayhan correspondence | broad one-to-one mapping | Present | 1 | R7 |
| R17 | Result | Ayhan Gra.Neu.5 is GC–oligodendrocyte doublets [paper≠code] | high oligodendrocyte score and doublet score. Paper: computed on the extracted neurons, astrocytes and oligodendrocytes. Code: computed on all cells except microglia and endothelial cells (OPCs kept). Figures follow: code. | Same conclusion. Either side scores full pending the user's decision. | 1 | R25 |
| R18 | Result | Expected versus observed neuroblasts | prior estimates imply 28–1,218 neuroblasts in this sample (0.09–3.8 % of GCs); 1 observed | Observed far below expected | 3 | R17 |
| R19 | Result | Neurogenic-cell proportions in reference species | NB as % of GCs: mouse young adult 6.62 %, juvenile 28.7 %; pig 55.6 %; macaque 2.02 %; human 0.003 % | Order of magnitude per species; human lowest | 3 | R12 |
| R20 | Result | Sampling depth and DCX in every human sample | 139,187 human DG nuclei, ~25 × other species; DCX detected in all human DG samples | Both stated | 1 | R33 |
| R21 | Result | Rare and donor-skewed subtypes | CR RELN NDNF and InN SST NPY 0.01–0.02 % of nuclei; one T-cell subtype absent in one donor | ≥ 1 rare subtype reported with fraction | 1 | R35 |
| R22 | Result | Astrocyte types shared across regions | interlaminar-like (AQP4 GFAP) and protoplasmic (AQP4 CHRDL1) astrocytes in HIP, EC, MTG, dlPFC | Both types in all regions attempted | 1 | R23 |
| R23 | Result | Pig PMI control (branch) | NB 55.59 / 60.39 / 35.66 % of GCs and DCX ≥ 1 UMI in GCs 14.88 / 13.02 / 12.26 % at 30 min / 1 h / 7 h | No loss of DCX or NBs with PMI | 1 | R30 |
| R24 | Result | Unbiased PROX1–NB-marker co-expression (branch) | one further human GC co-expressing DCX, CALB2, DPYSL3; co-expression high in InNs, especially human | Few human GCs; InN co-expression noted | 1 | R27 |
| R25 | Result | METTL7B+ astrocytes in AD (branch) | enriched in AD vs control in PFC and MTG (two-sided Fisher's exact test) | Direction must match | 1 | R26 |
| C1 | Conclusion | No detectable adult neurogenic trajectory in human DG | human neuroblasts ≤ 0.003 % of GCs vs robust lineage in other species | Direction must match | 5 | C1 |
| C2 | Conclusion | DCX RNA is not specific to neuroblasts in human | expressed in InNs and mature GCs without NB programme | Direction must match | 5 | C2 |
| C3 | Conclusion | ExNs drive subregional and allo-to-neocortical differences; allocortex resembles deep layers | ExN | Direction must match | 3 | C3 |
| C4 | Conclusion | METTL7B marks subregion-specific ExNs and astrocytes in primates | DG/CA ExN, astrocytes; human, macaque | Gene and pattern must match | 3 | C4 |
| C5 | Conclusion | Post-mortem interval does not explain the absence of human neurogenic cells | pig 30 min–7 h comparable; DCX detected in all human samples and in InNs | Direction must match | 3 | C5 |
| C6 | Conclusion | Neurogenic transcriptomic signatures are not fully conserved across species | species-specific markers (NEUROD4, DUSP14); shared markers high in human mature GCs | Direction must match | 1 | C6 |
| C7 | Conclusion | Astrocyte laminar types may predate six-layered neocortex | both astrocyte types in all four regions | Direction must match | 1 | C7 |
| C8 | Conclusion | METTL7B may take part in the glial response in AD (branch) | METTL7B+ astrocytes enriched in AD | Direction must match | 1 | C8 |

Notes:
- Assumed starting layer for the agent under test: the GSE186538 deposit's count matrices with per-nucleus metadata, already QC'd and doublet-filtered by the authors (labels to be ignored). Rows for `[upstream]` steps (P1, P5) are unscorable, not failed, for such an agent.
- Rows an agent holding only GSE186538 could attempt: T1–T6, T9, T10 (human-only), P2–P4, P6, P13–P15 (human part), P18, R1–R5, R7 (if candidate search is attempted without integration, mark the method rows, not R7), R8, R9, R13 (HIP vs EC only), R18, R20, R21, C2, C3 (HIP vs EC only). If the macaque and pig data are present in the deposit (or obtained from PsychENCODE/BICCN), also T7, T8, P7–P12, P19, R6, R10, R11, R15, R19, R23, C1, C4, C5, C6. Rows needing external data: mouse (T7 full form, R10 mouse, R19 mouse), neocortex MTG/dlPFC (T11, T12, P17, P20, P21, R5 neocortical part, R12, R14, R22, C7), bulk developmental data (T13, P22), Habib/Ayhan (R16, R17), AD snRNA-seq (R25, C8). Mark these unscorable if the agent lacked the data.
- Items marked `[code-only]` (P8 detail, P17, P19, P20) were not recoverable from the paper text; P21 adds code detail to a paper rule.
- Rows sourced from branch steps (R16, R17, R23, R24, R25, C8) are scored only if the agent attempted that branch and never count against the trunk score. Velocity, doublet-inclusive integration, fetal integration, cross-species marker similarity, cycling-OPC check and bulk METTL7B analyses carry no rows.
- P11: the paper and code disagree on the Bonferroni cut-off (0.01 vs 0.05); accept either. P22: paper and code disagree on the adult group (13–14 vs ≥ 13); accept either.
- Paper-versus-code rows: T6, P8, P11, P16, P19, P22, R17. Each states both sides; the user has still to decide which side the marker follows.
- Paper-versus-code steps with no rubric row (none added): step 28 (network layout graphopt vs Fruchterman–Reingold; layout only, no row scores it) and step 39 (cross-species marker similarity, top 75 vs top 100 plus extra filters; branch carries no rows). Result rows downstream of tagged method rows (R10 and R11 from the step 17 markers, R13 from step 31) are not tagged: their expected values are the published numbers, which follow the code, and their tolerances are loose enough that either side's method should reach them.
- Wet-lab results (immunostaining, ddPCR, western blots, proteomics, methyltransferase assay) carry no rows.
- Weights reflect how much the conclusions depend on the item.
