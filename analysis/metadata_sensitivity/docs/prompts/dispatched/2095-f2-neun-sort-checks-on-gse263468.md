---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2095
dispatched: 2026-11-13T11:48Z
agent: general
description: F2 NeuN sort checks on GSE263468
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute, on a project about how far single-cell cell-type labels can be trusted. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, before anything else. The second file has the datasets, paths, shared definitions and the rules for working on the cluster (NEMO); it is binding.

Your task is **F2: a first answer, from the labels that already exist, on what GSE263468's NeuN sort let in and what it left out.** Four other agents start at the same time on related tasks.

## Background you need

GSE263468 deposited 424,528 nuclei from 46 donors: 259,454 from libraries sorted for the neuronal marker NeuN, and 165,074 from libraries of unsorted nuclei, from 41 of the same donors, through the same sorter. That pairing makes it the one dataset where a sort can be compared with no sort in the same people. The project's design for the two tests is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`: section 6 (the negative test: what off-target cells got in, with what confidence) and section 7 (the positive test: did the sort capture neuronal subtypes evenly), with the reasoning in `docs/research/R2-negative-sort-methods.md` and `R3-positive-sort-methods.md`. That design is for a blind pipeline still being built. Yours is a quick version on existing labels: follow its statistics, skip its machinery, and say clearly that the labels used were not made blind.

## What to do

1. **Labels.** Our Pan-human Azimuth labels cover every nucleus of GSE263468. Find which teams' pooled ALL objects also label its NeuN-sorted nuclei, and with what (the custom team ran MapMyCells against the SEA-AD taxonomy, which gives neuronal subclasses). Mrinal believes the sorted nuclei may not have been typed; check, per pipeline, how many of the 259,454 have a label. If some sorted nuclei have no label from any source, label them with Pan-human Azimuth using the environment and scripts of the earlier run (`results/azimuth_panhuman/`, our folder; copy scripts into yours, do not write there).
2. **Negative test, quick version.** For each label source (each pipeline, and the authors' own labels), the fraction of sorted nuclei that are not neurons, overall and per class, by chemistry. Put a donor-level interval on it: Korn-Graubard (Clopper-Pearson on the design-adjusted effective sample size) with Wilson beside it, per spec 6.5, including its two fallbacks (none observed; concentrated in few donors). Then the per-donor ratio of each class's fraction in sorted against unsorted nuclei, with a t interval on the log scale across donors. Pass line for the method itself (spec 6.8): the off-target fraction in sorted nuclei at least ten times lower than in unsorted nuclei of the same donors.
3. **Positive test, quick version.** Among neurons only, compare subtype composition in sorted against unsorted nuclei of the same donor, region and chemistry (spec 7.5): per subtype, the paired difference in centred log-ratio share, averaged within donor, then a t interval across donors; relative capture against the abundance-weighted median subtype; verdicts captured, depleted or inconclusive against a twofold margin, with Benjamini-Hochberg adjustment within a label level. 10x units are primary; Drop-seq units are reported beside them. Do it for each subtype vocabulary available (the authors' 51 subtypes, MapMyCells subclasses, Azimuth's deeper levels). Then the subtype presence lists for the two fractions and their Jaccard index with a leave-one-donor-out interval (spec 7.10).
4. **Against the pool, descriptively.** The same neuronal compositions for the unsorted studies of the excGSE263468 pool, on one plot, with no significance claim (spec 7.6).

The R3 report notes that whether each of the 82 donor-region-chemistry units is one suspension and one sorting session is unconfirmed; check what the sample tables say.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/neun_sort_existing_labels/`: `report.md` leading with two tables (off-target fraction in sorted nuclei per label source, with intervals; subtypes judged depleted or inconclusive), then the details, figures and every table behind them. Large tables stay on NEMO in `results/sort_audit/analyses/neun_sort_existing_labels/`.

Your final message: the two headline tables; whether the pass line was met; how much the answer depends on which labels are used; what is provisional and why.
