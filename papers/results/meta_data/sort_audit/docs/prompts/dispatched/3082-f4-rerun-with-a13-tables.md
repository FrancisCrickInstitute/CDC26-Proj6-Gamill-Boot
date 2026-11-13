---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3082
dispatched: 2026-11-13T13:18Z
agent: general
description: F4 rerun with A13 tables
background: True
follow_up_to: ses_e2b47ca30ffe6FnaN1wuc9aEvo
---
Thank you; your report was clear. One rerun is needed: the definitive label-to-class tables (A13) have landed and differ from F1's provisional ones, mostly for microglia, perivascular macrophages and generic Azimuth myeloid labels. Mrinal has settled the open questions.

## The tables

Under `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/`. Read `label_to_class/STATUS.md`, `label_to_class/differences_summary.md`, and each `DECISION.md`.
- `label_to_class/panhuman_azimuth/label_to_class.tsv`
- `label_to_class/seaad_mtg/label_to_class.tsv`
- `label_to_class/team_labels/label_to_class.tsv` (custom and fable5.1)
- `author_labels/author_labels.tsv` (no class differs from F1)

**Readers (contract C8):**
- The deepest label that maps to one of the twelve classes wins. An `outside_vocabulary` label at a deep level is not a veto: the reader moves up to the parent.
- **SEA-AD:** read through the supertype (`cus_mmc_supertype`, column 23 of F1's table; F2's supertype for its labels), because the subclasses `VLMC` and `Microglia-PVM` span classes.
- **Custom team:** read through `cus_cell_state` (column 47; it exists in F1's version 2, whatever A13 says), falling back to `cus_cell_type`.
- **fable5.1:** `Microglia (PVM-like…)` maps outside in `cell_type` and `cell_type_fine`, so the cell takes fable's coarser label.

**Mrinal's decisions:**
1. SEA-AD `Micro-PVM_1` maps to other myeloid.
2. Labels from other tissues do not veto: the parent decides (C8 as written).
3. Neurons with no excitatory or inhibitory label stay `outside_vocabulary` for your Jaccard. They count as on-target only in F3's negative test, which is not your concern.

## What to do

1. Move the current results into `concordance/f1_provisional/`, locally and on NEMO, with a one-line README. Then rerun the mapping and every downstream table with A13's tables. Same rules, same intervals, same file names.
2. Write a tidy `diff_vs_f1_provisional.tsv`: per study × labelling × class, Jaccard and interval before and after, and the number of cells whose class changed. Add a short section to `REPORT.md` on what moved.
3. Answer these three questions specifically:
   - **GSE327289's perivascular macrophages:** how many of the authors' 7,240 now agree under custom curated, the custom team's per-cell MapMyCells and fable5.1?
   - **GSE263468:** how many cells change class, split by sorted and unsorted fraction and by labelling? F5's glial positive control used F1's subclass reading, so this tells us whether it needs a recheck.
   - **Headlines:** did any verdict, or any headline number in your hand-back, change?

Deliver the tables first: copy them back to `cdc26-sort-audit/fasttrack/concordance/` as each exists, because the report agent is waiting on section 3. Then `REPORT.md`. Your final message should lead with what changed.
