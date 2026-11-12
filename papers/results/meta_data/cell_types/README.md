# Cell types reported by the top 4 ranked datasets

Published cell-type annotations for the four Tier 1 datasets in [`datasets_ranking.md`](../../../../datasets_ranking.md).

**These tables record only what the original authors identified and reported.** No clustering, annotation, label transfer or cell typing was performed here. Every cell number, proportion, effect size and p-value is transcribed from the paper, its figures or its supplementary tables. Nothing is inferred from the GEO objects.

| Rank | GSE | Study | File |
|---|---|---|---|
| 1 | GSE263468 | Dharshini et al. 2026, *Nat Commun* 17:2223 | [GSE263468_dharshini-2026.md](GSE263468_dharshini-2026.md) |
| 2 | GSE243292 | Nguyen et al. 2020, *Acta Neuropathol* 140:477–493 (+ 2023 correction) | [GSE243292_nguyen-2020.md](GSE243292_nguyen-2020.md) |
| 3 | GSE303823 | Chia et al. 2025, *Genome Med* 17:92 | [GSE303823_chia-2025.md](GSE303823_chia-2025.md) |
| 4 | GSE284141 | Farrell et al. 2025, *Acta Neuropathol* 149:49 | [GSE284141_farrell-2025.md](GSE284141_farrell-2025.md) |

Combined machine-readable version: [`cell_types_top4.tsv`](cell_types_top4.tsv).

## Summary

| | GSE263468 | GSE243292 | GSE303823 | GSE284141 |
|---|---|---|---|---|
| Region | BA9, BA7, BA17 | Frontal / DLPFC | Prefrontal (MFG) | Frontal (BA10) |
| Donors | 46 | 15 (all male) | 20 | 16 |
| Disease groups | Braak 0–VI, 3 pathology tiers | A−T− / A+T− / A+T+ | NCI / AD / DLB / PDD | HA / DSAD / EOAD |
| Nuclei (post-QC) | 424,528 | 122,606 | 87,470 assigned (90,733 total) | 89,649 |
| Major classes named | 7 | 7 | 8 | 11 |
| Subtypes named | 18 Ex + 19 In + 10 glial states | 4 microglial states (+3 discarded) | 10 neuronal + 1 microglial state | 38 clusters |
| Per-cell-type counts published? | **No** (one exception) | **Yes**, per sample | **Yes**, per donor and group | **Yes**, per donor and cluster |
| Composition statistics published? | Yes (scCODA + GLMM) | Yes (Fisher's exact, ARM only) | No (plots only) | **No** |

## How to read these tables

- **Label strings are verbatim**, including the authors' own typos and inconsistent capitalisation. Where a label is spelled differently between text, figure and supplement, all variants are given.
- **`not reported`** means the paper gives no number for that cell type. It does not mean zero.
- **`no change reported`** means the authors describe no disease-related change for that cell type. It does not mean they tested and found nothing — in most cases no test was run.
- **`[D]` marks a derived value**, summed from the authors' own published per-donor or per-sample counts. Derived totals are given only where the component numbers are published; they are never used to create a figure the authors did not support.
- Findings from **other people's datasets** that these papers re-analysed or compared against are excluded from the cell-type tables and noted separately.

## Four things worth knowing before using these labels

1. **GSE263468 publishes almost no per-cluster cell numbers.** It has the richest annotation of the four — 47 named populations — but the only per-cluster count anywhere in the paper is Ex5 in BA9 (7,943 nuclei, 4.36% of 182,140 excitatory). Per-cluster counts exist only inside Supplementary Data 4. Its disease analyses cover BA9 and BA17 only; BA7 contributes nuclei but no comparison.

2. **GSE243292's astrocyte subtypes are not in the paper.** `datasets_ranking.md` lists this dataset as having "microglia (7) & astrocyte subtypes". The microglial subclustering is published (7 subclusters, 4 retained). The astrocyte subset object ships in the GEO deposit, but **Nguyen et al. describe no astrocyte subclustering anywhere** — no subtype names, no counts, no DE analysis. Those labels have no published description to validate against.

3. **GSE284141's 38 clusters are labelled after all.** `datasets_ranking.md` lists it as "**N** — 38 unlabelled clusters". The GEO objects are unlabelled, but all 38 clusters carry author-assigned names in Supplementary Information 2, with per-donor nuclei counts. The paper's own text names only 37 of them; `Smooth.musc` (830 nuclei) is never mentioned. Offsetting this, the paper runs **no statistical test of cell-type composition at all**, so there are no abundance changes to extract — only differential expression.

4. **GSE303823 is a DLB study, not an AD study.** It contributes only 4 AD donors against 4 controls, and most of its reported changes concern DLB and PDD. Every change in that table states which comparison it belongs to. Its headline AD claim (*MSR1* up in AD microglia) is not supported by its own supplementary DEG table, where AD microglia have a single retained DEG and *MSR1* is absent.

   Its apparent 87,470-vs-90,733 nuclei discrepancy is **not** a contradiction: Table S1's per-sample totals sum to 90,733, its eight cell-type columns sum to 87,470, and 3,263 nuclei are simply unassigned to any cell type. All eight published percentages reproduce against the 87,470 denominator.

## Provenance

Built from the converted papers and supplements in `papers/results/<GSE>/<slug>/` (`paper.md`, `supplement.md`, `ground_truth.md`) and the authors' supplementary workbooks in `papers/results/papers_and_sup/<GSE>/`. Values quoted from `.xlsx` supplements were read directly from those files.
