# GSE263468 — Molecular Signatures of Resilience to Alzheimer's Disease in Neocortical Layer 4 Neurons

## Publication
- **DOI:** [10.1038/s41467-026-68920-4](https://doi.org/10.1038/s41467-026-68920-4) — Dharshini SAP et al., *Nature Communications* (2026). "Molecular signatures of resilience to Alzheimer's disease in neocortical layer 4 neurons." (PMID 41620473)
- Related: the same PMID is also linked on GEO to GSE129308 (same lab, Cobos group; NFT-bearing soma dataset).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE263468

## Study overview
- **Organism / tissue:** Human, post-mortem fresh-frozen neocortex: prefrontal (BA9), precuneus (BA7) and primary visual cortex (BA17).
- **Technology:** single-nucleus RNA-seq; mixture of three platforms (verified in `obs$Assay`): Drop-seq (modified, 132,305 nuclei), 10x Chromium 3' v2 (61,873) and v3 (230,350). Sequenced on NextSeq 500 and NovaSeq 6000. Quantified with kallisto|bustools (La Manno workflow, GRCh38 release 105) — per GEO.
- **Design:** 46 donors (verified: 46 `Donor` levels) across Braak 0–VI; GEO: 18 low (Braak 0–II), 10 intermediate (III–IV), 18 high (V–VI). Each sample FANS-sorted into "All Nuclei" and "NeuN+" fractions. 244 GEO samples (GSMs, no per-sample files); 243 sample IDs in the object.
- Compares early-affected (BA9, BA7) vs late-affected (BA17) neocortex to find resilient neuron types; identifies a resilient RORB/CUX2/EYA4 layer-4 excitatory population and KCNIP4 as a resilience factor. ~80% of nuclei are neurons because of NeuN enrichment.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE263468_processed_data.h5ad` | 28.7 GB | AnnData h5ad (CELLxGENE-style schema) | Full processed object: counts, normalised, spliced/unspliced layers, cell metadata, PCA/Harmony/UMAP |

## Dimensions
- **Cells/nuclei:** 424,528 (post-QC, `X` shape; obs index unique). GEO text says "~500,000"; the object contains 424,528.
- **Genes/features:** 61,541 (var index = gene symbols, with versioned Ensembl IDs where no symbol; `var['ENSEMBLE GENE']` holds Ensembl IDs).

## Expression data
- **Raw counts:** yes — `layers['counts']`, integer (100k sampled values all integer, max 375). Verified `counts == spliced + unspliced` on sampled cells.
- **Normalised data:** yes — `X` and `layers['normalized']` (identical, log1p-normalised; `uns['log1p']` present).
- Other: `layers['spliced']`, `layers['unspliced']` (integer; RNA-velocity ready). Each layer has ~0.87 billion non-zeros (~7 GB in RAM per layer).
- Caveat: `obs['total_counts']` is non-integer and does not match the counts layer sum (e.g. 4,184.7 vs 10,640) — treat as stale/derived; recompute QC from `counts`.

## Metadata
- **Cell-level metadata:** yes (38 columns, all stored as categoricals, incl. numeric ones). Key columns:
  | Column | Example values |
  |---|---|
  | `sample` / `Unique.identifier` | 243 sample IDs (C0017…) |
  | `Donor` | 46 donors |
  | `Brain.Region` | Frontal Cx (BA9) 288,030; Precuneous (BA7) 72,088; Primary Visual Cx (BA17) 64,410 |
  | `SORT` | All Nuclei 165,074; NeuN 259,454 |
  | `Assay` | DropSeq / 10X-Chr-V2 / 10X-Chr-V3 |
  | `Braak.stage` | 0, I … VI |
  | `Disease.Group` | low / int / high |
  | `NP.Diagonis` | AD 310,773; PART 81,714; Control 32,041 |
  | `Amyloid` | No, DP (C0), C1, C2, C3 |
  | `APOE_class` | E2/E4, E3/E3, E3/E4, E4/E4 |
  | `Age`, `Age_group`, `Sex`, `Race`, `PMI.hr.`, `PMI_group`, `RIN`, `RIN_group`, `Brain.weight` | donor clinical data |
  | QC | `total_counts`, `n_genes`, `pct_counts_mt`, `droplet_FDR`, `doublefinder` (all 0) |
  | CELLxGENE ontology | `tissue_/assay_/cell_type_/disease_/sex_/development_stage_ontology_term_id`, `suspension_type`=nucleus |
- **Cell-type annotations:** yes, two levels:
  - `Major_celltypes` (7): Excitatory 282,930; Inhibitory 79,294; Oligodendrocytes 36,589; Astrocytes 14,691; OPC 5,770; Microglia 5,071; Vascular 183.
  - `author_annotation` (51): 18 excitatory (Ex1–Ex18, e.g. `Ex5:[RORB-CUX2-EYA4-LAMA3]`), 19 inhibitory (In1–In19), 4 astrocyte, 4 microglia (homeostatic + 3 reactive), 2 oligodendrocyte, OPC, Endothelial, Pericytes, VLMC.
- **Sample-level metadata (GEO characteristics):** assay, subject, APOE, brain region, sort, NP diagnosis, Braak, disease group, amyloid, PMI.
- **Link cells → donors/clinical data:** direct, via `Donor`/`sample` and the clinical columns in `obs`.
- Embeddings: `X_pca`, `X_pca_harmony` (50 dims each), `X_umap`; colour palettes in `uns`.

## Usability assessment
- **Usability score: 5/5**
- Strengths: large human AD neocortex atlas, three regions, Braak 0–VI continuum, integer counts + normalised data, rich donor clinical metadata (APOE, amyloid, PMI, RIN) and fine neuronal subtypes, all in one object.
- Caveats: very large (28.7 GB on disk; full in-memory load needs roughly 30+ GB RAM — load backed or drop layers); NeuN-enriched sorting distorts cell-type proportions (use `SORT == 'All Nuclei'` for composition); mixed Drop-seq / 10x v2 / v3 chemistries (batch); `total_counts` column unreliable; few vascular/microglia cells.
- **How to load:**
```python
import anndata as ad
a = ad.read_h5ad("GSE263468_processed_data.h5ad", backed="r")   # metadata only in memory
sub = a[a.obs["SORT"] == "All Nuclei"].to_memory()                # or subset by region/cell type
counts = sub.layers["counts"]
```
