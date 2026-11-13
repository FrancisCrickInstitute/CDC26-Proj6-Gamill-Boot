# GSE243292: Nguyen et al. 2020, Acta Neuropathol 140:477 (+ 2023 correction)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `samples.csv` (15 rows)

- `supplement.md`, corrected Table S1 (columns `Sample Number`, `AT score`); the 15 rows with an snRNA-seq mark. Groups are the paper's AT scores (A-T-, A+T-, A+T+).

### `cells_per_sample.csv` (15 rows)

- `supplement.md`, corrected Table S2, row `AFTER QC` (post-QC, before consensus annotation).

### `cells_total.csv` (1 rows)

- Corrected Table S2 (GT R2). The alternative published total, 122,606 annotated nuclei, is in the `source` cell.

### `clusters.csv` (1 rows)

- Paper Results; Methods "Cell type annotation" (GT R5).

### `composition_per_sample.csv` (210 rows)

- `supplement.md`, corrected Table S3 (rows ASTROCYTE ... NONE, columns 1-15) and corrected Table S4 (rows HOMEOSTATIC ... EX_MICROGLIA, columns 1-15). The MICROGLIA row of Table S3 is replaced by its seven Table S4 subclusters, which sum to it in every sample.
- NONE (nuclei failing the consensus annotation, removed by the authors) is kept so each sample sums to its Table S2 AFTER QC count.

### `composition_total.csv` (8 rows)

- `supplement.md`, corrected Table S3, column `SUM`, rows ASTROCYTE ... NONE (major level; the microglial subcluster totals are in Table S4 `SUM` and roll up to MICROGLIA = 3,982).
- Fraction left empty: the percentages in GT R5 are computed by the GT author, not printed.

### `label_map.csv` (15 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.
- `NONE` -> Unassigned: nuclei failing the 15-resolution consensus.
- `OLI_MICROGLIA`, `AST_MICROGLIA`, `EX_MICROGLIA` -> Microglia: they are subclusters of the 3,982 MICROGLIA nuclei that the authors removed as probable doublets with another lineage (GT R9); mapping them to Microglia keeps the roll-up equal to Table S3 MICROGLIA.

## Not built

- `markers.csv`: no marker table is in the sources: the supplement prints canonical markers only as figure axes (Fig. S3a), and the DEG lists (Data S2) are not in `papers_and_sup/GSE243292`.

## Judgement calls

- `cluster` level omitted: the DESC scan gave 8 to 16 clusters over 15 resolutions (GT R3) and labels come from a consensus across all of them; no single cluster count is published. The microglia re-clustering gave 7 subclusters at resolution 0.8 (GT R8); that is a subset clustering, kept out of `clusters.csv`.
- Astrocyte subpopulations (protoplasmic 7,153, fibrous 4,184, two doublet clusters) are from a companion paper (Dai et al. 2023) that re-filters astrocytes to 15,529 and gives no per-sample counts; they are not used.

## Cross-checks

- OK: Table S1 AT score vs evaluation/reference donors.csv: ['A-T-', 'A-T-', 'A+T-', 'A+T-', 'A+T-', 'A+T-', 'A+T-', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+'] vs ['A-T-', 'A-T-', 'A+T-', 'A+T-', 'A+T-', 'A+T-', 'A+T-', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+', 'A+T+']
- OK: Table S2 AFTER QC per-sample sum vs printed SUM: 131239 vs 131239
- OK: cells_total vs cells_per_sample sum: 131239 vs 131239
- OK: sample 1: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 10894 vs 10894
- OK: sample 1: Table S4 sum vs Table S3 MICROGLIA: 289 vs 289
- OK: sample 2: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 11455 vs 11455
- OK: sample 2: Table S4 sum vs Table S3 MICROGLIA: 26 vs 26
- OK: sample 3: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 10492 vs 10492
- OK: sample 3: Table S4 sum vs Table S3 MICROGLIA: 552 vs 552
- OK: sample 4: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 6893 vs 6893
- OK: sample 4: Table S4 sum vs Table S3 MICROGLIA: 71 vs 71
- OK: sample 5: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 8550 vs 8550
- OK: sample 5: Table S4 sum vs Table S3 MICROGLIA: 336 vs 336
- OK: sample 6: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 10758 vs 10758
- OK: sample 6: Table S4 sum vs Table S3 MICROGLIA: 260 vs 260
- OK: sample 7: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 6390 vs 6390
- OK: sample 7: Table S4 sum vs Table S3 MICROGLIA: 222 vs 222
- OK: sample 8: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 13649 vs 13649
- OK: sample 8: Table S4 sum vs Table S3 MICROGLIA: 357 vs 357
- OK: sample 9: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 11193 vs 11193
- OK: sample 9: Table S4 sum vs Table S3 MICROGLIA: 226 vs 226
- OK: sample 10: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 11225 vs 11225
- OK: sample 10: Table S4 sum vs Table S3 MICROGLIA: 688 vs 688
- OK: sample 11: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 3476 vs 3476
- OK: sample 11: Table S4 sum vs Table S3 MICROGLIA: 110 vs 110
- OK: sample 12: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 7586 vs 7586
- OK: sample 12: Table S4 sum vs Table S3 MICROGLIA: 183 vs 183
- OK: sample 13: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 4849 vs 4849
- OK: sample 13: Table S4 sum vs Table S3 MICROGLIA: 263 vs 263
- OK: sample 14: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 2838 vs 2838
- OK: sample 14: Table S4 sum vs Table S3 MICROGLIA: 64 vs 64
- OK: sample 15: Table S3 (incl. NONE, microglia via S4) vs Table S2 AFTER QC: 10991 vs 10991
- OK: sample 15: Table S4 sum vs Table S3 MICROGLIA: 335 vs 335
- OK: Table S3 annotated total vs printed SUM row total: 122606 vs 122606
- OK: Table S3 vs evaluation/reference/GSE243292/cell_type_counts.csv (cells differing): [] vs []
- OK: Table S3/S4 SUM columns vs cell_types_top4.tsv (labels differing): [] vs []
