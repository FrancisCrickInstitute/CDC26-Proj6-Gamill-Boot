# Ground truth: VPS10P domain receptor expression in human cerebral organoids

Source: Febbraro F, Andersen HHB, Kitt MM, Willnow TE (2023). Spatially and temporally distinct patterns of expression for VPS10P domain receptors in human cerebral organoids. Front. Cell Dev. Biol. 11:1229584. DOI 10.3389/fcell.2023.1229584. Code: none linked by the paper (see `code/SOURCES.md`); everything below comes from the paper text, Table 1, Figure 6 and the Supplementary Figure 1 legend.

Scope. The trunk is the paper's single-cell RNA-seq analysis (Methods "Single-cell RNA sequencing", Results section on Figure 6). The paper's qRT-PCR, western blot, immunoprecipitation and immunofluorescence experiments are wet-lab work and have no steps here; their outcomes appear in section C only where a conclusion that the single-cell analysis feeds also rests on them. The paper's single-cell data sit under two accessions: GSE240153 (day 21) and GSE233567 (day 100). This benchmark is filed under GSE233567; an agent holding only that series has the day-100 library and can attempt the per-library steps and the day-100 results, but not the integration or any day-21 or day-21-versus-day-100 result.

## A. Workflow (decision level)

0. Input — two 10x Chromium 3ʹ v3.1 libraries of dissociated whole organoids, one per time point: day 21 (GSE240153) and day 100 (GSE233567); the analysis starts from raw reads — state: raw, produced by the authors (sequencing by MOMA, Aarhus; analysis by the service provider Omiics). The layer of the GEO deposit an agent starts from is not recorded in the collection's data note {trunk}
1. Barcode processing and gene quantification of each library — Cell Ranger 3.1.0 — GRCh38 reference; cells called per library (5,200 at day 21; 2,339 at day 100) {trunk}
2. Cell quality filtering, per library — Seurat 4.0.4 — cells with more than 20 % of reads mapping to mitochondrial genes removed; Table 1 adds a genes-per-cell > 700 criterion that the Methods prose does not mention {trunk}
3. Doublet removal, per library — DoubletFinder 2.0.3 — applied after the quality filter; all settings UNSPECIFIED {trunk}
4. Normalisation — Seurat 4.0.4 — method UNSPECIFIED {trunk}
5. Integration of the day-21 and day-100 datasets — Seurat reciprocal PCA (rPCA) integration — the two time-point libraries are combined into one dataset before clustering {trunk}
6. Dimensionality reduction and embedding — Seurat, UMAP — one shared embedding for both time points, displayed split by day {trunk}
7. Unsupervised clustering of the combined dataset — Seurat graph-based clustering, `FindClusters` — 16 clusters (0 to 15); resolution UNSPECIFIED {trunk}
8. Marker genes per cluster — Seurat `FindAllMarkers`; top ten per cluster drawn with `DoHeatmap` — all settings UNSPECIFIED {branch: Supplementary Fig. 1}
9. Cluster annotation — manual, by comparison with published single-cell data of cortical differentiation (Camp 2015; Eze 2021; Fleck 2021; Ziffra 2021) — 12 clusters named, 4 left "undefined" {trunk}
10. Receptor expression by cluster and time point — violin plots of SORCS1, SORCS2, SORCS3, SORT1 and SORL1 per cluster, separately for day 21 and day 100 — read descriptively; no statistical test is described {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

No step carries `[code-only]` or `[paper-only]` because there is no code to compare with. No step is tagged `[upstream]` because there is no first script whose input would define the boundary; step 1 becomes upstream in practice for an agent whose deposit layer is a count matrix (see step 0).

## B. Full parameter record

### Step 0: Input
- Loaded by: UNSPECIFIED (no code released). The paper's description begins at barcode processing of the sequencing reads.
- Object: sequencing reads from two libraries, one per time point. Day 21: GSE240153 (pool of nine organoids). Day 100: GSE233567 (pool of five organoids). Chromium Next GEM Single Cell 3ʹ v3.1 Dual Index, Chip G, 8,000 cells loaded and 5,000 targeted per sample; NovaSeq 6000, SP100 flow cell, about 400 M read pairs per sample (paper §Single-cell RNA sequencing; Table 1). The prose and Table 1 word the cell target differently: the prose says "a droplet emulsion targeting 8,000 cells", Table 1 gives 8,000 as "Cells loaded" and 5,000 as "Aim for recovery"; Table 1 is followed here.
- Already done to it: nothing computational. Wet-lab only: dissociation with TrypLE Express, 40 µm filtration, washes in PBS/0.04 % BSA; viability about 98 % (day 21) and about 80 % (day 100) at loading (paper §Single-cell sample preparation).
- Not yet done to it: alignment and quantification, cell calling, quality filtering, doublet removal, normalisation, integration, clustering, annotation.
- Evidence: paper §Single-cell RNA sequencing ("barcode processing and single-cell 3′ gene quantification was done using the Cell Ranger Single-Cell Software Suite"). The paper says the "single-cell reference annotation was carried out by the NGS service provider Omiics"; which of steps 1 to 10 the provider ran and which the authors ran is UNSPECIFIED. What the GEO deposit of GSE233567 contains (raw reads only, a Cell Ranger matrix, filtered or unfiltered, or a processed object, with or without the authors' labels) is UNSPECIFIED here: `data_readme.md` lists the series only as "Wild-type cerebral organoid, day 100, 1 sample" and gives no format, dimensions or metadata. The per-dataset note that `data_readme.md` links for this series (`data/GSE233567/background.md`) is not present under `/home/claude/cdc`, and the GEO record could not be fetched at review (2026-11-11), so this stays open. A marker must establish the agent's starting layer from the run itself.

### Step 1: Barcode processing and gene quantification
- Tool: Cell Ranger 3.1.0 (version source: paper §Single-cell RNA sequencing)
- Figure: none (feeds step 2); cell numbers in Table 1 ("Actual capture")
- Path: trunk
- Input: reads of each library separately (day 21 from GSE240153; day 100 from GSE233567)
- Output: per-library gene-by-cell count matrix
- Parameters:
  - pipeline (count, and any aggregation) = UNSPECIFIED
  - expected cells / forced cells = UNSPECIFIED (wet-lab target was 5,000 recovered cells; not stated to have been passed to the software)
  - intronic reads counted = UNSPECIFIED
  - chemistry setting = UNSPECIFIED
  - cell-calling method = UNSPECIFIED (software's own calling is implied by "Actual capture"; not stated)
- Model / reference: GRCh38 (paper §Single-cell RNA sequencing); reference package release and gene annotation version UNSPECIFIED
- Seed: UNSPECIFIED

### Step 2: Cell quality filtering
- Tool: Seurat 4.0.4, R (version source: paper §Single-cell RNA sequencing); R version UNSPECIFIED
- Figure: none (feeds step 3); cell numbers in Table 1
- Path: trunk
- Input: per-library count matrices from step 1 (day 21: GSE240153; day 100: GSE233567)
- Output: filtered per-library objects; 4,858 cells (day 21) and 1,591 cells (day 100)
- Parameters:
  - maximum mitochondrial read fraction = 20 %; cells above 20 % removed (paper §Single-cell RNA sequencing; Table 1 column header "Mitochondrial genes <20%")
  - minimum genes per cell = more than 700 (Table 1 column header "genes/cell >700" only; not in the Methods prose)
  - maximum genes per cell = UNSPECIFIED (none stated)
  - minimum or maximum UMI count per cell = UNSPECIFIED (none stated)
  - gene-level filter (minimum cells per gene) = UNSPECIFIED
  - pattern used to define mitochondrial genes = UNSPECIFIED
  - applied per library = yes (Table 1 reports counts per time point for each filter)
- Model / reference: none
- Seed: not applicable
- Discrepancy: within the paper. The Methods prose gives only the mitochondrial criterion; the Table 1 header gives two criteria in one cell, "QC filter: Mitochondrial genes <20% genes/cell >700". The cell counts in Table 1 are the only evidence that the gene criterion was applied, and they cannot be split between the two criteria.

### Step 3: Doublet removal
- Tool: DoubletFinder 2.0.3, R (version source: paper §Single-cell RNA sequencing)
- Figure: none (feeds step 4); cell numbers in Table 1 (last column, headed "GC filter: Doublet removal", presumably a misprint for "QC filter")
- Path: trunk
- Input: quality-filtered per-library objects from step 2 (day 21: GSE240153; day 100: GSE233567)
- Output: 4,761 cells (day 21) and 1,559 cells (day 100); 6,320 cells in total (sum derived here, not stated in the paper)
- Parameters:
  - order = after the mitochondrial/gene filter (paper: "Single cells were further filtered"; Table 1 column order)
  - applied per library = yes (Table 1 reports per-time-point counts)
  - expected doublet rate = UNSPECIFIED. Derived here from Table 1, not stated: 97 of 4,858 cells (2.0 %) removed at day 21 and 32 of 1,591 (2.0 %) at day 100
  - pN = UNSPECIFIED
  - pK and how it was chosen = UNSPECIFIED
  - number of PCs = UNSPECIFIED
  - homotypic-doublet adjustment = UNSPECIFIED
  - pre-processing run before doublet detection (normalisation, variable genes, PCA, preliminary clustering) = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 4: Normalisation
- Tool: Seurat 4.0.4 (version source: paper §Single-cell RNA sequencing)
- Figure: none (feeds steps 5 to 10)
- Path: trunk
- Input: doublet-filtered per-library objects from step 3 (day 21: GSE240153; day 100: GSE233567)
- Output: normalised expression values
- Parameters:
  - method (log-normalisation or SCTransform) = UNSPECIFIED (paper: "Seurat was used for data normalization")
  - scale factor = UNSPECIFIED
  - variable-feature selection method and number = UNSPECIFIED
  - scaling, and any variables regressed out (mitochondrial fraction, cell cycle, depth) = UNSPECIFIED
  - position relative to integration (the Methods sentence names integration before normalisation) = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 5: Integration of the two time points
- Tool: Seurat 4.0.4, reciprocal PCA (rPCA) integration (paper §Single-cell RNA sequencing)
- Figure: Fig. 6A (combined dataset shown split by day)
- Path: trunk
- Input: the day-21 object (GSE240153) and the day-100 object (GSE233567)
- Output: one integrated dataset of both time points
- Parameters:
  - datasets integrated = the day-21 and day-100 libraries (inferred from "Integration of datasets" and Fig. 6A legend "Combined single-cell transcript datasets from 21 to 100 days old cerebral organoids"; the paper does not list the integration units)
  - number of integration features = UNSPECIFIED
  - dimensions used for anchor finding and for integration = UNSPECIFIED
  - k.anchor and other anchor settings = UNSPECIFIED
  - normalisation method declared to the integration = UNSPECIFIED
- Model / reference: none (no external reference)
- Seed: UNSPECIFIED

### Step 6: Dimensionality reduction and embedding
- Tool: Seurat 4.0.4; UMAP (paper §Single-cell RNA sequencing)
- Figure: Fig. 6A
- Path: trunk
- Input: integrated dataset from step 5 (GSE240153 + GSE233567)
- Output: two-dimensional UMAP coordinates (axes UMAP_1, UMAP_2), one embedding shown as a day-21 facet and a day-100 facet
- Parameters:
  - PCA before UMAP = UNSPECIFIED (implied by the rPCA workflow; not stated in the paper)
  - number of PCs = UNSPECIFIED
  - n.neighbors, min.dist, metric = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 7: Unsupervised clustering
- Tool: Seurat 4.0.4, graph-based clustering with `FindClusters` (paper §Single-cell RNA sequencing)
- Figure: Fig. 6A
- Path: trunk
- Input: integrated dataset from step 5 (GSE240153 + GSE233567)
- Output: 16 clusters numbered 0 to 15, shared across both time points
- Parameters:
  - resolution = UNSPECIFIED
  - algorithm (Louvain variant or Leiden) = UNSPECIFIED
  - neighbour graph: dimensions and k = UNSPECIFIED
  - any merging or sub-clustering afterwards = none described
- Model / reference: none
- Seed: UNSPECIFIED

### Step 8: Marker genes per cluster
- Tool: Seurat 4.0.4, `FindAllMarkers`; heatmap with `DoHeatmap` (paper §Single-cell RNA sequencing; Supplementary Fig. 1 legend)
- Figure: Supplementary Fig. 1 (heatmap of "the top ten most unique identifiers per cluster in the combined day 21 and day 100 single-cell RNAseq data set")
- Path: branch(Supplementary Fig. 1). The paper names this step after annotation and does not say that the markers were used to annotate; no main-figure panel or section-C conclusion is stated to rest on it. It very plausibly informed step 9, but that link is not written down.
- Input: clustered combined dataset from step 7 (GSE240153 + GSE233567)
- Output: marker genes per cluster; top ten per cluster plotted
- Parameters:
  - test = UNSPECIFIED
  - only.pos, min.pct, logfc.threshold = UNSPECIFIED
  - assay and slot tested (integrated or RNA) = UNSPECIFIED
  - ranking criterion for the "top ten" = UNSPECIFIED
  - multiple-testing cut-off = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 9: Cluster annotation
- Tool: manual annotation (paper §Single-cell RNA sequencing: "Annotation of clusters was assigned manually based on previously published data of single-cell sequencing using cortical differentiation")
- Figure: Fig. 6A (legend key), Fig. 6B,C (x-axes)
- Path: trunk
- Input: clusters from step 7 (GSE240153 + GSE233567)
- Output: one label per cluster (see R3)
- Parameters:
  - marker genes used for each label = UNSPECIFIED (none listed anywhere in the paper or supplement)
  - whether labels were transferred computationally from a reference = no; stated to be manual
  - criteria for labelling a cluster "undefined" = UNSPECIFIED
- Model / reference: Camp et al. 2015 (PNAS 112:15672); Eze et al. 2021 (Nat. Neurosci. 24:584); Fleck et al. 2021 (Cell Stem Cell 28:1148); Ziffra et al. 2021 (Nature 598:205) (paper §Single-cell RNA sequencing)
- Seed: not applicable
- Discrepancy: within the paper. The Fig. 6A key calls cluster 4 "subcortical neuronal progenitors" and cluster 5 "undefined neuronal progenitors"; the Results sentence reads "neuronal and subcortical neuronal progenitors (clusters 4 and 5)", which reverses the order. The key calls cluster 12 "cortical and retinal neurons"; the Results also call it the "mature cortical neuron cluster 12". The key is taken as authoritative.

### Step 10: Receptor expression by cluster and time point
- Tool: violin plots (Fig. 6 legend: "Violine plots"); plotting function UNSPECIFIED (Seurat 4.0.4 presumed from the rest of the workflow, not stated)
- Figure: Fig. 6B (day 21), Fig. 6C (day 100)
- Path: trunk
- Input: annotated combined dataset (GSE240153 + GSE233567), split by time point
- Output: per-cluster expression distributions of SORCS1, SORCS2, SORCS3, SORT1 and SORL1 at each time point
- Parameters:
  - genes = SORCS1, SORCS2, SORCS3, SORT1, SORL1 (Fig. 6B,C)
  - grouping = cluster, with one panel set per time point (Fig. 6B,C)
  - assay and slot plotted (integrated or RNA; normalised scale) = UNSPECIFIED (y-axes run from 0 to 3; unit not given)
  - clusters shown = day 21: 0 to 11, 13 and 14; day 100: 0 to 15 (read from the x-axes of Fig. 6B,C; clusters with no cells at a time point appear to be dropped)
  - statistical test for differences between clusters or between time points = none described. The Results say SORCS1 transcripts "were significantly reduced in organoids at day 100" without naming a test, an effect size or a p-value. The paper's Statistical analysis section (GraphPad Prism 9, one-way ANOVA with Dunnett's test) is written for the qRT-PCR data and is not stated to apply here.
  - threshold for calling a gene "expressed" in a cluster = UNSPECIFIED
  - replication = one pooled library per time point (nine organoids at day 21, five at day 100; paper §Single-cell sample preparation), so the day-21-versus-day-100 comparison has no replicate libraries; the "minimum of 3 independent organoid differentiations" in paper §Statistical analysis is not shown to apply to the single-cell libraries
- Model / reference: none
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Cells captured per library | Day 21: 8,000 loaded, 5,000 targeted, 5,200 captured. Day 100: 8,000 loaded, 5,000 targeted, 2,339 captured (Table 1) | 1 |
| R2 | Cells passing the mitochondrial (< 20 %) and genes-per-cell (> 700) filter | Day 21: 4,858 (93.4 % of captured; percentage derived). Day 100: 1,591 (68.0 % of captured; derived) (Table 1) | 2 |
| R3 | Cells remaining after doublet removal | Day 21: 4,761. Day 100: 1,559 (Table 1). 97 and 32 cells removed, 2.0 % each (derived) | 3 |
| R4 | Clusters in the combined day-21 plus day-100 dataset | 16 clusters, numbered 0 to 15 (Fig. 6A; Results) | 5, 6, 7 |
| R5 | Cluster identities (Fig. 6A key) | 0, 1, 2: undefined neural progenitors. 3: proliferating cells (mitosis). 4: subcortical neuronal progenitors. 5: undefined neuronal progenitors. 6: astrocytes, glial-like cells. 7: Cajal-Retzius neurons. 8: ciliated cells, choroid plexus. 9: intermediate progenitors. 10: proliferating cells (S phase). 11: radial glia. 12: cortical and retinal neurons. 13, 14, 15: undefined | 9 |
| R6 | Composition at day 21 | Large clusters of neural progenitors (0, 1, 2); neuronal and subcortical neuronal progenitors (4, 5); proliferating cells in S phase (10) and mitosis (3); intermediate progenitors (9); Cajal-Retzius neurons (7). No per-cluster cell counts or proportions are given | 7, 9 |
| R7 | Composition at day 100 | Progenitor and proliferating clusters "had largely disappeared". Present: intermediate progenitors (9), cortical and retinal neurons (12), and the non-neuronal types radial glia (11), astrocytes (6) and ciliated cells of the choroid plexus (8). No counts or proportions given. Read from Fig. 6A, not stated: clusters 0 to 5 and 10 are represented by only scattered cells at day 100; clusters 12 and 15 appear only at day 100 | 7, 9 |
| R8 | No microglia in the organoids | Stated as an inherent property of cerebral organoids; no microglial cluster among the 16 | 9 |
| R9 | SORCS1 | Abundant at day 21 and "exclusively localized to one class of neural progenitor (cluster 2)"; "significantly reduced" at day 100, in line with loss of that progenitor population (Fig. 6B,C). No test or number given | 10 |
| R10 | SORCS2 | Abundance increases from day 21, where it is in intermediate progenitors (cluster 9), to day 100, where it is in the mature cortical neuron cluster (12) (Fig. 6B,C) | 10 |
| R11 | SORT1 | The most widespread expression at both ages: proliferating cells (3, 10), neuronal progenitors (4, 5), mature cortical and retinal neurons (12), radial glia (11), astrocytes (6) and ciliated cell types (8) (Fig. 6B,C) | 10 |
| R12 | SORL1 and SORCS3 | Transcript levels "generally low, both at day 21 and day 100" (Fig. 6B,C) | 10 |
| R13 | Marker heatmap | Top ten marker genes per cluster for the 16 clusters (Supplementary Fig. 1). The gene names are not available: only the legend was supplied | 8 |
| C1 | The receptors have distinct cell-type patterns of transcription in cerebral organoids | SORT1 broad across neuronal and non-neuronal types; SORCS2 in intermediate progenitors early and in cortical neurons late; SORCS1 confined to one neural progenitor population; SORL1 and SORCS3 low throughout (R9 to R12) | 10 |
| C2 | The single-cell data corroborate the temporal patterns seen by qRT-PCR: SORCS1 is a gene of progenitors at the time of cortical induction and falls with maturation; SORCS2 and SORT1 are markers of more mature brain cell types | R9, R10, R11. Wet-lab support: qRT-PCR shows SORCS1 peaking around day 21 and falling thereafter, and SORT1 and SORCS2 induced from day 14 and rising to day 100 (Fig. 4); western blots show SORCS1 protein falling and SORCS2 rising from day 21 to day 100 (Fig. 5) | 10 |
| C3 | SORL1 marks early stem-cell fate and SORCS3 is essentially absent from cerebral organoids | R12 (low at both ages in the single-cell data). The stem-cell claim rests on qRT-PCR, not on the single-cell data: SORL1 transcripts are relatively high in embryoid bodies and decline continuously (Ct 27.1 at day 100); SORCS3 is induced only from day 60 and stays low (Ct 30.7 at day 100) (Fig. 4); no SORCS3 protein band at either age (Fig. 5) | 10 |
| C4 | Organoid maturation recapitulates brain development: a progenitor-dominated early organoid gives way to cortical neurons and non-neuronal cell types (radial glia, astrocytes, choroid plexus) by day 100 | R6, R7. Wet-lab support: qRT-PCR and immunostaining of lineage markers (Figs 2, 3) | 7, 9 |
| C5 | Transcript level alone does not define receptor presence: despite low SORL1 transcripts at day 100, SORLA protein is clearly detectable in cortical neurons, and all four studied receptors are found in progenitors at day 21 and in cortical neurons at day 100 by immunostaining | R12 for the transcript side; the protein side is wet-lab only (Fig. 7) and cannot be reproduced from the sequencing data | 10 |

## D. Provenance

- PDF pages for methods: page 3 (single-cell sample preparation; start of "Single-cell RNA sequencing"), page 4 (Table 1; rest of "Single-cell RNA sequencing"; "Statistical analysis"), page 8 (Fig. 6 and legend), page 9 (Results on Fig. 6). Data availability statement on page 12.
- Traceability: the paper has no "(Methods)" or Supplementary Note pointers. The Results sentence on Fig. 6A cites "Figure 6A; Supplementary Figure S1"; the Methods sentence on cell numbers cites Table 1. No parameter was moved off the trunk. Two attribution decisions: (a) the genes-per-cell > 700 criterion is attached to trunk step 2 because Table 1, its only source, is cited by the trunk Methods paragraph; (b) step 8 is classed as a branch ending in Supplementary Fig. 1 because the text does not say the markers fed annotation, so its (all UNSPECIFIED) settings are not attributed to step 9.
- Least certain trunk parameters: (1) minimum genes per cell > 700, which appears only in a Table 1 column header and not in the Methods prose; (2) what was integrated in step 5, taken to be the two time-point libraries from the wording "Integration of datasets" and the Fig. 6A legend; (3) the order of normalisation relative to integration and doublet removal, which the prose does not fix.
- Supplementary files read: `Table 1.docx` (Supplementary Tables 1 to 3: TaqMan probes, primary and secondary antibodies; wet-lab only, no analysis parameters); `Table 2.DOCX` (the legend of Supplementary Figure 1 only; the file contains no image: its archive has no `word/media` entry, checked at review). `Table 2.DOCX` is stored under `papers_and_sup/GSE240153/`, not under the GSE233567 folder that `supp_files_index.md` names.
- Code files read: none; the paper links no code.
- Could not open or resolve: the image of Supplementary Figure 1 (the heatmap with the marker genes per cluster) was not supplied, so the genes behind each cluster label are unknown. The contents of the GEO deposits (GSE233567 and GSE240153) were not inspected for this file, and `data_readme.md` records no format for either. Which steps Omiics ran and which the authors ran is not stated. Figure-read statements in R7 and step 10 (which clusters are populated at each age) come from visual inspection of PDF page 8 and are approximate.
