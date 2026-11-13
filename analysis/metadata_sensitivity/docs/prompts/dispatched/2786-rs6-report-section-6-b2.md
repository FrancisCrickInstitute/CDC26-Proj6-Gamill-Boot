---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2786
dispatched: 2026-11-13T13:39Z
agent: general
description: RS6 report section 6 (B2)
background: True
follow_up_to: 
---
You are writing one section of an analysis report, in parallel with other agents writing other sections, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Speed matters: he wants the report as soon as possible.

## Context, briefly

The report is about metadata in a pooled single-nucleus RNA-seq dataset of Alzheimer's disease brain (seven studies, three teams' analyses of the same pool): which metadata structures the data, and whether findings survive filtering by a metadata flag. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/REPORT_PLAN.md` (audience, structure, conventions), then skim `docs/context/fast-analyses-context.md` for the definitions.

## Your section: section 6, "Does cell-type differential expression hold?", from analysis B2

B2 is **still running** (its main models are running on NEMO). Its brief is `docs/prompts/track-b/dispatched/2095-b2-de-sensitivity-analysis.md`, narrowed by a later update to cell-type differential expression only (`2234-b2-scope-update.md`). What exists so far is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_de/` (`methods.md`, `PSEUDOBULK_README.md`, `actions_reasons_log.txt`, `scripts/`, `tables/`) and on NEMO in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_de/` (read with `ssh nemo`; read only; never open `META_DATA.xlsx`). From its methods and scripts (`scripts/04_de_sensitivity.R` in particular), work out the tables it will produce: per pool, flag half and cell type, the agreement of the half's log fold changes with the full data, the same for matched random subsets, the interaction test with its permutation null, and a verdict.

The report agent (BR) has built the machinery in `analyses/report/scripts/`: a section script per section writes its figures, tables, text fragments and values into `analyses/report/build/`, and `assemble.py` fills the report template from them. Read `rcommon.py` (helpers, and `NUMBERING`, the registered ids: section 6's are `de-headline` (table), `de-replication`, `de-interaction`, `de-verdicts`), `rstyle.py`, and `s5_composition.py` and `s7_claims.py` as models. Write `scripts/s6_de.py` the same way, against the table formats B2's scripts will write, and test it on small tables of that shape kept under `scripts/test_data/s6/` (never reaching the report). Make it so that when B2's real tables appear, running the script is all that is needed, and the section says "pending" cleanly until then, using the existing pending helper.

Then hand back. I will message you when B2 finishes; you will then run the script on the real tables, adapt it to any difference in format (the script adapts to the tables, not the reverse), write the section text from B2's `report.md` checked against its tables, and check that `assemble.py` fills section 6.

## Rules

- Write only `scripts/s6_de.py`, its test data, and the outputs it generates. Do **not** edit `rcommon.py`, `rstyle.py`, `assemble.py`, `render.py`, `appendix.py`, `provenance.py`, the template, or another section's script; report anything you need changed there.
- Do not render the report, and never write in B2's folders.

Your final message: what the script is ready to do, the table formats it expects, and anything you need changed in the shared files.
