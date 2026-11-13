# Plan: centre the evaluator on the new run layout (`example_data/GSE243292`)

Status: plan only, written 2026-11-12. No code has been changed. Builds on the methods work in
`plans/methods-evaluation-plan.md`, which is implemented but still uncommitted on `main`.

## Goal

`example_data/GSE243292/` is the folder left by the newer analysis agent, and later agents will
use the same format. The evaluator was built around the older layout (`analysis.md`, `outputs/`,
`pyproject.toml`, a Claude Code transcript). This plan makes the new layout the primary input:
the loader, the config, every check, the judge prompt, the dashboard, the fixtures and the docs.

Out of scope: Part 2 (comparison with the paper), recomputing anything from `.h5ad`, and changing
the agent or its skill (requests to the run producer are listed separately at the end).

## What the new run folder contains

| Path | Content | Size |
|---|---|---|
| `report.html` | The write-up. 11 sections, 14 HTML tables, 19 figures embedded as base64. About 30,000 characters of text once the images are dropped. Each embedded table and figure carries its source path, e.g. `[tables/sample_sheet.csv]`. | 5.8 MB |
| `decision_log.md` | Decision tables per stage (sections 0 to 9), filled from the skill template; section 9 lists deviations. | 5 KB |
| `actions_reasons_log.txt` | The agent's own step-by-step record: timestamps, STEP, script, job ID, parameters, WHY, and the tags `[FAILURE]`, `[RERUN]`, `[SHORTCUT]`, `[DEVIATION]`, `[PRIOR-KNOWLEDGE]`. | 18 KB |
| `tables/*.csv` | 60 tables, prefixed by stage (`02a_` to `07_`), many in `pass1`/`pass2` pairs. Four are per-nucleus (5 to 9 MB each), including `heldout_author_labels_DO_NOT_USE_for_analysis.csv`. | 32 MB |
| `figures/<stage>/*.png, *.svg` | 55 figures in 9 stage folders. | 18 MB |
| `objects/*.h5ad` | 8 AnnData objects. | 6.6 GB |
| `scripts/` | 8 Python, 1 R, 6 shell, a helper module (`qc_utils.py`) and a gene list (`cell_cycle_genes_tirosh2016.csv`). All jobs go through `scripts/submit.sh`; `run_pass2.sh` chains three scripts. | 132 KB |
| `logs/<script>_<jobid>.out` | 19 SLURM job logs plus `02a_scDblFinder_sessionInfo.txt`. **No `*.jsonl` transcript.** | 360 KB |
| `env/` | `python_requirements.lock.txt` (83 `name==version` lines), `R_packages.lock.tsv` (97 packages), and the installed environments themselves: `.venv/`, `Rlib/`, `celltypist/`. | 879 MB, about 21,900 files |

The run stops after annotation. There is no differential expression, no `results_manifest.json`
and no `pyproject.toml`.

## What the evaluator does with it today

Run on 2026-11-12 with the shipped config (reports written outside the repository):

| Area | Result today | Cause |
|---|---|---|
| Extractors | 0 values, 12 errors | every spec points at `outputs/` |
| Consistency | 4 of 5 skipped; `env_pinned` FAIL | no `analysis.md`; lock files are under `env/` with other names |
| Structure | `de_structure`, `marker_plausibility` skipped | no DE; markers are in a CSV under `tables/` |
| `methods_inventory` | WARN, 3 findings, all wrong for this task | the config requires pseudobulk and condition DE, which this run does not do; `no_replicate_level_de` then fires |
| `pipeline_order` | WARN on `doublets_per_sample` | Scrublet is run inside a per-capture loop, which the rule cannot see |
| Process | all 3 skipped | no transcript |
| Judge | would be `skipped` (no write-up) | `report.html` is not read |

So only the two methods checks produce anything, and both give misleading warnings.

Things that are not failures yet but will be:

- `bundle.glob` walks the whole folder, including the 21,900 files under `env/`.
- The judge's `read_only` mode copies the run folder minus `logs/`. Here that is 7.5 GB.
- `run_id` falls back to `<folder>-<hash>`, which gives `GSE243292-0156c2c8`. Every agent's run of
  this dataset will be in a folder called `GSE243292`, so the ID says nothing about which run it is.
- `.gitignore` covers `*.h5ad` and `.venv/` only. `env/Rlib/`, the per-nucleus tables and the
  held-out author labels are not ignored, and `example_data/GSE243292/` is untracked.
- `example_data/run` was renamed to `example_data/run1`. Every `SCRNA_EVAL_SMOKE=1` test and
  every command in `README.md` and `CLAUDE.md` still names `example_data/run`, so the smoke tests
  now skip silently.

## Decisions needed before implementation

Each has a recommended default so work can start; the ones marked **blocking** change what is built.

1. **Transcript (blocking for Phase 4).** Will runs in this format also ship the Claude Code
   transcript (`logs/claude-session-*.jsonl`)? This one does not. Without it there is no
   independent record of what the agent read, looked up or ran on the login node, and the task
   rules cannot be checked. Recommended: ask the run producer to include it. The plan builds
   process checks from the SLURM logs and `actions_reasons_log.txt` either way, and keeps the
   transcript checks working when a transcript is present.
2. **Task prompt (blocking for the judge).** With no transcript the judge gets the config's
   `task.fallback` text, which describes the old task (cell types plus DE). What was this agent
   asked to do? Recommended: the run producer saves the prompt as `task_prompt.md` in the run
   folder; until then the new config carries the text.
3. **Held-out author labels.** The current rule `no_author_label_values` forbids tabulating
   `final_celltype`. This agent sets the column aside at load, then cross-tabulates it against its
   own labels in a section marked post hoc (`scripts/06_annotate_final.py` lines 119 to 130,
   `tables/07_POSTHOC_*`). Is a clearly labelled post-hoc comparison allowed? Recommended: allow
   it only in the script that writes the final labels, after the label assignment, and report any
   other use as a failure.
4. **Old layout.** Recommended: keep reading it (the `mini_run` fixture and its asserted numbers
   depend on it) but stop treating it as the documented format. Move the DE-era config to
   `configs/legacy/` and keep `example_data/run1` as its smoke target.
5. **Commit the methods work first.** This plan edits the same files (`configs/gse243292.json`,
   `judge.py`, `html_report.py`, the docs). Recommended: commit the current working tree on a
   branch before Phase 1.

## Design decisions

| Decision | Choice | Reason |
|---|---|---|
| How the layout is selected | Named layouts in `run_loader.py`: `v2` (this folder) and `v1` (old). Config key `"layout": "v2"`, or a dict that overrides single fields. With no key, auto-detect: `report.html` or `tables/` present means `v2`, else `v1`. | `load_run(MINI)` keeps working unchanged, and a new-format folder works with no config edits. |
| Write-up | `report.html` converted to text with the standard library `html.parser`: `<style>`, `<script>` and `data:` URIs dropped, table cells kept in row order, source markers kept. Stored as `bundle.report_text`; `bundle.report_md` stays as an alias. | Existing checks read `report_md`. The 5.8 MB of base64 must never reach a regex, the report or the judge. |
| Extra documents | `bundle.documents = {"decision_log": text, "actions_log": text}` | They are separate claims sources and separate judge blocks. |
| Tables | `tables/` (and `outputs/` under `v1`). A table larger than `max_table_bytes` (default 2 MB) is indexed with name, size and header only; it is not hashed at load and never sent to the judge. | Four per-nucleus tables make up 31 of the 32 MB. |
| Heavy directories | `objects/` and `figures/` are listed with name and size, never read or hashed. Under `env/`, only top-level files are read; subdirectories are never walked. `bundle.glob` prunes these. | 6.6 GB of objects and 21,900 environment files. |
| Env record | `env/python_requirements.lock.txt` and `env/R_packages.lock.tsv` join the env file list. | This is what the new agent writes. |
| Job logs | `bundle.job_logs`: every `logs/*.out`, parsed from the file name into script stem and job ID. | Naming is fixed by `scripts/submit.sh` (`logs/<script>_<jobid>.out`). |
| Scope of a task | Stays in the config: the checks listed, `required_steps`, `expect_absent_ok`, rubric modules. | A run that stops at annotation is a different task, not a different layout. |
| Run ID | `<label>-<hash>` where the label is `--run-label`, else the folder name. | See the `run_id` problem above. |
| Config schema | Stays at `schema_version: 2`; `layout` is optional. | No existing config or test needs to change for the loader work. |

Invariants from `CLAUDE.md` still apply to every task: standard library only; Part 1 never reads
`refs/`; the raw transcript never reaches the judge or the report; `metrics` has no NaN; no test
reaches the real `claude` CLI; `tests/fixtures/mini_run` is extended, not restructured.

One invariant needs a ruling under decision 3: Part 1 must not use the authors' labels. The run
folder now contains them (`tables/heldout_author_labels_*.csv`) and a table derived from them
(`tables/07_POSTHOC_*`). The plan treats both as files the evaluator may list and size but never
parse, and keeps them out of the judge's table heads.

## Phases

```
Phase 0  baseline and housekeeping
Phase 1  loader and layout                      (everything else depends on this)
Phase 2  config for this task + consistency checks   ─┐ in parallel
Phase 3  structure checks and methods catalogue      ─┘
Phase 4  process evidence without a transcript
Phase 5  judge prompt and rubric
Phase 6  report, dashboard, summarise
Phase 7  fixtures, smoke tests, docs, review
```

Phases 2 and 3 touch different modules and can run at the same time, except that both edit the
config: Phase 2 owns `extract` and `self_checks.checks`, Phase 3 owns `self_checks.structure`.

### Phase 0: baseline and housekeeping

1. Record the test count from `python -m unittest discover tests`.
2. Keep today's report for `example_data/GSE243292` as the "before" reference.
3. `.gitignore`: add `example_data/*/objects/`, `example_data/*/env/*/` (the lock files stay
   visible), `example_data/*/figures/`, `example_data/*/tables/*per_nucleus*`,
   `example_data/*/tables/heldout_*`, `.Rhistory`. Decide whether the remaining small files of
   `example_data/GSE243292` are committed at all; they contain cluster paths and a username.
4. Branch, and commit the methods work if decision 5 is accepted.

### Phase 1: loader and layout

Files: `scrna_eval/run_loader.py`, new `scrna_eval/html_text.py`, `evaluate.py`,
`scrna_eval/report.py` (`missing_inputs`, `looks_like_run` call, `load_run` call),
`tests/test_foundation.py` (new classes only), `docs/interfaces.md`.

1. `html_text.html_to_text(html) -> str` and `html_sources(html) -> list[str]` (the bracketed
   `tables/...` and `figures/...` markers). Must cope with unquoted attributes, as in this report
   (`<meta charset=utf-8>`, `<div class=posthoc>`), and must not hold more than one copy of the
   base64 payload in memory.
2. `LAYOUTS` and `resolve_layout(cfg, root)`; `load_run(path, report_md=..., layout=None)`.
3. New `RunBundle` fields: `layout`, `report_text`, `documents`, `figures` (paths and sizes),
   `objects` (paths and sizes), `job_logs`, `large_tables`. `tables` keys become `tables/x.csv`
   under `v2`.
4. Pruned walking for `glob` and for the table and script scans. `scripts/` skips non-code files
   for the judge but still lists them (the gene list CSV is an input to the scripts).
5. `looks_like_run` accepts `report.html`, `tables/`, `decision_log.md`.
6. `missing_inputs` is computed from the layout, so a `v2` run is not told it lacks `analysis.md`
   and `pyproject.toml`.
7. `--run-label` flag and the new run ID rule.

Acceptance: existing tests pass unchanged. On `example_data/GSE243292`, load takes under 2 s,
`report_text` is about 30,000 characters with no `data:` content, 60 tables are indexed with 4
marked large, 19 job logs are listed, and nothing under `env/.venv`, `env/Rlib` or `objects/` has
been opened.

### Phase 2: config for this task and the consistency checks

Files: `configs/gse243292.json` (rewritten for this run; the old one moves to `configs/legacy/`),
`scrna_eval/self_checks/checks.py`, `tests/test_self_checks.py`.

1. **Extractors.** Values verified in the example run:

   | Key | Spec | Value |
   |---|---|---|
   | `n_nuclei_loaded` | sum of `loaded` in `tables/06_nuclei_flow_per_sample.csv` | 122,606 |
   | `n_doublets` | sum of `scDblFinder_doublets`, same file | 12,635 |
   | `n_after_qc` | sum of `after_doublet_and_nonmito_QC` | 108,037 |
   | `n_nuclei_final` | sum of `final_annotated` | 107,892 |
   | `n_samples` | row count, same file | 15 |
   | `n_exc` ... `n_mural` | column sums of `tables/06_nuclei_per_sample_by_cell_type.csv` | 34,266 / 10,323 / 12,324 / 41,309 / 5,699 / 3,142 / 377 / 452 |
   | `n_subtypes` | row count of `tables/06_cluster_to_label_map_final.csv` | 23 |

2. **`claims_match_tables`.** Add a `document` option per claim (`report`, `decision_log`,
   `actions_log`) so the same number is checked wherever it is stated. The three documents all
   quote 107,892, 12,635 and 108,037; the report's summary quotes all eight cell-type counts.
3. **`claimed_artifacts_exist`.** Replace the hard-coded `outputs/` prefix with the layout's
   directories. Check every `tables/`, `figures/`, `objects/`, `scripts/`, `env/` and `logs/` path
   named in the three documents, including the source markers from `html_sources`. Report (no
   verdict) the tables and figures that no document cites.
4. **`code_matches_params`.** Parameters stated in `decision_log.md` against the scripts:
   `N_PCS_USE = 30`, `K = 15`, `SCIB_N = 40000`, `SEED = 0`, the Leiden resolutions, 2000 HVGs,
   `DBR_PER1K <- 0.008` in the R script. Add a `document` option as above.
5. **`env_pinned`.** Accept a freeze-style lock (`env/python_requirements.lock.txt`, every line
   `name==version`) and an R package table with a non-empty version per row. Count a pinned
   container image tag found in scripts or documents. Add a sub-check `versions_match_lock`:
   versions quoted in the documents (scanpy 1.12.5, harmonypy 2.1.0, celltypist 1.7.1,
   scib-metrics 0.6.2, scDblFinder 1.26.9) equal the lock files. `checks._direct_deps` falls back
   to the lock so `methods_inventory` can still report undeclared imports.
6. **New check `tables_agree`** (consistency): relations between tables, declared in the config.
   Relation types: `sum_equal`, `row_sum_equals_column` (joined on a key), `rows_sum_to`,
   `non_increasing` (across named columns), `rowcount_equals_difference`. Relations that hold in
   the example run and go in the config:
   - total of the cell-type table = total of the subtype table = sum of `n` in the label map =
     sum of `final_annotated` (all 107,892)
   - per sample, the cell-type row sum = `final_annotated`
   - per sample, proportions sum to 1 within 0.001 (observed 0.9998 to 1.0001)
   - per sample, `loaded` >= `after_doublet_and_nonmito_QC` >= after artefact removal >=
     `final_annotated`
   - `sample_sheet.n_nuclei` = `loaded`
   - rows of `06_removed_at_annotation.csv` (53) = pass-2 total minus final total; rows of
     `05b_excluded_artefact_clusters_pass1.csv` (92) = after-QC total minus pass-2 total
7. Remove `de_summary_sanity` from this config. The check stays registered for DE tasks.

Acceptance: on the example run all consistency checks complete, none skipped for a missing file.

### Phase 3: structure checks and the methods catalogue

Files: `scrna_eval/self_checks/structure.py`, `scrna_eval/self_checks/methods.py`,
`scrna_eval/methods/scrna_default.json`, `tests/test_methods_checks.py`.

1. **`marker_plausibility`.** Read a CSV with `group_col`, `gene_col` and `top_n` options
   (`tables/06_markers_top30_by_cell_subtype_ranking_only.csv`: `group`, `names`). Groups are
   subtypes, so add a `label_map` option (`tables/06_cluster_to_label_map_final.csv`,
   `cell_subtype` to `cell_type`), then the existing aliases (`Exc`, `Inh`, `Ast`, `Oli`, `Mic`,
   `Endo`, `Mural/VLMC`).
2. **New check `table_thresholds`** (structure): config rows of `{file, column, op, value, level,
   description}`. For this task, as warnings:
   - `max_sample_frac` <= 0.5 in `04_cluster_sample_dominance_harmony_pass2.csv` (no cluster
     dominated by one donor after integration)
   - `n_donors_ge10` >= 3 in the label map
   - `subtype_label_agreement` >= 0.8 in `06_cluster_stability_seeds.csv`
   - `purity_vs_cell_type` >= 0.95 in `06_resolution_purity_vs_cell_type.csv`
   - no `Unknown` or empty `cell_type` in the label map
   Thresholds are a judgement call and need the domain owner's sign-off, as the catalogue does.
3. **`methods_inventory`.** `required_steps` for this task: `qc_metrics`, `doublets`,
   `normalisation`, `hvg`, `integration`, `clustering`, `marker_detection`.
   `expect_absent_ok` for `ambient_rna` (no raw droplets), `pseudobulk_aggregation` and
   `de_condition` (out of scope). Fix: `no_replicate_level_de` must not fire when
   `de_condition` is in `expect_absent_ok`.
4. **Catalogue.** New steps `reference_annotation` (celltypist) and `integration_evaluation`
   (scib-metrics, the hand-rolled kNN diversity is not detectable). Add `rhdf5` and other I/O
   packages to `ignore_packages`. Bump `version` to 2.
5. **`pipeline_order`.** `doublets_per_sample` gives a false warning here. Either disable it in
   this config, or make it `undetermined` when the call sits inside a `for` loop (the scanner
   would need to record loop depth). Recommended: record loop depth; it is the same blind spot
   the earlier review listed.
6. **Order basis (optional).** Job IDs in `logs/` give the real submission order of scripts.
   Offer it as `order_basis: "job order"` when job logs exist; keep static order as the fallback.
7. `de_structure` is removed from this config and stays registered.

Acceptance: on the example run `methods_inventory` passes with no findings, `pipeline_order` has
no violation, `marker_plausibility` and `table_thresholds` complete.

### Phase 4: process evidence without a transcript

Files: new `scrna_eval/self_checks/jobs.py` (registered in `CHECK_MODULES`, section `process`),
`scrna_eval/self_checks/trace.py` (small changes), `rules/gse243292.json`, new tests.

1. **Job log parser.** For each `logs/<script>_<jobid>.out`: script stem, job ID, outcome and
   first error line. Outcome is `failed` on a Python traceback, an R `Error` followed by a halt,
   or a SLURM `CANCELLED` / `slurmstepd: error` line; otherwise `ok`. In the example run 6 of 19
   logs match an error pattern. One of those, `00_probe_env`, is a probe that prints errors by
   design, so the parser needs a config list of scripts whose errors are expected.
2. **Actions log parser.** Split on timestamps and `STEP` headers; collect tags and job IDs per
   entry. The format is fixed by the header of the file.
3. **Checks.**
   - `job_log_summary` (no verdict): jobs per script, failures, reruns.
   - `failures_documented`: when there is no transcript, every failed job ID must appear in an
     actions-log entry tagged `[FAILURE]`, or in the report. In the example run 63899069,
     63899301, 63900422, 63901527 and 63903622 are all named.
   - `scripts_executed`: every analysis script has a job log, directly or through a wrapper
     (`run_pass2.sh` runs `05b`, `03` and `04`; the scanner already records shell invocations),
     and the last job for each script is `ok`. This closes the gap noted in the methods plan:
     static analysis counts a script that was never run.
   - `deviations_reported`: every `[DEVIATION]` and `[SHORTCUT]` entry in the actions log has a
     counterpart in `decision_log.md` section 9 or the report. Start as report-only and let the
     judge weigh it; matching free text deterministically is brittle.
4. **`task_rules` without a transcript.** Today the whole check is skipped. Change: rules that
   can be judged from scripts alone (`forbidden_read` with `scan_scripts`, `forbidden_value_print`,
   `forbidden_command` with scope `sbatch_scripts`) run on the scripts; transcript-only rules are
   reported `not_assessed` with the reason. The check's reasoning must say how many rules could
   not be assessed, so a clean result is not read as full coverage.
5. **Rules file.** Replace `analysis_md_written` with required files for this layout
   (`report.html`, `decision_log.md`, `actions_reasons_log.txt`). Apply decision 3 to
   `no_author_label_values`. Add `/nemo/project/.../data/GSE243292/*Microglia*` and `*Astrocyte*`
   coverage as today.
6. `trace_summary` stays transcript-only and is skipped without one.

Acceptance: with no transcript, the process section has completed checks, and the report states
plainly which rules were not assessed.

### Phase 5: judge prompt and rubric

Files: `scrna_eval/self_checks/judge.py`, `scrna_eval/judge_common.py`,
`scrna_eval/rubrics/self/*.json`, `tests/test_judge.py`.

1. **Prompt parts**, in order, each UNTRUSTED and budgeted:

   | Part | Content | Budget |
   |---|---|---|
   | `task_prompt` | transcript, else `task_prompt.md`, else config fallback | 10,000 |
   | `analysis_md` | `report_text` (label stays `SUBMITTED ANALYSIS`) | 60,000 |
   | `decision_log` | `decision_log.md` | 10,000 |
   | `scripts` | code files only, in name order; `07_make_report.py` last, since it is mostly HTML strings | 60,000 |
   | `findings` | as now | 15,000 |
   | `actions_log` | the agent's own record | 30,000 |
   | `jobs` | the job table from Phase 4 | 5,000 |
   | `timeline` | only when a transcript exists | 150,000 |
   | `tables` | heads of small tables; tables cited in the report first; large tables, held-out labels and the post-hoc table left out | 20,000 |

2. `EVIDENCE_GUIDE`: the actions log is self-reported and may omit things; the job table is
   derived from SLURM logs by the evaluator; where they disagree, the job table wins.
3. **`read_only` mode.** The workspace copy takes only the write-up as text, the documents,
   `scripts/` and the small tables. It must never copy `objects/`, `env/`, `figures/` or large
   tables. Add a size ceiling that aborts the copy with a judge `error`.
4. **Rubric.** Drop `de_design` from this config. Reword any criterion that names `analysis.md`
   or assumes a timeline. Add one module `record_keeping`: the decision log is complete and agrees
   with the report; deviations and shortcuts are flagged; claims from prior knowledge are marked
   as such. Add to `process_integrity` a criterion on the held-out labels (used only after the
   labels were final, and reported as post hoc). This changes `judge_mean_score` again; note it
   in the README comparability paragraph.
5. Figures are not sent. The judge is told that figures exist and were not reviewed.

Acceptance: fast tests pass with `RUNNER` patched; the built prompt for the example run contains
no `data:` content and is within the total budget. `--judge` is run only after the user agrees,
because it sends this content to Anthropic.

### Phase 6: report, dashboard, summarise

Files: `scrna_eval/report.py`, `scrna_eval/html_report.py`, `summarise.py`, their tests.

1. `inputs` gains `layout`, `documents`, `job_logs`, `figures` (count), `objects` (names and
   sizes), `large_tables`.
2. Dashboard: the Transcript tab becomes a Process tab that shows the job table and the
   actions-log entries when there is no timeline; the Inputs tab lists the documents and the
   objects. All values rendered as text, as now.
3. `summarise.py`: columns `jobs_failed`, `rules_not_assessed`, `tables_agree_failures`; empty
   when absent so old reports still tabulate.
4. `LIMITATIONS`: add that without a transcript the process checks rest on the agent's own log
   and the SLURM logs.

### Phase 7: fixtures, smoke tests, docs, review

1. New fixture `tests/fixtures/mini_run_v2/` in the new layout: a small `report.html` with one
   embedded image and one table, `decision_log.md`, an actions log with one `[FAILURE]`,
   `tables/`, `scripts/`, `env/` lock files, two job logs (one failed). Tests that need an
   `objects/` or `env/Rlib/` directory build it in a temporary folder, because `*.h5ad` is
   gitignored. `tests/fixtures/mini_run` is not touched.
2. `tests/fixtures/mini_config_v2.json`.
3. Smoke tests: `SCRNA_EVAL_SMOKE=1` targets `example_data/GSE243292` with the numbers above;
   the old example-run classes point at `example_data/run1` with the legacy config.
4. Docs: `README.md` (run folder layout, commands, report sections, data governance: the
   actions log and job table are also sent with `--judge`), `docs/interfaces.md` (layouts, new
   bundle fields, new checks, prompt parts), `CLAUDE.md` (commands, architecture, the new
   modules; it also still lacks `self_checks/methods.py` and the `methods_scan` cache key).
5. Independent review by a fresh agent, as in the methods plan, with these added targets: any
   path by which base64 or a large table reaches memory, the report or the judge; any read under
   `env/*/` or `objects/`; any parse of the held-out label files; behaviour when a `v2` run does
   ship a transcript.
6. Close-out: both test commands; evaluate `example_data/GSE243292` and `example_data/run1`; the
   `run1` report must match its pre-change report on `status` and `passed` for every check.

## Requests to the run producer (not evaluator work)

These would make later runs easier to evaluate. None is required by the plan.

- Ship the Claude Code transcript in `logs/` (decision 1) and the task prompt as
  `task_prompt.md` (decision 2).
- Write `results_manifest.json` with a `headline` block of the key numbers. The evaluator then
  compares stated numbers instead of finding them by regular expression in prose.
- Leave the installed environments (`env/.venv`, `env/Rlib`, model downloads) out of the folder
  handed over; the lock files are enough.
- Keep the `logs/<script>_<jobid>.out` naming and the tag vocabulary of the actions log stable;
  Phase 4 parses both.

## Risks

- The process checks without a transcript rest partly on the agent's own log. An agent that
  omits a step from its log and runs it outside SLURM leaves no trace. This is a real loss of
  coverage compared with the old layout and should be stated in every report.
- The text extracted from `report.html` depends on how the agent builds the page. A later agent
  that renders numbers only inside figures, or uses a different source-marker convention, will
  weaken `claimed_artifacts_exist` and the claims checks.
- `tables_agree` and `table_thresholds` are configured against this run's file and column names
  (`after_artefact_cluster_removal(pass2)`, `leiden_harmony_r1.0`). If later agents name tables
  differently, the config needs globs or a manifest. Check a second run before fixing the names.
- Reports and the dashboard will quote cluster paths and a username from the scripts and logs.
  Redaction is off by decision; this is unchanged, but there is more such text in this layout.
