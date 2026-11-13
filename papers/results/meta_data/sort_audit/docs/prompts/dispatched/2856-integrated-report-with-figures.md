---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2856
dispatched: 2026-11-13T13:08Z
agent: general
description: Integrated report with figures
background: True
follow_up_to: 
---
You are writing the integrated report of a fast-track analysis for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. He wants it, with figures, as soon as possible. Several analyses are finished; four are still running and will be added as they land. Start now with what exists.

## What the work is

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` (two pages) and `docs/plan/2026-11-13-fasttrack.md` (the fast-track plan, with the statistics in section 4). In short: seven public single-nucleus RNA-seq studies of Alzheimer's brain, two of them containing sorted material (GSE263468: NeuN-sorted neuronal nuclei beside unsorted nuclei from the same donors; GSE327289: a depletion sort followed by the authors' own selection). Three questions:

1. **The mapping.** For each cell of a paper, what does the paper say it is, and what does each cell typing say it is? Then the distributions of where each paper-defined population went, and per-class Jaccard indices with donor-level jackknife intervals. Mrinal's emphasis: the cell-by-cell mapping is the core result and everything else sits on top of it. The teams' labels are the primary comparison wherever they exist; ours (Pan-human Azimuth for the four Tier 1 studies, per-cell MapMyCells for GSE263468) are secondary, and the only ones made without access to metadata.
2. **The negative sort test.** Does the NeuN-sorted fraction contain cells that are not neurons, how many, how sure are we?
3. **The positive sort test.** Did the sort capture every kind of neuron evenly?

## What is finished, and where

Everything below is under `/Users/mj/Documents/Opencode/cdc26-sort-audit/`. Read each `REPORT.md` or `README.md` in full; the hand-back messages, which summarise them, are in `docs/handbacks/` (the most recent file per agent).

| Analysis | Folder | State |
|---|---|---|
| F1: every existing label harvested into one per-cell table (891,195 nuclei, 65 columns) | `fasttrack/harvest/` (`README.md`, `match_counts.tsv`, `dropped_cells_profile.tsv`, `vocab_to_class.tsv`) | Done |
| F2: per-cell MapMyCells labels for all GSE263468 nuclei, with an independence check | `fasttrack/mmc_gse263468/` (`REPORT.md`) | Done |
| F5: the positive sort test | `fasttrack/positive/` (`REPORT.md`, `RULES.md`, `headline_paired_subclass.tsv` and other tables) | Done |
| F7: per-cell marker evidence and panel pruning | `fasttrack/evidence/` (`README.md`, `panel_used.tsv`) | Done |
| The Pan-human Azimuth run | `code/nemo/azimuth_panhuman/` (`README.md`, `combined/`) and `code/README.md` | Done |
| The `celltype-concordance` skill's validation (interval coverage simulation) | `docs/handbacks/` (file containing `finish-celltype-concordance`) and `code/skills/celltype-concordance/validation/` | Done |
| F3: the negative sort test | `fasttrack/negative/` | Running |
| F4: the cell-by-cell mapping, distributions and Jaccard | `fasttrack/concordance/` | Running |
| F6: expression-profile comparison and the RBFOX3 marker ranking | `fasttrack/profiles/` | Running |
| F8: the label-free neighbourhood check of F5's chandelier finding | `fasttrack/neighbourhood/` | Running |
| Label-to-class tables (definitive mappings of each vocabulary to twelve broad classes) | `decisions/label_to_class/`, `decisions/author_labels/` | Running |

Small result tables are in those local folders. Where a table you need for a figure is only on NEMO (same folder names under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/`), copy it with `scp` or `rsync` over `ssh nemo`. Read only; never write anywhere on NEMO except a folder of your own, `results/sort_audit/fasttrack/report/`, if you need a job. Two rules: never read, list, open or copy `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx` without asking Mrinal; and do not write in `analyses/` (locally or on NEMO), which belongs to a second session.

## What to make

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/report/`:

- `REPORT.md`: the integrated report.
- `figures/`: each figure as PNG (300 dpi) and SVG, made by a script in `figures/scripts/` that reads only the result tables (copy the tables it reads into `report/data/` so the figures can be rebuilt from the report folder alone).
- `report/README.md`: how to rebuild the figures, and which analysis each number comes from.

**Structure of `REPORT.md`:**

1. **Summary**: half a page. The findings, each with its number, interval and denominator, in plain words, and what is not yet settled.
2. **Data and labels**: the seven studies, what was sorted, which labellings exist for which cells, how many cells each team's quality control dropped.
3. **The cell-by-cell mapping**: what each paper's populations were called, per study; the transition distributions; per-class Jaccard with intervals; kappa, ARI and AMI.
4. **The negative sort test** (GSE263468's NeuN-sorted fraction; GSE327289 in its limited form).
5. **The positive sort test** (paired; then against the pool, and why the pool alone misleads; the label-free check; the profile comparison and the marker).
6. **What these results do and do not show**: non-blind team labels, cluster smoothing, cells lost to quality control, the gene gaps in GSE263468, Drop-seq depth, what was left out (for example the mixed model), and every caveat the analyses raised.
7. **Methods in brief and provenance**: the statistics (section 4 of the fast-track plan), the tools and versions, the NEMO job IDs, where each script is.

**Figures to aim for** (adapt to what the data allow; a clear simple figure beats an ambitious one):

1. Overview: studies by labelling source, shaded by the share of cells labelled, with sort fractions marked.
2. The mapping: for each Tier 1 study, a row-normalised heatmap of the authors' labels against a team's labels, and an alluvial (Sankey) plot for GSE263468 from the authors' major classes to the teams' and our labels.
3. Per-class Jaccard: a forest plot per study and labelling, with the jackknife and Wilson intervals and the 0.75 verdict line.
4. Negative test: the composition of the NeuN-sorted fraction by labelling, the off-target share with its interval, the within-donor sorted-to-unsorted ratio, the per-cell statuses.
5. Positive test: the positive control (depletion per glial class); relative capture per subclass as a forest plot with the twofold margin; the pool comparison set beside the paired result, showing the four study effects against the one sort effect; capture by pathology group.
6. The label-free check and the profile comparison, when they land.

## How to work

- **Speed matters, and so does correctness.** Write the sections whose analyses are done first (2, 5, and the parts of 7 that are known), make their figures, and write `REPORT.md` with clearly marked placeholders ("Pending: F3, negative sort test") for the rest. Then fill each section as its analysis finishes; I will send you a message each time one does. Check the folders yourself too.
- **Every number in the report must come from a file**, and the report says which. Do not round in a way that changes a conclusion, and do not state anything more confidently than the analysis that produced it. Where analyses disagree, say so.
- Plotting from small tables runs on this Mac; use `uv` with a throwaway environment (matplotlib, pandas, numpy; a Sankey can be drawn with matplotlib alone). If a figure needs per-cell data from NEMO, run that as a short job in your NEMO folder and copy back only the small result.
- Plain, precise English; tables for numbers; no jargon a biologist on the team would not use without explanation. Each figure has a caption that says what it shows and how to read it.

Your final message (when I tell you all analyses are in, or when you have done everything you can) gives the path of the report, the list of figures, the headline findings as the report states them, and anything you could not do.
