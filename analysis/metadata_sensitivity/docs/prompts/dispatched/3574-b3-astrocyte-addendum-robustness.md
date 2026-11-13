---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3574
dispatched: 2026-11-13T14:07Z
agent: general
description: B3: astrocyte addendum robustness
background: True
follow_up_to: ses_e2b4218cbffeJYv2Gd7gMxGD2i
---
The review of B1 bears on your astrocyte addendum. It found:
- **Same donors in both teams.** Both teams' GFAP-high shares come from the same donors; per-donor shares correlate at r = 0.55, so the two teams are not independent evidence.
- **Leave-one-study-out.** Custom's version loses significance when GSE138852, GSE284141 or GSE303823 is left out (p 0.10–0.12).
- **Whole donors absorbed.** Custom's GFAP-high cluster takes whole donors: three AD donors have 98–100% of their astrocytes in it.
- **Dissection proxy.** Both versions partly track the donor's oligodendrocyte share, a proxy for white matter in the dissection.
- **Independent donors.** In GSE263468's 28 donors, the only independent ones, a split at finer resolution gives −5 points (p 0.53). This is exploratory.

Its details are in `analyses/review/B1_structure_review.md` and `B1_checks/`.

Please add to the addendum, quickly (about 20 minutes, local data only):
1. leave-one-study-out for both teams;
2. the effect with the donor's oligodendrocyte share as a covariate;
3. the effect with the three whole-donor AD donors left out.

Then restate the addendum's conclusion. Treat it as a candidate, and say plainly that the two teams' versions are not independent. Hand back with the revised wording.
