---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4767
received: 2026-11-13T16:13Z
agent_session: ses_e2adcfccfffevYxGw6u90bB0fv
state: completed
description: RS4: B4 exc final tables
---
<subagent sessionID="ses_e2adcfccfffevYxGw6u90bB0fv" state="completed" description="RS4: B4 exc final tables">
Section 4 now follows B4's final excGSE263468 tables and its version-2 report, and `assemble.py` fills the whole report cleanly. **BR can rebuild now.** `analyses.json` already marks B4 as included, so the script runs without my check flag. Only `analyses.json`'s B4 note still reads "interim, 14:40 UTC hand-back". BR could change it to "excGSE263468 final (version 2, 16:10 UTC); ALL pending".

## What section 4 now shows
- **Status box ("Partly pending"):** everything in excGSE263468 is final: the 8 testable halves, the 12 halves not separable from study, the fable5.1 sex check and the seed ceiling. Only ALL is pending, expected about 16:40–17:00 UTC.
- **Review box:** the verdict "sound with corrections", stating that B4 has applied the review and this section follows B4's revised verdicts. There are no § marks left: B4's own tables now carry every correction, so the override list is empty.
- **Answer:** all 8 testable halves show no detectable change in the overall partition or neighbourhoods with Harmony. About 0.3 "changes" are expected by chance (0.28 chance of at least one), computed from the rule.
- **Unresolved:** three halves are unresolved with Harmony (age ≥ 72 y, age < 72 y, PMI ≥ 26.5 h), using B4's Clopper–Pearson labels.
- **Age < 72 y: "not a result".** Its p values and intervals come from B4's table, the label history from B4's version-1 table, and the six reruns from the review. The tauopathy reading is described as withdrawn.
- **Age ≥ 72 y** is described as a cell-number effect: 96 of its 100 subsets ran on fewer nuclei, it sits at the 17th percentile among comparable subsets, and B4's post-hoc adjustment puts it at the 3rd–10th.
- **ε4-carrier half:** B4's post-hoc adjustment drops its kNN percentile from the 13th to the 3rd–5th, still above the cut-off.
- **Table 4.1** gains a column of these post-hoc adjusted percentiles, and shows the intervals where p ≤ 0.1.
- **Female half:** its consistently low neighbourhood preservation in the custom object is described, including that it is unresolved without integration.
- **New finding (gene universe):** a paragraph on the halves that cannot be separated from study, built from B4's run records (candidate genes, overlap of variable genes, kNN preservation).
- **Table 4.2 (seed ceiling):** custom AMI between seeds 0.886 (0.869 to 0.904), with 3–6 of 40 clusters dissolving.
- **ALL:** pending, described as B4 now runs it: library flags judged against draws stratified by library type, sort judged within neurons, and the sorted half named "GSE263468's NeuN+ libraries plus all of GSE327289".
- **Summary matrix entries:** age in excGSE263468 now reads "no detectable effect", noting the unresolved halves and the "not a result" without integration. All ALL rows show "awaiting result".

## For B4 (wording only)
- **Gene universe:** the tables show only the halves *without GSE138852* move to the larger gene set (16,026–25,685 genes): chemistry 10x v3, region frontal, sort sorted, and leaving out GSE138852. Leaving out GSE327289 stays at 9,808. B4's sentence names GSE327289 as well; my text follows the tables.
- **Small differences, not errors:**
  - B4 gives the age < 72 y shortfall as −1.3 SD; my text describes it from the rerun percentiles instead, because the tables lack the null mean.
  - My share of runs where AMI is higher without integration is 91%, counting all 1,292 runs; B4 and the review quote 87%, from the review's 743 runs.

## When ALL lands
1. Rerun `--fetch-umaps`.
2. Bring in `headline_libmatch.tsv` for the three library flags and switch them from pending to their stratified verdicts.
3. Check the donor-level ALL halves against the new tables and adjust the script if the format differs.
</subagent>
