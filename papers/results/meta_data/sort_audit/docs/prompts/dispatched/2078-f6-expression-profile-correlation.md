---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F6 expression profile correlation
background: True
follow_up_to: 
---
You are agent F6 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is what he calls the correlation mapper: **are the neurons recovered by sorting the same, in expression, as the neurons picked out computationally from unsorted data, subtype by subtype?**

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full. Then `docs/context/project-context.md`, `docs/spec/2026-11-13-sort-audit-design.md` section 7.9 (your specification) with 7.1 and 4.4, and `docs/research/R3-positive-sort-methods.md` sections 4.4 and 6 (the research behind it). Spec 7.9 explains why this is a check that a label means the same thing on both sides and not, by itself, evidence that a sort was complete: say that in your report too.

## What to compute

Cell labels and metadata come from the table F1 is writing (brief section 3). Subtype labels: the custom team's per-cell MapMyCells subclasses (`cus_mmc_subclass`) for neurons; broad classes for the rest. Raw counts come from the per-study prepared objects `results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad` (raw integer counts in `X`, Ensembl IDs in the `var` index, `var['symbol']`). While you wait for `harvest/READY`, write and test your code on synthetic data, and you may already compute per-cell sums per library from the counts, which need no labels.

Follow the eight steps and the report of R3 section 6, as spec 7.9 summarises them:

1. Sums of raw counts per study, donor and subtype (pseudobulks), streaming each object in row chunks, never holding a dense matrix of cells.
2. Depth made equal by binomial thinning to a common total, repeated and averaged.
3. Genes measured in every study involved and detected above a floor in each; minus mitochondrial, ribosomal and sex-linked genes, the sort marker *RBFOX3*, and genes marking non-neuronal classes. Discriminating genes chosen from the unsorted studies only, one study left out in turn. GSE263468 has genes that are barely detected because of how its authors counted reads (spec 4.4); the detection floor per study must catch them, and the report lists what was dropped.
4. Centring within study, kept only if it raises same-subtype agreement between unsorted studies relative to the floor (report the check either way).
5. Spearman correlation between every subtype on one side and every subtype on the other.
6. Baselines from the unsorted studies alone: ceiling (two halves of one study's donors), normal range (same subtype between studies), floor (different subtypes).
7. Donor-level values and a delete-one-donor jackknife interval for each matched pair.
8. Genes that differ, flagged against the range seen between unsorted studies, grouped by likely cause.

The comparisons, in order of importance:

- **Within GSE263468**: sorted against unsorted nuclei of the same donors, subtype by subtype. This is the cleanest view of what the sort alone does to a profile.
- **Sorted GSE263468 neurons against each unsorted study's neurons**, placed among the unsorted studies' own pairwise similarities.

Also compute, for the positive test's marker prediction (spec 7.8), the depth-adjusted *RBFOX3* expression of each neuronal subtype in the unsorted material only, as a ranking, with its detection rate per study. Write it to `rbfox3_by_subtype.tsv`; agent F5 will use it.

## Rules

Fix every threshold before you look at what it affects, and write it at the top of your report. Run the real work as jobs on NEMO in `results/sort_audit/fasttrack/profiles/`; up to 16 CPUs and 128 GB per job; GSE263468's object is 4.3 GB with about 870 million non-zero counts. Keep scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/profiles/`; write `REPORT.md` there and on NEMO, tables beside it.

Your final message leads with a table per neuronal subtype: its best match on the other side and whether it is mutual, the similarity with its interval, where that sits between floor and ceiling, and the verdict (matches, matches with a shift, does not match). Then the genes that differ most, by cause. Then what you ran, what you inferred, and what was left out.
