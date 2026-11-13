---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4499
dispatched: 2026-11-13T15:56Z
agent: general
description: RS6: B2 follow-up points
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
The reviewer's follow-up on B2 version 2 is in, at the end of `analyses/review/B2_de_review.md`. Its verdict is **sound**, with no verdict changes. B2 is making four small wording and number fixes; the column names stay the same. Carry these in section 6:

- **Review box:** "B2 version 2: sound (follow-up)".
- **Perivascular macrophages:** a small, borderline limma-only signal. All 6 genes sit at FDR 0.047–0.049, edgeR finds none, and none survives adjusting for residual microglia. Don't list the gene names, or name only LYVE1.
- **SAM-style FDR:** capped at 1, with the median beside it. It is a warning, not used in any verdict.
- **Chance calls for study rows:** 0.9 (exc) and 1.2 (ALL), and the two pools share donors.
- **OPC without GSE138852:** mark it in the grid, not a bare "MATTERS". Explain in a footnote that one library drives it (dropping AD1_AD2 or Ct1_Ct2 removes all 5 genes).

If B2's updated tables land while you're working, take them. Then hand back to BR as planned.
