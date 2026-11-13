# GSE138852: Grubman et al. 2019, Nat Neurosci 22:2087 (entorhinal cortex)

Written by `tools/build_reference.py`. Every number below is published by the authors; nothing was clustered, annotated or estimated here.

## Files

### `samples.csv` (12 rows)

- `41593_2019_539_MOESM3_ESM.xlsx`, sheet `Supplementary Table 1`, columns `Case#` and `Diagnosis`; rows for libraries AD7_AD8 and Ct7_Ct8 dropped.
- IDs are the authors' `<library> donor <1|2>` strings. vireo separates the two donors of a library but cannot say which clinical donor is which (paper Methods), so per-cell donor identity is not published.

### `cells_total.csv` (1 rows)

- Paper abstract and Results, first section (GT R1). 14,876 before QC.

### `clusters.csv` (1 rows)

- Paper Results, first section; Methods "Cell type identification".

### `composition_total.csv` (8 rows)

- Counts: paper Methods "Cell type identification" (GT R3). Fraction left empty: the percentages in GT R3 are computed by the GT author, not printed in the paper.
- Labels are the authors' codes (Supplementary Table 2 legend: "microglia (labelled mg, n = 449)" etc.; `unID` and `hybrid` from Supplementary Table 9).

### `markers.csv` (91 rows)

- `41593_2019_539_MOESM3_ESM.xlsx`, sheet `Supplementary Table 2` (header row 6), columns `group`, `geneID`, `logFC`, `FDR`; all 91 rows (FDR < 0.01, logFC > 2 by construction); rank = descending logFC within group (the table is not strictly ordered by logFC).
- These are the authors' *novel* markers: genes already in the BRETIGEA marker sets were excluded by design, so canonical markers (e.g. AQP4, MBP) are absent.

### `label_map.csv` (8 rows)

- Every paper label used in composition_per_sample.csv, composition_total.csv and markers.csv, mapped to the harness major classes.
- `neuron` -> Neuron: the paper does not split excitatory and inhibitory neurons at the cell-type level (BRETIGEA neuron set).
- `unID` and `hybrid` -> Unassigned: low-scoring and two-type (possible doublet) cells.

## Not built

- `composition_per_sample.csv`: no per-individual or per-library counts are published. Supplementary Table 5f gives counts per condition x cell type x sex (e.g. AD_astro_Female 235), not per sample.
- `cells_per_sample.csv`: not published per individual or per library.
- `markers.csv (subclusters)`: Supplementary Table 9 (subcluster-specific DEGs) is restricted to GWAS genes, so it is not a marker table and is not used.

## Judgement calls

- Which two libraries were discarded is not named in the text ("one Alzheimer's disease run and one control run"); AD7_AD8 and Ct7_Ct8 are the neuron-rich libraries in ED Fig. 2a, as read in ground_truth.md step 3.
- `cluster` level omitted: labels are per cell (BRETIGEA module scores), no global clustering is described. Per-cell-type subclustering gave 5+8+6+6+4+2 = 31 subclusters in the six types (Results) and 43 including unidentified u1-u7 and hybrid h1-h5 (GT R17); this is not a global cluster count.

## Cross-checks

- OK: individuals after library exclusion (paper: n = 6 per group): {'AD': 6, 'Control': 6} vs {'AD': 6, 'Control': 6}
- OK: composition_total sum vs cells_total: 13214 vs 13214
- OK: ST2 legend counts vs paper text: {'mg': 449, 'astro': 2171, 'neuron': 656, 'oligo': 7432, 'OPC': 1078, 'endo': 98} vs {'mg': 449, 'astro': 2171, 'neuron': 656, 'oligo': 7432, 'OPC': 1078, 'endo': 98}
