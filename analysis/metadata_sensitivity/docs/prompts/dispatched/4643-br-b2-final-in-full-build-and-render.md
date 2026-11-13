---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4643
dispatched: 2026-11-13T16:03Z
agent: general
description: BR: B2 final in, full build and render
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS6 has handed back section 6, built from B2's final version 2.1 tables, so section 6 is final. Mrinal wants this done quickly. Do these now, in order:

1. In `analyses.json`, for B2: remove the `"tables": "superseded/v1_interim_1450/tables"` pin, set `"interim": false`, and update the note to "final, version 2.1".
2. In `check_outputs.py`, `check_s6`: Figure 6.3 now plots `r_AB` (`quantity` = `r_AB`), so for `de-replication` compare against `s[r.quantity]`.
3. In `review_notes.tsv`, remove the three B2 lines, which describe the interim version. Add one line for ALL and excGSE263468 study: "OPC without GSE138852: chance level, carried by one control library".
4. Update the `NUMBERING` descriptions:
   - `de-headline` → "flag by cell type: halves' agreement, interaction against its null, verdict"
   - `de-replication` → "agreement of each flag's two halves with each other, against relabelled halves"
5. Run the full build (every section script, then `s0_summary.py`, `appendix.py`, `assemble.py`) and render.
6. Write B2's summary line by hand from the final values. No two-level flag matters where testable. Chemistry and region in ALL are not separable: a Drop-seq vs 10x technical confound. Study rows show no detectable effect; the one OPC call is at chance level. The GSE327289 macrophage signal is borderline. The AD genes for endothelial cells, pericytes and fibroblasts rest mostly on one sorted study.

Hand back with the paths, the check results and the synthesis lead. I'm making the final slide from your summary verdicts, so tell me as soon as `build/verdicts/*.tsv` are final.
