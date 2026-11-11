# Public AD cortex scRNA/snRNA-seq datasets — overview and ranking

This folder holds the GEO supplementary files for 30 series downloaded with
[data/data_download.sh](data/data_download.sh) into `data/<GSE>/`. Each dataset folder has a
`background.md` with full details (publication, files, dimensions, counts, metadata, loading code).
Cell and gene numbers below come from inspecting the files, not from the papers.

**Main finding:** only about a dozen of the 30 series are human post-mortem AD cortex at single-cell
resolution. Of those, only **4 are whole-tissue AD cortex objects with raw counts and per-cell donor/diagnosis
metadata** (Tier 1). Three more AD-relevant sets have per-cell metadata but a serious limitation (Tier 2). Most of the rest are raw per-sample count matrices that need QC and annotation from scratch,
or are off-target (Parkinson's, FTLD, epilepsy, development, organoids, iPSC, bulk, spatial).

## Ranking

Ranked by usability for AD cortex single-cell analysis, weighting how much **cell-level metadata**
ships with the data. Score rubric (1–5) is in each `background.md`.

Key: **Raw** = integer counts available · **Norm** = normalised matrix available ·
**Cell meta** = per-cell table (donor/diagnosis etc.) · **Cell types** = cell-type labels provided.

### Tier 1 — load-and-go, rich cell-level metadata (best candidates)

| Rank | GSE | Region / design | Cells × genes | Raw | Norm | Cell meta | Cell types | Format | Score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [GSE263468](data/GSE263468/background.md) | PFC BA9, precuneus BA7, visual BA17; 46 donors, Braak 0–VI (AD/PART/Control) | 424,528 × 61,541 | Y | Y | **Y — very rich**: donor, region, Braak, amyloid, APOE, age, sex, race, PMI, RIN, sort, assay | Y — 7 major / 51 subtypes | h5ad (28.7 GB) | 5 |
| 2 | [GSE243292](data/GSE243292/background.md) | DLPFC; 15 donors (2 normal, 5 path. aging, 8 AD) | 122,606 × 26,423 (+ microglia & astrocyte subsets) | Y | N | **Y**: donor, A/T score, APOE, TREM2 | Y — 7 major; microglia (7) & astrocyte subtypes | 3 × h5ad.gz | 5 |
| 3 | [GSE303823](data/GSE303823/background.md) | PFC; 4 AD, 4 ctrl (+12 DLB/PDD) | 87,470 × 33,538 | Y | Y (SCT) | **Y**: sample, diagnosis, sex, QC, clusters | Y — 8 major | Seurat v4 rds (14.6 GB) | 4 |
| 4 | [GSE284141](data/GSE284141/background.md) | Frontal cortex; 8 Down syndrome-AD, 4 early-onset AD, 4 ctrl | 89,649 × 33,738 | Y | Y (SCT) | **Y**: donor, diagnosis, sex, age, PMD, batch | **N** — 38 unlabelled clusters | Seurat v4 rds.gz* + mtx | 4 |

### Tier 2 — usable, with per-cell metadata but an important limitation

| Rank | GSE | Region / design | Cells × genes | Raw | Norm | Cell meta | Cell types | Format | Score | Main limitation |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | [GSE327289](data/GSE327289/background.md) | Inferior temporal gyrus; 16 AD, 7 ctrl (+CBD/PiD/PSP), 71 donors | 37,265 × 17,191 | Y | Y | **Y — very rich**: diagnosis, age, sex, APOE, Braak, Thal, CERAD, ADNC, tau SIMOA | Y — 7 major / 12 fine | Seurat v5 rds + mtx | 3 | Vascular and immune nuclei only (sorted) |
| 6 | [GSE138852](data/GSE138852/background.md) | Entorhinal cortex; AD vs ctrl (Grubman 2019) | 13,214 × 10,850 | Y | N | Y: AD/ctrl, cell type, subcluster | Y — 6 major / 43 subclusters | dense CSV + covariates CSV | 3 | Small, gene-filtered, 2 donors pooled per library |
| 7 | [GSE287652](data/GSE287652/background.md) | Entorhinal cortex; 10 asymptomatic donors, early pathology vs none | 27,706 × 36,601 | Y | Y | Minimal: sample, QC, clusters | Implicit only (via 6 subset objects) | 7 Seurat rds.gz* | 3 | Preclinical only; no age/sex; labels not explicit |

### Tier 3 — on-target AD cortex, but raw per-sample counts only (needs QC + annotation)

| Rank | GSE | Region / design | Cells × genes | Raw | Cell meta | Sample metadata on GEO | Format | Score | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 8 | [GSE157827](data/GSE157827/background.md) | PFC; 12 AD, 9 ctrl (Lau 2020) | 179,392 × 33,538 (filtered) | Y | N | diagnosis only (rest in paper supp.) | 21 × 10x mtx | 3 | Clean filtered matrices, good size |
| 9 | [GSE268599](data/GSE268599/background.md) | EC, ITG, DLPFC, V2, V1; 32 donors, 146 libraries | 1,230,371 × 36,601 (filtered, pre-QC) | Y | N | donor, region, age, sex (**no diagnosis/Braak on GEO**) | 146 × 10x mtx | 3 | Astrocyte-enriched sort (neurons and oligodendrocytes removed) |
| 10 | [GSE188545](data/GSE188545/background.md) | Middle temporal gyrus; 6 AD, 6 ctrl | 81,975 × 33,538 | Y | N | diagnosis (in title) only | 12 × 10x mtx | 3 | One low-quality AD sample |
| 11 | [GSE129308](data/GSE129308/background.md) | PFC BA9; 8 AD (Braak VI), 8 ctrl | 140,085 × 33,694 (pre-QC) | Y | N | age, sex, PMI, RIN, Braak, ABC | 27 × 10x h5 | 3 | Neuron-only sorted somas (tangle-bearing vs tangle-free) |
| 12 | [GSE272082](data/GSE272082/background.md) | PFC, EC, hippocampus; 4 early-onset AD, 5 ctrl | 96,498 × 36,601 (+ATAC) | Y | N | region, diagnosis, sex, age, PMI | 21 × 10x multiome h5 + fragments | 3 | Early-onset AD; small; 1/3 hippocampus |
| 13 | [GSE147528](data/GSE147528/background.md) | Entorhinal + superior frontal gyrus; Braak 0/2/6, 10 donors | ~110k estimated × 33,694 | Y | N | region, Braak, age, sex, donor | 20 × raw 10x h5 | 3 | **Unfiltered droplets** — needs cell calling |

### Tier 4 — weak fit for AD cortex single-cell work

| Rank | GSE | What it is | Cells | Cell meta / types | Score |
|---|---|---|---|---|---|
| 14 | [GSE295998](data/GSE295998/background.md) | Parkinson's **amygdala**, 23 donors (some with AD pathology) | 168,270 | **Y, very rich** (Braak, age, sex, 56 subtypes, UMAP) | 2 |
| 15 | [GSE186538](data/GSE186538/background.md) | Healthy human hippocampus/EC atlas (+ macaque, pig); no AD | 219,058 (human) | Y — 69 fine types; usable as a healthy reference | 2 |
| 16 | [GSE146639](data/GSE146639/background.md) | Sorted microglia from AD/ctrl cortex: bulk + Smart-seq2 + 10x | ~11.8k + ~4k | N | 2 |
| 17 | [GSE308007](data/GSE308007/background.md) | Entorhinal cortex, 31 neurotypical donors (APOE risk genotype contrast) | ~120k est. (unfiltered) | N; no donor metadata on GEO | 2 |
| 18 | [GSE293791](data/GSE293791/background.md) | Temporal cortex, 16 donors grouped by early tau | ~50–100k est. (unfiltered) | N; reduced 20.6k gene reference | 2 |
| 19 | [GSE175814](data/GSE175814/background.md) | 2 AD vs 2 ctrl, regions unclear | 28,769 | N | 2 |

### Tier 5 — not appropriate (wrong disease/tissue/assay)

| GSE | What it is | Score |
|---|---|---|
| [GSE288106](data/GSE288106/background.md) | FTLD-TDP frontal cortex (annotated Seurat; 5 control donors could serve as extra controls) | 1 |
| [GSE202210](data/GSE202210/background.md) | Parkinson's PFC, 6 PD vs 6 ctrl (controls usable), raw counts only | 1 |
| [GSE199762](data/GSE199762/background.md) | Developing / young temporal lobe; ambient-corrected non-integer counts | 1 |
| [GSE302285](data/GSE302285/background.md) | Paediatric epilepsy surgical neocortex, no controls | 1 |
| [GSE220442](data/GSE220442/background.md) | AD middle temporal gyrus but **Visium spatial**, not single-cell | 1 |
| [GSE278619](data/GSE278619/background.md) | MAPT R406W iPSC organoids | 1 |
| [GSE345792](data/GSE345792/background.md) | ABCA7-KO glial organoids (Parse) | 1 |
| [GSE233567](data/GSE233567/background.md) | Wild-type cerebral organoid, day 100, 1 sample | 1 |
| [GSE240153](data/GSE240153/background.md) | Wild-type cerebral organoid, day 21, 1 sample | 1 |
| [GSE299277](data/GSE299277/background.md) | **Bulk** RNA-seq of iPSC neurons (the paper's post-mortem snRNA-seq is not in this series) | 1 |
| [GSE244209](data/GSE244209/background.md) | **Bulk** TPM of iPSC microglia | 1 |

## Recommendations

- **Core AD cortex set:** GSE263468 and GSE243292. Both have raw counts, cell types and donor-level
  pathology on every cell. GSE263468 is the largest and best annotated, but about 80% of its nuclei are
  NeuN-sorted neurons. Use the `SORT == "All Nuclei"` fraction for cell-type proportions, and correct for
  its mixed chemistries (Drop-seq and 10x v2/v3).
- **Add with light work:** GSE303823 (use the AD and control donors only) and GSE284141. GSE284141 has
  no cell-type labels, so transfer labels from GSE263468 or GSE243292. Its AD donors are Down syndrome-AD
  and early-onset AD, not sporadic late-onset.
- **Specialised questions:** GSE327289 for vascular and immune cells (best clinical metadata of any
  set), GSE268599 for astrocytes across regions, and GSE138852/GSE287652 for entorhinal cortex.
- **To grow the cohort:** GSE157827 and GSE188545 (and GSE129308 for neurons) are on-target raw counts.
  Budget for QC, doublet removal and label transfer. Their donor covariates are mostly in the paper
  supplements, not on GEO.

## Practical caveats

- \*The `.rds.gz` files in **GSE284141, GSE288106 and GSE287652 are double-gzipped**, so plain
  `readRDS()` fails. Load them with `readRDS(gzcon(gzfile(f, "rb")))`.
- **GSE327289:** paired GSMs in `RAW.tar` hold byte-identical matrices, so summing them double-counts
  cells. Use the `.rds` object (37,265 unique cells).
- **GSE147528, GSE308007, GSE293791 and GSE146639 (10x)** provide only unfiltered droplet matrices, so
  their cell numbers above are estimates (barcodes with ≥500 UMI).
- **Cell counts for raw per-sample sets are before the authors' QC.** Expect 5–50% fewer cells after
  filtering.
- **No paper is linked on GEO** for GSE287652 (bioRxiv 10.1101/2024.12.31.630881), GSE295998, GSE302285
  or GSE345792.
- **Wrong primary paper on GEO:** for GSE129308, GEO's PubMed link points to the 2026 layer-4 resilience
  paper. The dataset's own paper is Otero-Garcia et al., *Neuron* 2022.
- **GSE188545 and GSE308007** are linked to preprints. **GSE327289** is linked to a Research Square
  preprint.
