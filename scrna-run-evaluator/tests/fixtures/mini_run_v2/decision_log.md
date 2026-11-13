# scRNA-seq analysis decision log: MINI2

## 0. Project
| Field | Value |
|---|---|
| Project / dataset | MINI2, synthetic snRNA-seq |
| Design | 3 donors: ctrl 1, case 2 |

## 1. QC
| Decision | Value | Why |
|---|---|---|
| Doublet detection | scDblFinder per capture, 200 doublets removed | standard practice |
| Mito threshold | MAD 3 per sample (`N_MADS = 3`) | sample-specific distributions |
| Nuclei after QC | 2,250 | |

## 2. Annotation
| Decision | Value | Why |
|---|---|---|
| Final nuclei | 2,200 | after removing artefact clusters |

## 9. Deviations from the skill
| Deviation | Why |
|---|---|
| None | |
| Artefact clusters removed at annotation without recomputing the embedding | 25 of 2,225 nuclei |
