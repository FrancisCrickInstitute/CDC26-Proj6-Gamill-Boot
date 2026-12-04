---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3512
dispatched: 2026-11-13T13:45Z
agent: general
description: Report: F3 finished
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
F3 has finished; one sensitivity job (63973544) is still running and F3 will add it. Fill section 4 from `fasttrack/negative/REPORT.md` and `fasttrack/negative/tidy/` (read its README), using A13's tables throughout, and drop the "provisional" mark apart from a note that two sensitivities are pending.

Points to carry; take the numbers from the files:
- **Off-target share by labelling, with intervals and the within-donor ratio.** The three curated teams give 0.70–0.82% (about 60-fold depletion). Per-cell MapMyCells gives 1.46–1.68%. The teams' CellTypist labels fail the tenfold check and are not usable as a measure.
- **Marker evidence reconciles the labellings:**
  - 0.58–0.72% of sorted nuclei are confirmed non-neuronal single nuclei;
  - 0.06–0.17% are hybrids;
  - MapMyCells' extra calls are mostly unconfirmed.
- **RBFOX3:** the confirmed non-neuronal nuclei are RBFOX3-negative (4.4% with any count, against 73% of sorted neurons). The unconfirmed MapMyCells calls carry it at nearly the neuronal rate (39%), so they are misclassified neurons. This links section 4 to 5.8.
- **Donor D91:** its sorted fraction is 8–9% non-neuronal, only about 7-fold depleted. This is a weak sort in one donor.
- **Oligodendrocyte precursors** rest on a three-gene panel.
- **The Korn-Graubard interval covers 86–94%, not 95%,** under unequal donor sizes; the bias-reduced version is printed beside it.
- **GSE327289:** it tests the authors' selection, not the sort. With microglia counted alongside perivascular macrophages, 1.7–4.0% fall outside by team. The teams disagree on which nuclei these are.
- **Mrinal's rule** (a neuron of unknown type counts as on-target) moved 2,843 Azimuth, 101 fable5.1 and 30 custom sorted nuclei.
- **Figure 4** (composition, off-target share with intervals, ratio by donor, the RBFOX3 cross-table) should reflect A13's tables.

Then update section 1 and rebuild the HTML and PDF. After this, only F8 is outstanding. When the rebuild is done, send me your short status message (page count, figures, what is pending).
