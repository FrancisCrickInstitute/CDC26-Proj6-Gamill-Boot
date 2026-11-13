# scRNA-seq analysis decision log (skill template, filled)

Full step-by-step record with commands, job IDs, failures and reruns: actions_reasons_log.txt. Date 2026-11-12.

## 0. Project
| Field | Value |
|---|---|
| Project / dataset | Cross-study re-analysis of 6 human AD snRNA-seq GEO datasets: GSE243292, GSE303823, GSE284141, GSE327289, GSE138852, GSE287652 |
| Question | Common processing from raw counts to cell-type annotation; biological questions deferred (user request) |
| Design | Donors per stage (final object): Control 24, Intermediate/preclinical 11, AD 43, Other neurodegenerative 60 (tables/06_annotation/final_stage_x_study_donors.csv) |
| Known confounders | Study nests region (frontal / temporal / entorhinal), chemistry (v2 vs v3), enrichment (GSE327289 FACS NeuN-/OLIG2-) and diagnosis categories (DLB/PDD only GSE303823; PSP/PiD/CBD only GSE327289; preclinical only GSE287652) |
| Species / genome | Human GRCh38 (per-study Cell Ranger references); genes keyed by symbol |
| Environment | Container bioconductor_docker 3.23-R-4.6.0-v1.14.0 via env/R-4.6.0; env/Rlib; env/py (env/python_requirements_frozen.txt); env/software_versions.csv |
| Seeds | 0 everywhere |

## 1. Loading
| Item | Decision | Why |
|---|---|---|
| Inputs | Raw integer counts: Seurat RNA counts layers (GSE303823, GSE327289, GSE287652), GEO h5ad X (GSE243292), dense CSV (GSE138852), pre-QC Cell Ranger mtx (GSE284141) | Rawest counts available; verified integer |
| Gene IDs | Symbols; outer join with var present_GSE flags; 9,614 genes shared by all studies | Two studies were gene-filtered by their authors |
| Sample key | sample = 10x capture (study-prefixed); donor_id separate | Per-capture QC and doublets; donor = replicate |

## 2. Empty droplets and ambient RNA
| Item | Decision | Why |
|---|---|---|
| Cell calling | Cell Ranger / author calls kept | No raw droplet matrices available |
| Ambient | DecontX per sample: median 0.01-0.19 (GSE284141_03 0.40) | No empty droplets, so CellBender/SoupX impossible |
| Corrected counts used for | Nothing downstream; stored as layers decontx for sensitivity | Corrected counts are model outputs |

## 3. Cell and gene QC
| Metric | Rule |
|---|---|
| Counts / genes | Low side only, 5 MADs per sample [DEVIATION: upper tail = neurons] |
| Top-20 gene % | High side only, 5 MADs [DEVIATION: low tail = high-complexity neurons] |
| Mito % | above median + 3 MADs AND above 5 % (GSE327289: author percent.mt) |
| Doublets | scDblFinder per sample, dbr.per1k 0.008; per-cell removal only in GSE243292, GSE138852, GSE284141 (34,331 nuclei); doublet clusters 19, 32 removed at annotation |
| Genes | Detected in at least 20 nuclei (39,105 to 34,221) |

Totals: 466,661 loaded; 415,649 after QC; 396,375 annotated (84.9 %). Per sample: tables/03_04/cells_per_sample_filtering_steps.csv.

## 4. Normalisation, features, scaling
Shifted log at median depth (layers lognorm); 3,000 seurat_v3 HVGs on counts per sample (samples below 300 nuclei pooled per study), restricted to the 9,614 shared genes, technical and sex-chromosome genes excluded from HVGs only; scale clip 10; no regression; cell cycle scored only.

## 5. Dimensionality reduction and clustering
50 PCs, 30 used; kNN k=15 on X_pca_harmony; Leiden igraph r 0.2-2.0; r1.0 (38 clusters) annotated; UMAP min_dist 0.5, display only.

## 6. Integration
| Item | Decision | Why |
|---|---|---|
| Needed? | Yes: same-study kNN fraction 0.62-0.95 vs 0.03-0.36 expected; study explains 34 % of PC2 | Strong study batch effect |
| Batch key | sample | Finest technical unit; condition is not the key |
| Methods | scVI (GPU) and Harmony, scored with scib-metrics (batch = study and = sample) | Skill stage 5 |
| Chosen | Harmony: total 0.659 / 0.683 vs scVI 0.634 / 0.629 and PCA 0.609 / 0.628 | Best under both batch definitions |
| Over-correction check | Canonical markers still separate lineages; T cells, ependymal and vascular populations preserved | Marker dot plots |

## 7. Annotation
CellTypist Adult_Human_MTG and Adult_Human_PrefrontalCortex (per study, own genes, cluster majority) plus canonical markers [PRIOR-KNOWLEDGE] plus per-cluster QC; author labels not used. Map with evidence: tables/06_annotation/cluster_annotation_map.csv. 4 lineages, 12 coarse, 23 fine labels with Cell Ontology IDs. Removed: clusters 4 and 12 (low quality / ambient), 19 and 32 (doublets). Two neuronal clusters left as Neuron unresolved subtype.

## 8. Differential expression
Not performed (user asked to stop after annotation). Recommended: donor-level pseudobulk (edgeR QL or DESeq2) per cell type, study as covariate, genes measured in every included study only.

## 9. Deviations from defaults
One-sided MAD rules (counts/genes low only; top-20 high only); mito floor 5 %; per-cell doublet removal only for studies not already doublet-filtered; HVG batches pooled below 300 nuclei; umap-learn pinned below 0.6; GSE327289 mito from author metadata.
