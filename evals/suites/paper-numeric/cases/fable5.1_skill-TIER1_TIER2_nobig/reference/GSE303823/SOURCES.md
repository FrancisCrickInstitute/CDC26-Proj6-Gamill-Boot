# GSE303823: Chia et al. 2025, Genome Med 17:92 (prefrontal cortex, DLB/PDD/AD/NCI)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `samples.csv` (20 rows)

- `13073_2025_1519_MOESM1_ESM.xlsx` (Additional file 1), sheet `Table S1`, column `Samples`; group = ID prefix (NCI, AD, DLB, PDD). There is no DLB_6 row (DLB_1-5 and DLB_7), as printed.

### `cells_per_sample.csv` (20 rows)

- Same sheet, column `All cell types` ("Number of cells").

### `cells_total.csv` (1 rows)

- Paper Results (GT R1). Alternative published total 90,733 in the `source` cell.

### `clusters.csv` (1 rows)

- Paper Results (GT R2).

### `composition_per_sample.csv` (160 rows)

- Same sheet, the eight cell-type columns (Excitatory neuron ... Ependymal cell), long format.
- Nuclei not assigned to any of the eight types (All cell types minus the eight columns) are not a published label and are not added.

### `composition_total.csv` (8 rows)

- Fractions: paper Results, first section (GT R2), printed percentage / 100. Labels follow Table S1. Pooled counts left empty: Table S1 prints per-sample counts and per-group subtotals only.

### `label_map.csv` (8 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.

## Not built

- `markers.csv`: no marker table: Tables S5-S10 are disease DEG lists; markers are given only in the text and Fig. 1c (SYT1, CBLN2, GRIP1, ST18, PCDH15, SLC1A2, DOCK8, FLT1, CFAP54).

## Judgement calls

- `cluster` level omitted: the paper gives no cluster count (the code implies at least 47 clusters, ids 0-46; not published). The 10 neuronal subclusters have no published counts.

## Cross-checks

- OK: donors per group (paper: 4 NCI, 4 AD, 6 DLB, 6 PDD): {'DLB': 6, 'PDD': 6, 'NCI': 4, 'AD': 4} vs {'DLB': 6, 'PDD': 6, 'NCI': 4, 'AD': 4}
- MISMATCH: cells_total (Results) vs Table S1 per-sample `All cell types` sum: 87470 vs 90733
- NOTE: the 3,263 nuclei difference are counted in Table S1 `All cell types` but in none of its eight cell-type columns; the eight columns sum to the Results' 87,470 (checked below). The authors do not explain the gap.
- OK: NCI: per-sample cell types summed vs printed group subtotals: [8978, 4094, 2278, 466, 5304, 798, 216, 1] vs [8978, 4094, 2278, 466, 5304, 798, 216, 1]
- OK: NCI: per-sample `All cell types` vs printed subtotal: 22683 vs 22683
- OK: AD: per-sample cell types summed vs printed group subtotals: [6185, 2678, 3600, 1495, 17812, 1415, 306, 1] vs [6185, 2678, 3600, 1495, 17812, 1415, 306, 1]
- OK: AD: per-sample `All cell types` vs printed subtotal: 34734 vs 34734
- OK: DLB: per-sample cell types summed vs printed group subtotals: [157, 9468, 2316, 1246, 5779, 1275, 312, 1111] vs [157, 9468, 2316, 1246, 5779, 1275, 312, 1111]
- OK: DLB: per-sample `All cell types` vs printed subtotal: 22846 vs 22846
- OK: PDD: per-sample cell types summed vs printed group subtotals: [2351, 2975, 711, 413, 3126, 364, 213, 26] vs [2351, 2975, 711, 413, 3126, 364, 213, 26]
- OK: PDD: per-sample `All cell types` vs printed subtotal: 10470 vs 10470
- OK: per-sample composition sum vs cells_total (Results): 87470 vs 87470
- NOTE: published percentages sum to 99 % (rounding).
- OK: per-sample sums vs cell_types_top4.tsv (types differing): [] vs []
