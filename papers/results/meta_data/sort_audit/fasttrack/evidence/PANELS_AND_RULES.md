# F7: marker panels and evidence rules, fixed before any data was read

Written 2026-11-13 by agent F7 before any count matrix was opened. The SHA-256 of every file named here is in `actions_reasons_log.txt` (local copy beside this file, and on NEMO under `results/sort_audit/fasttrack/evidence/`). Nothing below is changed after results are seen; if something has to be, the old version is kept and the change is logged with its reason.

## 1. Panels (`marker_panels.tsv`)

Twelve panels, one per broad class of the fast-track brief (section 3), 4 to 8 genes each, 75 genes in all. **No gene sits in two panels**, so the twelve marker fractions of a cell never share a count. Built from `panel_spec.tsv` by `00_resolve_panel.py` (Ensembl REST, GRCh38, release 116). Genes offered by the sources and left out, with the reason, are in `panel_excluded.tsv`.

Source codes in the `source` column:

| Code | Source |
|---|---|
| `R2` | Canonical markers the source papers used, as listed in `docs/research/R2-negative-sort-methods.md` section 3 step 3 (Hodge 2019, Nguyen 2020, Alsema 2020 and others named there) |
| `TEAM` | The team's draft panel, `technical_evals/marker_panel.json`, branch `evals-technical`, commit `a1b9239` (2026-11-13 09:31 UTC). It is no longer at `evals/tech_eval_test/` on NEMO; the copy used is `ref/team_marker_panel_evals-technical_a1b9239.json` |
| `CUSTOM` | The custom team's table `skill_custom/assets/markers_human_brain.csv`; copy used is `ref/skill_custom_markers_human_brain.csv` |
| `LIT_VANHOVE2019` | Van Hove et al. 2019, Nat Neurosci 22:1021 (border-associated macrophages: Mrc1, Lyve1, Cd163, in mouse). Added by F7 because no source above has a panel for other myeloid cells; taken from F7's knowledge of the paper, not re-read today |
| `LIT_HAO2021` | Hao et al. 2021, Cell 184:3573 (human blood reference: CD14 monocytes FCN1, S100A8, S100A9; NK NKG7; B MS4A1). Added by F7 for monocytes and for lymphoid cells other than T cells; same caveat |

**Close pairs.** The `separates` column names the class each gene distinguishes its own class from.

- *Excitatory against inhibitory neurons.* Every gene in the two neuron panels separates them: SLC17A7, SATB2, CAMK2A, NRGN, RALYL, CBLN2 against GAD1, GAD2, SLC32A1 (pan-GABAergic) and SST, PVALB, VIP, LHX6, ADARB2 (subsets). Pan-neuronal genes (SNAP25, SYT1) are in neither panel, because they would add the same counts to both. Where a test needs "any neuron", use the larger of the two neuron fractions (spec 6.4 does exactly that).
- **RBFOX3 is not used.** Its protein, NeuN, is the gate of the sort under test, so neuronal evidence must not rest on it.
- *Microglia against other myeloid cells.* P2RY12 and TMEM119 are microglia-restricted, CX3CR1 partly; MRC1, LYVE1, CD163, F13A1 (border macrophages) and FCN1, S100A8, S100A9 (monocytes, neutrophils) mark the other side. CSF1R, C3 and DOCK8 in the microglia panel are shared with other myeloid cells (DOCK8 also with lymphocytes): an "other myeloid" cell will show some microglia fraction, and the separating genes are the ones listed.
- *Endothelial, mural, fibroblast.* Endothelial: CLDN5, FLT1, VWF, ABCB1, ERG, ATP10A. Mural: RGS5, NOTCH3, KCNJ8, ABCC9 (pericytes), ACTA2, MYH11, CNN1 (smooth muscle). Fibroblast and VLMC: DCN, LUM, COL1A2, COL1A1, CEMIP. PDGFRB, TAGLN, CALD1 and LAMA2 are left out because they span two of the three.

**Known weak points.** OPC has four genes only (PTPRZ1, CSPG4, OLIG1, OLIG2 were left out as shared). Ependymal cells and lymphoid cells are rare in cortex, so their panels will be near zero almost everywhere. AQP4, GFAP and GJA1 are also expressed by ependymal cells. The two literature panels (other myeloid, the non-T part of lymphoid) were not checked against brain data before being fixed.

## 2. Per-cell quantities

Computed per study from `results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`, `X` (raw counts, CSR), streamed in row chunks of 20,000. No obs column other than `orig_barcode`, `sample_id` and `study` is read. No label of any kind is read.

- `cell_key` = `<study>:<orig_barcode>`, the rule F1 uses (`harvest/scripts/02_counts.py`).
- `library` = obs `sample_id`.
- `n_counts`: sum of the row. `n_genes`: number of genes with a count above 0.
- `pct_mito`: 100 × counts on the 13 protein-coding mitochondrial genes (MT-ND1, -ND2, -CO1, -CO2, -ATP8, -ATP6, -CO3, -ND3, -ND4L, -ND4, -ND5, -ND6, -CYB, matched by symbol) / `n_counts`. Empty when the matrix holds none of them (GSE327289) and when `n_counts` is 0.
- `marker_frac__<class>`: counts on the kept genes of that class's panel / `n_counts`. Empty when `n_counts` is 0. A class with no kept gene in a study gets an empty column for that study.

**Gene matching.** By Ensembl ID (version suffix stripped) against the `var` index; if the ID is not there, by symbol against `var['symbol']`, only if that symbol occurs once. A gene found neither way is "absent" for that study.

## 3. The pruning rule (spec 6.2), made exact

Per study, on every deposited nucleus of that study (for GSE263468, both fractions together):

1. Detection rate of a gene = share of the study's nuclei with a count above 0 for it.
2. Absent genes have no rate, are not kept, and do not enter any median.
3. For each present gene g of a panel, m_g = median of the detection rates of the *other present* genes of the same panel. Drop g when rate_g < 0.1 × m_g.
4. Applied once, to all genes of the panel at the same time (not iteratively). A panel with one present gene keeps it. The gene with the highest rate is never dropped.

What the rule can and cannot catch: it catches a gene that one study's quantification misses while the rest of its panel is detected (the GSE263468 case). It cannot tell that from a gene expressed by only a small subset of the class (PVALB, CBLN2, SST may be dropped for that reason in some study), and it says nothing about a class that is rare in a study, because all of that panel's genes are then rare together. Per-library and per-chemistry detection counts are written beside it (`panel_detection_by_library`) so either reading can be checked.

## 4. Doublet score

Scrublet as implemented in scanpy (`scanpy.pp.scrublet`), one library (`sample_id`) at a time, on that library's raw counts, all parameters at scanpy's defaults (expected doublet rate 0.05, simulated doublet ratio 2, 30 principal components, `random_state=0`). `doublet_score` is the observed-cell score; `doublet_flag` is scanpy's `predicted_doublet` at its automatic threshold.

- Libraries with fewer than 100 nuclei are not scored: both columns empty.
- If Scrublet fails on a library, or cannot place an automatic threshold, the affected column is left empty for that library and the reason is recorded in `<GSE>_scrublet_libraries.tsv`.
- Recorded only. Never used as a filter. In a library that is nearly all one cell type (a NeuN sort), most simulated doublets are pairs of that type, so the score is weak for exactly the neuron-glia mixtures the sort audit cares about.

## 5. Outputs (NEMO, `results/sort_audit/fasttrack/evidence/`)

- `per_study/<GSE>_evidence.tsv.gz`, `<GSE>_panel_used.tsv`, `<GSE>_panel_detection_by_library.tsv.gz`, `<GSE>_scrublet_libraries.tsv`, `<GSE>_summary.json`.
- `evidence.tsv.gz`: the per-study tables concatenated in the order GSE263468, GSE327289, then GSE243292, GSE303823, GSE284141, GSE138852, GSE287652. Written by appending one gzip member per study, so earlier rows are never rewritten. `evidence_manifest.tsv` lists the studies it holds.
- `panel_used.tsv`: all studies' panel tables stacked.
- `READY`: written when GSE263468 and GSE327289 are in `evidence.tsv.gz`, updated when the other five are.
