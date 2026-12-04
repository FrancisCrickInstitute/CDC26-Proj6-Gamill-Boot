---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3082
dispatched: 2026-11-13T13:18Z
agent: general
description: Report: A13, F4 rerun, RBFOX3
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
Three updates; carry on, and still build the first HTML and PDF as soon as sections 2, 3 and 5 are written.

## 1. The label-to-class tables (A13) are definitive, and F4 is rerunning

A13's tables are under `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/`: read `label_to_class/STATUS.md`, `label_to_class/differences_summary.md`, each `DECISION.md`, and `training_data/decision.tsv`. They differ from F1's provisional mappings mainly for microglia, perivascular macrophages and generic Azimuth myeloid labels.

Mrinal decided three points:
- SEA-AD `Micro-PVM_1` maps to other myeloid.
- Labels from other tissues do not veto; the parent label decides.
- Neurons with no transmitter label count as on-target for the NeuN gate in the negative test, but stay outside the twelve classes for Jaccard.

F4 is rerunning section 3's tables with A13's tables. It is keeping the old results in `fasttrack/concordance/f1_provisional/` and writing `diff_vs_f1_provisional.tsv`. Until that lands:
- mark section 3's numbers "provisional (F1 class tables)";
- the GSE327289 perivascular-macrophage result is the one most likely to change.

Add a short subsection to section 2 (or to the methods) on how each vocabulary was mapped to the twelve classes:
- A13's records and the three decisions;
- the training-data check: no study is in either classifier's training data, except a possible overlap for GSE138852 with Azimuth. Azimuth was not run on GSE138852, so this affects nothing reported;
- the non-independence of Azimuth and SEA-AD, since both draw on Allen middle temporal gyrus data.

## 2. NeuN (RBFOX3) expression: Mrinal asked how it relates to neurons and other cell types

F6's `fasttrack/profiles/rbfox3_by_subtype.tsv` (with its `README.md`) is ready. It is computed from unsorted nuclei only, and was fixed before F5's capture result was known.
- Chandelier cells have by far the lowest RBFOX3 of the 18 neuronal subclasses: score −2.45 log2 against the neuronal mean, and about 5% of nuclei with any RBFOX3 at 1,000 counts.
- Pvalb is second lowest (−0.77) but was captured at 0.95.

Make the figure now:
- **x axis:** F6's score per subclass, with its range across studies.
- **y axis:** F5's log2 relative capture with its 95% t interval.
- Colour by excitatory or inhibitory, label chandelier and Pvalb, and draw the twofold-margin band.

F6 is now doing the formal comparison (`rbfox3_vs_capture.tsv`). It is also making RBFOX3 by all twelve broad classes (`rbfox3_by_class.tsv`) and sorted against unsorted by class in GSE263468 (`rbfox3_sorted_vs_unsorted.tsv`). Use those for the statistics and add a class-level figure when they land.

Until then:
- say the formal test is pending;
- quote no correlation coefficient;
- caption the figure with the caveat that transcript is not NeuN protein (Chung 2021 found them inversely related in the same nuclei).

Put this in section 5, under the marker prediction.

## 3. F3 will add one more table

F3 will add a cross-table of its per-cell statuses in the sorted fraction against RBFOX3 detection. Section 4 should use it when it lands.
