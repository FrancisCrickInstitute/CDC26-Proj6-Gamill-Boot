# Rubric: Single-nucleus multiomics of sporadic early-onset Alzheimer's disease in three brain regions

Derived from ground_truth.md. Never shown to the agent under test.

| id | Kind | Item | Expected | Tolerance | Weight | Source |
|---|---|---|---|---|---|---|
| T1 | Tool | Ambient RNA removal on the RNA modality | CellBender on raw droplets | Unscorable from the deposit (no unfiltered matrices); any ambient-correction approach on filtered data or a justified omission passes | 1 | step 2 [upstream] |
| T2 | Tool | Per-nucleus QC on both modalities | Gene-count bounds on RNA plus nucleosome signal and TSS enrichment on ATAC | Must use both modalities; RNA-only QC scores half | 3 | step 4 |
| T3 | Tool | Doublet removal | DoubletFinder per library | Any per-library doublet detector passes; none scores 0 | 3 | step 6 |
| T4 | Tool | Joint RNA + ATAC representation with sample-level correction | Harmony on RNA PCA and ATAC LSI by library, then WNN | Any multimodal joint embedding with batch/sample correction passes; single-modality only scores half | 3 | step 10 |
| T5 | Tool | Cell-type annotation by reference mapping to published human cortex atlases | Seurat SCT anchor transfer from Mathys 2019 PFC and SEA-AD MTG | Any reference-based label transfer passes; marker-only manual annotation scores half; two references with consistency filter scores full | 3 | step 11 |
| T6 | Tool | Peak calling per cell type | MACS2 via Signac CallPeaks grouped by cell type | Any pseudobulk-per-cell-type peak caller passes; using only vendor per-library peaks scores half | 3 | step 14 |
| T7 | Tool | Compositional test for cell-type proportions | scCODA (Bayesian compositional model) | Any compositional method that accounts for the sum constraint passes; per-type t/Wilcoxon on proportions scores half | 3 | step 16 |
| T8 | Tool | Single-nucleus DE with covariates | MAST with sex, age, batch | Any cell-level DE with these covariates passes | 3 | step 18 |
| T9 | Tool | DE model with donor as random effect | Negative-binomial GLMM (glmmTMB), donor random intercept, LRT | Any donor-aware model (GLMM or pseudobulk) passes | 5 | step 19 |
| T10 | Tool | Consensus DEGs from two models | Intersection of MAST and mixed-model calls | Any requirement of agreement between two approaches passes; single model scores half | 3 | step 20 |
| T11 | Tool | GO BP enrichment of up- and down-regulated DEGs separately [paper≠code] | Paper: clusterProfiler GSEA, BH, simplify. Code: clusterProfiler enrichGO (over-representation), BH, simplify. Figures follow: code. | Any GO over-representation or GSEA tool passes | 3 | step 22 |
| T12 | Tool | Peak-to-gene linkage using paired nuclei | Signac LinkPeaks (Spearman, background-corrected) | Any correlation-based link method on paired multiome data passes | 5 | step 27 |
| T13 | Tool | Motif enrichment in DEG-linked cCREs vs GC-matched background | Signac FindMotifs (hypergeometric) with JASPAR CORE human | Any motif enrichment with matched background passes | 3 | step 31 |
| T14 | Tool | Per-cell motif activity | chromVAR | Any per-cell motif deviation score passes | 3 | step 32 |
| T15 | Tool | TF footprinting with Tn5 bias correction | Signac Footprint | Any bias-corrected footprinting passes | 1 | step 33 |
| T16 | Tool | Enhancer-driven GRN inference from multiome | SCENIC+ (pycisTopic, cisTarget/DEM) | Any multiome eGRN method (e.g. FigR, Pando, SCENIC+) passes; RNA-only SCENIC scores half | 5 | step 34 |
| T17 | Tool | Differential cell-cell communication with sample-level design | MultiNicheNet | Any condition-comparative LR method using samples passes; single-condition LR inference scores half | 3 | step 37 |
| T18 | Tool | Ligand-to-target regulatory potential | NicheNet ligand activity | Any prior-knowledge ligand-target model passes | 1 | step 38 |
| T19 | Tool | LD expansion of GWAS index SNPs [paper≠code] | Paper: LD proxies from 1000 Genomes phase 3 European ancestry. Code: LDlinkR LDproxy, CEU population. Figures follow: undeterminable. | Any LD-proxy approach with a European panel passes | 3 | step 40 |
| T20 | Tool | Enrichment test of GWAS SNPs in DEG-linked cCREs | One-sided Fisher's exact test, Holm | Any overlap enrichment test against non-linked peaks passes | 3 | step 41 |
| T21 | Tool | Heritability enrichment | sLDSC 1.0.1 | Any partitioned-heritability method passes | 5 | step 44 |
| T22 | Tool | Pseudobulk DE robustness check | DESeq2 on aggregated counts | Branch; scored only if attempted | 1 | step 23 |
| T23 | Tool | Power analysis for DE | hierarchicell simulation | Branch; any simulation-based power estimate passes | 1 | step 25 |
| P1 | Param | Minimum genes per nucleus | > 200 | 100–500 or justified | 1 | step 4 |
| P2 | Param | Maximum genes per nucleus [paper≠code] | Paper: < 7,500. Code: < 10,000. Figures follow: undeterminable. | Either value, or 5,000–12,000, or justified | 1 | step 4 |
| P3 | Param | Nucleosome signal | < 2.5 | 2–4 or justified | 1 | step 4 |
| P4 | Param | TSS enrichment | > 2 | 1–4 or justified | 3 | step 4 |
| P5 | Param | Mitochondrial filtering [paper≠code] | Paper: percent.mt regressed in SCTransform, no mitochondrial filter. Code: k-means 2 clusters per library, keep low-mito cluster [code-only], plus percent.mt regressed in SCTransform. Figures follow: undeterminable. | Any mito-based filter or regression passes | 1 | steps 5, 8 |
| P6 | Param | Expected doublet rate | 5 % per library | 3–10 % or loading-based estimate | 1 | step 6 |
| P7 | Param | Dimensions for joint embedding | RNA PCs 1:30; ATAC LSI 2:50 (drop LSI 1) | Dropping the first LSI component is required for full marks; dims within ±50 % | 3 | steps 8, 10 |
| P8 | Param | Integration grouping variable | Library/sample (`individual_ID`) | Sample, donor or batch accepted | 1 | step 10 |
| P9 | Param | Annotation confidence | Prediction score ≥ 0.95 in both references and labels agree | Any stringent score cut-off (≥ 0.8) with removal of ambiguous nuclei passes | 3 | step 11 |
| P10 | Param | Rare vascular types excluded from comparisons | Endothelial and VLMC/pericytes excluded (< 200 nuclei) | Must note insufficient numbers | 1 | step 15 |
| P11 | Param | Composition model reference cell type and FDR | OPC reference; FDR 0.05 | Any stable reference type; FDR ≤ 0.1 | 1 | step 16 |
| P12 | Param | DE covariates | sex, age at death, batch | All three for full marks; two scores half | 5 | steps 18, 19 |
| P13 | Param | Gene detection filter for DE [paper≠code] | Paper: ≥ 25 % of nuclei in each of the two condition groups. Code: ≥ 25 % in either group for MAST (after a > 1 % pre-filter), > 25 % of the cell type overall for the mixed model. Figures follow: undeterminable. | 10–30 % or justified. Either side scores full pending the user's decision. | 3 | steps 18, 19 |
| P14 | Param | DEG significance [paper≠code] | Paper: Bonferroni-adjusted P < 0.05 in both models. Code: Bonferroni adj. P ≤ 0.05 for MAST, BH adj. P ≤ 0.05 for the mixed model. Figures follow: code. | Any FDR/FWER ≤ 0.05 | 5 | step 20 |
| P15 | Param | DEG effect-size cut-off | \|log2FC\| > 0.25 | 0.1–0.5 or justified | 3 | step 20 |
| P16 | Param | Log-normalisation scale factor [paper≠code] | Paper: 1 × 10⁵. Code: 1 × 10⁴. Figures follow: code. | Either; or justified | 1 | step 17 |
| P17 | Param | GO significance [paper≠code] | Paper: BH-adjusted P < 0.05; redundancy reduction with simplify cutoff 0.8. Code: BH-adjusted P < 0.05; simplify with no cutoff argument (tool default 0.7). Figures follow: code. | Any FDR ≤ 0.05. Either side scores full pending the user's decision. | 1 | step 22 |
| P18 | Param | Peak-gene window | ±500 kb from TSS | 100 kb–1 Mb | 3 | step 27 |
| P19 | Param | Peak-gene correlation and significance [paper≠code] | Paper: Spearman > 0.05, BH P < 0.05 calculated in each region, positive links only, per cell type. Code: Spearman > 0.05 over all nuclei of the region, BH applied only to links already at nominal P < 0.05 per cell type × direction, keep BH P < 0.05, positive links only. Figures follow: code. | Positive links required; thresholds within reason. Either side scores full pending the user's decision. | 3 | step 27 |
| P20 | Param | Links attributed to cell type by peak called in that type [paper≠code] | Paper: no attribution rule described. Code: peak must be in that cell type's peak set [code-only]. Figures follow: code. | Any cell-type restriction passes. Either side scores full pending the user's decision. | 1 | step 28 |
| P21 | Param | Motif database [paper≠code] | Paper: JASPAR 2020 CORE human, 755 TFs. Code: JASPAR 2024 CORE human, 755 PFMs. Figures follow: code. | Any JASPAR CORE vertebrate/human release | 1 | step 31 |
| P22 | Param | TF expression filter for motif hits | TF gene detected in > 25 % of the cell type | 10–30 % or justified | 3 | step 31 |
| P23 | Param | Motif enrichment significance | BH P < 0.05 | Any FDR ≤ 0.05 | 1 | step 31 |
| P24 | Param | Differential chromVAR | Bonferroni P < 0.05, sEOAD vs control within cell type | Any multiple-testing control | 1 | step 32 |
| P25 | Param | eRegulon prioritisation [paper≠code] | Paper: top 5 % positive and bottom 5 % negative TF–cistrome correlation; drop extended when direct exists. Code: fixed per-region Rho cut-offs (PFC −0.66/0.89, EC −0.71/0.86, HIP −0.78/0.93). Figures follow: code. | Any correlation-based activator/repressor selection | 3 | step 35 |
| P26 | Param | CCC thresholds | Unadjusted P < 0.05, \|logFC\| ≥ 0.75, expressed in ≥ 25 % of sender cells, ≥ 10 cells per sample | Use of nominal P must be justified by sample size; values within ±50 % | 3 | step 37 |
| P27 | Param | Number of prioritised LR signals reported | Top 25 per sender/receiver | 10–50 | 1 | step 37 |
| P28 | Param | LD threshold and panel [paper≠code] | Paper: R² > 0.8, 1000 Genomes phase 3 European ancestry. Code: R² ≥ 0.8, CEU population. Figures follow: undeterminable. | R² 0.6–0.9. Either side scores full pending the user's decision. | 3 | step 40 |
| P29 | Param | GWAS index SNP sources | 148 index SNPs from Kunkle 2019, Jansen 2019, Wightman 2021, Bellenguez 2022 | Any recent LOAD GWAS set | 3 | step 40 |
| P30 | Param | sLDSC multiple testing | BH FDR < 0.05 per GWAS | Any FDR control | 1 | step 44 |
| P31 | Param | Cell type-specific cCRE definition | Bonferroni P < 0.01, \|log2FC\| ≥ 1, LR test with library size | Branch; any marker-peak test | 1 | step 45 |
| P32 | Param | Differentially accessible region call (sEOAD vs control) | Adjusted P < 0.05 (Bonferroni), no fold-change cut-off; LR test with batch and peak count as covariates | Branch; any multiple-testing-controlled DA test | 1 | step 30 |
| R1 | Result | Nuclei retained | 76,173 | ±20 % | 3 | C R1 |
| R2 | Result | Eight major cell types, oligodendrocytes most abundant | Oli 36.3k, Exc 12.9k, Ast 9.3k, Inh 7.3k, Mic 5.6k, OPC 4.8k, VLMC/Per 183, Endo 105 | All 8 present; proportions within ±30 % relative | 3 | C R2 |
| R3 | Result | Neurons have lower TSS enrichment and are lost at higher rates in QC | Qualitative | Present/absent | 1 | C R4 |
| R4 | Result | Neurons depleted in EC and HIP vs PFC | Exc and Inh credible decrease (inclusion prob. > 0.95) | Direction and both neuron classes | 3 | C R5 |
| R5 | Result | Excitatory neurons reduced in sEOAD PFC only | PFC Exc credible decrease (0.982); no credible change elsewhere | Direction; no other strong claims | 5 | C R6 |
| R6 | Result | DEG totals per region | PFC 1,269; EC 3,348; HIP 2,735 | Ordering EC > HIP > PFC required; counts within ±50 % | 5 | C R7 |
| R7 | Result | Inhibitory neurons have more down- than up-regulated DEGs in all regions; oligodendrocytes and astrocytes more up | See C R8 | Pattern in ≥ 2 regions | 3 | C R8 |
| R8 | Result | Larger effect sizes in EC and HIP | More \|log2FC\| > 1 DEGs in EC/HIP | Direction | 1 | C R9 |
| R9 | Result | DEGs shared across all three regions | 274 | ±50 % | 3 | C R10 |
| R10 | Result | ZBTB16 up in microglia in all three regions | Up, all regions | Gene, cell type and direction | 3 | C R11 |
| R11 | Result | Other named consistent DEGs | CIRBP down and ITGB8 up (Ast); MAML2 down (Oli) | ≥ 2 of 3 | 1 | C R11 |
| R12 | Result | GRM3 down in astrocytes in PFC and EC | Down in PFC and EC | Direction in both | 1 | C R12 |
| R13 | Result | GO: inhibitory neuron up-DEGs enriched for synaptic transmission terms in all regions; down-DEGs for synaptic vesicle transport, axonogenesis, ATP metabolism | See C R14 | Synaptic up-term in Inh in ≥ 2 regions | 3 | C R14 |
| R14 | Result | Microglial up-DEGs enriched for peptidyl-serine phosphorylation in EC and HIP | Present | Present/absent | 1 | C R14 |
| R15 | Result | Total cell-type peaks | 317,963 | ±50 % | 1 | C R18 |
| R16 | Result | Peak overlap with existing catalogues | 74.62 % Li 2023, 61.29 % ENCODE, 91.66 % SCREEN, 48.06 % psychSCREEN | Each within ±15 percentage points | 1 | C R18 |
| R17 | Result | Peak genomic distribution | 22.55 % ≤ 3 kb TSS, 46.00 % intronic, 24.18 % distal | ±10 percentage points | 1 | C R19 |
| R18 | Result | DEG-linked cCRE counts | PFC 3,802 (727 DEGs), EC 21,467 (2,475), HIP 15,268 (1,821) | Ordering EC > HIP > PFC; counts within an order of magnitude | 3 | C R20 |
| R19 | Result | Modest link correlations | median Spearman 0.07–0.09; median 3/6/5 cCREs per DEG | Median correlation < 0.2 | 1 | C R20 |
| R20 | Result | Linked cCREs mostly distal enhancer-like | ~52–55 % ENCODE dELS | ≥ 40 % enhancer-like | 1 | C R21 |
| R21 | Result | Motif enrichment | 207 motifs; ZNF148 in all cell types; SPI1 and IKZF1 in microglia; EGR1/3 in excitatory neurons | ≥ 2 of the named cell type-specific motifs | 3 | C R22 |
| R22 | Result | Regulator counts per region | PFC 19, EC 31, HIP 16 | EC highest; counts ±50 % | 3 | C R23 |
| R23 | Result | Conserved regulators | RFX4 (Ast); FLI1, IKZF1, MEF2C, RUNX1, FOXN3, POU2F2 (Mic); SOX6 (OPC) | RFX4-Ast and IKZF1-Mic required; ≥ 4 of 8 for full | 5 | C R25 |
| R24 | Result | EC astrocyte activators and RFX4 activity | RFX4, PAX6, RFX2, EMX2, TCF7L2; RFX4 chromVAR higher in sEOAD (BH P = 8.59e-32) | RFX4 required; direction of chromVAR change | 3 | C R26 |
| R25 | Result | IKZF1 and FLI1 targets in EC microglia | 71 up, 19 down DEGs; immune terms | Mostly up-regulated targets; immune GO | 3 | C R26 |
| R26 | Result | EC astrocyte outgoing signals down in sEOAD | All top 25 down; EFNA5→EPHA3/EPHA6, PTN→PTPRS/PTPRB | Majority down; ≥ 1 named pair | 3 | C R28 |
| R27 | Result | PSAP–LRP1 (Mic→Ast) down in all regions; TGFB1–ITGB8 (Mic→Ast) up in EC and PFC | Present | ≥ 1 of the two | 3 | C R29 |
| R28 | Result | Astrocyte ligands active on excitatory neuron DEGs | SLITRK2, EFNB2, OLFM2, EFNA5; targets EGR1, EGR3, JUN | ≥ 2 ligands or targets | 1 | C R30 |
| R29 | Result | LOAD SNP expansion and overlap | 148 → 3,180 SNPs; 124 SNPs in cCREs linked to 23 DEGs; HLA-DRB1/HLA-DRA in microglia top; rs9271058 | HLA-DRB1 microglia required; counts ±50 % | 3 | C R32 |
| R30 | Result | sLDSC on DEG-linked cCREs | No LOAD enrichment; schizophrenia and bipolar enrichment in Exc/Inh | Both halves | 5 | C R35 |
| R31 | Result | Pseudobulk DE finds fewer DEGs with good overlap | Qualitative | Branch | 1 | C R15 |
| R32 | Result | Power low in rare types (e.g. EC Inh 0.175 at FC 1.5) | See data S4 | Branch; ±0.15 | 1 | C R17 |
| R33 | Result | Region-interaction genes (VIPR1, NEUROD2, SLC26A4, MPPED1, FREM2, INPP5D, AKR1C3, HAPLN1) | ≥ 2 named | Branch | 1 | C R16 |
| R34 | Result | sc-eQTL overlap: 703 DEGs; CLU in astrocytes | Present | Branch | 1 | C R33 |
| R35 | Result | Cell type-specific cCREs: microglia enriched for LOAD and immune traits; Exc for psychiatric | Present | Branch | 1 | C R36 |
| R36 | Result | IKZF1 up and SOX6 down in independent bulk data | Present | Branch; needs external data | 1 | C R27 |
| R37 | Result | GO of EC astrocyte DEGs targeted by microglial ligands | Down-regulated targets: peptidyl-tyrosine phosphorylation, astrocyte differentiation, axon guidance; up-regulated targets: estradiol response, immune modulation | ≥ 1 term per direction | 1 | C R37 |
| R38 | Result | DE calls robust to stricter gene-detection filters | Fewer genes tested; significant DEGs largely unchanged | Branch; qualitative | 1 | C R38 |
| R39 | Result | Marker expression and accessibility confirm the major types | AQP4 (Ast), SLC17A7 (Exc), GAD2 (Inh), CSF1R and CD74 (Mic), MOBP (Oli), PDGFRA (OPC), FLT1 (Endo), PDE5A (VLMC/Per) | One supporting marker per type for ≥ 6 of 8 types; any canonical marker accepted | 1 | C R3 |
| R40 | Result | Size of the enhancer-driven regulatory networks | Region-to-gene links 161,751 / 443,615 / 144,891 (PFC/EC/HIP), about 70 % positive | EC largest; counts within an order of magnitude | 1 | C R24 |
| R41 | Result | Neuronal nuclei show higher chromatin erosion scores | Qualitative | Branch; present/absent | 1 | C R31 |
| R42 | Result | Overlap of PFC DEGs with published LOAD single-nucleus DEG lists | 833 PFC DEGs consistent with earlier LOAD studies; 188 matching Anderson 2023 in cell type and direction | Branch; ±50 % | 1 | C R13 |
| R43 | Result | EOAD index SNP expansion | 5 index SNPs → 172 SNPs | Branch; ±50 % | 1 | C R34 |
| C1 | Conclusion | sEOAD transcriptomic changes are cell type-specific and larger in EC and HIP than PFC | EC/HIP > PFC | Direction must match | 5 | C C1 |
| C2 | Conclusion | Synaptic signalling dysregulated in neurons and astrocytes, region-dependent | Neurons/astrocytes, synaptic | Direction and population | 3 | C C2 |
| C3 | Conclusion | Excitatory neuron loss in sEOAD PFC | Decrease, PFC Exc | Direction must match | 3 | C C3 |
| C4 | Conclusion | DEG-linked cCREs are mostly distal enhancers with modest correlations | Distal, modest | Qualitative | 1 | C C4 |
| C5 | Conclusion | RFX4 (astrocytes) and IKZF1 (microglia) are key conserved regulators of sEOAD genes | RFX4-Ast, IKZF1-Mic | Both required for full; one scores half | 5 | C C5 |
| C6 | Conclusion | Glia-to-neuron signalling altered, astrocyte signals reduced in EC | Down in sEOAD | Direction must match | 3 | C C6 |
| C7 | Conclusion | DEG-linked cCREs overlap LOAD loci (HLA-DRB1 microglia) but lack LOAD heritability enrichment and carry psychiatric risk in neurons | As stated | Both the absence of LOAD enrichment and neuronal psychiatric enrichment | 5 | C C7 |
| C8 | Conclusion | HLA-DRB1 reduced in sEOAD microglia | Down | Direction must match (transcript level) | 3 | C C8 |

Notes:
- Assumed starting layer for the agent under test: the GSE272082 deposit, i.e. 21 per-library vendor-filtered (cell-called) Multiome HDF5 matrices plus ATAC fragment files, raw counts, no per-cell metadata. Rows for `[upstream]` steps are unscorable, not failed: T1 (ambient RNA removal needs unfiltered droplets, which are not deposited). Outlier-library removal (step 9) is already reflected in the deposit (UT2106 absent) and has no row.
- Items marked `[code-only]` were not recoverable from the paper text: P5 (k-means mitochondrial filter part), P20 (cell-type assignment of links), and the link-width > 3 kb restriction in motif enrichment (no row). Score them only if the marker chooses to.
- Rows sourced from branch steps (T22, T23, P31, P32, R31–R36, R38, R41–R43) are scored only if the agent attempted that branch and never count against the trunk score.
- Where paper and code disagree (P2, P13, P14, P16, P21), either value scores full.
- Paper-versus-code rows: T11, T19, P2, P5, P13, P14, P16, P17, P19, P20, P21, P25, P28. Each states both sides; the user has still to decide which side the marker follows.
- Paper-versus-code differences with no rubric row (recorded in ground_truth.md, no row added): order of doublet removal and annotation (step 6), blacklist removal on the downstream peak set (step 14), the code-only common peak set (step 3), protein-coding restriction (step 7) and cluster-majority clean-up (step 12), the paper-only ChIPseeker annotation (step 26) and the code-only link-width > 3 kb restriction before motif enrichment (step 31).
- Rows an agent holding only GSE272082 can attempt with no external data at all: T2–T4, T6–T12, T14, T15, T22, T23, P1–P8, P10–P20, P24, P32, R1–R15, R18, R19, R31–R33, R38, R39, C1–C4, C8.
- Rows that also need public reference resources but no other study's data: T5, P9 (reference atlases); T13, P21–P23, R21 (JASPAR); T16, P25, R22–R25, R40, C5 (motif collections / cisTarget databases for the GRN); T17, T18, P26, P27, R26–R28, R37, C6 (ligand-receptor and ligand-target prior networks); R41 (Roadmap chromatin-state maps); R16, R17, R20 (ENCODE, SCREEN, psychSCREEN, Li 2023 cCREs, gene annotation).
- Rows that need external genetic data not in GSE272082 (LOAD/other GWAS summary statistics, 1000 Genomes LD panel, sc-eQTL catalogue): T19–T21, P28–P31, R29, R30, R34, R35, R43, C7. R42 needs the published LOAD DEG lists. R36 needs a bulk RNA-seq dataset whose accession the paper does not give; treat as unscorable.
- Weights reflect how much the conclusions depend on the item.
