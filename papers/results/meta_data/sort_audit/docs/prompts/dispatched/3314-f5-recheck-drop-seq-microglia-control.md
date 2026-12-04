---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3314
dispatched: 2026-11-13T13:36Z
agent: general
description: F5: recheck Drop-seq microglia control
background: True
follow_up_to: ses_e2b478edeffe0Wo56kipyxXFo6
---
A small recheck, prompted by the definitive label-to-class tables (A13), which F4 has now applied (`/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/concordance/REPORT.md` section 0 and `microglia_readings.tsv`).

**What changed:**
- A13 reads SEA-AD MapMyCells labels through the **supertype**, not the subclass. The subclasses `Microglia-PVM` and `VLMC` span classes and now map outside the vocabulary. Their supertypes map to microglia, other myeloid (`Micro-PVM_1`, Monocyte), lymphoid, mural or fibroblast. Tables are under `decisions/label_to_class/seaad_mtg/`; readers are in `decisions/label_to_class/STATUS.md`.
- Mrinal decided that `Micro-PVM_1` maps to other myeloid.

**Why it matters for you.** With a simple unsorted-over-sorted share ratio on F2's labels, F4 found the microglia depletion in Drop-seq is:
- 10.3 when read by subclass alone;
- 17.7 under F1's provisional reading;
- 21.0 under A13's.

On 10x every reading passes easily, at 31 to 34. If your positive control read MapMyCells microglia by subclass, the Drop-seq microglia check sits right at the tenfold line and should be redone.

**What to do:**
1. Say which reading you used.
2. Rerun the positive control (all glial classes, both strata, the custom team's MapMyCells and F2's) with A13's supertype reading. Use your donor-level estimator and intervals, unchanged otherwise.
3. Confirm that no neuronal subclass result moves. It should not, since neuronal subclasses are unaffected. A one-line check is enough.
4. Keep the old outputs in `f1_provisional/`.

Copy the updated tables back to `fasttrack/positive/` and add a short "Rerun on A13's tables" section to `REPORT.md`. Keep it brief: one job if possible. Do not touch `META_DATA.xlsx` or `analyses/`.
