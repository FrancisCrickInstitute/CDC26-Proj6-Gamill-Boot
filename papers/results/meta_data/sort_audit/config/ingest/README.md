# config/ingest (package A14)

Small files written by the ingest package. The authoritative copies are on NEMO under
`results/sort_audit/ingest/`; these are copies.

## Status of each file

| File | Status |
|---|---|
| `author_label_values.tsv` | PROVISIONAL (2026-11-13). Built from the teammate's per-study sidecar (`author_labels_sidecar_NOT_USED.csv.gz`), not yet compared with the deposits. Totals for the named cell-type columns agree with the counts in each deposit's `background.md`. Will be replaced by a copy checked against the deposits. |

## `author_label_values.tsv`

Columns: `accession`, `column`, `value`, `n_cells` (contract), plus two extra:

- `kind`: `cell_type` (a named cell type), `cluster` (a cluster number or subcluster code, not a name), `flag` (a yes/no column the sidecar carries).
- `is_author_label`: `true` for the one column per study whose value is written to `author_label` in the sealed cell metadata (contract C3).

Read with `keep_default_na=False` and `dtype=str`: the value `nan` occurs (GSE284141 `seurat_clusters`, for barcodes that are not in the authors' object).
