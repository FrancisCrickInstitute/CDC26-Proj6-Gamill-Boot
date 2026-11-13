---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4591
received: 2026-11-13T16:01Z
agent_session: ses_e2b4246c5ffeY6MLMLYv9urbTk
state: completed
description: B2: four small fixes from follow-up
---
<subagent sessionID="ses_e2b4246c5ffeY6MLMLYv9urbTk" state="completed" description="B2: four small fixes from follow-up">
I've made all four corrections. No verdict changed in either pool, and nothing ran on NEMO: I re-ran the summary script (now version 2.1) locally on the existing outputs. `report.md`, `methods.md`, `tables/`, `tables/README.md` and the log are updated, and version 2 is kept in `superseded/v2_1545/`.

1. **Macrophage AD genes.** The report now calls them a small, borderline signal found by limma only:
   - all 6 sit at FDR 0.047–0.049, and edgeR finds none;
   - 5 of the 6 track the residual microglia, and none survives adjustment for them;
   - under the authors' PVM label only LYVE1 is shared.

   Only LYVE1 is named. In `methods.md` the stability sentence now says the reviewer checked the macrophage-against-microglia genes, not these 6.
2. **SAM-style FDR.** It is capped at 1 and shown with the median beside the mean; the null median is 0 in every row. It is labelled a warning that no verdict uses, and its low bias is stated.
3. **Expected chance calls.** For study rows they now come from the pseudo-study draws themselves: 0.9 (excGSE263468) and 1.2 (ALL). For two-level rows they are 0.23 and 0.51. The 0.51 counts decided rows only. The 0.54 also counted the not-separable chemistry and region rows, which can never be called "matters", so `null_false_matters` is now blank for those rows and the table sums match `methods.md`. The text now notes that ALL contains every excGSE263468 donor, so the two pools are not independent.
4. **OPC without GSE138852.** The text now says that leaving out library AD1_AD2 or Ct1_Ct2 removes all 5 genes, and that CNDP2 and ZMIZ2 have almost no counts in Ct1_Ct2. The grids show "matters‡", with a footnote: chance level, carried by one control library, not a finding.

**Columns for RS6:** no column was renamed or removed. Two were appended to `verdicts_<pool>.tsv`: `int_null_median` and `sam_fdr_median`. Values changed only in `sam_fdr` (capped), `null_false_matters`, and the OPC row's `note`.

I have no disagreement with the follow-up. The reply section of `report.md` records it, including the reviewer's own correction that the region result supports "not separable".
</subagent>
