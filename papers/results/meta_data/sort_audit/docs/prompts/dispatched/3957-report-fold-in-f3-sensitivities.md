---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3957
dispatched: 2026-11-13T14:26Z
agent: general
description: Report: fold in F3 sensitivities
background: True
follow_up_to: ses_e2ac7b322ffeeWYY1as2VvxnRr
---
F3 has landed; this is the last piece. Job 63973544 completed cleanly. F3 has added a section 3.2 to `../fasttrack/negative/REPORT.md` and three new tidy tables, listed in `tidy/README.md`. Fold them into section 4 of the report, remove the "pending" mark, update the status table and section 7.3, and do the final rebuild. The same rules on context size apply as before.

Points to carry, with numbers taken from F3's files:
- **The headlines are unaffected.** The off-target shares, within-donor ratios and the tenfold check do not use the marker statuses, and the normal 5/95 setting reproduces the earlier result exactly.
- **Confirmed non-neuronal share under the quantile settings, teams' labels:**
  - 0.67–0.78% at 1/99;
  - 0.58–0.66% at 5/95;
  - 0.50–0.57% at 10/90.
- **Against the unsorted studies as reference:** about 15% fewer are confirmed (0.49–0.57% at 5/95). This is why the spec prefers the dataset's own unsorted nuclei.
- **Across all six settings:** 0.40–0.78% for every team labelling.
- **Detection calls:** 14 change in at least one setting.
  - Astrocytes keep their protocol-level claim, pooled and in 10x, everywhere. They drop out only in Drop-seq at the strictest setting.
  - Microglia lose the protocol-level claim only with the unsorted-studies reference at 1/99.
  - Oligodendrocytes and precursors are unchanged for the teams.
- **GSE327289:** nuclei confirmed outside the authors' selection are 0.02–0.64%, against 1.7–4.0% by labels alone.

A table of the six settings by labelling would do; no new figure is needed. Make sure `00_collect_data.sh` copies the new tidy files.

Your final message: page count, figure count, confirmation that nothing is marked pending any more (or what still is), and anything not done.
