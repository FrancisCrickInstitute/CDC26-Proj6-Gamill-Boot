# `rbfox3_per_cell.tsv.gz`: RBFOX3 count per nucleus, all seven studies

On NEMO only: `results/sort_audit/fasttrack/profiles/rbfox3_per_cell.tsv.gz` (12.6 MB). Written by F6, job 63973378 (`scripts/05_rbfox3_cells.py`), 2026-11-13 13:25 UTC. It has 891,195 rows, one per nucleus of the seven deposits as loaded in the custom team's prepared objects (`results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`). It is tab-separated with a header.

| Column | Meaning |
|---|---|
| `cell_key` | F1's join key, `<accession>:<barcode as deposited>`, identical to `harvest/cells.tsv.gz` |
| `study` | Accession |
| `rbfox3_count` | Raw count of *RBFOX3* (ENSG00000167281) in the nucleus |
| `total_counts_U0` | Raw counts summed over the genes F6 uses as the CPM denominator. These are the 9,784 genes measured in all four frontal studies (GSE263468, GSE243292, GSE303823, GSE284141) that pass F6's detection floors: pooled unsorted-neuron CPM ≥ 5 in every study, and not more than tenfold below the median of the other studies. *RBFOX3* is one of them. In GSE138852 only 8,004 of them are measured, and in GSE327289 9,515, so their totals cover fewer genes. The list is in `tables/main/genes_universe.tsv.gz` (column `in_U0`). CPM = 1e6 × `rbfox3_count` / `total_counts_U0` |
| `total_counts_all` | Raw counts over every gene of the deposit's matrix. F6's "detection at 1,000 counts" thins each nucleus to 1,000 of these |
| `n_genes` | Genes with at least one count |

No nucleus was removed. Filters used elsewhere in F6 (≥ 300 genes, in the custom team's object, not `Exclude (QC)`) are not applied here.
