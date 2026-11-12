# GSE243292 — Single-nucleus RNA sequencing of dorsolateral prefrontal cortex from normal, pathological aging, and Alzheimer's disease human brains

## Publication
- **DOI:** [10.1007/s00401-020-02200-3](https://doi.org/10.1007/s00401-020-02200-3) — Nguyen AT et al., *Acta Neuropathologica* (2020). "APOE and TREM2 regulate amyloid-responsive microglia in Alzheimer's disease" (PMID 32840654)
- Related: PMID 37589745, [10.1007/s00401-023-02620-x](https://doi.org/10.1007/s00401-023-02620-x) — Correction to the above (2023). The astrocyte object (subpopulations, CarDEC denoising, pseudotime) appears to belong to a separate astrocyte analysis from the same group that is not linked on GEO.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243292

## Study overview
- **Organism / tissue:** Human post-mortem **dorsolateral prefrontal cortex** (middle frontal neocortex).
- **Technology:** single-nucleus RNA-seq, 10x Genomics (3', chemistry not stated on GEO); Cell Ranger 3.0.2 with intronic reads, GRCh38; Illumina HiSeq 2500.
- **Design:** 15 donors / 15 GSMs: 2 normal (A−T−), 5 pathological aging (A+T−), 8 AD (A+T+); varying APOE (E3/E3, E3/E4, E4/E4) and TREM2 (WT vs p.R47H).
- Summary: cell-type-specific transcriptomic changes across the amyloid/tau pathology spectrum and AD genetic risk (APOE, TREM2); identifies amyloid-responsive microglia (ARM) whose response depends on APOE/TREM2. Nuclei QC: 200–4000 genes, <5 % mito; clustering with DESC.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE243292_ADsnRNAseq_GEO.h5ad.gz` | 295 MB (1.1 GB unzipped) | AnnData | All nuclei: counts + obs metadata incl. major cell type |
| `GSE243292_Microglia_GEO.h5ad.gz` | 7.6 MB (30 MB) | AnnData | Microglia subset with microglia subpopulations |
| `GSE243292_Astrocyte_GEO.h5ad.gz` | 998 MB (2.1 GB) | AnnData (dense) | Astrocyte subset: counts + CarDEC-denoised layer, subpopulations, pseudotime |
| `GSE243292_processed_data_readme.txt` | 680 B | text | Describes the three h5ad files |

GSMs have no per-sample files. h5ad files use an older anndata layout (`obs/__categories`); no `obsm`/`uns`.

## Dimensions (verified)
- **Full object:** 122,606 nuclei × 26,423 genes (post-QC).
- **Microglia:** 3,982 nuclei × 26,423 genes.
- **Astrocytes:** 15,529 nuclei × 17,012 genes (includes 4,192 nuclei labelled as astrocyte–neuron/oligo doublets).
- **Gene IDs:** symbols as var index; Ensembl IDs in `var['Ensembl']`, also `var['genename']`.

## Expression data
- **Raw counts:** yes — `X` holds integer UMI counts (float32 storage; checked 200k random values) in all three objects (astrocyte `X` is dense).
- **Normalised data:** no log-normalised matrix provided.
- Other: astrocyte `layers['denoised counts']` = CarDEC-denoised expression (non-integer).

## Metadata
- **Cell-level metadata:** yes. obs columns:
  - `cellname` (barcode), `sampleID` (1–15), `atscore` (A−T− / A+T− / A+T+), `apoe` (E3/E3, E3/E4, E4/E4), `trem2` (WT / R47H), `final_celltype`.
  - Microglia: `microglia_subpopulations`; Astrocytes: `astrocyte_subpopulation`, `pseudotime` (0–1; NaN for doublets).
- **Cell-type annotations:** yes — 7 major types in full object: Oli 44,182; Ex 39,176; Ast 15,683; In 12,286; Opc 6,853; Mic 3,982; End 444. Microglia subpopulations (7): Motile, ARM, Oli_microglia, Ex_microglia, Dystrophic, Homeostatic, Ast_microglia. Astrocyte subpopulations (4): Protoplasmic, Fibrous, Astrocyte-Neuron Doublets, Astrocyte-Oligo Doublets.
- **Sample-level metadata (GEO characteristics):** tissue, amyloid/tau (AT) pathology score, APOE genotype, TREM2 genotype. **No age, sex, PMI or Braak** on GEO or in obs.
- **Link cells → donors/clinical data:** directly via `sampleID` in obs, which also carries AT score/APOE/TREM2 (sampleID matches GSM title "sample N"). Barcode suffix (e.g. `-I2`, `-A3`) = library ID (3 samples have no suffix).
- Per-sample nuclei: 2,570–12,654.
- Embeddings: none (no UMAP/PCA stored).

## Usability assessment
- **Usability score: 5/5**
- Strengths: human AD DLPFC; post-QC object with raw integer counts, major cell types, and donor/pathology/APOE/TREM2 per nucleus; microglia and astrocyte subtype objects; loads in one step.
- Caveats: modest cohort (15 donors, only 2 A−T− controls); HiSeq 2500 / early 10x chemistry (lower depth); no age/sex/Braak; genes pre-filtered (26,423); no embeddings or normalised layer; astrocyte object is dense (2.1 GB in memory) and contains labelled doublets.
- **How to load:**
```python
import gzip, shutil, anndata as ad
with gzip.open("GSE243292_ADsnRNAseq_GEO.h5ad.gz") as i, open("ADsnRNAseq.h5ad","wb") as o: shutil.copyfileobj(i,o)
a = ad.read_h5ad("ADsnRNAseq.h5ad")   # a.X = raw counts; a.obs[['sampleID','atscore','apoe','trem2','final_celltype']]
```
