# Step 0–1: metadata curation and loading

## Sample sheet (one row per library / sample)

Required: `sample_id, path, format, species, assay`. Strongly recommended for AD cohorts:
`donor, condition, sex, age, pmi, region, chemistry, batch, study`. Optional per-row loader
hints: `counts_layer` (for h5ad: `X`, `raw`, or a layer name), `transpose` (csv/tsv given as
genes × cells), `gex_only` (drop non-gene features).

Keep three keys straight and name them in `config.yaml`:

| Key | Meaning | Example |
|---|---|---|
| `sample_key` | library-level unit of capture; doublets and QC are per sample | `sample_id` |
| `batch_key` | technical batch for HVG selection/integration | `batch`, `study`, `chemistry` |
| `condition_key` | biological contrast for DE | `condition` (AD/control) |

For cohort data the donor is usually the unit of replication for DE (`de.sample_col`). If one
donor has several libraries, pseudobulk at the donor level or include library as a covariate.

## Supported inputs (`scripts/01_load.py`)

| `format` | Reader | Notes |
|---|---|---|
| `10x_mtx` | `sc.read_10x_mtx(path, var_names="gene_symbols", make_unique=True)` | `filtered_feature_bc_matrix/`; keeps `gene_ids` |
| `10x_h5` | `sc.read_10x_h5(path, gex_only=True)` | multiome/CITE files: GEX only |
| `cellbender_h5` | `sc.read_10x_h5`, fallback `cellbender.remove_background.downstream.anndata_from_h5` | use the `*_filtered.h5` output |
| `h5ad` | `anndata.read_h5ad` | pick counts via `counts_layer`; cellxgene exports keep counts in `.raw.X` and Ensembl IDs as `var_names` with `feature_name` |
| `loom` | `sc.read_loom` | velocyto/loompy |
| `csv` / `tsv` | `sc.read_csv` | dense; set `transpose` if genes × cells |
| `rds` | `rds2py` (SingleCellExperiment → `to_anndata()`), then `py8rds.seurat2adata` (Seurat) | last resort: convert in R with `zellkonverter`/`anndataR` to h5ad |

Note that `load.join` governs genes **and** per-cell obs columns: with `inner`, an obs column
present in only some inputs (e.g. a previous study's labels) is dropped; use `outer` or carry it
in the sample sheet.

Checks performed: integer-valued counts (fails loudly if a normalised matrix is detected);
gene symbol uniqueness (`var_names_make_unique`); Ensembl IDs kept in `var["ensembl_id"]`;
barcodes prefixed with `sample_id`; metadata joined; `var["n_datasets"]` = in how many
datasets a gene was measured (important for `join: outer`).

## Ambient RNA (upstream, optional but recommended for snRNA-seq brain)

Run CellBender `remove-background` on the **raw** (unfiltered) matrix of each sample, in its
own environment, ideally on GPU:

```bash
cellbender remove-background --cuda --input raw_feature_bc_matrix.h5 \
  --output sample_cellbender.h5 --fpr 0.01 --epochs 150
```

Then set `format: cellbender_h5` with `path: sample_cellbender_filtered.h5`. Alternatives:
scAR (scvi-tools, Python), SoupX/decontX (R). If the raw matrix is unavailable, note it in
the report and watch for ambient signatures (neuronal transcripts in glia clusters, high
`MALAT1`/`hemoglobin` fractions) during annotation.

## Species and gene identifiers

- Human: mito prefix `MT-`, ribosomal `RP[SL]`, haemoglobin `HB[^P]`. Mouse: `mt-`, `Rp[sl]`,
  `Hb[^p]`. The scripts pick these from `species`.
- Multi-dataset collections: keep one symbol namespace. If symbols differ between annotations
  (GRCh38 2020-A vs 2024-A), map through Ensembl IDs when available
  (`var["ensembl_id"]`), otherwise accept the intersection and record lost genes.
- Mouse models (e.g. 5xFAD) in a human collection: load as their own `species: mouse`
  datasets; orthologue mapping (`mousipy`, as in the thesis) belongs to the future integration
  step.

## snRNA-seq specifics

- Count matrices should include intronic reads (Cell Ranger ≥ 7 default `include-introns`);
  note it in the sample sheet if unknown.
- Expect `pct_counts_mt` near zero and high `MALAT1`; both are normal for nuclei.
