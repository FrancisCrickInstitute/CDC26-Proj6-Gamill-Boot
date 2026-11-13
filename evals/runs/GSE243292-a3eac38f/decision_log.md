# scRNA-seq analysis decision log: GSE243292 (filled from the skill template)

## 0. Project
| Field | Value |
|---|---|
| Project / dataset | GSE243292, human DLPFC snRNA-seq, amyloid/tau (AT) pathology spectrum |
| Date started | 2026-11-12 |
| Biological question(s) | Deferred (this run stops after annotation). Planned: cell-type-specific changes across A-T- / A+T- / A+T+, APOE/TREM2 |
| Design | 15 donors: A-T- 2, A+T- 5, A+T+ 8; 1 library per donor |
| Known confounders | APOE E4/E4 and TREM2 R47H only in amyloid+ groups; no sex/age/PMI/batch metadata; donor = library = capture; grey/white-matter dissection varies (Oli 9-61% of nuclei) |
| Species / genome / quantifier | Human, GRCh38, Cell Ranger 3.0.2 with intronic reads (per background.md) |
| Environment | BABS bioconductor_docker 3.23-R-4.6.0-v1.14.0 (Singularity); env/.venv (env/python_requirements.lock.txt); env/Rlib (env/R_packages.lock.tsv) |
| Random seed(s) | 0 everywhere; Leiden seeds 1-3 for stability only |

## 1. Loading
| Item | Value / decision | Why |
|---|---|---|
| Input | data/GSE243292/GSE243292_ADsnRNAseq_GEO.h5ad.gz (authors post-QC counts) | Only deposited object with counts |
| Raw or filtered | Filtered (authors: 200-4000 genes, <5% mito) | No raw matrices deposited |
| Gene IDs | Symbols as var_names (no duplicates), Ensembl in var["gene_ids"] | |
| Metadata | sampleID -> sample S01-S15; atscore -> condition; apoe; trem2; library from barcode suffix. final_celltype held out | User constraint |
| Cells per sample at load | tables/sample_sheet.csv (2,570-12,654) | |

## 2. Empty droplets and ambient RNA
| Item | Value / decision | Why |
|---|---|---|
| Cell calling | Not re-done (authors Cell Ranger calls) | No raw droplets |
| Ambient assessed / corrected | Not possible | No raw droplets; limitation stated |

## 3. Cell and gene QC
| Metric | Threshold | Removed |
|---|---|---|
| log1p counts / genes / top-20 % | 5 MADs per sample, both sides | flagged on any of these: removed (with doublets: 122,606 -> 108,037) |
| Mito % | >3 MADs above sample median AND >1%: FLAG ONLY | 11,515 flagged, kept (flag tracks neurons) |
| Genes | detected in >=20 nuclei | 26,423 -> 24,271 |
| Doublets | scDblFinder 1.26.9 per capture, dbr.per1k 0.008, clusters=TRUE | 12,635 removed; Scrublet 2nd opinion (90% overlap) |
| Artefact clusters | pass1 cluster 8 (92 nuclei, re-run); pass2 cluster 13 (53 nuclei, no re-run) | mixed lineages, high doublet scores, few donors |
Per-sample flow: tables/06_nuclei_flow_per_sample.csv. Final: 107,892 nuclei.

## 4. Normalisation, features, scaling
| Item | Value |
|---|---|
| Normalisation | shifted log, target_sum = median (1,129) -> layers["lognorm"]; counts in layers["counts"] |
| HVG | seurat_v3 on counts, batch_key=sample, 2000; MT-/RP[SL]/HB/MALAT1 excluded from HVG set only |
| Regression | none; cell cycle scored as diagnostic only |
| Scaling | z-score HVGs, max_value 10 |

## 5. Dimensionality reduction and clustering
| Item | Value / decision | Why |
|---|---|---|
| PCA | 50 computed, 30 used | skill default; PC1 = neuron/glia (depth-correlated r 0.71) |
| Graph | X_pca_harmony, k=15 | |
| UMAP | min_dist 0.5, display only | |
| Leiden | igraph, res 0.2/0.5/1.0/2.0; chosen 1.0 (24 clusters) | resolves canonical subclasses; seed-stable (88-96% label agreement) |

## 6. Integration
| Item | Value / decision | Why |
|---|---|---|
| Needed? | Yes: unintegrated cluster 92% one donor; kNN donor diversity 4.2/15 | |
| Batch variable | sample (= donor = library) | condition never used as batch |
| Method | harmonypy 2.1.0 on 50 PCs, defaults (theta 2), max_iter 20 | simple design |
| Evaluation | scib-metrics 0.6.2 (40k subsample): batch 0.442 -> 0.561, bio 0.534 -> 0.531, total 0.497 -> 0.543 | |
| Over-correction | all clusters contain all AT groups; label neighbourhood diversity unchanged | |

## 7. Annotation
| Item | Value |
|---|---|
| Automated | CellTypist 1.7.1, Adult_Human_PrefrontalCortex + Adult_Human_MTG, per nucleus, summarised per cluster |
| Markers | canonical cortex markers [prior knowledge], listed in scripts/05a_annotation_evidence.py |
| Labels | cell_class / cell_type (8) / cell_subtype (23); map: tables/06_cluster_to_label_map_final.csv |
| Unknown / removed | none unknown; 2 artefact clusters removed |
| Ontology | CL terms in obs["cell_ontology"] |

## 8. Differential expression
Not performed (out of scope for this run).

## 9. Deviations from the standard workflow
- Mito MAD flag not applied as a filter (rationale: cell-type bias; all nuclei already <5% mito).
- No cell calling / ambient correction (inputs unavailable).
- scib-metrics on a 40k subsample.
- Second artefact cluster removed without a full re-run (0.05% of nuclei).
