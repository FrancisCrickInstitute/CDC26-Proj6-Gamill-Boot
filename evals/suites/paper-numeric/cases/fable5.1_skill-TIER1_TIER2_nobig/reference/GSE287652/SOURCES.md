# GSE287652: Rodriguez-Rodriguez et al. 2025, bioRxiv 2024.12.31.630881 v3 (entorhinal cortex)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `samples.csv` (10 rows)

- Paper Results, first section: snRNA-seq on C1-C5 (no tau pathology) and ADN1-ADN5 (Braak II, "Alzheimer's disease neuropathology"). Hard-coded from the text.

### `cells_total.csv` (1 rows)

- Paper Results (GT R1).

### `clusters.csv` (2 rows)

- Paper Results (major) and Fig. 1b/1d cluster labels 0-33 (GT R2).

### `composition_total.csv` (8 rows)

- Paper Results, first section (GT R3); fraction = printed percentage / 100. Counts are not published (Fig. 1e/1f plot proportions only).

### `label_map.csv` (55 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.
- `pericytes` -> Mural (STEAP4, JAG1 markers, Results).

## Not built

- `composition_per_sample.csv`: not published; Fig. 1e/1f are proportion plots without values.
- `cells_per_sample.csv`: not published.

## Judgement calls

- All 10 sequenced donors are listed. C5 (extensive amyloid) and ADN1 (no amyloid) were "excluded from our comparative analysis" (Results); every comparison and abundance panel uses C1-C4 vs ADN2-ADN5. Whether their nuclei are in the 27,706 is not stated (GT step 0/4).
- `cluster` = 34 is read from the cluster ids 0-33 printed on Fig. 1b/1d (GT R2); the text gives no number.

## Cross-checks

- NOTE: published percentages sum to 99.3 % (rounding).
- OK: subclusters with markers per type: {'Exc': 15, 'Inh': 9, 'Oligo': 8, 'Micro': 7, 'Astro': 5, 'OPC': 3} vs {'Exc': 15, 'Inh': 9, 'Oligo': 8, 'Micro': 7, 'Astro': 5, 'OPC': 3}
