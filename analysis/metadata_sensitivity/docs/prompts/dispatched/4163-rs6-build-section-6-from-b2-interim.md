---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4163
dispatched: 2026-11-13T14:46Z
agent: general
description: RS6: build section 6 from B2 interim
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
B2 has handed back an interim report (`analyses/metadata_sensitivity_de/report.md`; table states in `tables/README.md`):
- excGSE263468 is final.
- ALL is final for 8 of 11 classes. Glutamatergic, oligodendrocytes and OPC are still running (job 63973893, about 15:10 UTC).

Build section 6 from these now, and mark it **interim**. Show what is final, partial and pending, using B2's own states.

**Column changes since the 14:05 `05_summarise.py`:**
- New `paired_donors` column, for ALL's library flags, which now use a paired within-donor test.
- New `int_null` column, saying which null was used.
- On study rows, `int_perm_q95` and `int_p_nsig` now hold the **pseudo-study** null. B2 added it after its first results, because relabelled data give many nominal interaction genes. Say so in the text.
- `05_summarise.py` now takes `--set primary|unrestricted`. The primary set restricts GSE327289 to its shared (AD-progression) batch. The unrestricted runs are kept as `*_unrestricted`, and `tables/batch_restriction_effect.tsv` compares the two. Show that comparison briefly, as a table or a sentence.

**What the text must carry, checked against the tables:**
- **excGSE263468:**
  - Sex does not matter detectably in all 10 classes.
  - Age is testable only inside GSE327289, and does not matter detectably in four classes.
  - APOE ε4 and PMI are not assessable.
  - Chemistry, region and sort are not separable from study.
  - Leaving out GSE327289 **matters for microglia**: 11 interaction genes against a pseudo-study 95th percentile of 1, including C3, SPP1, NRP1 and TNS3 weaker there and LYVE1 stronger.
- **ALL so far:**
  - Sex, age, APOE ε4 and PMI do not matter detectably where they are testable.
  - Chemistry, region and sort are tested by a paired test within GSE263468 donors. None matters so far.
  - Chemistry has 174 interaction genes in GABAergic neurons (null 95th percentile 110), and 518 in the pending glutamatergic run (null 9). That verdict is pending.
  - Two "matters": microglia without GSE327289, and inhibitory neurons without GSE263468. The second is provisional and uncalibratable.
- **Provisional:** both "matters" verdicts. Study coincides with sort, region and depth.
- **Decision-rule amendment:** B2's amendment for library flags, written into `methods.md` before the full runs.

Confirm that `assemble.py` fills section 6, then tell BR to set B2 to included, flagged interim. The script must refresh cleanly when the remaining classes land.
