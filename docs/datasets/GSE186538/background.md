# GSE186538 — Transcriptomic Taxonomy and Neurogenic Trajectories of Adult Human, Macaque and Pig Hippocampal and Entorhinal Cells

## Publication
- **DOI:** [10.1016/j.neuron.2021.10.036](https://doi.org/10.1016/j.neuron.2021.10.036) — Franjic D et al., *Neuron* (2022). "Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells" (PMID 34798047)
- Related: three of the human donors (HSB231/237/628 EC) were re-used by GSE199762 (Nascimento et al. 2024).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE186538

## Study overview
- **Organism / tissue:** Human (primary focus here), rhesus macaque and pig. Human: post-mortem hippocampal–entorhinal system — dentate gyrus (DG), CA1, CA2-4, subiculum (SUB) and **entorhinal cortex (EC)**. Macaque: DG only; pig: hippocampus.
- **Not AD:** all 6 human donors are neurotypical adults (ages 44–79; GEO lists no diagnosis field and the study is a normal-tissue atlas). **No AD samples exist** in this series.
- **Technology:** snRNA-seq, 10x Chromium 3' v3; Illumina HiSeq 4000; Cell Ranger 3.0.2; Seurat v3 QC/integration.
- **Design (human):** 6 donors, 37 GEO samples. HSB231 (79y), HSB237 (51y M), HSB628 (50y F): all five subregions each. HSB179 (48y M), HSB181 (44y M), HSB282 (48y M): DG only (7–8 technical libraries each). Macaque: 3 donors / 4 DG samples; pig: 9 samples with different PMIs.
- Cross-species atlas of hippocampal-entorhinal cell types; found little evidence of adult neurogenesis in humans and described subregion-specific types (e.g. METTL7B+ neurons/astrocytes).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE186538_Human_counts.mtx.gz | 1.5 GB | MatrixMarket (genes x cells), integer | Human UMI counts, 33,939 x 219,058 |
| GSE186538_Human_genes.txt.gz | 121 KB | text, 1 col | Gene symbols (row names) |
| GSE186538_Human_cell_meta.txt.gz | 4.7 MB | TSV | Cell metadata, 219,058 rows (= matrix columns) |
| GSE186538_Rhesus_{counts.mtx,genes,cell_meta}.txt.gz | 172 MB total | as above | 33,960 genes x 36,107 nuclei |
| GSE186538_Pig_{counts.mtx,genes,cell_meta}.txt.gz | 215 MB total | as above | 29,886 genes x 36,851 nuclei |

## Dimensions
- **Cells/nuclei (human):** 219,058 post-QC nuclei (matrix header and metadata rows agree). By region: DG 139,187; EC 27,447; SUB 18,726; CA1 18,675; CA2-4 15,023. By donor: HSB282 45,336; HSB231 41,001; HSB179 40,322; HSB237 34,139; HSB181 30,545; HSB628 27,715. EC nuclei come from 3 donors only (HSB231 13,741; HSB237 8,855; HSB628 4,851).
- **Genes/features (human):** 33,939 gene symbols (no Ensembl IDs).

## Expression data
- **Raw counts:** yes — `%%MatrixMarket matrix coordinate integer`; sampled values integer (UMI counts).
- **Normalised data:** no.
- Other: no barcode file — cell names are in column 1 of `cell_meta` (format `HSB179_1_eDG_<barcode>`).

## Metadata
- **Cell-level metadata:** yes (human) — columns: `cell_name`, `nCount_RNA`, `nFeature_RNA`, `percent.mt`, `samplename` (donor, 6 levels), `region` (DG/CA1/CA24/SUB/EC), `cluster`. (Rhesus/pig also have `percent.ribo`, `PMI`, `species`.)
- **Cell-type annotations:** yes — `cluster`, 69 fine-grained human types named "Class Marker1 Marker2", e.g. `Oligo OPALIN LAMA2`, `DG GC PROX1 SGCZ`, `Astro AQP4 GFAP`, `Micro C1QB P2RY12`, `EC L2 CUX2 CALB1`, `InN PVALB MEPE`, `CA1 dorsal GRIK1 GRM3`, `T SKAP1 CD247`. Major class derivable from the prefix.
- **Sample-level metadata (GEO characteristics):** tissue/subregion, age, sex, organism. No diagnosis/Braak/APOE (healthy donors).
- **Link cells → donors/clinical data:** `samplename` + `region` columns; age/sex join from GSM table (note: GSE199762's metadata lists HSB231 as male while GSE186538 GEO says female).
- Embeddings: none provided.

## Usability assessment
- **Usability score: 2/5**
- Strengths: large, well-annotated (69 types) atlas with integer counts and per-cell donor/region; EC subset (27k nuclei) is a useful healthy-reference for AD-vulnerable cortex.
- Caveats: **no AD donors** — control/reference only; mostly hippocampus (DG-dominated), EC from only 3 donors; no UMAP; matrix lacks dimnames (must attach genes/cell_meta manually).
- **How to load:**
```r
library(Matrix)
m <- readMM("data/GSE186538/GSE186538_Human_counts.mtx.gz")
rownames(m) <- readLines(gzfile("data/GSE186538/GSE186538_Human_genes.txt.gz"))
meta <- read.delim("data/GSE186538/GSE186538_Human_cell_meta.txt.gz", row.names = 1)
colnames(m) <- rownames(meta)
so <- Seurat::CreateSeuratObject(m, meta.data = meta)
ec <- subset(so, subset = region == "EC")
```
