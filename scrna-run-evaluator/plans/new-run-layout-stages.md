# Stages for `new-run-layout-plan.md`

Written 2026-11-12. Splits `plans/new-run-layout-plan.md` (the "plan") into 10 stages, each sized
to fit one session of about 100k tokens including reads, edits, test output and subagent digests.
This file does not repeat the plan's content: each stage names the plan lines it implements.

Token figures are bytes / 4, measured on the working tree on 2026-11-12. Baseline: 267 tests,
9 skipped, 3.2 s.

## How to run a stage

1. Start a fresh session. Read: this section, the stage's own section, the plan lines it names,
   and `plans/stages-handoff.md` (created by Stage 1).
2. Read only the files listed under "Read". Anything under "Do not read" is reached by `grep`,
   by a line range, or through a subagent.
3. Finish with `python -m unittest discover tests`, then append to `plans/stages-handoff.md`:
   what was built, any deviation from the plan, new public names (functions, bundle fields,
   config keys, check names), and doc notes for Stage 9. Keep each entry under 40 lines.
4. Commit on the working branch only when the user asks.

Rules that apply to every stage:

- Never `Read` these in the main session: `example_data/GSE243292/report.html` (5.8 MB, base64),
  anything under `logs/` (360 KB, about 90k tokens), `tables/*per_nucleus*`, `env/*/`,
  `objects/`. Use a subagent or a short script that prints counts and a few lines.
- Never parse `tables/heldout_author_labels_*` or `tables/07_POSTHOC_*`, in code or by hand.
- `docs/interfaces.md` (8.5k tokens) is read by section via `grep -n '^#'`, not whole. Stages 1
  to 8 record doc changes in the handoff file; Stage 9 writes them.
- No `--judge` run without the user's agreement.

## Change to the plan's order

The plan builds the `mini_run_v2` fixture in Phase 7, but the tests of Phases 1 to 6 need it.
Stage 1 therefore creates a minimal `tests/fixtures/mini_run_v2/` and `mini_config_v2.json`, and
each later stage extends them for its own checks. Stage 9 only completes and documents them.

## Overview

| Stage | Covers | Depends on | Estimate | Blocked by decision |
|---|---|---|---|---|
| 1 | Phase 0, Phase 1, seed fixture | none | 95k | 5 (commit first) |
| 2 | Phase 2: config and consistency checks | 1 | 90k | none |
| 3 | Phase 3 items 1 to 4, 7: structure checks, catalogue | 1 | 70k | none |
| 4 | Phase 3 items 5, 6: scanner loop depth, order basis | 1 | 80k | none |
| 5 | Phase 4 items 1 to 3: job and actions-log checks | 1 | 80k | none |
| 6 | Phase 4 items 4 to 6: task rules without a transcript | 5 | 70k | 1, 3 |
| 7 | Phase 5: judge prompt and rubric | 2, 3, 5, 6 | 90k | 2, 3 |
| 8 | Phase 6: report, dashboard, summarise | 5, 6 | 90k | none |
| 9 | Phase 7 items 1 to 4: fixtures, smoke tests, docs | 1 to 8 | 85k | 4 |
| 10 | Phase 7 items 5, 6: review and close-out | 9 | 70k | none |

```
1 ──┬── 2 ──────────────┐
    ├── 3 ──────────────┤
    ├── 4               ├── 7 ──┐
    └── 5 ── 6 ─────────┤       ├── 9 ── 10
                 └───── 8 ──────┘
```

Stages 2, 3, 4 and 5 can run at the same time in separate worktrees. Config ownership in
`configs/gse243292.json`: Stage 2 writes the file and owns `extract` and `self_checks.checks`;
Stage 3 owns `self_checks.structure`; Stage 4 edits only the `pipeline_order` options; Stage 5
owns `self_checks.process`; Stage 7 owns `self_checks.judge`. If Stage 2 has not landed, the
other stages put their config block in the handoff file and Stage 2's owner merges it.

---

## Stage 1: housekeeping, loader and layout

Plan lines 88 to 110 (design decisions), 128 to 162 (Phases 0 and 1).

Read (about 22k): `scrna_eval/run_loader.py` (2.2k), `scrna_eval/report.py` (3.8k),
`evaluate.py` (0.9k), `tests/test_foundation.py` (4.6k), `.gitignore`, the loader and bundle
sections of `docs/interfaces.md` (about 3k).

Do not read: `report.html`; `html_report.py`; any check module.

Subagents:
- One `Explore` agent, before writing `html_text.py`: "Describe the HTML structure of
  `example_data/GSE243292/report.html` without printing base64: tag inventory, how tables and
  `<img>` are written, the exact form of the source markers, unquoted attributes, and the text
  length once `data:` URIs are removed. Return under 60 lines."
- None for the code; the loader is one file and must stay in the main context.

Deliverables:
- Phase 0 items 1 to 4. The branch and the commit of the methods work need the user's go-ahead.
- Phase 1 items 1 to 7.
- `tests/fixtures/mini_run_v2/`: `report.html` (one table, one embedded image, source markers,
  unquoted attributes), `decision_log.md`, `actions_reasons_log.txt`, two tables, one script,
  both lock files, two job logs. `tests/fixtures/mini_config_v2.json` with `"layout": "v2"` and
  no checks yet.
- `plans/stages-handoff.md` with the final `RunBundle` field list and the `LAYOUTS` shape.

Acceptance: plan lines 159 to 162. Check "nothing under `env/.venv`, `env/Rlib`, `objects/` was
opened" with a test that patches `open`, on a temporary folder.

## Stage 2: task config and consistency checks

Plan lines 164 to 212.

Read (about 20k): `scrna_eval/self_checks/checks.py` (6.3k), `scrna_eval/extractors.py` (1.4k),
`configs/gse243292.json` (1.9k), `tests/test_self_checks.py` (4.1k), `mini_config_v2.json`, the
`RunBundle` part of `run_loader.py`, `example_data/GSE243292/decision_log.md` (1.2k).

Do not read: `actions_reasons_log.txt` whole (4.6k; `grep` the numbers), the example scripts
whole (`grep` the parameter names from item 4).

Subagents:
- One `general-purpose` agent at the start, in parallel with reading the code: "Using only the
  standard library `csv` module, verify each value and relation in plan lines 169 to 209 against
  `example_data/GSE243292/tables/`. Report exact column names, any value that differs, and for
  each quoted number which of the three documents states it and in what form (thousands
  separators, wording). Do not open the held-out or post-hoc tables." This keeps 60 table
  headers out of the main context.

Deliverables: move the old config to `configs/legacy/`; the new config; items 1 to 7; tests on
`mini_run_v2` (extend its tables so each `tables_agree` relation type has a passing and a
failing case).

Order inside the stage, so a session that runs short stops at a clean point: items 1, 3, 2, 4
first (existing checks made layout-aware), then item 6 (`tables_agree`), then item 5
(`env_pinned`). If the context passes 80k before item 5, hand item 5 to a follow-up session and
say so in the handoff file.

Acceptance: plan line 212.

## Stage 3: structure checks and the methods catalogue

Plan lines 214 to 240 (items 1 to 4), 247 to 250.

Read (about 14k): `scrna_eval/self_checks/structure.py` (2.6k), `scrna_eval/self_checks/methods.py`
(4.1k), `scrna_eval/methods/scrna_default.json` (3.3k), the `methods_inventory` test classes of
`tests/test_methods_checks.py` (find them with `grep -n '^class'`; do not read all 8.7k).

Do not read: `methods_scan.py`, `tests/test_methods_scan.py` (Stage 4).

Subagents: none needed. The five thresholds in item 2 can be checked with one short script.

Deliverables: items 1 to 4 and 7; `self_checks.structure` block; `table_thresholds` tests on
`mini_run_v2`. Record in the handoff file that the thresholds await the domain owner's sign-off.

Acceptance: `methods_inventory` passes with no findings on the example run;
`marker_plausibility` and `table_thresholds` complete.

## Stage 4: scanner loop depth and order basis

Plan lines 241 to 246.

Read (about 25k): `scrna_eval/methods_scan.py` (10.7k), the `pipeline_order` part of
`scrna_eval/self_checks/methods.py` (about 1.5k), the scanner test classes that cover call
recording in `tests/test_methods_scan.py` (about 4k of 12.9k, by `grep -n '^class'`), the
Scrublet loop in `example_data/GSE243292/scripts/02b_qc_flags.py` (1.5k).

Subagents:
- Optional `Explore` agent if the scanner's call-record shape is not clear after reading:
  "List every place that builds or consumes a call record in `methods_scan.py` and
  `self_checks/methods.py`, with line numbers."

Deliverables: loop depth on call records; `doublets_per_sample` returns `undetermined` inside a
loop; `order_basis: "job order"` when `bundle.job_logs` is non-empty (uses the Stage 1 field
only, not Stage 5). Bump the `methods_scan` cache key if the record shape changes.

Acceptance: no `pipeline_order` violation on the example run; existing scanner tests unchanged.

## Stage 5: job logs and the actions log

Plan lines 252 to 275 (items 1 to 3).

Read (about 12k): `scrna_eval/registry.py` (1.4k), the `RunBundle` part of `run_loader.py`, the
first 60 lines and one full entry of `actions_reasons_log.txt`, `scripts/submit.sh` and
`scripts/run_pass2.sh` (0.4k), the `CheckResult` section of `docs/interfaces.md`.

Do not read: any file under `logs/`; `trace.py` (Stage 6).

Subagents:
- One `Explore` agent first: "For each of the 19 `logs/*.out` files in
  `example_data/GSE243292/`, report script stem, job ID, whether it contains a Python traceback,
  an R `Error` plus halt, `CANCELLED` or `slurmstepd: error`, and the first error line (one line,
  truncated to 200 characters). Then list every job ID that appears in `actions_reasons_log.txt`
  with the tags on its entry. Return a table only." The digest is the test oracle for the parser.

Deliverables: `scrna_eval/self_checks/jobs.py` with both parsers and the four checks, registered
in `CHECK_MODULES`; `tests/test_jobs.py`; the `expected_error_scripts` config list; extend
`mini_run_v2` with a rerun and a `[DEVIATION]` entry. Store the parsed job table in `ctx["cache"]`
under a new reserved key and name it in the handoff file (Stages 7 and 8 consume it).

Acceptance: on the example run, 6 of 19 logs match an error pattern, `00_probe_env` is exempt,
and the five job IDs in plan line 267 are found documented.

## Stage 6: task rules without a transcript

Plan lines 276 to 288 (items 4 to 6). Needs decisions 1 and 3.

Read (about 20k): `scrna_eval/self_checks/trace.py` — the `task_rules` function and its rule
handlers only (about 4k of 9.7k, by `grep -n 'def '`), `rules/gse243292.json` (1k), the
`task_rules` classes of `tests/test_trace.py` (about 3k of 6.8k),
`example_data/GSE243292/scripts/06_annotate_final.py` lines 100 to 140 (decision 3).

Subagents: none.

Deliverables: items 4 to 6; `not_assessed` per rule with a reason and a count in the reasoning;
the rules file for this layout. If decision 3 is still open, implement the recommended default
behind a rule option and record that in the handoff file.

Acceptance: plan lines 287 to 288; every existing transcript test passes unchanged.

## Stage 7: judge prompt and rubric

Plan lines 290 to 324. Needs decisions 2 and 3.

Read (about 21k): `scrna_eval/self_checks/judge.py` (5.6k), `scrna_eval/judge_common.py` (5.3k),
`scrna_eval/rubrics/self/process_integrity.json`, `reproducibility.json`,
`code_matches_writeup.json` (0.3k), `tests/test_judge.py` by class (about 4k of 6.6k), the
handoff entries of Stages 1, 5 and 6.

Subagents:
- One `Explore` agent: "`grep` every rubric module in `scrna_eval/rubrics/self/` and every
  prompt string in `judge.py` and `judge_common.py` for `analysis.md`, `timeline`, `transcript`,
  `outputs/`. Return file, line and the sentence." Gives the rewording list for item 4.
- After the code is written, one `general-purpose` agent: "Build the judge prompt for
  `example_data/GSE243292` with `RUNNER` patched. Report the size of each part, the total,
  whether `data:` appears anywhere, and whether any held-out, post-hoc or large table name
  appears in the `tables` part. Do not print the prompt." The prompt is about 50k tokens and
  must not enter the main context.

Deliverables: items 1 to 5; `record_keeping.json`; the `read_only` size ceiling with a test in a
temporary folder.

Acceptance: plan lines 322 to 324.

## Stage 8: report, dashboard, summarise

Plan lines 326 to 338.

Read (about 22k): `scrna_eval/report.py` (3.8k), `summarise.py` (1.6k),
`tests/test_html_report.py` (2.1k), the report-shape assertions in `tests/test_integration.py`
(about 2k of 4.4k), and from `scrna_eval/html_report.py` (15k) only the Transcript tab, the
Inputs tab and the tab registration (about 6k; locate with `grep -n -i 'transcript\|inputs\|tab'`).

Subagents:
- After the change, one `general-purpose` agent: "Run `python evaluate.py` on
  `example_data/GSE243292` and on `tests/fixtures/mini_run`, writing reports to the scratchpad.
  Open both HTML files in a headless check or parse them: confirm the Process tab shows the job
  table for the first and the timeline for the second, no `innerHTML` was added, and the embedded
  JSON still escapes `<`, `>`, `&`. Return pass or fail per point."

Deliverables: items 1 to 4.

Acceptance: old saved reports still tabulate in `summarise.py`; the dashboard renders for a run
with and without a transcript.

## Stage 9: fixtures, smoke tests, docs

Plan lines 340 to 353 (items 1 to 4). Needs decision 4.

Read (about 25k): `plans/stages-handoff.md` (all entries), `README.md` (6.6k),
`docs/interfaces.md` (8.5k), `CLAUDE.md` (already in context), the smoke-test classes
(`grep -rn SCRNA_EVAL_SMOKE tests/`).

Subagents, in parallel, each given the handoff file as its source of truth:
- `general-purpose`: update `docs/interfaces.md`.
- `general-purpose`: update `README.md` (layout, commands, report sections, data governance).
- Main session: smoke tests, fixture completion, `CLAUDE.md`.

If the docs are delegated, the main session reads neither file whole; it reviews the two diffs.
That brings the stage to about 60k.

Acceptance: both test commands pass; no command in `README.md` or `CLAUDE.md` names
`example_data/run`.

## Stage 10: independent review and close-out

Plan lines 354 to 359 (items 5, 6).

Read: the handoff file and the review findings only.

Subagents:
- Three fresh `general-purpose` reviewers in parallel, each given the code and one target, not
  the implementers' conclusions:
  1. any path by which base64 or a large table reaches memory, the report or the judge;
  2. any read under `env/*/` or `objects/`, and any parse of the held-out or post-hoc files;
  3. behaviour when a `v2` run ships a transcript, and when a `v1` run is evaluated (`run1`
     against its pre-change report: `status` and `passed` per check).
  Each returns findings as file, line, failure scenario.
- The main session verifies each finding before fixing it.

Deliverables: fixes with tests; the close-out runs in plan line 358; a short final entry in the
handoff file listing what is still open (decisions, threshold sign-off, the second run needed to
confirm file and column names).

---

## Decisions that gate stages

| Decision (plan lines 61 to 86) | Gates | If unanswered |
|---|---|---|
| 5: commit the methods work first | Stage 1 | Stage 1 stops after Phase 0 item 3 and asks |
| 3: held-out author labels | Stages 6, 7 | Recommended default, behind an option |
| 1: transcript shipped or not | Stage 6 | Build both paths, as the plan already does |
| 2: task prompt text | Stage 7 | Judge code is built; the config fallback text is left marked as a placeholder |
| 4: old layout | Stage 9 | Recommended default (keep reading `v1`, move config to `configs/legacy/`) |
