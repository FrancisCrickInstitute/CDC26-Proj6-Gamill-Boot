---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F3 negative sort test
background: True
follow_up_to: 
---
You are agent F3 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is the first scientific answer he is waiting for: **does the NeuN-sorted fraction of GSE263468 contain cells that are not neurons, how many, and how sure can we be?** And the same, in its limited form, for GSE327289.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full. Then `docs/context/project-context.md`, `docs/spec/2026-11-13-sort-audit-design.md` section 6 (the negative test as designed) and sections 2 and 3.1, and `docs/research/R2-negative-sort-methods.md` (the research behind it, with the formulas). Work as a careful single-cell statistician.

## The situation

The full design in spec section 6 assumes blind labels from two classifiers and per-cell marker evidence. The fast track uses the labels that already exist (fast-track brief, section 1), so you implement as much of section 6 as those labels and the per-cell counts support, and you say exactly what is left out. Your input is the table F1 is writing (brief section 3). Start by writing and testing your code on a synthetic table in that format while you wait for `harvest/READY`.

## What to compute

For the NeuN-sorted fraction of GSE263468, separately for each labelling (our Azimuth labels; the custom team's per-cell MapMyCells labels; the custom team's curated labels; fable5.1's; clawbio's if present; the authors'), on both denominators and by chemistry:

1. **Composition.** The share of each of the twelve broad classes, and the off-target share (everything that is not a neuron class, with `outside_vocabulary` reported separately, never silently counted as on- or off-target).
2. **Intervals** as section 4 of the brief prescribes: Korn-Graubard and Wilson on the design-adjusted effective sample size; donor-level statements where nothing is observed or where off-target cells are concentrated in a few donors (report the share contributed by the top donor); the leave-one-donor-out range.
3. **Sorted against unsorted within donor.** For donors with both fractions, the ratio of the off-target share in sorted to unsorted nuclei, per class, with a t interval on its logarithm across donors. This is the positive control of spec 6.8: the sorted fraction must be at least tenfold lower. Report whether each labelling passes.
4. **A false-positive floor**, as spec 6.6 item 2 defines it, from the unsorted nuclei of the same study: among nuclei the authors labelled as neurons, the share a given labelling calls non-neuronal, per donor; the floor is the 95th percentile across donors. Then whether each off-target class in the sorted fraction exceeds its floor.
5. **Agreement between labellings on the off-target cells themselves.** Of the cells one labelling calls off-target in the sorted fraction, how many does each other labelling also call off-target, and the same class? Cells that several independent routes agree on are the strongest candidates for real contamination. Our Azimuth labels and the per-cell MapMyCells labels are the two that used no metadata; give their agreement its own line.
6. **What the off-target cells look like**, from the count-derived columns: counts and genes per cell against neurons of the same libraries and against the same class in the unsorted fraction. Doublets carry more counts; low-quality nuclei fewer. If F1 has not added those columns, say so.
7. **Detection calls** by spec 6.7, as far as they can be applied: rule 1 (above the floor), rule 2 (at least 30 cells, 50 to quote a fraction), rule 4 (two labellings agree); rule 3 needs expression and is not run. "In k of D donors."

For GSE327289 the deposit is the authors' own selection of vascular and immune nuclei (spec 3.1). Report the composition by each labelling, the share outside that target set, and the same intervals. Say plainly that this tests the authors' selection, not the sort.

## Rules

Fix every threshold before you look at the number it affects, and write it at the top of your report. Two things are known in advance and are not results: the authors' own labels put 0.86% of the sorted nuclei outside neurons (R1), and our Azimuth run put 1.6% outside neurons. Your job is the intervals, the per-class breakdown, the floor, the agreement and the caveats around those numbers. Run the real analysis as jobs on NEMO in `results/sort_audit/fasttrack/negative/`; keep scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/negative/`; write `REPORT.md` there and on NEMO.

Your final message leads with a table: per labelling, the off-target share of the NeuN-sorted fraction with its Korn-Graubard interval, the within-donor sorted-to-unsorted ratio, and which off-target classes clear the detection rules. Then the GSE327289 result. Then what you ran, what you inferred, and what was left out.
