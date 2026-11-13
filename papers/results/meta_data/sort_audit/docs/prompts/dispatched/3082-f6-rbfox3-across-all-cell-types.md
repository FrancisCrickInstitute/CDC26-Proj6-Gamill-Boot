---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3082
dispatched: 2026-11-13T13:18Z
agent: general
description: F6: RBFOX3 across all cell types
background: True
follow_up_to: ses_e2b4757a3ffe9dBD3ov3Zb4VY1
---
Thank you for `rbfox3_by_subtype.tsv`. It landed before the comparison and was fixed before F5's result, which is what makes it useful.

Mrinal now asks: **how does NeuN (RBFOX3) expression relate to neurons and to other cell types?** Please extend the RBFOX3 work as follows, after or alongside what you are doing. Deliver (A) and (B) first.

## A. The spec 7.8 comparison with F5

F5's paired capture estimates are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/positive/headline_paired_subclass.tsv`. Use the rows with `source=cus`, `qc=g300`, `stratum=10x`, the columns `log2_rc` and `rc`, and the t and jackknife intervals; read `positive/REPORT.md`.

I took a quick look from the two small tables. Over 17 assessable subclasses:
- Spearman between your score and F5's log2 relative capture: 0.35, and 0.22 without chandelier;
- Pearson: 0.79, driven by chandelier (your rank 18 of 18, score −2.45, 5% detection at 1,000 counts; F5 relative capture 0.34);
- Pvalb is the obvious exception: rank 17 (−0.77) but captured at 0.95.

Those are my quick look, not results. Do the comparison properly, as spec 7.8 and R3 4.5 set it out:
- Say what the prespecified prediction was. Your table predates F5's result, so this is a confirmatory test of it, and should be reported as one.
- Use an interval that respects the structure of the data. Justify the choice: for example, resample donors in both the profile and the capture estimates, or at least subclasses.
- Report it with and without chandelier, and for interneurons alone.
- Report the expected share of a subclass's nuclei with zero RBFOX3 counts at 1,000 counts, against capture. That is closer to what a gate sees than mean CPM.
- Keep the caveat that transcript level is not NeuN protein (Chung 2021).
- Make a tidy table, `rbfox3_vs_capture.tsv`.

## B. RBFOX3 across all twelve broad classes

In unsorted material, per study:
- pooled CPM;
- centred log2 CPM relative to the neuronal mean, as in your subtype table;
- raw detection and detection at 1,000 counts;
- donor mean and SD;
- for each of the twelve broad classes, using the teams' labels.

Read classes through A13's definitive tables, not F1's provisional ones:
- tables: `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/label_to_class/` (`team_labels/`, `seaad_mtg/` and `panhuman_azimuth/`, each with a `label_to_class.tsv`; readers in `STATUS.md`);
- custom team: through `cus_cell_state`;
- SEA-AD: through the supertype;
- `Micro-PVM_1` maps to other myeloid (Mrinal's decision).

The question: how far below neurons do glia, vascular and immune cells sit? Is any non-neuronal class RBFOX3-positive often enough that a NeuN gate might let it through? Write `rbfox3_by_class.tsv`.

## C. GSE263468, sorted against unsorted, by class

In the paired 10x units, RBFOX3 per class in the sorted and the unsorted fraction, with the same measures. Two questions:
- Are the non-neuronal nuclei found in the NeuN-sorted fraction RBFOX3-higher than the same class in the unsorted fraction? That would suggest doublets, ambient RNA or misclassified neurons rather than true glia.
- Are the neurons that were sorted RBFOX3-higher than neurons of the same subclass left in the unsorted fraction?

Write `rbfox3_sorted_vs_unsorted.tsv`. Describe it; do not over-interpret it: sorting selects on protein, and the transcript is downstream.

## D. A per-cell file for F3

Write `results/sort_audit/fasttrack/profiles/rbfox3_per_cell.tsv.gz` on NEMO, one row per nucleus of all seven studies, with `cell_key`, the raw RBFOX3 count and the total count over the same genes you use for CPM. Say which in the README. F3 will cross-tabulate its per-cell statuses against it. This is cheap, so do it in the same job as (B) or (C) if that is convenient.

Copy each table back to `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/profiles/` as it exists, then add sections to `REPORT.md`. Your final message should lead with the answer to Mrinal's question in two or three plain sentences, then the numbers.
