---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2518
dispatched: 2026-11-13T13:09Z
agent: general
description: BR Track B analysis report
background: True
follow_up_to: 
---
You are writing the analysis report for a set of analyses that are still running, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Results will arrive over the next hours, one analysis at a time. Your job is to build the report so that each result drops into place as it lands, with publication-quality figures, graphs and tables.

Read these first, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` and `fast-analyses-context.md` beside it: the project, the pooled datasets, the shared definitions (donor as the unit, the AD-against-control contrast, the metadata flags).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/log-track-b.md`: what Track B is and which agent does what.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/REPORT_PLAN.md`: the plan for the report: audience, structure, the figures to expect, the conventions. It is your brief for the report's shape.
4. The five analysis briefs, so you know what each analysis will produce: `docs/prompts/track-b/dispatched/` (the B1 to B5 files; the later short messages to the same agents are updates).

## The five analyses and where their results land

| Agent | Question | Folder under `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/` |
|---|---|---|
| B1 | Which metadata structures each team's embedding and clustering; which clusters one metadata value defines | `metadata_structure/` |
| B2 | Does cell-type differential expression, AD against control, hold in each half of each flag? | `metadata_sensitivity_de/` |
| B3 | Does cell-type composition hold? | `metadata_sensitivity_composition/` |
| B4 | Do the cell populations (embedding and clustering) hold? | `metadata_sensitivity_clustering/` |
| B5 | Do the 59 published claims hold? | `metadata_sensitivity_claims/` |

Each agent writes a `report.md`, a `methods.md` and its tables and figures there when it finishes. Large tables stay on NEMO under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/<folder>/`; you may copy small ones with `ssh nemo`/`rsync` (read only; never write on NEMO, never open `META_DATA.xlsx`).

## What to do now

Nothing is finished yet, but B1 has already published its metadata inventory and per-donor flags in `metadata_structure/tables/` (`metadata_inventory.tsv`, `donor_flags.tsv`, `flag_donor_counts.tsv`, `flag_medians.json`, `library_flags.tsv`, `object_keys.tsv`). So:

1. Build the report skeleton in `analyses/report/` following the plan: `report.md` with every section present, a placeholder in each section that says which analysis will fill it, and a figure and table numbering scheme.
2. Write section 1 (data and design) for real, from B1's tables: donors and cells per study and condition, the flags, the assessability table (donors of each condition in each half of each flag, with the halves that cannot test the contrast marked), and which flags split along study lines. Make its figures and tables.
3. Write the figure scripts for the other sections now, in `analyses/report/scripts/`, against the outputs each analysis is likely to produce, with a shared style module (one colour-blind-safe palette, consistent colours for flags and verdicts, captions that state donors and intervals). Test each script on small synthetic tables of the expected shape so that it works the moment real tables arrive; keep the synthetic tables under `scripts/test_data/` and never let one reach the report.
4. Find out how to render the report to HTML and PDF on this Mac (pandoc, Quarto, or the `make-pdf` skill available to you) and render the skeleton once.

Then stop and hand back. **Do not wait or poll for results.** I will send you a message each time an analysis finishes, naming its folder, and you will then bring it into the report: read its `report.md` and `methods.md`, make its figures and tables with your scripts (adapting them to the real table formats, not the other way round), write its section, update the summary and the synthesis, re-render, and record the update in `CHANGES.md`.

## Standards

- Every number in the report comes from a table by a script. Nothing is typed by hand or copied from a hand-back message.
- Report what each analysis found, including its caveats, without strengthening it. If an analysis's own report and its tables disagree, the tables win and you say so.
- A flag confounded with study is "not separable", never an effect. A half that cannot test the contrast is "not assessable".
- The labels behind these analyses were not made blind, and the pooled objects are after each team's quality control: the summary says so.
- Write only in `analyses/report/`. The analysis folders belong to the agents producing them.

Your final message each time: what is now in the report, what is waiting on which analysis, and anything in an analysis that looked wrong to you.
