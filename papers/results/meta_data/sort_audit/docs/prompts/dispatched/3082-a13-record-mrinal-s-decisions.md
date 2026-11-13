---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3082
dispatched: 2026-11-13T13:18Z
agent: general
description: A13: record Mrinal's decisions
background: True
follow_up_to: ses_e2b44a489ffeddaE4Nl9yEyUU6
---
Thank you; the records are clear, and the analyses are switching to them now. Mrinal has answered your three questions.
1. **SEA-AD `Micro-PVM_1`:** stays other myeloid, as you proposed.
2. **Labels from other tissues:** do not veto. The parent decides (C8 as written); no contract change.
3. **Neurons with no transmitter label:** count as **on-target** for a NeuN gate in the negative sort test. They stay `outside_vocabulary` in the class tables; this is a reading rule for the gate, not a class mapping.

Please record these in the relevant `DECISION.md` files: who decided, when (2026-11-13), and the options that were offered. Set those parts from `proposed` to `accepted`, and leave everything else proposed. Write rule 3 down where a reader of the negative test will find it: the `team_labels` and `panhuman_azimuth` records, under a "Reading rules for sort gates" note.

On the file names: `label_to_class.tsv` is the name readers use (C8). Keep `decision.tsv` only if C16 requires a file of that name in every record, and add a test that the two stay byte-identical. Otherwise delete it.

Your note about F1's harvest was out of date: F1's version 2 has `cus_cell_state` (column 47), so nothing is needed there. Also correct `STATUS.md` line 19.

Rerun your tests and recompute the hashes in `provenance.json`. Keep it short: this is a records update only, with no new analysis. Do not touch `META_DATA.xlsx` or `analyses/`.
