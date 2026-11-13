# GSE284141: Farrell et al. 2025, Acta Neuropathol 149:49 (frontal cortex BA10)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `samples.csv` (16 rows)

- `401_2025_2889_MOESM3_ESM.xlsx` (Supplementary Information 2), sheet `Cell cluster ID + nuclei number`, header row (donor columns HA1-HA4, EOAD1-EOAD4, DSAD1-DSAD8; non-breaking spaces stripped). Group = the ID prefix: HA healthy ageing, EOAD early-onset AD, DSAD Down syndrome-AD.

### `cells_per_sample.csv` (16 rows)

- Same sheet, row `Total nulciei collected` (sic).

### `cells_total.csv` (1 rows)

- Paper Results (GT R1).

### `clusters.csv` (1 rows)

- Paper Results (GT R2); Supplementary Information 2 cluster IDs 0-37.

### `composition_per_sample.csv` (608 rows)

- Same sheet, rows clusters 0-37 (column `ID` = cluster name), donor columns; long format.

### `label_map.csv` (38 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.
- `Pericytes` and `Smooth.musc` -> Mural (PDGFRB and MYH11 markers, Fig. 2c-k).

## Not built

- `composition_total.csv`: the authors print nuclei per cluster per donor only; no pooled per-cluster or per-class count or fraction is published (pooled values in GT R4 and the top-4 tables are sums made by their authors).
- `markers.csv`: no marker table: the SI2 DEG sheets are disease contrasts within clusters, not cluster markers; markers appear only as figure axes (Fig. 2c-k).

## Judgement calls

- `major` level omitted: the paper never states a number of major classes. The text enumerates 10 classes covering 37 clusters (8 Exc, 4 Inh, 13 Olig, 2 Micro, 4 Astro, 2 OPC, endothelial, T cell, fibroblast, pericyte); SI2 adds an 11th, `Smooth.musc` (830 nuclei), never named in the text.

## Cross-checks

- OK: donors per group (paper: 4 HA, 4 EOAD, 8 DSAD): {'DSAD': 8, 'HA': 4, 'EOAD': 4} vs {'DSAD': 8, 'HA': 4, 'EOAD': 4}
- OK: cells_total vs per-donor totals sum: 89649 vs 89649
- OK: clusters in SI2 vs 38: 38 vs 38
- OK: HA1: cluster sum vs printed total: 5143 vs 5143
- OK: HA2: cluster sum vs printed total: 5726 vs 5726
- OK: HA3: cluster sum vs printed total: 5938 vs 5938
- OK: HA4: cluster sum vs printed total: 7860 vs 7860
- OK: EOAD1: cluster sum vs printed total: 6683 vs 6683
- OK: EOAD2: cluster sum vs printed total: 3134 vs 3134
- OK: EOAD3: cluster sum vs printed total: 1494 vs 1494
- OK: EOAD4: cluster sum vs printed total: 5347 vs 5347
- OK: DSAD1: cluster sum vs printed total: 5414 vs 5414
- OK: DSAD2: cluster sum vs printed total: 7888 vs 7888
- OK: DSAD3: cluster sum vs printed total: 7253 vs 7253
- OK: DSAD4: cluster sum vs printed total: 5730 vs 5730
- OK: DSAD5: cluster sum vs printed total: 7857 vs 7857
- OK: DSAD6: cluster sum vs printed total: 4410 vs 4410
- OK: DSAD7: cluster sum vs printed total: 5362 vs 5362
- OK: DSAD8: cluster sum vs printed total: 4410 vs 4410
- OK: per-cluster donor sums vs cell_types_top4.tsv (clusters differing): [] vs []
- OK: SI2 per-group donor totals vs GT R1: {'DSAD': 48324, 'EOAD': 16658, 'HA': 24667} vs {'DSAD': 48324, 'EOAD': 16658, 'HA': 24667}
- NOTE: the top-4 cell-type file (`GSE284141_farrell-2025.md`, Total row) prints HA 23,667 and DSAD 49,324, which disagree with SI2 by 1,000 each; SI2 and GT R1 agree.
