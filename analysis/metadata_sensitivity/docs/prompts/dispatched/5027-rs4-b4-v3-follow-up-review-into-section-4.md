---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 5027
dispatched: 2026-11-13T17:07Z
agent: general
description: RS4: B4 v3 follow-up review into section 4
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
The reviewer's follow-up on B4 version 3 is at the end of `analyses/review/B4_clustering_review.md`. Its outputs are in `B4_checks/` (`c8`, `c9`, `nemo/share_matched/`). Verdict: **sound, with small corrections**. B4 is fixing the wording in its report now; update section 4 to match, from the review addendum and B4's corrected text:

- **Review box:** "B4 version 3: sound with small corrections (follow-up)". The ALL review limitation (ALL unreviewed) can now go.
- **Region "other":**
  - Remove "the kNN shortfall disappears after adjustment". With study shares matched, both halves stay below all 50 draws, on AMI and kNN, in both arms.
  - The T-cell loss is a study-weighting artefact (Jaccard 0.82–0.83 with shares matched).
  - The verdict follows from area-specific neuron content (L4 IT, L6b, L2/3 IT), not from unstable clustering.
- **Chemistry "other":** technical, but not separated from the donor set (fewer effective donors than every draw). The Chandelier loss depends on the seed.
- **Age ≥ 72 y:** "partly cell number, still low after allowing for it".
- **Interval labels:** with fewer than 146 draws a half can only be "holds" or "unresolved", including in excGSE263468. Age < 72 y arm U reads "unresolved".
- **Post hoc adjustment:** for donor-level halves only.

Run only in test mode until you're done, then once in the real build. Tell BR to do the final build and render.
