# Cell types reported by the top 4 ranked datasets

Published cell-type annotations for the four Tier 1 datasets in [`datasets_ranking.md`](../../../../datasets_ranking.md).

**These tables record only what the original authors identified and reported.** No clustering, annotation, label transfer or cell typing was performed here. Every cell number, proportion, effect size and p-value is transcribed from the paper, its figures or its supplementary tables. Nothing is inferred from the GEO objects.

| Rank | GSE | Study | File |
|---|---|---|---|
| 1 | GSE263468 | Dharshini et al. 2026, *Nat Commun* 17:2223 | [GSE263468_dharshini-2026.md](GSE263468_dharshini-2026.md) |
| 2 | GSE243292 | Nguyen et al. 2020, *Acta Neuropathol* 140:477–493 (+ 2023 correction); astrocytes in Dai et al. 2023, *Acta Neuropathol Commun* 11:127 | [GSE243292_nguyen-2020.md](GSE243292_nguyen-2020.md) |
| 3 | GSE303823 | Chia et al. 2025, *Genome Med* 17:92 | [GSE303823_chia-2025.md](GSE303823_chia-2025.md) |
| 4 | GSE284141 | Farrell et al. 2025, *Acta Neuropathol* 149:49 | [GSE284141_farrell-2025.md](GSE284141_farrell-2025.md) |

Combined machine-readable version: [`cell_types_top4.tsv`](cell_types_top4.tsv).

**Cell Ontology mapping:** every label is mapped to a CL term in [`ontology/`](ontology/). Start with [`ontology/cell_types_top4_with_cl.tsv`](ontology/cell_types_top4_with_cl.tsv), which adds CL IDs and a `harmonised_class` column for comparing cell types across the four studies.

## Summary

| | GSE263468 | GSE243292 | GSE303823 | GSE284141 |
|---|---|---|---|---|
| Region | BA9, BA7, BA17 | Frontal / DLPFC | Prefrontal (MFG) | Frontal (BA10) |
| Donors | 46 | 15 (all male) | 20 | 16 |
| Disease groups | Braak 0–VI, 3 pathology tiers | A−T− / A+T− / A+T+ | NCI / AD / DLB / PDD | HA / DSAD / EOAD |
| Nuclei (post-QC) | 424,528 | 122,606 | 87,470 assigned (90,733 total) | 89,649 |
| Major classes named | 7 | 7 | 8 | 11 |
| Subtypes named | 18 Ex + 19 In + 10 glial states | 4 microglial + 4 astrocyte | 10 neuronal + 1 microglial state | 38 clusters |
| Per-cell-type counts | Supp. Data 4, per donor × region (neurons only) | Tables S3/S4, per sample | Table S1, per donor and group | Suppl. Info 2, per donor |
| Composition statistics published? | Yes (scCODA + GLMM) | Yes (Fisher's exact, ARM only) | No (plots only) | **No** |

## Gap audit

Every supplementary workbook and metadata file was opened to check whether a missing cell count could be recovered. **120 of 141 populations now carry a published count.** The `n_basis` column in the TSV records, for each one, whether the number was printed in the paper, recovered from a supplementary file, or is genuinely absent.

| Gap | Outcome |
|---|---|
| GSE263468 — 37 neuronal clusters had no counts | **Closed.** Supplementary Data 4 (`MOESM6`, sheet `Absolute`) gives nuclei per cluster **per donor per region**. Summed here, with per-region breakdown. |
| GSE243292 — astrocyte subtypes appeared undescribed | **Closed.** They belong to a companion paper GEO does not link: **Dai, Li & Lee 2023**, *Acta Neuropathol Commun* 11:127. Four subpopulations with counts, pseudotime and validation. |
| GSE284141 — 38 clusters unlabelled in GEO | **Closed.** Supplementary Information 2 names all 38 with per-donor counts. |
| GSE303823 — group subtotals vs total nuclei | **Closed.** Both totals are sums of Table S1: 87,470 = the eight cell-type columns, 90,733 = the 'All cell types' column. The net gap of 3,263 is not simply unassigned nuclei: in two donors the cell-type columns exceed their own total (DLB_2 by 12, DLB_4 by 302). |
| **GSE263468 — 10 glial states** | **Genuinely missing.** Checked Supplementary Data 1–10 (`MOESM3`–`MOESM12`). Data 4 covers neurons only; `MOESM3` is donor metadata, `MOESM4` per-library QC. No glial-state counts exist in any file. |
| **GSE303823 — 10 neuronal subclusters + the 'distinct microglia'** | **Genuinely missing.** Checked Additional file 1, Tables S1–S10. Table S1 gives major classes only; S3 is donor pathology, S4 is PCR primers; S5–S10 are DEG lists. No subcluster counts anywhere, and Fig. 4d plots a percentage with no denominator. |

## How to read these tables

- **Label strings are verbatim**, including the authors' own typos and inconsistent capitalisation. Where a label is spelled differently between text, figure and supplement, all variants are given.
- **`not reported`** means the number is absent from the paper *and* from every supplementary file, after checking each one. It does not mean zero. The TSV's `n_basis` column states where each count came from, or exactly which files were searched when it is missing.
- **`no change reported`** means the authors describe no disease-related change for that cell type. It does not mean they tested and found nothing — in most cases no test was run.
- **`[D]` marks a derived value**, summed from the authors' own published per-donor or per-sample counts. Derived totals are given only where the component numbers are published; they are never used to create a figure the authors did not support.
- Findings from **other people's datasets** that these papers re-analysed or compared against are excluded from the cell-type tables and noted separately.

## Four things worth knowing before using these labels

1. **GSE263468's per-cluster counts are in Supplementary Data 4, not the paper.** The text quotes only Ex5 in BA9. Supplementary Data 4 holds the rest, per donor and region — but it covers **76 of 81 donor-region combinations** (five with <500 nuclei were dropped), so it totals 361,209 neurons against the paper's 362,224, and its excitatory/inhibitory split disagrees with the main text by −1,203 and +188. Disease analyses cover BA9 and BA17 only; BA7 contributes nuclei but no comparison.

   Also note **In10 and In11 are swapped** between Fig. 1j's name list and both the figure's own marker axis and Supplementary Data 4. Counts here are keyed to the marker label, not the In-number.

2. **GSE243292's astrocyte subtypes are published — in a paper GEO does not link.** `datasets_ranking.md` credits this dataset with "microglia (7) & astrocyte subtypes", and the astrocyte object does ship in the deposit. Nguyen et al. 2020 never mention astrocyte subclustering, which makes the labels look orphaned. They are described in full by **Dai DL, Li M, Lee EB (2023), *Acta Neuropathol Commun* 11:127** — same lab, same 122,606 nuclei: protoplasmic (7,153), fibrous (4,184) and two doublet clusters (2,161 and 2,031), with PAGA pseudotime, 196 reactivity genes and ERBB4/NFIA protein validation. GEO lists only the 2020 paper and its correction, so this link is invisible from the deposit.

3. **GSE284141's 38 clusters are labelled after all.** `datasets_ranking.md` lists it as "**N** — 38 unlabelled clusters". The GEO objects are unlabelled, but all 38 clusters carry author-assigned names in Supplementary Information 2, with per-donor nuclei counts. The paper's own text names only 37 of them; `Smooth.musc` (830 nuclei) is never mentioned. Offsetting this, the paper runs **no statistical test of cell-type composition at all**, so there are no abundance changes to extract — only differential expression.

4. **GSE303823 is a DLB study, not an AD study.** It contributes only 4 AD donors against 4 controls, and most of its reported changes concern DLB and PDD. Every change in that table states which comparison it belongs to. Its headline AD claim (*MSR1* up in AD microglia) is not supported by its own supplementary DEG table, where AD microglia have a single retained DEG and *MSR1* is absent.

   Its apparent 87,470-vs-90,733 nuclei discrepancy is **not** a contradiction: Table S1's 'All cell types' column sums to 90,733 and its eight cell-type columns sum to 87,470. The net gap of 3,263 should not be read as unassigned nuclei: for 18 donors the total exceeds the cell-type sum (by 3,577 in all), but for DLB_2 and DLB_4 the cell-type columns exceed the donor's own total (by 12 and 302). The authors do not explain either. All eight published percentages reproduce against the 87,470 denominator.

## Provenance

Built from the converted papers and supplements in `papers/results/<GSE>/<slug>/` (`paper.md`, `supplement.md`, `ground_truth.md`) and the authors' supplementary workbooks in `papers/results/papers_and_sup/<GSE>/`. Values quoted from `.xlsx` supplements were read directly from those files.
