# Ground truth: Single-nucleus RNA-seq of early-stage Alzheimer's disease and control human brain

Source: Soreq L, Bird H, Mohamed W, Hardy J (2023). Single-cell RNA sequencing analysis of human Alzheimer's disease brain samples reveals neuronal and glial specific cells differential expression. PLoS ONE 18(2): e0277630. DOI 10.1371/journal.pone.0277630. Code: none linked by the paper (no repository; see code/SOURCES.md). Everything below comes from the paper text and figure legends; the one command line given is the ICGS2 call in step 2.

General caution for the marker: the paper is internally inconsistent in several places (region, donor ages, cluster count, DEG count, which test). Where it contradicts itself both values are recorded and the marker should accept either.

## A. Workflow (decision level)
0. Input — four per-sample feature-barcode count matrices (33,538 features each; 6,223 / 6,262 / 5,332 / 10,952 barcodes) from GSE175814, libraries A1 and A3 AD, A2 and A4 control per the GEO sample records — cell-called by the vendor pipeline against GRCh38 with an exon+intron annotation; no ambient removal, doublet removal or cell QC described; produced by the authors [upstream] {trunk}
1. Gene filter — UNSPECIFIED tool (R / MATLAB named) — keep genes with count > 10 in each sample {trunk}
2. Joint unsupervised clustering and automatic annotation of all four samples — ICGS2 in AltAnalyze 2.1.4 — default options, no cell-cycle exclusion, PageRank down-sampling to 5,000 cells; yields 30 (Methods) or 28 (Results) populations labelled by the BioMarker gene-set database {trunk}
3. Re-run at lower maximum resolution because several populations were single-sample — ICGS2 — reduce resolution so populations span AD and control [paper-only detail; parameter not given] {trunk}
4. Aggregate clusters by assigned identity and UMAP proximity — manual — e.g. Astrocyte = c25 + c23, Inhibitory_CXCL14 = c46 + c32; about 11 named populations {trunk}
5. Re-classify every AD and control cell to the aggregate populations — cellHarmony (AltAnalyze) — MarkerFinder top 60 markers per aggregate-cluster centroid, correlation cut-off rho = 0.5 {trunk}
6. Cell-type frequency per sample and AD versus control comparison — cellHarmony output; Fisher's exact test on cell counts — nucleus-level test; microglia increased in AD {trunk}
7. Per-population differential expression AD versus control — cellHarmony — all AD cells versus all control cells within each population; fold change > 1.2, p < 0.05 FDR-corrected (empirical Bayes moderated t-test) {trunk}
8. Hierarchical clustering heat maps of DEGs by population — cellHarmony / AltAnalyze HCL — Euclidean distance {trunk}
9. Pathway / GO enrichment of up- and down-regulated DEGs — GO-Elite (AltAnalyze) — Fisher's exact p < 0.05, FDR-corrected {trunk}
10. Transcription-factor gene regulatory networks per population — AltAnalyze/cellHarmony network module — prior-evidence TF–target and protein–protein interaction relationships among DEGs {trunk}
11. Marker-gene feature plots on the UMAP and marker-based verification of identities — AltAnalyze — APBB1IP, ST18, PDGFRA, GRIK3, SV2B (and RELN, GFAP, SYNPR in Fig 1C) {trunk}
12. Comparison with an external ageing mouse brain dataset (GSE129788) — t-test, FDR correction [paper-only, external data] {branch: none (text only)}
13. Comparison of cell-type marker genes with an external human AD prefrontal cortex dataset (GSE157827) — fold change and p value of marker genes, cell-type proportions [paper-only, external data] {branch: Fig 6}

## B. Full parameter record

### Step 0: Input
- Loaded by: no code; the paper says feature-barcode matrices were analysed in RStudio and MATLAB R2021a (Bioinformatics Toolbox) and by AltAnalyze from "input sparse matrix files" (paper §Methods, Statistical analyses; §Cluster Analysis).
- Object: one sparse feature-barcode matrix per sample, 4 samples (A1–A4), 33,538 features each; barcodes 6,223, 6,262, 5,332, 10,952 (sum 28,769, which matches the 28,769 cells counted in the GSE175814 supplementary files per /home/claude/cdc/data_readme.md).
- Data accession: GSE175814 (all trunk steps 0–11).
- Already done to it:
  - FASTQ generation with Illumina bcl-convert v3.7.5 (paper §Methods) [upstream, authors/UCL Genomics].
  - Alignment and counting with 10x Genomics Cell Ranger (version not stated) to GRCh38 with a GTF including exons and introns, Ensembl annotation (paper §Methods) [upstream, authors]. The paper elsewhere says "The iCell8 software was used to generate feature-barcode matrices" (§Statistical analyses); iCell8 is a different platform and this appears to be an error.
  - Cell calling by the same pipeline (barcode counts are the filtered barcodes) [upstream].
  - Library chemistry: 10x Genomics Chromium, Single Cell 3' kit v3.1; paired-end sequencing on NovaSeq 6000, at least 200 GB raw data per library (paper §Materials and methods) [upstream, wet lab; recorded because Cell Ranger chemistry depends on it].
  - Sequencing QC reported by the authors: 68% reads passing filter; over 1.6 billion clusters (S1 flow cell); 97% bases > Q30; genome mapping rate 63–81% (paper §Statistical analyses, first paragraph) [upstream].
  - Read counts per library: 1,718,425; 12,372,392; 13,206,940; 3,351,685 (paper §Statistical analyses, second paragraph; order assumed to be samples 1–4).
- Sample-to-condition mapping: A1 (GSM5348374) AD, A2 (GSM5348375) control, A3 (GSM5348376) AD, A4 (GSM5348377) control (GEO GSE175814 sample records, read 2026-11-11; titles "A1_AD Braak stage III/IV", "A2_control brain", "A3_AD Braak stage III/IV", "A4_control"; files GSM…_A1_ to GSM…_A4_ barcodes/features/matrix). GEO gives no donor IDs, sex or age and does not link brain-bank cases to libraries.
  - Agreement with the paper: the first Statistical-analyses paragraph labels sample 1 AD, sample 2 control, sample 3 AD and sample 4 AD (three AD for a 2 + 2 design); it agrees with GEO for samples 1–3 and disagrees for sample 4, which looks like a slip given the 2 + 2 design stated everywhere else. The figures label groups Control-1, Control-2, AD-1, AD-2 (Fig 2A, Fig 3B images), a 2 + 2 split consistent with GEO, but never say which library is which, so the figures can neither confirm nor contradict A1/A3 = AD. The barcode sentence is also garbled ("6,262 for sample 2 3,538 for sample 3 5,332 barcodes and for sample 4, 10,952", paper §Statistical analyses); the assignment 5,332 to sample 3 and 10,952 to sample 4 follows the first paragraph and the 28,769 total. Under the GEO mapping, AD libraries hold 6,223 + 5,332 = 11,555 barcodes and controls 6,262 + 10,952 = 17,214; no figure or text gives group totals to check against.
- Braak stage: GEO gives "Braak stage III-IV" for A1 and A3 (GEO GSE175814 sample records, read 2026-11-11); the paper's text and supplementary case tables give Braak I and II. Not used by any analysis step.
- Brain region: UNSPECIFIED / inconsistent across sources. Methods and Brain samples say anterior hippocampal cortex (HIPP); Results and Conclusions say frontal cortex ("we focused our analyses solely on the frontal cortex", paper §Results); p. 7 refers to "the AD compared to control HIPP single cell expression data". GEO tissue field: "BA41/42, BA 6/8, anterior hippocampal cortex" for A1 and A3, "Brain tissue" for A2 and A4 (GEO GSE175814 sample records, read 2026-11-11). The paper says BA41/42, BA6/8 and anterior hippocampal cortex data were profiled but left out of the manuscript; GEO lists exactly those three for the AD libraries, so it is unclear whether the AD libraries are the frontal-cortex samples analysed or a pool of the regions the paper says it excluded.
- Donor ages: Methods give AD 69 M, 63 M and controls 63 M, 74 M; Brain samples gives controls 69 M (PMI 49) and 63 M (PMI 76) and AD 52 (PMI 52) and 77 (paper §Materials and methods; §Brain samples). Not used by any analysis step.
- Not yet done to it: ambient-RNA removal, doublet removal, per-cell QC filtering (none is described anywhere in the paper), normalisation, gene filtering.
- Evidence: paper §Methods (barcode and feature counts); GEO GSE175814 sample records, read 2026-11-11 (library-to-group mapping, tissue and stage fields); data_readme.md row for GSE175814 (28,769 cells, no per-cell metadata, no cell-type labels). Whether the deposited values are raw integer counts is not recorded: UNSPECIFIED.

### Step 1: Gene filter
- Tool: UNSPECIFIED (RStudio and MATLAB R2021a are named for "analysis" without saying which step) (paper §Statistical analyses)
- Figure: none (feeds step 2)
- Path: trunk
- Input: step 0 matrices (GSE175814)
- Output: filtered gene set
- Parameters:
  - keep genes with count value > 10 per gene in each sample (paper §Methods, "Statistical analyses: we included in our current analysis only genes with count value > 10 per gene in each sample")
  - whether this filter was applied before ICGS2 or only to the DE stage = UNSPECIFIED
  - per-cell QC thresholds (genes per cell, UMIs, mitochondrial fraction) = UNSPECIFIED (none described)
- Model / reference: none
- Seed: not applicable

### Step 2: Joint clustering and automatic annotation (ICGS2)
- Tool: AltAnalyze 2.1.4, ICGS2 (Iterative Clustering and Guide-gene Selection, version 2) (version source: paper §Cluster Analysis)
- Figure: Fig 3A (UMAP labelled with first-pass ICGS2 cluster names, e.g. Astrocyte SLC1A2 high_c25, Microglia_c4, Oligodendrocyte_c2, Pericyte_c18, Epithelial_c42, CXCL14 high_c29/c41, UNK_c15/c26, per the figure image text; the Fig 3 legend itself describes an HCL); otherwise feeds steps 3–4
- Path: trunk
- Input: the four samples jointly, from sparse matrix files in one input directory (GSE175814)
- Output: 30 transcriptionally distinct populations (§Cluster Analysis) / 28 populations (§Results) with automatic cell-type labels
- Parameters (paper §Cluster Analysis; command quoted as `AltAnalyze.py --runICGS yes --species Hs --platform RNASeq --expdir $path --excludeCellCycle no --downsample 5000`):
  - runICGS = yes
  - species = Hs
  - platform = RNASeq
  - excludeCellCycle = no (no cell-cycle removal)
  - downsample = 5000 cells (PageRank down-sampling; Louvain clustering named)
  - all other options = "default options" (paper); their values = UNSPECIFIED (not filled from tool defaults)
  - normalisation = UNSPECIFIED (internal to ICGS2, not described)
  - number of guide genes / HVGs, PCs, k, resolution = UNSPECIFIED
- Model / reference: ICGS2 BioMarker gene-set enrichment database for automatic cell-type labels (paper §Cluster Analysis); database version UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Methods say 30 populations; Results say 28. Accept either. Cluster identifiers in the paper run to at least c46 (c46 in §Cluster Analysis; c41, c42 in Fig 3A), so ICGS2 cluster numbers are not a count of populations.

### Step 3: Re-run at reduced resolution
- Tool: ICGS2 / AltAnalyze 2.1.4 (paper §Results)
- Figure: Fig 1A, Fig 2A (bar plots of populations spanning AD and control)
- Path: trunk
- Input: as step 2
- Output: a coarser set of populations each spanning AD and control samples
- Parameters:
  - reason: "several of these populations were predominantly associated with a single-sample, we re-ran this analysis to restrict the diversity of clusters (decreased maximum resolution)" (paper §Results)
  - new maximum resolution value = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the Methods describe manual aggregation (step 4) rather than a re-run; the Results describe a re-run. It is unclear whether both were done or the two describe the same reduction. Figures show the aggregated, named populations.

### Step 4: Aggregate clusters into named populations
- Tool: manual (paper §Cluster Analysis)
- Figure: Fig 1A, Fig 2A, Fig 3A
- Path: trunk
- Input: ICGS2 clusters with assigned labels and UMAP coordinates
- Output: aggregate populations. Names that appear in the figures: Microglia; Astrocyte; Excitatory; Inhibitory; Inhibitory-iA; Inhibitory-iB; Inhibitory CXCL14; Inhibitory GRIK-ERBB4; Macroglial-Oligodendrocyte; Macroglial-Polydendrocyte; Pericyte (11). Fig 3A also shows fine labels (e.g. Astrocyte SLC1A2-high c25, Microglia c4, Oligodendrocyte c2, Pericyte c18, Epithelial c42, CXCL14-high c29/c41, UNK c15/c26).
- Parameters:
  - aggregation rule: by assigned cell identity and similarity of UMAP embedding of the clusters (paper §Cluster Analysis)
  - examples given: Astrocyte = c25 + c23; Inhibitory_CXCL14 = c46 + c32 (paper §Cluster Analysis)
  - full cluster-to-population map = UNSPECIFIED
- Seed: not applicable

### Step 5: Re-classification of all cells (cellHarmony)
- Tool: cellHarmony (part of AltAnalyze 2.1.4) with MarkerFinder (paper §Cluster Analysis)
- Figure: none directly (feeds steps 6–10)
- Path: trunk
- Input: all AD and control cells; aggregate-cluster centroids
- Output: each cell assigned to one aggregate population
- Parameters:
  - reference profile = centroids of aggregate clusters built from MarkerFinder top 60 markers per cluster (paper §Cluster Analysis)
  - correlation cut-off rho = 0.5 (paper §Cluster Analysis)
  - correlation type = UNSPECIFIED (Pearson implied by "rho"? not stated)
- Seed: not applicable

### Step 6: Cell-type frequency comparison
- Tool: cellHarmony output; Fisher's exact test (paper §Results)
- Figure: Fig 2A (cell-cluster frequency bar plot per sample, Control-1, Control-2, AD-1, AD-2), Fig 3B
- Path: trunk
- Input: step 5 assignments
- Output: per-sample frequency of each population; AD vs control test
- Parameters:
  - test = Fisher's exact test on cell counts ("Fig 2 Fisher Exact test p = 5.0E-126 (based on cell Harmony analysis results)") (paper §Results)
  - unit = cells (nuclei) pooled by group, not donors (implied by the p value; not stated explicitly)
  - groups = AD: A1 + A3; control: A2 + A4 (GEO GSE175814 sample records, read 2026-11-11). Fig 2A labels bars Control-1, Control-2, AD-1, AD-2 without library numbers; whether AD-1/AD-2 are A1/A3 in that order is UNSPECIFIED.
  - multiple-testing correction across populations = UNSPECIFIED
- Seed: not applicable

### Step 7: Differential expression AD versus control per population
- Tool: cellHarmony (AltAnalyze 2.1.4) (paper §Cluster Analysis; §Results)
- Figure: Fig 2B (number of DEGs per population, up and down), Fig 1C, Fig 3A
- Path: trunk
- Input: all AD cells (libraries A1, A3) versus all control cells (A2, A4) within each aggregate population (step 5; mapping from GEO GSE175814 sample records, read 2026-11-11)
- Output: DEG list per population; 3,693 DEGs in total (3,694 in a later sentence)
- Parameters:
  - comparison = all AD cells vs all control cells per population (paper §Cluster Analysis)
  - fold change > 1.2 (paper §Cluster Analysis; §Results)
  - p < 0.05, FDR corrected (paper §Cluster Analysis; §Results)
  - test = empirical Bayes moderated t-test (paper §Results, p. 6)
  - FDR method = UNSPECIFIED (Benjamini–Hochberg not stated)
  - unit = cells (not pseudobulk) (implied by "all AD and control cells")
  - covariates = none stated
- Seed: not applicable

### Step 8: Hierarchical clustering heat maps
- Tool: AltAnalyze / cellHarmony HCL (paper Fig 1C, Fig 2B, Fig 3 legends)
- Figure: Fig 1C, Fig 2B, Fig 3A, Fig 3C
- Path: trunk
- Input: DEGs from step 7 with log2 fold changes per population
- Output: heat maps of log fold change (range shown −1.4 to 1.4 in Fig 3; −1.5 to 1.5 in Fig 1C)
- Parameters:
  - distance = UNSPECIFIED (step 10 uses Euclidean per the Fig 4 legend; not shown to apply here: none of the Fig 1C, 2B, 3A or 3C legends gives a distance)
  - linkage = UNSPECIFIED
- Seed: not applicable

### Step 9: Pathway and GO enrichment
- Tool: GO-Elite (AltAnalyze) (paper §Results p. 6)
- Figure: Fig 3A (pathway names and p values on left), Fig 2B (legend: "Left: Relevant gene functional categories are noted"), S1 Table referenced
- Path: trunk
- Input: commonly up- and down-regulated DEGs in Microglia, Macroglial-Oligodendrocyte, Macroglial-Polydendrocyte and Astrocyte; also per-population lists
- Output: enriched GO terms and pathways
- Parameters:
  - test = Fisher's exact test, p < 0.05, FDR corrected (paper §Results)
  - gene-set databases = UNSPECIFIED (GO and pathway collections named implicitly by the terms: GO biological process, Reactome-like "transmission across chemical synapses", PID-like "Beta1 integrin cell surface interactions")
  - background gene set = UNSPECIFIED
- Seed: not applicable
- Note: the paper says the results are in S1 Table, but the supplied S1 Table (s002.xlsx) holds only clinical case data. The enrichment table was not supplied.

### Step 10: Transcription-factor regulatory networks
- Tool: AltAnalyze / cellHarmony network module ("prior evidenced transcription factor targets relationships from our cell Harmony analysis") (paper §Results p. 7; Fig 4 and 5 legends)
- Figure: Fig 4A (astrocyte/macroglia–oligodendrocyte network), Fig 4B (pericyte network), Fig 5 (microglia network)
- Path: trunk
- Input: per-population DEGs (step 7)
- Output: networks with TF nodes, verified TF–target edges (red arrows), protein–protein interaction edges (grey)
- Parameters:
  - interaction sources = "prior evidenced" TF–target relationships and protein–protein interactions; database names and versions = UNSPECIFIED
  - node-selection rule (how core TFs are chosen) = UNSPECIFIED
  - distance = Euclidean (Fig 4 legend, "Distance method: Euclidian. The analysis was done in AltAnalyze program"; stated for Fig 4A, the macroglia/oligodendrocyte network display)
- Seed: not applicable

### Step 11: Marker-gene plots and identity verification
- Tool: AltAnalyze (paper Fig 1, Fig 2 legends)
- Figure: Fig 1A/B (UMAPs of control and AD samples with population labels), Fig 1B / Fig 2A (feature plots of APBB1IP, ST18, PDGFRA, GRIK3, SV2B), Fig 1C (RELN, APBB1IP, ST18, PDGFRA, GFAP, SYNPR, GRIK3); Fig 5 image (microglia-highlighted UMAPs of control and AD brains and APBB1IP, ST18, PDGFRA, GRIK3, SV2B feature plots, per the figure image text; the Fig 5 legend describes only the network)
- Path: trunk
- Input: ICGS2 UMAP coordinates; expression of marker genes
- Output: verification that population identities match "well-established neuronal cell-population markers"
- Parameters:
  - UMAP parameters = UNSPECIFIED (computed inside ICGS2)
  - marker set: APBB1IP (microglia), ST18 (oligodendrocytes), PDGFRA (polydendrocytes/OPC), GRIK3 and SV2B (neurons), GFAP (astrocytes), RELN, SYNPR (from figures)
- Seed: UNSPECIFIED (UMAP embedding computed inside ICGS2; no seed given)
- Discrepancy: Fig 2 legend calls these "genes found as differentially expressed"; the Results call them marker genes used to verify identity. Treat as markers.

### Step 12: Comparison with ageing mouse brain dataset (GSE129788)
- Tool: UNSPECIFIED; t-test with FDR correction (paper §Comparison to external datasets, p. 9)
- Figure: none
- Path: branch (text only)
- Input: GSE129788 / PRJNA532831 (16 mice, 37,089 processed cells) — not in GSE175814
- Output: narrative only; the text largely restates the original study's findings
- Parameters: t-test, FDR correction; everything else UNSPECIFIED
- Seed: UNSPECIFIED

### Step 13: Comparison with human AD prefrontal cortex dataset (GSE157827)
- Tool: UNSPECIFIED
- Figure: Fig 6
- Path: branch(Fig 6)
- Input: GSE157827 (Lau et al. 2020; 12 AD, 9 control; the paper also says 13 AD and 9 controls, 21 samples) — not in GSE175814
- Output: fold change versus p value of cell-type marker genes for astrocytes, endothelial cells, excitatory and inhibitory neurons, microglia and oligodendrocytes; proportions of up- and down-regulated marker genes per cell type
- Parameters: all UNSPECIFIED
- Seed: UNSPECIFIED

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Joint unsupervised analysis found transcriptionally distinct populations with labels matching known neuronal and glial subsets | 30 populations (Methods) / 28 (Results) before aggregation | 2 |
| R2 | Several first-pass populations were dominated by a single sample | qualitative | 2–3 |
| R3 | Aggregated populations: microglia, astrocytes, excitatory neurons, several inhibitory neuron populations (iA, iB, CXCL14, GRIK-ERBB4, general), oligodendrocytes (macroglial-oligodendrocyte), polydendrocytes/OPC (macroglial-polydendrocyte), pericytes | about 11 populations | 4–5 |
| R4 | Cell frequencies were broadly consistent or highly variable between samples except microglia, which were consistently more frequent in AD | Fisher's exact p = 5.0E-126 | 6 |
| R5 | Total DEGs across all AD vs control population comparisons | 3,693 (also given as 3,694) | 7 |
| R6 | Up-regulation dominated; astrocytes had by far the most up-regulated genes, stromal cells the fewest | > 1,700 up in astrocytes; 14 up in stromal cells | 7 |
| R7 | Ranking of populations by number of cell-specific changes | Astrocyte > Microglia > Oligodendrocytes > Excitatory > Pericyte | 7 |
| R8 | Genes commonly up-regulated in Microglia, Macroglial-oligodendrocytes, Macroglial-polydendrocytes and Astrocytes are enriched for PAR1-mediated thrombin signalling, cell projection, axon guidance, cell differentiation, Rho protein signal transduction, ubiquitin-dependent protein catabolism, mitochondrial electron transport, Beta1 integrin cell-surface interactions | Fisher's exact p < 0.05 FDR | 9 |
| R9 | Commonly down-regulated genes are enriched for transmission across chemical synapses, ion channel binding, neuronal projection, RNA splicing | Fisher's exact p < 0.05 FDR | 9 |
| R10 | Astrocyte up-regulated networks are most enriched for extracellular signalling pathways | qualitative | 9 |
| R11 | Astrocyte up-regulated networks regulated by HIF1A, SOX2, NRF1 and RB1 | network nodes | 10 |
| R12 | HIF1A is a core node in microglia and pericyte networks; RB1 core in microglia | network nodes | 10 |
| R13 | Population-specific regulators: ESR1, FOS, BACH1 (microglia); CREB5, TCF4, MITF (first oligodendrocyte subset); BACH1 (second oligodendrocyte subset); STAT3 (pericytes); PBX1 also in the pericyte network; HIF1A, PPARA, RB1, RUNX1 highlighted in the microglia network; RBL2 in macroglia/oligodendrocyte network | network nodes | 10 |
| R14 | NOTCH2 and MAPT are in the network of AD-altered genes | named | 10 |
| R15 | Marker genes APBB1IP, ST18, PDGFRA, GRIK3, SV2B (and GFAP, SYNPR, RELN) mark the populations and show AD vs control differences | feature plots, HCL | 8, 11 |
| R16 | Discussion names ST18, VWF, GFAP, SYNPR and CXCL1 among changed genes, and changes in pericytes, astrocytes, microglia and oligodendrocytes | named | 7 |
| R17 | Differential expression found in marker genes of stromal cells, microglia, oligodendrocytes, astrocytes, inhibitory and excitatory neurons and "cerebellum"; p values computed for 3,694 genes, with fold change per gene and organised differentials per neuronal cell type | 3,694 genes | 7 |
| R18 | Number of nuclei profiled | "over 25,000 single-nuclei" (Abstract); barcode total 28,769 (§Statistical analyses) | 0, 5 |
| R19 | Genes restored by microglial replacement in aged mice (Map1a, Map1b, Prepl, Ttll7, Clasp2, Nfasc, Cltc, Kif1a, Kif1b, Kif21a, Dync1h1, Dnm3) were not found altered in this dataset by network analysis (§Introduction) | negative finding | 10 |
| R20 | Discussion: transcriptome profiling revealed changes in endothelial cells, astrocytes and inhibitory neurons, and in oligodendrocytes and microglia | named | 7 |
| C1 | Astrocytes and microglia show the greatest transcriptomic impact of AD, with both shared and distinct gene programmes | R5–R7, R8 | 7, 9 |
| C2 | Cell-type-specific changes outnumber changes shared across glia | R7 | 7 |
| C3 | Glial cell-specific markers are elevated in AD; microglia (and, per the Conclusions, astrocytes and oligodendrocytes) are more frequent in AD | R4, R6 | 6, 7 |
| C4 | AD-associated changes sit downstream of extracellular signalling networks (proteoglycan, HGF, IGF, VEGF, PAR1, ESR1) and of HIF-1, NRF1 and SOX2 transcriptional networks in astroglia | R10–R13 | 9, 10 |
| C5 | Glial changes are probably reactive rather than causal; the design cannot separate upstream from downstream changes | interpretive | 6–10 |
| C6 | (Branch) Comparison with GSE157827 shows cell-type marker genes altered in both studies | Fig 6 | 13 |

Note: the Discussion also states that "the proportions of astrocytes, excitatory neurons, inhibitory neurons, microglia, and oligodendrocytes were similar between the Alzheimer's and neurological controls" — this sentence is restated from Lau et al. 2020 (GSE157827), not from this dataset, and contradicts C3 if read as about GSE175814.

Note: the numbers in §Comparison to external datasets were not produced by this analysis and are not C rows: 16 mice, 50,212 raw / 37,089 processed cells (GSE129788, restated from Ximerakis et al. 2019); 169,496 nuclei (90,713 AD, 78,783 control), six cell-type marker pairs, and 1,113 / 764 DEGs overlapping prefrontal / temporal cortex microarrays (GSE157827, restated from Lau et al. 2020, although the paper phrases them as "our" analysis). The only output the paper attributes to its own handling of GSE157827 is Fig 6 (C6, step 13).

## D. Provenance
- PDF pages for methods: pp. 3–4 (Materials and methods, Brain samples, Statistical analyses, Cluster Analysis); results pp. 4–7; external comparisons pp. 7–10; figure legends pp. 5–11.
- Traceability: no supplement or code. All trunk parameters come from the main-text Methods and Results (pp. 3–7). The t-test with FDR (step 12) belongs only to the mouse comparison and was not attributed to the trunk DE, which the paper describes separately as an empirical Bayes moderated t-test (p. 6). No parameter was moved between trunk and branch. One parameter was moved between trunk steps on the pointer rule: step 8, distance = Euclidean, source Fig 4 legend, now in step 10 (Fig 4 is that step's figure; no legend of a step 8 panel, Fig 1C/2B/3A/3C, gives a distance); step 8 distance restored to UNSPECIFIED.
- Least certain trunk parameters: (1) the reduced maximum resolution in the ICGS2 re-run (step 3), not given; (2) whether the gene filter "count > 10 in each sample" (step 1) was applied before clustering or only before DE; (3) the cluster-to-population aggregation map beyond the two examples (step 4).
- Supplementary files read: journal.pone.0277630.s002.xlsx (S1 Table, short clinical table; its green highlighting marks SD040/13, SD063/13 and SD027/13, which does not match the AD cases named in the Methods, SD037/13 and SD043/13); journal.pone.0277630.s003.xlsx (S2 Table, full case and block list).
- Code files read: none (no code linked).
- Could not open or resolve: the enrichment results cited as "S1 Table" (the supplied S1 Table holds only clinical data); S1 Graphical abstract (PDF, not supplied); S1/S2 Files (ethics documents, not needed); the PMC supplement list in papers_index.md mentions s002–s007 including a .docx (s006) that was not supplied. The GEO sample records were not available to the original author; they were read on 2026-11-11 (GSM5348374–GSM5348377) and the library-to-group mapping, Braak and tissue fields in step 0 come from them.
- GEO sample records read: GSE175814 SOFT text, 2026-11-11.
