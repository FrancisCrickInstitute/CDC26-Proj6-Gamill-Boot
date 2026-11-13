---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4499
dispatched: 2026-11-13T15:56Z
agent: general
description: B2: four small fixes from follow-up
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
The reviewer's follow-up on your version 2 is at the end of `analyses/review/B2_de_review.md`. **Verdict: sound.** Every finding is addressed, no verdict changes, and it agrees with your region and OPC calls. Make four small corrections, about 20 minutes, local only:

1. **The perivascular macrophages' 6 AD genes are weaker than reported.**
   - All 6 sit at FDR 0.047–0.049, and edgeR finds none.
   - 5 of the 6 track the residual microglia in the class; adjusted for that, none remains.
   - With the authors' own PVM label, only LYVE1 is shared.

   Report it as a small, borderline signal from limma only. Drop the gene names, or keep LYVE1 alone. Also, `methods.md` implies the reviewer checked these 6 genes for stability; it checked only the macrophage-against-microglia genes. Fix that sentence.
2. **SAM-style FDR.** Cap it at 1 and give the median beside the mean. Four rows exceed 1, up to 25.8. Say it is a warning that no verdict uses.
3. **Expected chance calls for study rows.** Use your own method on the pseudo-study draws: 0.9 (exc) and 1.2 (ALL), not 1.5 and 1.75. Note that the pools share donors. Also fix the ALL two-level figure, which `methods.md` gives as 0.51 against 0.54 elsewhere.
4. **OPC without GSE138852.**
   - Leaving out one library (AD1_AD2 or Ct1_Ct2) removes all 5 genes.
   - CNDP2 and ZMIZ2 have almost no counts in Ct1_Ct2.
   - Add that to the text. In the grids, give the cell a mark and a footnote rather than a bare capital "MATTERS".

Update `report.md`, `methods.md` and the tables if any value changes. Then hand back briefly. RS6 is adapting the report to your version-2 tables, so keep column names unchanged.
