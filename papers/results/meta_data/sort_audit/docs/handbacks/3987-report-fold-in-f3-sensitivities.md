---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3987
received: 2026-11-13T14:30Z
agent_session: ses_e2ac7b322ffeeWYY1as2VvxnRr
state: completed
description: Report: fold in F3 sensitivities
---
<subagent sessionID="ses_e2ac7b322ffeeWYY1as2VvxnRr" state="completed" description="Report: fold in F3 sensitivities">
F3's sensitivity analyses are now in section 4, and the final build is done: `REPORT.pdf` is **78 pages** with **14 figures** (14 images in the PDF, 14 data URIs in the HTML).

**Nothing is marked pending any more.** The only "pending" left in the PDF is the opening line saying no section is pending, and `README.md` has none either.

**What changed:**
- **New section 4.6** holds the table of the six settings by labelling, built from F3's `tidy/status_sensitivity.tsv`. The section 4 "pending" note is replaced with a pointer to it. The old 4.6 (GSE327289) and 4.7 are now 4.7 and 4.8, and the one cross-reference to them is updated.
- **Numbers in 4.6, checked against F3's tables:**
  - The headlines don't move: the off-target shares, within-donor ratios and tenfold check don't use the marker statuses. F3's normal 5/95 setting reproduces the earlier result exactly (0 of 24,780 rows differ).
  - Confirmed non-neuronal share by the teams' labels: 0.67–0.78% at 1/99, 0.58–0.66% at 5/95, 0.50–0.57% at 10/90.
  - With the unsorted studies as reference, about 15% fewer are confirmed (0.49–0.57% at 5/95).
  - Across all six settings: 0.40–0.78% for every team labelling.
  - 14 detection calls change in at least one setting, with the astrocyte, microglia and oligodendrocyte/precursor details as you listed.
  - GSE327289: 0.02–0.64% confirmed outside the authors' selection, against 1.7–4.0% by labels alone.
- **Section 1:** the sentence saying the sensitivities were pending now gives their result, and the item is gone from "Not yet settled".
- **Status table, section 7.3 and README:** F3 is marked done, job 63973544 is listed as completed, and the README points to the new files.
- **`00_collect_data.sh`** already copied every F3 tidy table; it now also names the three new files, so it reports if one is missing. They're in `report/data/f3/`.
- **Appendix:** two new tables, the confirmed/hybrid/unsupported shares under all six settings and the 14 changed detection calls. I checked that page of the PDF and it lays out cleanly.
- **One stale sentence fixed in 5.9:** "F3's per-cell statuses will test it" now says they do, and points to 4.5.

**Not done:** nothing outstanding. No new figure was made, as you said. I didn't remake Figure 4, because the F3 tables it draws from hadn't changed since the last build.
</subagent>
