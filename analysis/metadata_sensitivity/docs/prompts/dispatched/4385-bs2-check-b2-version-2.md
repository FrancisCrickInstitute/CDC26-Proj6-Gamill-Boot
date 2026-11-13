---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4385
dispatched: 2026-11-13T15:15Z
agent: general
description: BS2: check B2 version 2
background: True
follow_up_to: ses_e2aa0278bffeb8PKnBvi77K502
---
B2 has applied your review, and all its jobs are finished. `analyses/metadata_sensitivity_de/report.md` is now version 2 and final: §6 replies to you, and `methods.md` §6b gives the new rules. Version 1 is under `superseded/v1_interim_1450/`.

Please do a quick follow-up, about 30 minutes, written as an addendum at the end of `analyses/review/B2_de_review.md`:

1. Is each of your findings addressed?
2. Are the new rules sound?
   - Replication is now half against half, tested against relabelled halves.
   - Study rows are decided by the interaction against pseudo-studies only, labelled post hoc.
   - There is a SAM-style FDR (null mean ÷ observed).
   - Each pool states the expected number of chance "matters" calls.
3. Two things that are new since your review:
   - Region in ALL is now "not separable": the paired controls' frontal units hold 28–44% less Drop-seq material.
   - OPC without GSE138852 "matters" under the new rule, which B2 calls chance level, at one call per pool against about 1.5 expected.

   Check both.
4. **Microglia handling.** B2 removed GSE327289 from the microglia class rather than splitting it by markers, to avoid relabelling cells on the genes being tested. GSE327289's macrophages now have their own AD result (6 genes). Check that this is sound.

Hand back with a verdict for version 2 and anything that still changes a conclusion.
