---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2240
dispatched: 2026-11-13T11:46Z
agent: general
description: Label-to-class tables (redo A13)
background: True
follow_up_to: 
---
An earlier agent was given this job and was stopped by a provider rate limit before it wrote anything. Its brief, which is yours, is at `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/dispatched/1047-a13-label-to-class-tables.md` (if the number differs, it is the file in that folder whose name ends `a13-label-to-class-tables.md`). Read it in full, and everything it tells you to read, before starting. Nothing of the earlier attempt survives, so start from the beginning.

Three things have changed since that brief was written. They change the order of work, not the content.

1. **Your output is now needed by a fast-track analysis that is running.** Mrinal Joshi asked for results as fast as possible, so six agents are computing the sort audit on labels that already exist (`docs/plan/2026-11-13-fasttrack.md`; read sections 1 to 3). Agent F1 is building a per-cell table with provisional mappings of every label vocabulary to the twelve broad classes, written to `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/harvest/vocab_to_class.tsv`. Yours are the definitive ones that replace them. So deliver in this order and say when each is done: (a) Pan-human Azimuth; (b) the SEA-AD taxonomy, where the vocabulary is the labels at class, subclass and supertype (the agent that was to extract it from the reference file was also stopped; take the vocabulary from the Allen Institute's published taxonomy or from the reference file itself, `results/skills_custom/TIER1/env/references/mapmycells/precomputed_stats.20231120.sea_ad.MTG.h5` on NEMO, reading it in a short job); (c) the authors' labels; (d) the training-data check.
2. **The authors' label values now exist.** The ingest agent wrote them before it was stopped: `/Users/mj/Documents/Opencode/cdc26-sort-audit/config/ingest/author_label_values.tsv`, with its `README.md` beside it. It is provisional (built from a teammate's sidecar files, not checked against the deposits), and its `is_author_label` column marks the one label column per study that is used. Map every value of those columns.
3. **Two more vocabularies matter now**: the curated labels of the two teams whose seven-study objects the fast track uses. The custom team's `cell_type` (27 values, mostly SEA-AD subclass names) and fable5.1's `cell_type_coarse`, `cell_type` and `cell_type_fine` (with Cell Ontology IDs). Take their values from F1's `vocab_to_class.tsv` once it exists, and map them the same way, as a fifth record `label_to_class/team_labels/`. If F1's file is not there when you reach this step, say so and stop at (d).

Everything else in the brief stands: map from definitions, never from how a dataset came out; each table is a decision record with `status: proposed`; the one-page `DECISION.md` for each. Your final message is the hand-back the brief asks for, plus a list of every value where your mapping differs from F1's provisional one, which I will use to tell the analysis agents what changed.
