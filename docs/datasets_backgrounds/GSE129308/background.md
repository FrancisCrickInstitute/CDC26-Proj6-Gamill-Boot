# GSE129308 — Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer's disease

## Publication
- **DOI:** [10.1016/j.neuron.2022.06.021](https://doi.org/10.1016/j.neuron.2022.06.021) — Otero-Garcia M et al., *Neuron* (2022). "Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer's disease." (DOI from GEO `Series_web_link`; GEO also cites the bioRxiv preprint [10.1101/2020.05.11.088591](https://doi.org/10.1101/2020.05.11.088591).)
- Related: GEO lists PMID 41620473 (Dharshini SAP et al., *Nat Commun* 2026, [10.1038/s41467-026-68920-4](https://doi.org/10.1038/s41467-026-68920-4), same lab; primary data paper for GSE263468). That is **not** the primary paper for this dataset.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE129308

## Study overview
- **Organism / tissue:** Human, post-mortem fresh-frozen prefrontal cortex (BA9).
- **Technology:** single-**soma** RNA-seq (dissociation without detergent/enzymes; FACS for AT8 = pathological tau/NFT and MAP2 = neuronal), 10x Chromium 3' v2 or v3, NovaSeq 6000, Cell Ranger. One AD donor (6b) also has standard single-nucleus libraries (NeuN+ and All Nuclei).
- **Design:** 8 Braak VI AD donors (MAP2+ NFT-free and AT8+ NFT-bearing somas per donor) + 8 healthy controls (MAP2+ only). 27 GEO samples (16 AD MAP2/AT8 libraries, 3 libraries from donor 6b, 8 control MAP2).
- Profiles neurons with and without neurofibrillary tangles to quantify NFT susceptibility of 20 neocortical subtypes; NFT-bearing neurons up-regulate synaptic-transmission/vesicle-cycling genes. Neuron-only by design.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE129308_RAW.tar` | 337 MB | tar of 27 × 10x `filtered_feature_bc_matrix.h5` | Per-library Cell Ranger filtered counts |
| `GSE129308_Sequencing_metrics.csv.gz` | 1.6 KB | CSV | Cell Ranger metrics for the 16 AD MAP2/AT8 libraries (Suppl. Table 3) |
| `filelist.txt` | 2 KB | text | GEO file list |

## Dimensions
- **Cells:** 140,085 barcodes across 27 filtered matrices (verified). Split: 16 AD MAP2/AT8 libraries = 63,296 (38,523 MAP2 + 24,773 AT8); donor 6b: 6b-MAP2 6,069, 6b-NeuN 7,125, 6b-All 3,555; 8 controls = 60,040. These are pre-QC Cell Ranger "filtered" barcodes; GEO reports 24,660 NFT + 38,465 NFT-free + 63,110 control somas after QC.
- **Genes/features:** 33,694 (Cell Ranger GRCh38 1.2.0 reference; symbols + Ensembl IDs).

## Expression data
- **Raw counts:** yes — integer UMI counts (int32) in every h5.
- **Normalised data:** no.
- Other: none (no processed object).

## Metadata
- **Cell-level metadata:** no (no per-barcode table, no cell-type labels, no NFT/cluster assignments beyond the library sort gate).
- **Cell-type annotations:** no. The library itself encodes the sort gate (MAP2 = NFT-free neurons, AT8 = NFT-bearing, NeuN/All = nuclei).
- **Sample-level metadata (GEO characteristics):** number of cells sequenced, age, sex, PMI, RIN, brain weight, region, disease (AD / healthy control), AD stage (NIH-AA ABC score + Braak), other pathology, biomaterial provider (controls).
- **Link cells → donors/clinical data:** via per-library file → GSM title (e.g. `3-AT8` = donor 3) → GSM characteristics. AT8 and MAP2 libraries of the same donor share the donor number.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: clean per-library filtered 10x h5 files with integer counts; clear donor clinical data; unique NFT-bearing vs NFT-free contrast; prefrontal cortex.
- Caveats: neurons only (sorted somas, not a whole-tissue atlas); whole-soma vs nuclear RNA differs from typical snRNA-seq; AD and control libraries were generated at different times (2019 vs 2022 GSMs; v2/v3 chemistry mix possible); controls lack AT8 fraction; no annotations, so QC and clustering must be redone.
- **How to load:**
```r
library(Seurat)
fs <- list.files("extract/GSE129308", pattern = "h5$", full.names = TRUE)
objs <- lapply(fs, function(f) CreateSeuratObject(Read10X_h5(f),
                 project = sub("_filtered.*", "", basename(f))))
obj <- merge(objs[[1]], objs[-1])
```
