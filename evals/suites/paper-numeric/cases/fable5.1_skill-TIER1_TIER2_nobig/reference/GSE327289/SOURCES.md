# GSE327289: Estrella et al. 2026, Research Square rs-10197270 v1 (ITG vascular nuclei)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `cells_total.csv` (1 rows)

- Paper Results (GT R1).

### `clusters.csv` (1 rows)

- Fig. 1E (GT R1, step 12).

### `composition_total.csv` (7 rows)

- Fig. 1E, the per-cluster nucleus counts printed on the UMAP (GT R1). Labels as in Fig. 1E (the deposit's `MajorCellType`). Fractions not published as numbers.

### `label_map.csv` (7 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.
- `Immune` -> Other immune: peripheral immune cells sub-typed as CD4 T, CD8 T, other T and NK (Fig. 2A), so not purely T cells.
- `PVM` (perivascular macrophages, CD163/F13A1) -> Other immune, not Microglia.
- `Pericytes` and `SMC` -> Mural.
- `Unknown` -> Unassigned.

## Not built

- `samples.csv`: donor IDs are not published: Table 1 gives only group sizes (CTRL 7, AD 16, CBD 7, PiD 8, PSP 33) and the supplementary workbook has no donor column.
- `cells_per_sample.csv`: not published (Fig. 2B-D plot donor proportions without counts).
- `composition_per_sample.csv`: not published.
- `markers.csv`: no marker table: the supplementary workbook holds disease-vs-control DEGs and pathways only; canonical markers appear only in Fig. 1F.

## Judgement calls

- `major` = 7 counts the seven labelled groups of Fig. 1E, including `Unknown`; the Results sentence names six types. The 12 fine categories of Fig. 2A (3 EC zones, 4 immune subtypes) have no published counts; `cluster` level omitted (resolution-0.1 cluster count not stated).

## Cross-checks

- OK: Fig. 1E counts sum vs cells_total: 37265 vs 37265
