# Stage 1: Data loading

**Purpose:** get raw counts from whatever the quantifier produced into one well-labelled
object per sample, with stable gene identifiers and sample-level metadata attached, without
losing information you will need later (raw droplets, intron status, modality).

**Default:** read each sample separately from the quantifier's native output, attach
sample metadata from a separate sample sheet, keep Ensembl IDs as the stable gene key, and
concatenate only after per-sample cell calling and QC.

## Contents

1. Know what the upstream tool produced
2. Platform-specific notes
3. Containers: AnnData, SingleCellExperiment, Seurat v5
4. Multiple samples and metadata
5. Format conversion
6. Code
7. Pitfalls and checks
8. Citations

## 1. Know what the upstream tool produced

Before loading, establish and record in the decision log:

- Quantifier and version (Cell Ranger, STARsolo, kallisto|bustools, alevin-fry/simpleaf,
  zUMIs, split-pipe, BD pipeline).
- Reference genome, annotation version, and whether intronic reads were counted. Cell
  Ranger 7 and later count introns by default (`--include-introns true`), which raises
  sensitivity; STARsolo `Gene` is exonic only and `GeneFull` includes introns. Mixing
  intron-included and exon-only matrices across samples creates a batch effect that
  looks like biology.
- Whether you have the raw (all barcodes) matrix as well as the filtered one. The raw
  matrix is needed for EmptyDrops, SoupX and CellBender.
- Whether the matrix contains more than one feature type (antibody capture, CRISPR
  guides, multiplexing tags, peaks). These must be split off, not loaded as genes.
- For velocity work: which layers are spliced/unspliced. kb-python's `nac` workflow now
  names them nascent/mature/ambiguous; alevin-fry's USA mode writes S/U/A columns.

## 2. Platform-specific notes

| Platform | Output and loading notes |
|---|---|
| 10x Cell Ranger | `raw_feature_bc_matrix` and `filtered_feature_bc_matrix` as MEX (`matrix.mtx.gz`, `features.tsv.gz` with Ensembl ID, symbol, feature type; `barcodes.tsv.gz`) and `.h5`. Cell Ranger's cell calling is an EmptyDrops variant and is usually adequate. |
| STARsolo | `Solo.out/{Gene,GeneFull,Velocyto}/{raw,filtered}`. Use `GeneFull` for nuclei or to mimic Cell Ranger >= 7. Flags to mimic Cell Ranger: `--soloUMIfiltering MultiGeneUMI_CR --soloUMIdedup 1MM_CR --soloCellFilter EmptyDrops_CR`. |
| kallisto|bustools | `kb count` (nac workflow) gives nascent/mature/ambiguous. Build spliced = mature + ambiguous, unspliced = nascent if needed. |
| alevin-fry / simpleaf | Use the splici reference. Load with `pyroe.load_fry(output_format="scRNA")` (X = S + A) or `"snRNA"` (X = U + S + A); R `fishpond::loadFry`. |
| Smart-seq2 (full length, no UMIs) | Read counts are length biased. For between-cell comparison use raw counts with size-factor normalisation (length cancels per gene), or `tximport(countsFromAbundance = "lengthScaledTPM")`. SCTransform, scran pooling and Pearson residuals assume UMI-like counts. Seurat has no gene-length normalisation. |
| Smart-seq3 | Has UMI-bearing 5' reads plus internal reads; decide which you quantify and say so. |
| Parse Evercode (split-pipe) | `DGE_filtered/` and `DGE_unfiltered/` with `count_matrix.mtx`, `all_genes.csv`, `cell_metadata.csv`. Matrix is cells x genes (no transpose for scanpy). Parse recommends the unfiltered matrix for custom analysis. |
| BD Rhapsody | Use RSEC (not DBEC) counts from the MEX zip; the pipeline also emits a Seurat `.rds` and `.h5ad`. |
| 10x Flex (probe based) | Counts are probe-ligation events; only probe-set genes (~18k) exist, so gene filters and marker lists must be probe-set aware. Non-junction probes carry genomic DNA background. Multiplet rate ~0.8% per 1000 cells. |
| Multiome / CITE-seq | One `.h5` with several `feature_types`. `sc.read_10x_h5(gex_only=True)`, Seurat `Read10X_h5()` returns a named list, `SingleCellExperiment::splitAltExps()`. For multiome cell calling, Cell Ranger ARC can miss many nuclei (EmptyDropsMultiome, Megas et al. 2024). |
| snRNA-seq | Expect near-zero mitochondrial fraction; use an intron-inclusive quantification. |

## 3. Containers

- **AnnData** (cells x genes). `sc.read_10x_h5`, `sc.read_10x_mtx`, then
  `adata.var_names_make_unique()`. Store raw counts in `layers["counts"]` before any
  processing. `var` should hold `gene_ids` (Ensembl) and `feature_types`.
- **SingleCellExperiment** (genes x cells). `DropletUtils::read10xCounts(samples,
  sample.names = , col.names = TRUE)` concatenates samples, adds `colData$Sample`, keeps
  Ensembl IDs as row names and symbols in `rowData$Symbol`; errors if gene sets differ.
- **Seurat v5** (genes x cells; `Assay5` with layers). `Read10X(gene.column = 2)` returns
  symbols; `CreateSeuratObject(min.cells = , min.features = )`; `merge()` with
  `add.cell.ids` keeps per-sample layers (`counts.sample1`, ...); `JoinLayers()` recombines
  them (needed before most non-integration operations and before export).
  `LayerData(obj, layer = "counts")` replaces the old `GetAssayData(slot = )`. BPCells
  gives on-disk layers for large data.

## 4. Multiple samples and metadata

- Keep a sample sheet (one row per biological sample: donor, condition, batch, chemistry,
  lane, processing date, sex, age) separate from cell-level metadata. Join it onto
  `obs` / `colData` by the sample key. Cell-level metadata holds only per-cell quantities
  (QC metrics, doublet scores, labels).
- Use Ensembl IDs as the stable gene key and keep symbols as a column; symbols are
  duplicated and change between annotation versions.
- Concatenate after per-sample cell calling, ambient assessment and doublet detection,
  since all of those are per capture. `ad.concat(adatas, label="sample", keys=[...],
  join="inner", index_unique="-", merge="same")`. `join="outer"` fills missing genes with
  zeros and can hide the fact that samples were quantified against different references.
  Barcodes collide across lanes, so always add the sample suffix.
- For very large sets use `anndata.experimental.concat_on_disk` or BPCells.

## 5. Format conversion

- **anndataR** (native HDF5; `read_h5ad(as = "Seurat" | "SingleCellExperiment")`,
  `write_h5ad()`) is the current recommendation for R. **zellkonverter** (SCE to h5ad via
  basilisk) is robust. **SeuratDisk** is effectively unmaintained for Seurat v5 and breaks
  often. `scCustomize::as.anndata()` handles v5 layers. `MuDataSeurat` for multimodal.
- Orientation differs (AnnData cells x genes; SCE and Seurat genes x cells).
- After every conversion verify: the counts layer is integer and identical, cell and gene
  IDs match, metadata columns survived with the right types, embeddings came across.

## 6. Code

### Python

```python
import scanpy as sc, anndata as ad, pandas as pd

samples = pd.read_csv("sample_sheet.csv")          # one row per sample
adatas = {}
for _, row in samples.iterrows():
    a = sc.read_10x_h5(f"{row.path}/filtered_feature_bc_matrix.h5", gex_only=True)
    a.var_names_make_unique()
    a.var["ensembl_id"] = a.var["gene_ids"]
    for col in samples.columns:                     # attach sample metadata
        a.obs[col] = row[col]
    a.layers["counts"] = a.X.copy()
    adatas[row["sample"]] = a
# ... per-sample QC and doublet calling happen here, then:
adata = ad.concat(adatas, label="sample", index_unique="-", join="inner", merge="same")
adata.obs_names_make_unique()
```

### R (Seurat v5)

```r
samples <- read.csv("sample_sheet.csv")
objs <- lapply(seq_len(nrow(samples)), function(i) {
  m <- Read10X_h5(file.path(samples$path[i], "filtered_feature_bc_matrix.h5"))
  if (is.list(m)) m <- m[["Gene Expression"]]
  o <- CreateSeuratObject(m, project = samples$sample[i], min.cells = 0, min.features = 0)
  for (col in colnames(samples)) o[[col]] <- samples[[col]][i]
  o
})
obj <- merge(objs[[1]], y = objs[-1], add.cell.ids = samples$sample)   # per-sample layers
```

### R (Bioconductor)

```r
sce <- DropletUtils::read10xCounts(setNames(samples$path, samples$sample), col.names = TRUE)
colData(sce) <- cbind(colData(sce), samples[match(sce$Sample, samples$sample), ])
rownames(sce) <- rowData(sce)$ID         # Ensembl; symbols stay in rowData(sce)$Symbol
sce$sample <- sce$Sample                 # the skill's scripts expect a lower-case `sample` column
```

## 7. Pitfalls and checks

- Loading antibody tags or multiplexing oligos as genes.
- `join="outer"` hiding reference mismatches; mixing intron-included and exon-only samples.
- Calling cells or doublets on a concatenated matrix (the ambient profile and the doublet
  rate are per capture).
- Losing the raw matrix, which you need for ambient correction.
- Before moving on: per-sample cell counts recorded; counts are integers; gene IDs are
  Ensembl with a symbol column; sample sheet joined; the object has one sample column and
  one batch column named consistently.

## 8. Citations

- 10x Genomics Cell Ranger algorithm overview:
  https://www.10xgenomics.com/support/software/cell-ranger/latest/algorithms-overview/cr-gex-algorithm
- Kaminow B, Yunusov D, Dobin A. 2021. STARsolo. bioRxiv.
  https://github.com/alexdobin/STAR/blob/master/docs/STARsolo.md
- Melsted P et al. 2021. kallisto|bustools. Nat Biotechnol 39:813.
- He D et al. 2022. Alevin-fry. Nat Methods 19:316. https://pyroe.readthedocs.io/
- Brüning RS et al. 2022. Comparative analysis of common alignment tools for single-cell
  RNA sequencing. GigaScience.
- Hagemann-Jensen M et al. 2020. Smart-seq3. Nat Biotechnol 38:708.
- Megas S, Lorenzi V, Marioni JC. 2024. EmptyDropsMultiome. Genome Biol.
- anndata concat: https://anndata.scverse.org/en/latest/generated/anndata.concat.html
- Seurat v5 essential commands: https://satijalab.org/seurat/articles/seurat5_essential_commands
- anndataR: https://anndatar.scverse.org/ ; zellkonverter:
  https://bioconductor.org/packages/zellkonverter
- sc-best-practices raw data processing chapter:
  https://www.sc-best-practices.org/introduction/raw_data_processing.html
