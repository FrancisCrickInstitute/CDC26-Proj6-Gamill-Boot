---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 5018
dispatched: 2026-11-13T17:07Z
agent: general
description: B4: three wording fixes from follow-up
background: True
follow_up_to: ses_e2b377c25ffeiJaJBk3QSq3XDf
---
The reviewer's follow-up on your version 3 is at the end of `analyses/review/B4_clustering_review.md`. Verdict: **sound, with small corrections**. It ran one small NEMO job matching study shares for the two ALL "changes" halves: both still sit below all 50 draws, so library size doesn't explain them. Please fix these in `report.md` and `methods.md`, wording only, in about 15 minutes:

1. **Region "other":**
   - Delete "the kNN shortfall disappears after adjustment". With study shares actually matched, kNN stays below every draw; the post hoc adjustment extrapolated beyond the draws.
   - List the T-cell loss as a study-weighting artefact (GSE327289's larger share), not "unexplained". It recovers to Jaccard 0.82–0.83 with shares matched.
   - Say that the verdict follows from area-specific neuron content (L4 IT, L6b, L2/3 IT persist), as for sort, not from unstable clustering.
2. **Chemistry "other":** technical, but not separated from the donor set (28 of 46 GSE263468 donors ran on one chemistry; fewer effective donors than every draw). "Deeper 10x v3 libraries shape the clustering" is an untested hypothesis. The Chandelier loss depends on the seed (Jaccard 0.08, 0.08 and 0.90).
3. **Age ≥ 72 y:** "partly cell number, still low after allowing for it", not "a cell-number effect". The reviewer withdrew its own earlier wording.
4. **Interval labels:** say that with fewer than 146 draws a half can only come out "holds" or "unresolved". That includes excGSE263468 (100 draws). Age < 72 y arm U should read "unresolved", as its table does.
5. **Post hoc adjustment:** say it applies only to donor-level halves.

No new jobs. Keep version 3 under `superseded/`. Hand back briefly.
