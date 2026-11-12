# GSE199762 — Protracted neuronal recruitment in the temporal lobe of young children

## Publication
- **DOI:** [10.1038/s41586-023-06981-x](https://doi.org/10.1038/s41586-023-06981-x) — Nascimento MA et al., *Nature* (2024). "Protracted neuronal recruitment in the temporal lobes of young children." (PMID 38122823)
- Related: 3 adult EC samples re-processed from GSE186538 (Franjic et al. 2022, Neuron).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199762

## Study overview
- **Organism / tissue:** Human post-mortem developing/young temporal lobe: **entorhinal cortex (EC)**, EC migratory stream, and fetal ganglionic eminences (CGE/MGE/LGE).
- **Developmental, NOT AD:** donors from 23 gestational weeks to 27 years (plus re-used adult EC donors aged 50–79 from GSE186538, all neurotypical). No AD or disease samples.
- **Technology:** snRNA-seq, 10x Chromium Next GEM 3' v3.1; NovaSeq 6000; Cell Ranger; SoupX ambient-RNA correction; freemuxlet (multiplexed run) / DoubletFinder; nuclear-fraction >0.5 filter; reference = optimised GRCh38 (Pool et al. 2023).
- **Design:** 9 donors / 18 GEO samples. Singleplex: H69 (23 GW; CGE, MGE, LGE, embryonic EC), H71 (14 d; EC stream + EC), H31 (13 y EC), H37 (27 y EC). Multiplexed run: 5 donors pooled and split into two replicates g1/g2 (H48 2 y, H39 3 y, H46 33 d, H29 54 d, H33 54 d).
- Shows that young neurons (CGE-derived LAMP5+RELN+ interneurons) continue migrating into the postnatal EC for ~1–3 years.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE199762_RAW.tar | 3.4 GB | tar of 18 x {barcodes.tsv.gz, genes.tsv.gz, counts.mtx.gz, metadata.csv.gz} | Per-sample SoupX-corrected matrices + cell metadata |
| GSE199762_samples_from_GSE186538.tar.gz | 744 MB | tar.gz of 3 x {barcodes.tsv, genes.tsv, counts.mtx, metadata.csv} | Adult EC donors hsb231/hsb237/hsb628 from GSE186538, re-processed with this study's pipeline |
| filelist.txt | 5 KB | text | GEO tar listing |

## Dimensions
- **Cells/nuclei (this study):** 99,370 (post-QC; barcodes = metadata rows per sample). By donor/region: H69 23GW germinal zone 20,677 + embryonic EC 11,050; H71 14d stream 7,618 + EC 7,814; H46 33d 12,544; H29 54d 11,034; H33 54d 3,420; H48 2y 8,363; H39 3y 4,033; H31 13y 6,948; H37 27y 5,869.
- **Re-used GSE186538 EC:** 25,547 (hsb231 12,543; hsb237 8,445; hsb628 4,559).
- **Genes/features:** 36,387 gene symbols (all files).

## Expression data
- **Raw counts:** **no (not strictly)** — matrices are `%%MatrixMarket ... real`; ~98% of sampled values non-integer (SoupX-adjusted counts; `nCount_RNA` also non-integer). Can be rounded for count-based methods. True raw reads are in dbGaP.
- **Normalised data:** no (ambient-corrected counts only).

## Metadata
- **Cell-level metadata:** yes — per-sample `metadata.csv` (row names = barcodes with `-1_<n>` suffix, matching barcodes.tsv): `nCount_RNA`, `nFeature_RNA`, `sample`, `age` (23GW…27y), `sex`, `percent.mt`, `nuclear_fraction`, `RNA_snn_res.{0.5,0.8,1,1.5}`, `region` (Germinal Zone / Migratory Stream / Embryonic EC / Postnatal EC), `age_group` (Fetal, Infant, Toddler, Teen, Adult), `stream_highlight`, `dec_highlight`, `all.exp_type`, `donor`, `sample_multiplexed` (multiplexed samples only).
- **Cell-type annotations:** yes, broad — `all.exp_type` 11 classes: Excitatory Neurons 29,965; Cortical Interneurons 16,817; Progenitor Cells 12,593; Astrocytes 10,394; OPCs 6,808; Oligodendrocytes 6,807; Vascular Cells 6,690; Non-cortical Interneurons 4,297; Microglia 2,361; Ependymal Cells 1,534; Dividing Cells 1,104.
- **Sample-level metadata (GEO characteristics):** tissue, donor, age, assay type (singleplex/multiplex).
- **Link cells → donors:** directly via `donor`/`age`/`sex` columns (demultiplexed donors in multiplexed runs). Note: re-used metadata lists hsb231 as male (79 y) whereas GSE186538 GEO lists HSB231 as female.
- Embeddings: none.

## Usability assessment
- **Usability score: 1/5** (for an AD-cortex collection)
- Strengths: well-annotated EC data with per-cell donor/age/sex; could serve as a developmental/young-adult EC reference.
- Caveats: developmental study, no AD; counts are SoupX-corrected non-integer values; adult EC portion duplicates GSE186538 donors.
- **How to load:**
```r
library(Seurat)
m <- ReadMtx("GSM8002949_H31_counts.mtx.gz", cells = "GSM8002949_H31_barcodes.tsv.gz",
             features = "GSM8002949_H31_genes.tsv.gz", feature.column = 1)
meta <- read.csv("GSM8002949_H31_metadata.csv.gz", row.names = 1)
so <- CreateSeuratObject(round(m), meta.data = meta)
```
