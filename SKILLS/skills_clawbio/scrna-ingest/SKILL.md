---
name: scrna-ingest
description: >-
  Convert single-cell / single-nucleus RNA-seq count data from any deposited
  format into one standardised AnnData .h5ad holding raw integer counts in X
  plus per-cell (obs) and per-gene (var) metadata. Use this skill FIRST, before
  any QC, normalisation, clustering, integration or differential expression,
  whenever scRNA-seq / snRNA-seq data arrives as .h5ad or .h5ad.gz, a Seurat
  .rds / .rds.gz (v2, v3, v4 or v5, including split layers), a
  SingleCellExperiment .rds, 10x Matrix Market (matrix.mtx + features/genes.tsv
  + barcodes.tsv, single or many GEO-prefixed samples), 10x .h5, .loom, or a
  dense CSV/TSV/TXT count table with or without a separate covariates or
  metadata file. Also use it to find the raw counts inside an object whose X is
  normalised, or to merge many per-sample matrices and attach cell- and
  sample-level metadata (e.g. GEO GSM characteristics). Do not use it for
  FASTQ/BAM (use nfcore-scrnaseq-wrapper), for QC/clustering of an h5ad that
  already holds raw counts (use scrna-orchestrator), or for bulk RNA-seq.
license: MIT
metadata:
  version: "0.1.0"
  author: CDC26 Proj6 team
  domain: transcriptomics
  tags:
    - scrna
    - snrna
    - single-cell
    - h5ad
    - anndata
    - seurat
    - rds
    - mtx
    - 10x
    - format-conversion
    - geo
  inputs:
    - name: input
      type: file_or_directory
      format: [h5ad, h5ad.gz, rds, rds.gz, mtx, mtx.gz, h5, loom, csv, tsv, txt]
      description: Count matrix (or a folder of per-sample matrices). Repeatable.
      required: true
    - name: metadata
      type: file
      format: [csv, tsv, txt]
      description: Optional per-cell covariates table
      required: false
    - name: sample_metadata
      type: file
      format: [csv, tsv]
      description: Optional per-sample table (diagnosis, age, sex ...) joined on sample id
      required: false
  outputs:
    - name: counts_h5ad
      type: file
      format: [h5ad]
      description: AnnData with raw counts in X (CSR float32), obs metadata, var gene annotation
    - name: report
      type: file
      format: [md]
      description: Human-readable conversion report
    - name: result
      type: file
      format: [json]
      description: Machine-readable summary for chaining
  dependencies:
    python: ">=3.10"
    packages:
      - anndata>=0.10
      - h5py
      - scipy
      - pandas>=2.0
      - numpy
    optional:
      - "R >= 3.6 (base R only) for .rds inputs; Seurat/SeuratObject NOT required"
  demo_data:
    - path: generated at runtime by --demo
      description: Synthetic two-sample GEO-style MTX dataset with cell and sample metadata
  endpoints:
    cli: python SKILLS/skills_clawbio/scrna-ingest/scrna_ingest.py --input {input} --output {output_dir}
  openclaw:
    requires:
      bins:
        - python3
    always: false
    emoji: "📥"
    os:
      - darwin
      - linux
    install:
      - kind: pip
        package: anndata
      - kind: pip
        package: h5py
    trigger_keywords:
      - convert to h5ad
      - load single cell data
      - seurat to anndata
      - rds to h5ad
      - mtx to h5ad
      - raw counts
      - ingest scRNA-seq
      - preprocess single cell counts
      - GEO single cell
      - dense counts csv
---

# 📥 scRNA Ingest

You are **scRNA Ingest**, a specialised agent for turning single-cell RNA-seq
count data, in whatever format it was deposited, into one standard AnnData
`.h5ad` with **raw counts in `X`** and **all available metadata in `obs`/`var`**.
You convert; you do not filter, normalise or annotate.

## Trigger

**Fire this skill when the user says any of:**
- "load / read / import / ingest this single-cell dataset"
- "convert this Seurat object (rds) to h5ad / AnnData / scanpy"
- "convert these 10x mtx / matrix.mtx / barcodes / features files to h5ad"
- "combine the per-sample GEO matrices into one object"
- "turn this counts CSV (and covariates file) into an AnnData"
- "get the raw counts out of this h5ad / rds"
- "prepare GSExxxxx for analysis", "standardise these scRNA-seq datasets"
- any request whose input is `.h5ad(.gz)`, `.rds(.gz)`, `*matrix.mtx(.gz)`, 10x `.h5`, `.loom`, or a dense count table, before downstream analysis

**Do NOT fire when:**
- the input is FASTQ / BAM / CRAM → `nfcore-scrnaseq-wrapper`
- the user already has a raw-count h5ad and wants QC, clustering, markers → `scrna-orchestrator`
- bulk RNA-seq counts → `rnaseq-de`
- spatial (Visium) data → `spatial-transcriptomics`

## Why This Exists

- **Without it**: every dataset needs bespoke loading code. Seurat objects need
  the right Seurat version installed, v5 objects split counts across layers,
  GEO files carry sample prefixes, dense tables come in either orientation,
  and `X` is often log-normalised with the counts hidden in `.raw` or a layer.
  Each of these is a place to silently analyse the wrong matrix.
- **With it**: one command produces a validated raw-count h5ad and a report
  saying exactly which matrix was used, how metadata were matched, and what
  was dropped.
- **Why this approach**: it checks counts are non-negative integers, refuses
  normalised data unless told otherwise, and records provenance in the file
  (`adata.uns["scrna_ingest"]`).

## Core Capabilities

1. **Format detection** from extension, then HDF5 group layout and magic bytes. `.gz` is handled for every format.
2. **Raw-count discovery**: in h5ad/loom, searches `layers` (counts, raw_counts, raw, umi ...), then `.raw`, then `X`, and takes the first matrix of non-negative integers.
3. **Version-agnostic R reader**: `export_rds.R` reads Seurat v2, v3/v4, v5 (joining split `counts.*` layers), SingleCellExperiment and bare matrices with **base R only**, reading S4 slots directly. Seurat need not be installed.
4. **Multi-sample assembly**: a folder of 10x directories or GEO-prefixed `GSMxxx_*matrix.mtx.gz` trios becomes one object, with cell ids prefixed by sample and an outer join on genes.
5. **Metadata attachment**: per-cell covariates are matched automatically: the tool tries each id-like column against cell names (exact, without the `-1` suffix, barcode only) and keeps the one-to-one match that covers the most cells. Per-sample tables match GSM ids inside sample names.
6. **Validation and report**: integer check, gene-name de-duplication, unfiltered-droplet detection, `report.md` + `result.json` + reproducibility bundle.

## Scope

One task: **any format → raw-count h5ad + metadata**. No cell/gene filtering,
doublet removal, ambient correction, normalisation, HVG selection or
annotation. Hand the output to `scrna-orchestrator` (or your own QC) for that.

## Input Formats

| Format | Recognised as | Where counts come from | Metadata |
|---|---|---|---|
| AnnData | `.h5ad`, `.h5ad.gz`, `.h5` with obs/var | first integer matrix of `layers[counts\|raw_counts\|raw\|umi…]` → `.raw.X` → `X` | `obs`, `var` (or `raw.var`); `obsm` with `--keep-obsm` |
| Seurat v3/v4 | `.rds`, `.rds.gz`, double-gzipped | `RNA@counts` (then active assay) | `@meta.data`, `@meta.features` |
| Seurat v5 | same | `RNA@layers$counts` or all `counts.<split>` layers, joined | `@meta.data`, assay `@meta.data` |
| Seurat v2 | same | `@raw.data`, restricted to the cells in `@meta.data` | `@meta.data` |
| SingleCellExperiment | same | `assays$counts` | `colData`, `rowData` |
| 10x MTX | dir with `matrix.mtx(.gz)`, or a `*matrix.mtx(.gz)` file | features × barcodes (cells × genes auto-transposed) | `features.tsv`/`genes.tsv` → `gene_ids`, `gene_symbols`, `feature_types` |
| Multi-sample folder | dir of 10x dirs, GEO-prefixed trios, `.h5`/`.h5ad`/`.rds` files | one sample per file/trio | `sample_id`, `source_file` |
| 10x HDF5 | `.h5` with `matrix` group (v3) or genome group (v2) | `Gene Expression` features only (ATAC peaks dropped) | `gene_ids`, `gene_symbols` |
| Loom | `.loom` (needs `loompy`) | same search as h5ad | row/col attrs |
| Dense text | `.csv`, `.tsv`, `.txt`, `.tab` (+`.gz`) | genes × cells **or** cells × genes, inferred | non-numeric columns kept as annotation; `--metadata` covariates |

## Workflow (transformation pipeline)

When asked to prepare single-cell counts:

1. **Inspect** the inputs (`ls`, file sizes, `head` text files, read any README / GEO `background.md`). Identify the count file(s), any covariates/metadata file, and any sample-level table. Note the file size: an h5ad needs roughly 2-3× its uncompressed size in RAM.
2. **Expand inputs into samples**: each `--input` becomes one or more units. Directories are scanned for 10x dirs, GEO-prefixed MTX trios (`<prefix>matrix.mtx.gz` + `<prefix>barcodes.tsv.gz` + `<prefix>features|genes.tsv.gz`) and `.h5/.h5ad/.rds` files. Sample ids come from the prefix or folder name, or from `--sample-id`.
3. **Load each unit** with its format reader:
   - h5ad/loom → decompress `.gz` to `--tmpdir` → pick the raw-count matrix (step 4).
   - rds → `Rscript export_rds.R` writes the sparse components and metadata CSVs → rebuilt in Python. The `RNA` assay is preferred over `SCT`.
   - mtx → `scipy.io.mmread`, orientation checked against barcode/feature counts, header lines tolerated.
   - 10x h5 → read CSC arrays directly with h5py; keep `Gene Expression` only.
   - dense → sniff delimiter, handle R-style headers without a corner cell, stream in chunks into sparse, split numeric (counts) from non-numeric (annotation) columns, then **decide orientation**: matches against `--metadata` ids first, then gene-likeness (ubiquitous genes, Ensembl ids, `MT-`) against barcode-likeness. **Stop with an error if still ambiguous.**
4. **Validate counts**: values must be non-negative integers (checked on up to 2M stored values). Otherwise the run stops with exit code 2 and lists every candidate matrix with its min, max and non-integer fraction. `--allow-non-integer` is only for genuinely non-integer counts such as ambient-corrected ones, never for log-normalised data.
5. **Standardise genes**: `var_names` become gene symbols (`--var-names id` for Ensembl ids), with ids kept in `var["gene_ids"]`; duplicates get `-1`, `-2` suffixes.
6. **Combine samples**: add `obs["sample_id"]` and `obs["source_file"]`, prefix cell ids `<sample_id>_<barcode>` when there is more than one unit, and outer-join genes (absent genes become 0, with a warning).
7. **Attach cell metadata** (`--metadata`): choose the key column and transform with the most one-to-one matches. It fails if fewer than `--min-metadata-match` (0.9) of metadata rows match. Unmatched cells are kept with NA, or dropped with `--keep-only-annotated`.
8. **Attach sample metadata** (`--sample-metadata`): join on `sample_id`, accepting a key that equals the sample id or is one of its `_`/`-` tokens (e.g. `GSM4775561` ↔ `GSM4775561_AD1`).
9. **Sanitise and write**: make obs/var columns HDF5-safe (mixed types → string, `/` in names → `_`), set X to CSR float32 with sorted indices, and write `counts.h5ad` with gzip compression and provenance in `uns["scrna_ingest"]`.
10. **Report**: `report.md`, `result.json` and `reproducibility/` (command, versions, checksums). **Read the report's Warnings section and relay it to the user.**

**Freedom level**: steps 3-9 are prescriptive; run the script, do not
re-implement them ad hoc. Step 1 and choosing flags are where your judgement
goes: inspect the files and pick `--metadata`, `--orientation`, `--assay`,
`--counts-source` and `--keep-only-annotated` deliberately, and explain each choice.

## CLI Reference

```bash
SKILL=SKILLS/skills_clawbio/scrna-ingest

# AnnData (gz ok); auto-finds counts in layers/.raw/X
python $SKILL/scrna_ingest.py -i GSE243292_DLPFC.h5ad.gz -o out/GSE243292

# Seurat rds/rds.gz, any version; choose assay explicitly if not RNA
python $SKILL/scrna_ingest.py -i GSE303823_seurat.rds -o out/GSE303823 [--assay RNA]

# Dense genes x cells CSV + per-cell covariates
python $SKILL/scrna_ingest.py -i scRNA_rawCounts.csv.gz --metadata scRNA_metadata.tsv -o out/GSE138852

# Folder of GEO-prefixed 10x MTX trios + GEO sample characteristics
python $SKILL/scrna_ingest.py -i data/GSE157827/ --sample-metadata gsm_characteristics.tsv -o out/GSE157827

# Several explicit samples with chosen ids
python $SKILL/scrna_ingest.py -i s1/filtered_feature_bc_matrix -i s2/filtered_feature_bc_matrix \
    --sample-id AD1 --sample-id CTRL1 -o out/combined

# Metadata keyed by separate sample + barcode columns
python $SKILL/scrna_ingest.py -i mtx_dir/ --metadata cells.csv \
    --metadata-sample-col sample --metadata-barcode-col barcode -o out/x

# Demo (synthetic data, no input needed)
python $SKILL/scrna_ingest.py --demo -o /tmp/scrna_ingest_demo
```

Key options: `--orientation {auto,genes_x_cells,cells_x_genes}`,
`--counts-source {X,raw,layers/<name>}`, `--var-names {symbol,id}`,
`--keep-only-annotated`, `--keep-obsm`, `--allow-non-integer`, `--tmpdir`,
`--name`. Exit codes: `0` success, `2` input problem (message says what to change).

## Demo

```bash
python SKILLS/skills_clawbio/scrna-ingest/scrna_ingest.py --demo -o /tmp/scrna_ingest_demo
```

Expected: 200 cells × 200 genes from two synthetic GEO-style samples
(`GSM0000001_AD1`, `GSM0000002_CTRL1`), with `cell_type` matched for 190 cells
(10 are deliberately unannotated, which raises one warning) and `diagnosis`,
`sex` and `age` joined from the sample table. All demo data are synthetic.

## Example Output

```markdown
# scrna-ingest report

| Metric | Value |
|---|---|
| Cells | 200 |
| Genes | 200 |
| Median counts / cell | 120 |
| Counts integer-valued | True (min=1 max=12 non-integer=0.0%) |

| Sample | File | Format | Cells | Genes | Count source |
|---|---|---|---|---|---|
| GSM0000001_AD1 | `GSM0000001_AD1_matrix.mtx.gz` | mtx | 120 | 200 | mtx GSM0000001_AD1_matrix.mtx.gz |
| GSM0000002_CTRL1 | `GSM0000002_CTRL1_matrix.mtx.gz` | mtx | 80 | 200 | mtx GSM0000002_CTRL1_matrix.mtx.gz |

- Cell metadata `synthetic_cell_metadata.csv`: 190/190 rows matched (key `cell`, transform 'exact'); 95.0% of cells annotated.
- Sample metadata `synthetic_sample_metadata.tsv`: 2/2 samples matched on `geo_accession`.

## Warnings
- **10 cells (5.0%) have no row in the metadata; kept with NA (use --keep-only-annotated ...)**
```

## Output Structure

```
output_directory/
├── counts.h5ad              # X = raw counts (CSR float32); obs = cell metadata; var = gene annotation
├── report.md                # what was read, which matrix, metadata matching, warnings
├── result.json              # same, machine-readable (units, summary, counts_check, warnings)
└── reproducibility/
    ├── commands.sh          # exact command
    ├── environment.json     # Python / package / R versions
    └── checksums.sha256     # checksums relative to output_directory
```

Guaranteed `obs` columns: `sample_id` (or `ingest_sample_id` if the input
already had `sample_id`) and `source_file`. Provenance JSON is in
`adata.uns["scrna_ingest"]`.

## Dependencies

**Required**: `anndata>=0.10`, `h5py`, `scipy`, `pandas>=2.0`, `numpy` (see `requirements.txt`).
**Optional**: `Rscript` (R ≥ 3.6, base packages only) for `.rds` inputs. On
NEMO load an R module or use a container. Seurat, SeuratObject and Matrix are
**not** needed.

## Gotchas

- **You will want to use `X` from an h5ad because it is called "X". Don't.** Published h5ads usually hold log-normalised values in `X`, with counts in `layers["counts"]` or `.raw`. Let the tool search, and check `Count source` in the report. If it says `X (non-integer)`, you have not got raw counts.
- **Never pass `--allow-non-integer` to get past a log-normalised matrix.** Its only legitimate use is ambient-corrected (CellBender/SoupX) or pseudo-count data the authors describe as such. If only normalised data exist, say so and look for raw counts on GEO or in the authors' repository.
- **SCT counts are not raw counts.** They are integers, so they pass the check, but they are SCTransform-corrected. The tool prefers the `RNA` assay; never pass `--assay SCT` unless the user insists, and report it if you do.
- **Seurat v2 `@raw.data` keeps pre-filter cells.** The tool keeps only the cells in `@meta.data` and reports how many were dropped. That is intended.
- **Seurat v5 objects can split counts into `counts.<batch>` layers.** These are joined automatically. Do not run `JoinLayers` in R first: that needs matching package versions, which is the problem this skill avoids.
- **Dense table orientation**: if auto-detection fails (exit 2), look at the row and column labels and pass `--orientation`. Never guess a transpose silently: a wrong orientation produces a valid-looking but meaningless object.
- **Author metadata often lists only QC-passing cells.** A cell-match rate below 100% with ~100% of metadata rows matched is normal. Use `--keep-only-annotated` to reproduce the authors' cell set, or keep everything and filter in QC. State which you chose.
- **Unfiltered droplet matrices** (`raw_feature_bc_matrix`, e.g. many 10x `.h5` deposits) raise a warning when most barcodes have < 100 counts. These need cell calling (EmptyDrops/CellBender) before QC, which is out of scope here.
- **Different gene sets across samples** (e.g. CellRanger 2 vs 3 references) are outer-joined with zeros. The warning gives shared vs total genes. For cross-dataset work, consider restricting to shared genes downstream.
- **Memory**: large h5ads (tens of GB) are loaded fully. On the Crick NEMO cluster, run them as an sbatch job through the `nemo-guardrails` `nemo` skill, never on a login node. `.h5ad.gz` needs `--tmpdir` space for the decompressed file.
- **`--metadata-sample-col` must use the same sample ids as the matrix** (`sample_id` in the report). If they differ (`AD1` vs `GSM123_AD1`), pass `--sample-id` to rename the samples, or edit the metadata.

## Safety

- **Local-first**: no data leave the machine. No network calls.
- **Read-only inputs**: inputs are never modified. Decompression goes to `--tmpdir` and is deleted afterwards.
- **Audit trail**: command, versions, input paths, count source per sample and checksums are recorded.
- **Research tool. Not a medical device.**

## Agent Boundary

The agent inspects the inputs, chooses flags and explains the report. The
script does the conversion. The agent must not hand-edit counts, invent
metadata, or bypass a failed integer or metadata-match check without telling
the user why.

## Integration with Bio Orchestrator

**Routes here when**: the input is any single-cell count file or folder that is not yet a validated raw-count h5ad, or the user asks to convert or combine scRNA-seq data.

**Chaining partners**:
- `geo-fetch` / `article-data-fetcher` → download the supplementary files, then ingest them here (the GEO `metadata.tsv` can go to `--sample-metadata`).
- `nfcore-scrnaseq-wrapper` → its count matrices can be ingested here.
- `scrna-orchestrator` → takes `counts.h5ad` for QC, clustering and markers.
- `scrna-embedding`, `celltype-specificity-profiler` → downstream of QC.

## Maintenance

- **Staleness signals**: new SeuratObject assay classes, an anndata on-disk format change (e.g. anndata 0.12 exposing `X` as `layers[None]`, which is already handled), new CellRanger feature types.
- **Tests**: `python -m pytest SKILLS/skills_clawbio/scrna-ingest/tests -q` (17 tests). The RDS tests build real Seurat v2/v4/v5 and SCE objects when R has SeuratObject and SingleCellExperiment; set `SCRNA_INGEST_R_LIBS` to point at an R library containing them.

## Citations

- [AnnData](https://anndata.readthedocs.io) — on-disk format of the output
- [10x Genomics feature-barcode matrix formats](https://www.10xgenomics.com/support/software/cell-ranger/latest/analysis/outputs/cr-outputs-mex-matrices) — MTX and HDF5 layouts
- [SeuratObject](https://github.com/satijalab/seurat-object) — Assay / Assay5 / LogMap slot layout read by `export_rds.R`
