---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4234
received: 2026-11-13T14:59Z
agent_session: ses_e2adcd6e1ffez5oyU5N0BlXd5E
state: completed
description: RS6: build section 6 from B2 interim
---
<subagent sessionID="ses_e2adcd6e1ffez5oyU5N0BlXd5E" state="completed" description="RS6: build section 6 from B2 interim">
Section 6 is built from B2's interim tables and marked interim. The real build is back on "pending" for now, so it only goes live when BR sets B2 to included. `assemble.py` fills section 6 completely when the section is live: no placeholders left, with Figures 6.1–6.4 (full-data genes, verdict grid, replication, interaction) and Table 6.1 in order. I checked this with a forced in-memory run, writing to a temp file so `report.md` was not touched. BR's plotted-value check passes too: 439 values, no mismatch.

**For BR (needed before section 6 goes live)**
1. In `analyses.json`, set B2 to `"included": true` and `"interim": true`, with `included_utc` and a note ("interim, 14:50 UTC; ALL glutamatergic, oligodendrocyte and OPC pending").
2. Add `{{if:B2}}{{insert:tab:de-full-table}}{{endif:B2}}` to the appendix, beside the B3 line. `assemble.py` currently reports this table as generated but not placed.
3. Run `s6_de.py`, then `s0_summary.py`, `appendix.py` and `assemble.py`.

**How it shows what is final, partial and pending**
- **States**: they come from B2's `tables/README.md`. excGSE263468 is final; ALL is partial, with glutamatergic, oligodendrocyte and OPC running (job 63973893, about 15:10 UTC).
- **Banner**: an "Interim" box opens the section.
- **Pending classes**: shown as "awaiting result" in the grid, the full-data figure, the table and the summary matrix, and left out of every count.

**What the text carries.** All of these were checked against B2's tables, and they match what you listed:
- **excGSE263468:**
  - Sex: no detectable effect in all 10 classes.
  - Age: tested only inside GSE327289, no detectable effect in 4 classes. Astrocytes and microglia meet the interaction criterion only.
  - APOE ε4 and PMI: not assessable.
  - Chemistry, region and sort: not separable from study wherever they are assessable.
  - Without GSE327289, microglia matter: 11 interaction genes against a pseudo-study 95th percentile of 1 (P 0.020). C3, SPP1, NRP1, TNS3 and others are weaker there; LYVE1 is stronger.
- **ALL so far:**
  - Sex, age, APOE ε4 and PMI show no detectable effect where testable.
  - Chemistry, region and sort use the paired within-donor test in GSE263468 donors. None matters so far.
  - Chemistry in GABAergic neurons has 174 interaction genes against a null 95th percentile of 110 (interaction criterion only). The pending glutamatergic run shows 518 against 9, and that verdict is pending.
  - Two "matters": microglia without GSE327289 (25 genes against 1), and GABAergic neurons without GSE263468. The second cannot be calibrated, because no pseudo-study null can be drawn.
- **Also in the text:**
  - **Provisional:** both "matters" verdicts, because leaving out a study also removes its sort, region and depth.
  - **Pseudo-study null:** added after B2's first results, because relabelled data give many nominal interaction genes (permutation 95th percentile up to 110). On study rows it fills `int_perm_q95` and `int_p_nsig`, and the study rule is unchanged.
  - **Rule amendments:** B2's library-flag amendment and the paired test, both made before any verdict was read.
- **Batch restriction:** one sentence from `batch_restriction_effect.tsv`. In excGSE263468 five classes changed (endothelial 624 → 201, microglia 398 → 297, among others) and the log fold changes still correlate at 0.99 or more. The microglia GSE327289 heterogeneity fell from 107 to 11 genes. No ALL verdict is compared, because B2 marks its unrestricted ALL runs as not for results.
- **Rule check:** I recomputed every verdict with B2's rule, including the new paired-donor assessability rule, and all agree with B2's.

Two items are not in B2's local tables: the microglia gene names and the 518 against 9. The script quotes them from B2's `report.md`, cited as B2's, and I confirmed both against B2's NEMO outputs (read-only).

**When the remaining classes land.** B2 reruns `05_summarise.py` and updates `tables/README.md` to final. Running `s6_de.py` then fills the three classes everywhere and replaces the quoted 518 with the table value. The banner disappears once nothing is partial, B2's report no longer says interim and `analyses.json` drops the interim flag. B2's README is treated as the authority: if it still says "pending" while the tables have the rows, the script keeps them pending and prints a warning.

I also updated the synthetic test data to B2's current layout: both run sets, the pseudo-study null, the paired test and one pending class. It tests clean in test mode. Nothing was written in B2's folders.
</subagent>
