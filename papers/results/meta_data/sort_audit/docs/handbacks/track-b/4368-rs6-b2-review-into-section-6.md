---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4368
received: 2026-11-13T15:15Z
agent_session: ses_e2adcd6e1ffez5oyU5N0BlXd5E
state: completed
description: RS6: B2 review into section 6
---
<subagent sessionID="ses_e2adcd6e1ffez5oyU5N0BlXd5E" state="completed" description="RS6: B2 review into section 6">
Section 6 now carries the independent review, and `assemble.py` fills it cleanly. Section 6 has no unresolved placeholders, Figures 6.1–6.4 and Table 6.1 are placed, and the appendix table A.4 is in. I checked this by writing to a temp file, so `report.md` was not touched. The 439 plotted values match the tables they were drawn from, and test mode passes.

**Which tables it reads.** B2 is already rewriting `tables/` in a new format: a separate perivascular macrophage class, a different replication criterion, new column names. It has not updated its README or handed back. The interim version the review addressed is frozen by B2 in `superseded/v1_interim_1450/`. The script reads that frozen copy, and the interim box says so. When B2 hands back the corrected tables, I'll adapt the script to the new format.

**What the section now shows**
- **Review box** (below the interim box), with three reclassifications, each shown as "not assessable" with B2's own verdict beside it:
  - **† Microglia without GSE327289: cell-type mismatch, not a flag effect.** GSE327289's microglia-class nuclei are perivascular macrophages. For 10 of the 11 genes the AD effect there has the opposite sign, not a weaker one (B2's "weaker" reading is quoted and corrected in the text). The result is fragile in excGSE263468, stable in ALL, and all 297 and 341 full-data microglia genes keep their sign without GSE327289.
  - **‡ Chemistry in ALL: technology, not AD biology.** The test uses 5 AD and 3 control donors and amounts to Drop-seq against 10x v2. Its effects correlate 0.90 to 0.92 with a pure technology contrast, and region and depth differ within the pairs. The pending glutamatergic count (518) is flagged the same way.
  - **§ GABAergic neurons without GSE263468: not assessable.** Random pseudo-studies meet the study rule 17–45% of the time, and no null can be drawn for GSE263468.
- **Replication r measures data share.** This is stated in the box, in the replication figure's caption (Figure 6.3 in the current numbering; Figure 6.2 is the verdict grid), in the table notes and wherever the text uses criterion (a). Table 6.1 has a new "Half against half" column, and the text gives that agreement for each pool: it falls below its null in 3 pairs, none of them with an interaction.
- **Calibration and provenance.**
  - Limma's interaction FDR is optimistic here: at least one gene appears by chance with median 10%, and in more than 5% of relabellings in 75% of sets.
  - The pseudo-study P is labelled everywhere as a check added after the first results.
  - The endothelial, pericyte, fibroblast and T-cell findings rest mostly on GSE327289. Its share of counts is 74%, 62% and 78%, and all of the T cells. It has 7 controls in endothelial cells, pericytes and T cells, and 5 in fibroblasts.
  - The "lost precision, not a different effect" claim is not used. The text says zero genes from an uncalibrated test is not evidence of no difference.

The review's numbers are read from its prose and its check outputs, not typed into the script.

**Summary verdicts that changed** (`build/verdicts/B2.tsv`; all others unchanged):

| Pool | Flag | Was | Now |
|---|---|---|---|
| excGSE263468 | Study left out | matters | no detectable effect († microglia without GSE327289) |
| ALL | Study left out | matters | no detectable effect († microglia without GSE327289; § GABAergic without GSE263468) |
| ALL | Chemistry | no detectable effect | not assessable (‡ technology) |

No B2 cell in the summary matrix is "matters" any more, which fits the template's line that no "matters" verdict stands.

**For BR**
1. **Pin B2's tables in `analyses.json`:** add `"tables": "superseded/v1_interim_1450/tables"` to B2 until B2 hands back. My script falls back to that folder on its own, but `check_outputs.py` reads B2's tables through the pin. Without it, the check compares against B2's half-rewritten `tables/` and reports false mismatches.
2. **Replace the three B2 lines in `review_notes.tsv`.** They come from B2's interim report and are now out of date. Suggested notes:
   - excGSE263468, study: "review: microglia without GSE327289 is a cell-type mismatch (perivascular macrophages), not a flag effect"
   - ALL, study: "review: microglia without GSE327289 is a cell-type mismatch; GABAergic neurons without GSE263468 have no calibrated test"
   - ALL, chemistry: "review: Drop-seq against 10x v2 in 5 AD and 3 control donors; technology, not AD biology"
3. **Rerun the build:** `s6_de.py`, `s0_summary.py`, `appendix.py` (the appendix still lists the old table paths), then `assemble.py`.

I wrote only `s6_de.py`, its test data (now including a synthetic review) and its outputs. Nothing was written in B2's folders.
</subagent>
