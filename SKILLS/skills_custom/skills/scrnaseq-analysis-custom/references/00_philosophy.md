# Ferran's approach, distilled (thesis + Qin & Cardoso Rodriguez et al. 2023)

Sources: PhD thesis (github.com/fercrcode/FerranCardoso_ThesisPhD, chapters 01intro,
02methods, 04seq), the Cell paper (doi:10.1016/j.cell.2023.11.004) and its companion
repository (github.com/TAPE-Lab/Qin-CardosoRodriguez-et-al, notebook
`scRNAseq_PreprocessExploration.ipynb` and `Figure1_S1/Main_INTepi.ipynb`).
The original work was done in R/Seurat; this skill translates it to scverse.

## Framing

- **Three axes of dimensionality**: features (genes), units (cells) and conditions. Analyses
  must handle all three ("meta-dimensionality"); cohort studies live on the condition axis.
- **Two kinds of structure**: in the cell space (clustering, embeddings, trajectories,
  compositional analysis) and in the gene space (DE, markers, signatures, gene graphs).
- There is "no uncontested gold standard workflow"; choices must be explicit and justified.
- Clusters are a convenience. Cells sit on continua; neighbourhood-level methods (Milo) and
  global-structure embeddings (PHATE) are preferred for perturbation/condition questions.

## What the thesis actually did (scRNA-seq, Seurat 4)

| Step | Thesis / companion notebook |
|---|---|
| Alignment | Cell Ranger 5.0.1, custom reference with transgenes; filtered + raw matrices kept |
| Gene filter | genes in < 4 cells removed |
| Cell filter | ≥ 600 unique genes; counts 1,200–80,000 set manually per dataset from depth and composition (macrophages captured less efficiently, so thresholds respected cell-type composition); organoid example: nFeature > 1200, 1800 < nCount < 70,000, mito < 3 % |
| Lineage sanity | integrated epithelial object: cells lacking any of Epcam/Krt8/Krt18/Krt19/Cldn7 removed |
| Doublets | scDblFinder explored; calls few and uniformly spread on embeddings, so **not removed** |
| Normalisation | LogNormalize ×1e4 (for gene-expression comparison/visualisation) **and** SCTransform (6,000–10,000 features) regressing mito % and the cell-cycle **difference** (S − G2M) for graphs/embeddings |
| Cell cycle | custom gene set (s, g2m, g1 columns); scoring uses (S ∪ G1) \ G2M vs G2M; phases relabelled Other / Cycling / M-phase; "intra-cycle differences were not central" so regressed |
| Integration | Seurat RPCA (k.anchor 12) on SCT features; CCA rejected for over-smoothing; scVI (30 latent dims, batch = patient, covariate = mito %) for large/cross-species tasks, raw counts, top 6,000 HVGs; mousipy for orthologues |
| Dim. reduction | 50–100 PCs → PHATE 2D with default parameters (knn 5, decay 40, t auto, seed 12); the same mid-dimensional PCA space builds most kNN graphs |
| Graph | FindNeighbors on PCs 1:48, k.param 20, prune.SNN 1/15, Euclidean |
| Clustering | Leiden at resolutions 0.1–0.8; final annotation defined *retrospectively* by curated markers, clustree relationships (sc3 stability colouring, sugiyama layout) and cross-condition DA behaviour; clusters merged via an explicit map; outlier clusters (< 1 % of cells) excluded |
| DE | Wilcoxon (FindAllMarkers/FindMarkers), log FC + BH-adjusted p; independence assumption acknowledged |
| DA | Milo (neighbourhoods on the same kNN graph, edgeR GLM, SpatialFDR 5 %) |
| Signatures | UCell (rank-based, composition-independent) preferred over AddModuleScore |
| Reproducibility | FAIR: code, data, seeds and figure sources public |

## What this skill keeps, changes, and why

| Topic | Kept | Changed (and why) |
|---|---|---|
| QC | per-dataset thresholds, lenient floors, composition-aware caps, lineage sanity filter optional, doublets flagged not auto-removed | thresholds are derived per sample from quantiles/MADs and then reviewed, instead of by eye only |
| Normalisation | ×1e4 + log for expression comparison; regress mito and cell-cycle difference; scale before PCA | SCTransform replaced by shifted log + `regress_out` + `scale` (Python-native, "light touch", and the shifted log benchmarks at least as well: Ahlmann-Eltze & Huber 2023; the thesis intro itself calls log transforms "simpler and seemingly more robust") |
| Features | large HVG sets allowed | default 3000 batch-aware `seurat_v3` HVGs; mt/ribo/hb excluded |
| DR | PCA 50–100 → PHATE; inspect PCs for artefacts | PHATE is computed **from the same kNN graph** used for Leiden (user instruction), with PCA-input PHATE as fallback |
| Clustering | Leiden ladder + clustree + markers + explicit merge map + outlier rule | pyclustree instead of clustree; stability score computed in Python |
| Integration | light-touch linear method first (RPCA → Harmony here), scVI for hard cases, 30 latent dims, mito covariate | scib-metrics used to compare; integration restricted to cell-space tasks |
| Annotation | marker-first, retrospective, hierarchical | CellTypist and optional scANVI mapping to an established, pathology-aware reference added (user instruction) |
| DE | Wilcoxon markers kept as descriptive | condition DE moves to pseudobulk + PyDESeq2 with covariates (user: "good modelling practices based on metadata"; Squair 2021) |
| DA | Milo on the same graph | future step (pertpy Milo / scCODA) |

## Phrases to keep in mind

- "steps that relied on building a kNN graph or low-dimensional representation use the
  variance-stabilised data; explicit comparison or visualisation of gene expression uses the
  log-normalised matrix" → two matrices, two purposes.
- "CCA … appeared to smooth out and erase too much biological signal" → prefer the mildest
  correction that fixes the problem.
- "cluster annotations were retrospectively defined" → clusters are hypotheses until markers,
  tree structure and condition behaviour agree.
