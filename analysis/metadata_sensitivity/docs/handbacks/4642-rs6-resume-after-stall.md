---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4642
received: 2026-11-13T16:03Z
agent_session: ses_e2adcd6e1ffez5oyU5N0BlXd5E
state: completed
description: RS6 resume after stall
---
<subagent sessionID="ses_e2adcd6e1ffez5oyU5N0BlXd5E" state="completed" description="RS6 resume after stall">
Section 6 is ready for BR. It is built from B2's final version 2.1 tables, and `assemble.py` fills it cleanly: no unresolved placeholders, no interim box, Figures 6.1–6.4, Table 6.1 and appendix Table A.4 all in place. I tested that by writing to a temp file. Every verdict, recomputed with B2's version 2 rule, agrees with B2's table, and all 387 plotted values match it.

I ran the finished script in the real build twice, the second time after a one-word fix. Both runs had B2's 2.1 settings applied in memory only, without touching `analyses.json`. So `build/` now holds section 6 from the final tables, but the summary still reads the old ones until BR rebuilds. Earlier runs went only to `build/test_out/`.

**What the section now says**
- **Review box:** first review, sound with three major corrections; **B2 version 2: sound (follow-up)**, with no verdict changes, and the follow-up's corrections are carried.
- **New rules:**
  - Criterion (a) is now the two halves against each other, tested against relabelled halves; how well a half matches the full data is description only.
  - Study rows are decided on their interaction against pseudo-studies; that null is labelled post hoc, and rows where it can't be drawn are not assessable.
  - Every interaction count shows its null's mean, median and 95th percentile. The SAM-style FDR is capped at 1, shown with its median version, and marked as a warning that enters no verdict.
- **Chance calls:** about 0.2 two-level and 0.9 study calls in excGSE263468, and 0.5 and 1.2 in ALL (0.05 per row would give at most 1.50 and 1.75). The two pools share donors.
- **OPC without GSE138852:** "matters‡" in the grid and the table, with B2's note in a footnote: chance level, carried by one control library.
- **Microglia:** GSE327289 is out of the class. Its perivascular macrophages are a small, borderline limma-only signal: FDR 0.047–0.049, none found by edgeR, none left after adjusting for residual microglia. Only LYVE1 is named.
- **Not assessable:** GABAergic neurons without GSE263468, and endothelial cells, pericytes and fibroblasts without GSE327289 (GSE327289 holds 74%, 62% and 78% of their counts).
- **Chemistry and region in ALL:** not separable, a technical confound (Drop-seq against 10x v2). Sort is balanced.
- **Two-level flags:** no flag matters anywhere it can be tested.

**Summary verdicts that changed** (`build/verdicts/B2.tsv`):

| Pool | Flag | Interim v1 | Review-marked version | Now (2.1) |
|---|---|---|---|---|
| excGSE263468 | Study left out | matters | no detectable effect († microglia) | no detectable effect (OPC‡ call at chance level, ~0.9 expected) |
| ALL | Study left out | matters | no detectable effect († microglia, § GABAergic) | no detectable effect (OPC‡ call at chance level, ~1.2 expected) |
| ALL | Chemistry | no detectable effect | not assessable (‡ technology) | not separable (technical confound) |
| ALL | Region | no detectable effect | no detectable effect | not separable (technical confound) |

Within unchanged categories, excGSE263468 age is now tested in 3 classes rather than 4, because microglia no longer includes GSE327289.

**For BR**
1. **`analyses.json`, B2:** remove `"tables": "superseded/v1_interim_1450/tables"`, set `"interim": false` (included is already true), and update the note.
2. **`check_outputs.py`, `check_s6`:** Figure 6.3 now plots `r_AB` (`quantity` = `r_AB`), so for `de-replication` compare against `s[r.quantity]`. As it stands, the check would look for the old `r_A`/`r_B` columns.
3. **`review_notes.tsv`:** the three B2 lines describe the interim version and should go. If you want a note, use "OPC without GSE138852: chance level, carried by one control library".
4. **`NUMBERING` descriptions:** the ones for `de-headline` and `de-replication` still describe version 1. Suggested replacements:
   - "flag by cell type: halves' agreement, interaction against its null, verdict"
   - "agreement of each flag's two halves with each other, against relabelled halves"
5. **Then the full build and render:** `s6_de.py`, `s0_summary.py`, `appendix.py`, `assemble.py`, render.

The synthetic test tables in `scripts/test_data/s6/` are still in version 1's format, so a run on them in test mode will be wrong until I convert them; my test-mode checks above ran on B2's real tables. I can do that after the render if you want it.
</subagent>
