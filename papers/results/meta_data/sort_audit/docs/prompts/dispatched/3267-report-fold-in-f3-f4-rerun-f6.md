---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3267
dispatched: 2026-11-13T13:31Z
agent: general
description: Report: fold in F3, F4 rerun, F6
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
Mrinal wants the report as soon as possible. Good work on the first HTML and PDF. Please fold in what has landed, in this order, and rebuild the HTML and PDF after each step so there is always a current version.

1. **Section 4, the negative test, now.**
   - F3 has written `fasttrack/negative/REPORT.md` and its tidy tables in `fasttrack/negative/tidy/`: `offtarget_share.tsv`, `neun_sorted_composition.tsv`, `ratio_by_donor.tsv`, `ratio_by_class.tsv`, `gse327289_composition.tsv`, `detection_labels.tsv`, `floor.tsv` and `README.md`.
   - Its headline: the three teams' curated labels put 0.70% to 0.82% of the 259,454 NeuN-sorted nuclei outside neurons. The sorted-to-unsorted ratio within donor is about 0.016 to 0.018.
   - F3 is still adding A13's tables and an RBFOX3 cross-table. Mark the section "provisional, F3 finishing" and take numbers only from its files, not from this note.
   - Make Figure 4 (composition, off-target share with intervals, within-donor ratio).
   - **Mrinal's decision on retinal-neuron calls:** keep as is. An Azimuth path such as `Neuron|Neuron of retina|Amacrine cell` counts as on-target under the NeuN gate, because the parent decides. At most 522 of the 259,454 sorted nuclei carry such a label (0.20%; 661 of 165,074 unsorted; mostly Drop-seq; source `code/nemo/azimuth_panhuman/combined/label_mix_by_design_group_all_studies.csv`). It touches only Azimuth. Add one sentence and those numbers to section 4's caveats.
2. **Section 3: F4's rerun on A13's tables.**
   - New tables are in `fasttrack/concordance/`: `diff_vs_f1_provisional.tsv`, `diff_summary_vs_f1_provisional.tsv`, `class_changes.tsv`, plus the rerun `per_class_jaccard_vs_authors.tsv` and `summary_metrics_vs_authors.tsv`. The old ones are in `f1_provisional/`.
   - Check the file times and F4's `actions_reasons_log.txt` to confirm the rerun finished. If it has, replace section 3's numbers and figures and drop the "provisional" mark. State in one short paragraph what moved, especially GSE327289's perivascular macrophages.
3. **Section 5.8: RBFOX3 by class and sorted against unsorted.** F6 has written `fasttrack/profiles/rbfox3_by_class.tsv` and `rbfox3_sorted_vs_unsorted.tsv`. Add a class-level RBFOX3 figure. Mrinal asked how NeuN relates to neurons and to other cell types, so make that question the subsection's lead.
4. **Leave F8 (5.7) and F6's profile comparison (5.9) marked pending** until they land. Do not wait for them before rebuilding.

Keep the summary (section 1) current with each step. After each rebuild, check the PDF and send me nothing until all three steps are done. Then send a short message: page count, figure count, and what is still pending.
