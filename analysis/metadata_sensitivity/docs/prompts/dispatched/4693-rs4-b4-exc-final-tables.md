---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4693
dispatched: 2026-11-13T16:06Z
agent: general
description: RS4: B4 exc final tables
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
B4's excGSE263468 results are now final at 100 subsets per half, and B4 has applied the review (report section 9; version 1 is under `superseded/`).

**Verdicts:** every testable half holds in arm H. Arm H is the only primary arm, with U shown beside it.
- **Age < 72 y** is reported as not a result. It holds in H (p 0.040) but is unresolved, because its Clopper–Pearson interval straddles 0.025. In U it crosses the line (p 0.020).
- **Each p now has a Clopper–Pearson interval.** Unresolved in H: age ≥ 72, age < 72, PMI ≥ 26.5 h.
- **Cell-number adjustment** (post hoc, `adjusted_percentiles.tsv`): age ≥ 72 is re-read as a cell-number effect. The ε4-carrier half falls to the 3rd–5th percentile on kNN, still above the cut-off.
- **Seed ceiling** (final): custom AMI 0.886 between seeds, with 3–6 of 40 clusters dissolving.
- **New finding:** leaving out GSE138852 or GSE327289 enlarges the HVG source set from 9.6k to 16–26k genes. That explains most of the neighbourhood loss in the not-separable halves.

**New columns and files:**
- `headline.tsv` gains `*_tail_ci` and `cp_label_H/U`.
- New files: `null_covariates.tsv`, `adjusted_percentiles.tsv`, `run_covariates.tsv`, and `headline_libmatch.tsv` (ALL only).

**ALL:** expected around 16:40–17:00 UTC.
- The library flags are now judged against a library-type-stratified null, with sort judged within neurons (`methods.md` §1.8).
- The "sorted" half is relabelled "GSE263468 NeuN+ libraries + all of GSE327289".

Update section 4 from B4's final excGSE263468 tables and report now. Drop the review overrides (§ marks) that B4's own verdicts now carry, and keep ALL pending. When `assemble.py` fills cleanly, tell BR. When B4's ALL tables land, I'll message you again.
