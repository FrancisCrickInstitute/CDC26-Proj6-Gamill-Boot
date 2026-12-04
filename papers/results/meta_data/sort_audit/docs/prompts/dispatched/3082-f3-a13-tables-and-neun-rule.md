---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3082
dispatched: 2026-11-13T13:18Z
agent: general
description: F3: A13 tables and NeuN rule
background: True
follow_up_to: ses_e2b480474ffeOgsYSCgUc1vZ2j
---
Three updates; carry on.

## 1. Use A13's label-to-class tables

The definitive tables have landed under `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/label_to_class/` (`panhuman_azimuth/`, `seaad_mtg/` and `team_labels/`, each with `label_to_class.tsv` and `DECISION.md`; also read `STATUS.md` and `differences_summary.md`). Use them instead of F1's provisional `vocab_to_class.tsv`.

**Readers (contract C8):**
- The deepest label that maps to one of the twelve classes wins. An `outside_vocabulary` label at a deep level is not a veto: the reader moves up to the parent.
- **SEA-AD:** read through the supertype (`cus_mmc_supertype` in F1's table).
- **Custom team:** read through `cus_cell_state`, falling back to `cus_cell_type`.

**Mrinal's decision:** SEA-AD `Micro-PVM_1` maps to other myeloid.

The changes are mostly among microglia, perivascular macrophages and generic Azimuth myeloid labels: an Azimuth path that stops at `Macrophage` or `Myeloid cell` is now outside, not other myeloid. If you have already computed results, rerun them with the new tables. Keep the old ones in a subfolder named `f1_provisional/` and say what moved.

## 2. Mrinal's rule for the NeuN gate

A nucleus labelled as a neuron but neither excitatory nor inhibitory counts as **on-target** in the NeuN-sorted fraction, never as off-target. This covers, for example, Azimuth `Neuron`, `Neuron of brain` or `Miscellaneous neuron`, and the teams' unresolved neurons. It stays `outside_vocabulary` for the class Jaccard, which is F4's concern, not yours. Report how many sorted nuclei the rule affects, per labelling.

## 3. RBFOX3 per cell, coming from F6

Mrinal asked how NeuN (RBFOX3) expression relates to neurons and other cell types, so F6 is writing per-cell RBFOX3 counts for all nuclei to `results/sort_audit/fasttrack/profiles/rbfox3_per_cell.tsv.gz` (`cell_key`, raw RBFOX3 count, total counts).

When that file appears, add one tidy table to your outputs: your per-cell statuses in the NeuN-sorted fraction, cross-tabulated against RBFOX3 detection. Give the share with at least one count, and the expected share at 1,000 counts if you can. The question it answers: are the off-target nuclei that got through the sort RBFOX3-negative, as true glia should be, or RBFOX3-positive, as doublets or misclassified neurons would be?

Your core tables come first, as before.
