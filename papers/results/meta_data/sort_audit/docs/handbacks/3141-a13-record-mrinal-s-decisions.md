---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3141
received: 2026-11-13T13:24Z
agent_session: ses_e2b44a489ffeddaE4Nl9yEyUU6
state: completed
description: A13: record Mrinal's decisions
---
<subagent sessionID="ses_e2b44a489ffeddaE4Nl9yEyUU6" state="completed" description="A13: record Mrinal's decisions">
The records are updated with Mrinal's three answers. 125 tests pass and every `provenance.json` hash checks out. No new analysis was done, and nothing on NEMO, in `META_DATA.xlsx` or in `analyses/` was touched.

**What is now accepted.** Each record keeps `status: proposed` overall. The decided parts are marked in an `accepted_parts` list in the `DECISION.md` front matter and in `provenance.json`, each with who decided (Mrinal Joshi, relayed by you), the date 2026-11-13 and the options he was offered:
- **`seaad_mtg`, call 2:** `Micro-PVM_1` stays other myeloid. The options were other myeloid or `outside_vocabulary`.
- **`panhuman_azimuth`, call 6:** other-tissue labels do not veto; the parent decides, and the reading rule (C8) is unchanged. The options were this, or a veto value that would have needed a contract change.
- **Rule 3, recorded in `panhuman_azimuth` (call 1, neuron labels only) and `team_labels` (call 3):** neurons with no transmitter label stay `outside_vocabulary` but count as on-target for a NeuN gate. The options were on-target, or unresolved. The glial and myeloid labels in Azimuth's call 1 stay proposed.

**Where a reader finds rule 3.**
- Both records now have a "Reading rules for sort gates" section that lists the qualifying labels:
  - Azimuth: `Neuron`, `Neuron of brain`, `Miscellaneous neuron` and its four children.
  - custom team: its unresolved-neuron labels and their two states.
  - fable5.1: `Neuron (unresolved)` and the FOXP2+/PDE10A+ label.
- Both tables carry a new `neuron_no_transmitter` column marking those labels, so the rule can be applied mechanically. C8 readers ignore extra columns.
- The rule is written as `neun_gate_on_target` in `common.py`. Unplaced cells are unresolved before it applies.

**One consequence to check with Mrinal.** Because the parent decides, a retinal-neuron path in Azimuth (for example `Neuron|Neuron of retina|Amacrine cell`) also counts as on-target under a NeuN gate, through `Neuron`. The test file now expects this, and the Azimuth note says so.

**File names.** C16 requires a `decision.tsv` in every record, so I kept it. A new `tests/test_records.py` checks that it is byte-identical to `label_to_class.tsv` (or `author_labels.tsv`, `training_data.tsv`) in all five records.

**Corrections.**
- `STATUS.md` line 19 and the team-labels call 1 now say that F1's harvest version 2 carries `cus_cell_state` (column 47).
- The SEA-AD record wrongly said F1's broad class came from the subclass alone; it now says F1 already reads the supertype inside `VLMC` and `Microglia-PVM`.

**Tests and hashes.** `<mapper venv python> -B -m pytest -q -p no:cacheprovider decisions/label_to_class/tests` gives 125 passed, 0 failed (109 before, plus 16 in `test_records.py`). All five `provenance.json` files were recomputed: the original `made_at` is kept, `updated_at` is 13:24Z, and no hash mismatches.
</subagent>
