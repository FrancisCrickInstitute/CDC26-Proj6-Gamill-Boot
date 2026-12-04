---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3313
received: 2026-11-13T13:36Z
agent_session: ses_e2b47ca30ffe6FnaN1wuc9aEvo
state: completed
description: F4 rerun with A13 tables
---
<subagent sessionID="ses_e2b47ca30ffe6FnaN1wuc9aEvo" state="completed" description="F4 rerun with A13 tables">
I've rerun the mapping and every downstream table on A13's definitive label-to-class tables (NEMO job 63973402, 3 min 19 s). Almost nothing moved, except GSE327289's perivascular macrophages and one Drop-seq check that F5 should redo. All 18 tests pass locally (16 old, plus 2 for the A13 class-table reading).

## What changed

**Cells whose class changed:**

| Labelling | Cells | Change |
|---|---|---|
| custom per-cell MapMyCells | 6,702 | microglia → other myeloid (SEA-AD supertype `Micro-PVM_1`); 5,773 of them in GSE327289 |
| Azimuth (ours) | 2,011 | 1,962 other myeloid → outside (labels that stop at a generic macrophage or myeloid term); 49 outside → a class (27 lymphoid, 20 endothelial, 2 fibroblast) |
| F2 MapMyCells | 212 | microglia → other myeloid, all in GSE263468 |
| custom curated | 154 | microglia → other myeloid (its `cell_state` "Perivascular macrophage") |
| fable5.1, clawbio, authors | 0 | — |

Every label in every source was found in A13's tables, and the authors' classes match F1's for every cell. Another 1,909 Azimuth cells only switched reason ("outside the vocabulary" to "unplaced"); both are unresolved, so I didn't count them as changes. clawbio keeps F1's classes because A13 has no table for it.

**Q1, GSE327289's 7,240 perivascular macrophages:** how many the authors and each labelling now both call other myeloid.

| Labelling | Before | Now | Where most of the rest go now |
|---|---|---|---|
| custom curated | 0 | 154 (2.1%) | 6,975 to microglia, because its `cell_state` "Microglia" holds them |
| custom per-cell MapMyCells | 42 | 5,738 (79.3%) | 1,367 to microglia |
| fable5.1 | 3,498 | 3,498 (48.3%) | 3,371 to microglia |

For custom MapMyCells this class goes from discordant (Jaccard 0.42) to concordant, 0.990 [0.984, 0.994].

**Q2, GSE263468 cells that change class, NeuN-sorted / unsorted:**
- custom curated, fable5.1, clawbio: 0 / 0
- custom MapMyCells: 18 / 165
- F2 MapMyCells: 30 / 182
- Azimuth: 41 / 990

For F5's microglia positive control, I compared three ways of reading F2's MapMyCells labels. The figure is a simple unsorted-over-sorted share ratio, not F5's donor-level estimator:

| Reading | 10x | Drop-seq |
|---|---|---|
| subclass only | 31.4 | **10.3** |
| F1 provisional | 32.2 | 17.7 |
| A13 (supertype) | 33.9 | 21.0 |

On 10x every reading clears the tenfold pass line comfortably. On Drop-seq a subclass-only reading sits right at it, because Monocyte and Lymphocyte supertypes in low-depth sorted nuclei inflate the sorted count. **If F5 read MapMyCells by subclass alone, its Drop-seq microglia check needs redoing with the supertype reading.**

**Q3, did headlines or verdicts change?**
- **Headline pooled Jaccard and kappa (cells both label):** only GSE327289 moved by more than 0.001. custom curated went 0.957 → 0.954 and custom MapMyCells 0.993 → 0.994. GSE263468 is unchanged at three decimals.
- **Verdicts at the hand-back level (whole study, cells both label):** three changed, all GSE327289 other myeloid:
  - custom MapMyCells: discordant → concordant.
  - custom curated: not comparable → inconclusive.
  - best available label: discordant → inconclusive.
- **Verdicts elsewhere (all-cells denominator or subsets):** 11 more changed. They are microglia shifts of about 0.03–0.04 in Drop-seq and GSE284141, plus four rows that only change because other myeloid now appears in a small subset.
- **One all-cells number looks alarming but isn't:** custom curated on GSE327289 drops 0.850 → 0.688. Its 154 macrophage cells make "other myeloid" a class both sides now use, so the authors' macrophages that it calls microglia now count against it. custom MapMyCells on the same denominator rises 0.753 → 0.908.
- **Pairwise contrasts:** no conclusion changed on the cells both labellings share; three changed on all cells.
- **Teams agreeing with each other on GSE327289:** 76.7% → 70.8% of cells.

Every other finding in the hand-back stands. The curated teams still agree almost perfectly with the authors on cortex. Our blind Azimuth still trails them slightly there and still leads on GSE303823's striatal neurons. GSE263468's vascular classes are still discordant everywhere.

**What I did:**
- **Preserved the old results:** on the Mac I moved them to `f1_provisional/`. On NEMO I copied them there instead, because the team rule forbids `mv` on the share; `runs/real_r1/` is left in place.
- **Read the classes:** the mapping now applies A13's reading rules for each source. Each cell also keeps its old class, so every change traces back to a row of the mapping.
- **Not done:** I didn't recheck F5's donor-level estimator myself, only the simple ratio above.
- **META_DATA.xlsx:** never touched.

Everything is in `cdc26-sort-audit/fasttrack/concordance/` and the NEMO folder, with the same file names as before. Start with:
- `REPORT.md` (section 0 covers what moved)
- `diff_vs_f1_provisional.tsv`
- `diff_summary_vs_f1_provisional.tsv`
- `class_changes.tsv`
- `microglia_readings.tsv`
</subagent>
