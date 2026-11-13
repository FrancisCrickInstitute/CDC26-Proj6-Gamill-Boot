---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2658
dispatched: 2026-11-13T13:34Z
agent: general
description: B3 follow-up: GFAP-high astrocytes
background: True
follow_up_to: ses_e2b4218cbffeJYv2Gd7gMxGD2i
---
A follow-up to your composition analysis, from B1's results. B1 found one AD signal at donor level that two teams agree on: the custom and fable5.1 teams both split astrocytes into a GFAP-high cluster and a protoplasmic cluster (the same nuclei in both), and AD donors put more of their astrocytes in the GFAP-high one: +23 percentage points with custom's clusters (p = 0.02, q = 0.19) and +13 with fable5.1's (q = 0.047). ClawBio keeps a single astrocyte cluster. Details are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/report.md` and its tables.

Please test it the way you tested the broad classes: the share of astrocytes in the GFAP-high state, AD against control, at donor level with study as a covariate, then its sensitivity to each flag with the interaction test and the matched random subsets, for both teams' clusters. Say plainly that this test was chosen after B1 saw the signal, so it is a confirmation in the same data and not an independent one.

Also check three things B1 found against what you did, and correct if needed: the custom team's condition field is `ad_path_stage`, not `ad_pathology_stage` (that is fable5.1's); GSE243292 is 10x v2, so it belongs with "other" in the `chemistry` flag; and in GSE327289 the tauopathy donors marked Low or Intermediate are non-AD dementia, not controls. If you used B1's `donor_flags.tsv` throughout, say so and that these are already right.

Add the result to your `report.md` as a clearly marked addendum, and end with a short hand-back.
