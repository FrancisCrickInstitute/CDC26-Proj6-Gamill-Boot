# Stage handoff for `new-run-layout-stages.md`

One entry per stage, appended when the stage ends: what was built, deviations from the plan, new
public names, doc notes for Stage 9. Under 40 lines each.

## Stage 1: housekeeping, loader and layout (2026-11-12)

Baseline before any change: 267 tests, 9 skipped. After Stage 1: 280 tests, 10 skipped.
Branch `new-run-layout`; the methods work is commit `1f04a20`. `example_data/` is left untracked
(cluster paths, a username), so the tracked `example_data/run` shows as deleted and is not staged.

Built:
- `scrna_eval/html_text.py`: `html_to_text(html: str|bytes) -> str`, `html_sources(html) -> list[str]`,
  `sources_in_text(text) -> list[str]`, `strip_data_uris(html) -> str`. Headings become `#`-prefixed
  lines, `<li>` becomes `- `, `<code>` is wrapped in backticks, one table row per line with cells
  joined by ` | `. `<style>`, `<script>`, `<title>`, `<head>` and `data:` URIs are dropped.
- `run_loader.LAYOUTS = {"v1": {...}, "v2": {...}}`. Keys of each layout: `report`,
  `report_format` (`md`/`html`), `documents` (`{name: file}`), `table_dirs`, `max_table_bytes`,
  `restricted` (fnmatch patterns), `listed_dirs` (`{bundle field: dir}`), `prune` (dirs never
  walked), `env_dir`, `env_expected`, `expects_manifest`. A resolved layout also has `name`.
- `resolve_layout(cfg_or_layout_value, root, report_md=None) -> dict`. Config key `layout` is a
  name or `{"base": "v2", <key>: <override>}`. No key: `report.html` or `tables/` present means `v2`.
- `load_run(path, report_md=None, layout=None, run_label=None)`.
- New `RunBundle` fields: `layout` (dict), `report_sources` (list of marker paths), `documents`
  (`{"decision_log": text, "actions_log": text}`, present ones only), `figures` and `objects`
  (`[{"path", "bytes"}]`), `job_logs` (`[{"path", "script", "job_id"}]`, files not read at load),
  `large_tables` (`{rel: {"bytes", "header", "restricted"}}`), `run_label`, `load_hash`.
  Properties and methods: `report_text` (alias of `report_md`, settable), `code_scripts` (scripts
  with a code suffix; `scripts` still holds every file), `document(key)` (`report` or a document
  key; raises `MissingInput`), `document_name(key)`, `is_restricted(rel)`.
- `bundle.env` under `v2` adds every top-level file of `env/` (keys like
  `env/python_requirements.lock.txt`); the six `v1` keys are still present (as absent).
- `report.missing_inputs` follows the layout. `evaluate.py --run-label LABEL` (option `run_label`).
- Fixture `tests/fixtures/mini_run_v2/` and `tests/fixtures/mini_config_v2.json` (no checks yet).
  Fixture totals: loaded 2,500; doublets 200; after QC 2,250; pass 2 2,225; final 2,200;
  Exc 1,280, Inh 550, Ast 370; 3 samples; job 1001 failed (traceback), 1002 ok.

Deviations from the plan:
- The example run has 62 table files, not 60. 57 are loaded lazily; `large_tables` has 5: three
  per-nucleus tables over 2 MB and two restricted ones (`tables/heldout_*`, `tables/*POSTHOC*`).
  Restricted tables are listed and sized only (`header` is `None`); `bundle.table()` and
  `read_bytes()` raise `ValueError` for them, so a check that asks for one reports `error`.
  A large, unrestricted table can still be read by name; it is not added to `bundle.tables`.
- `figures/` holds 49 files (47 png, 2 svg), not 55.
- `run_id`: the hash is now fixed at the end of `load_run` (files read at load), so it no longer
  depends on which tables the config's extractors read. With `--run-label` the ID is
  `<label>-<hash>` even when a transcript exists; without it the transcript session ID still wins.
- `report["inputs"]["layout"]` was NOT added: `test_no_deterministic_or_layout_keys` asserts its
  absence. Stage 8 adds the key and must update that test.
- `configs/gse243292.json` still has `"report_md": "analysis.md"`, which overrides the layout's
  write-up name. The Stage 2 config must drop that key.

Doc notes for Stage 9: `docs/interfaces.md` sections "CLI" (`--run-label`), "RunBundle" (all of
the above, the ignore and prune rules), "Tests and fixtures" (`mini_run_v2`); `README.md` run
folder layout. The three smoke-test errors with `SCRNA_EVAL_SMOKE=1` come from the rename of
`example_data/run` to `run1` and are Stage 9 work.

## Stage 3: structure checks and the methods catalogue (2026-11-12)

Built:
- `marker_plausibility` (`structure.py`): options `group_col` (`type_col` still read), `top_n`
  (`k` still read; `top_n` wins), `label_map` `{"file", "from", "to"}`, `level` (`fail` default,
  or `warn`). With `label_map`, metrics gain `label_map` `{file, from, to, n_labels,
  groups_not_in_map}` and `per_type[].mapped_type`.
- New check `table_thresholds` (structure): option `thresholds`, rows of `{file, column, op,
  value, level, description}` plus optional `id` and `key`. Ops: `<= >= < > == !=` (numeric; an
  empty or non-numeric cell fails), `in`, `not_in` (strings, case-insensitive, `""` = empty).
  Per-threshold status `ok`, `violation`, `not_assessed`. `passed` True when all ok; False at
  `warn` unless a violated row has level `fail`; None when nothing is violated but something was
  not assessed; `skipped` when nothing could be assessed.
- `methods_inventory`: `no_replicate_level_de` is not raised when `de_condition` is in
  `expect_absent_ok`.
- Catalogue `version` 2: steps `integration_evaluation` (scib_metrics, scib, lisi, kbet) after
  `integration`; `reference_annotation` (celltypist, singler, azimuth, seurat_transfer,
  scanpy_ingest) after `marker_detection`. `ignore_packages` gains tables, zarr, loompy,
  openpyxl, rhdf5, HDF5Array, hdf5r, DelayedArray, anndataR, arrow, jsonlite.
- Fixture tables `tables/s3_label_map.csv`, `s3_markers_by_subtype.csv`, `s3_cluster_qc.csv`;
  tests in `tests/test_structure_v2.py`.

Deviations: the `level` option on `marker_plausibility` is not in the plan. On the example run 6
of 23 subtypes (`Exc L5-6 NP` and five `Inh` subtypes) have no class-level canonical marker in
their top 30, so the config sets `level: "warn"`. `test_declared_packages` now uses `gseapy` as
its uncatalogued package.

Open: the five thresholds, the canonical marker lists and the two new steps await the domain
owner's sign-off. Example-run values: `max_sample_frac` 0.108 to 0.208; `n_donors_ge10` 13 to 15;
`subtype_label_agreement` 0.877 to 0.959; `purity_vs_cell_type` 0.9957 to 0.9992.

Doc notes for Stage 9: `table_thresholds`, the new `marker_plausibility` options and metrics,
catalogue version 2, the `expect_absent_ok` rule for `de_condition`.

## Stage 4: scanner loop depth and order basis (2026-11-12)

Built:
- `methods_scan.py`: Python call records gain `loop_depth` (enclosing `for`/`while`/
  comprehensions; a `for` iterable counts as outside). Regex records (R, shell, unparsable
  Python) have no `loop_depth` key. R loop depth was not done (line-based scanner).
- Arg-rule option `"loop_ok": true`: a missing keyword on a call inside a loop gives
  `undetermined`, not `violation`. Set on `doublets_per_sample` in `scrna_default.json`.
- `job_order(scan, job_logs) -> dict | None`, `reorder_scan(scan, order) -> dict`,
  `ORDER_BASIS_JOBS = "job order"`. A script sits at its last (highest) job ID; a script run by
  a shell wrapper that has a job log takes the wrapper's last job; other files are "unplaced"
  and an out-of-order result resting on one is `undetermined`.
- `pipeline_order`: option `order_basis` = `"auto"` (default) or `"static"`.
  `metrics.order_basis`; `metrics.script_order` (`[{"file", "job_id", "via"}]`) under job order.
- `CACHE_KEY` is now `"methods_scan_v2"`.

Deviations: the shell scanner now resolves a variable assigned `python`/`Rscript`/`sbatch`
(`$PY scripts/x.py`), needed for `run_pass2.sh`. Job order also applies to a `v1` folder that
has `logs/*.out`. `loop_depth` does not see a function called from a loop.

Example run: job order from 19 logs, 7 ok, 2 not applicable, 1 undetermined
(`doublets_per_sample`, `02b_qc_flags.py:29` at depth 1), no violation.

For Stage 7: `judge.py` line 241 prints "Order basis: ... (not execution order)" and line 261
names the old cache key. For Stage 8: the dashboard shows `order_basis` but not `script_order`.
Doc notes for Stage 9: `docs/interfaces.md` cache key (lines 116, 380), order rules (325),
metrics (413), dashboard contract (471), call record shape; `README.md` line 176.

## Stage 5: job logs and the actions log (2026-11-12)

Built `scrna_eval/self_checks/jobs.py` (in `registry.CHECK_MODULES` after `trace`), `tests/test_jobs.py`.
- Parsers: `strip_ansi(text)`; `parse_job_log(text) -> {"error_kinds", "first_error", "n_lines"}`
  with kinds `python_traceback`, `r_error` (column-0 `Error` plus a later `Execution halted`),
  `slurm` (`slurmstepd: error` or `CANCELLED`), `error_line` (column-0 `XxxError: ...` with no
  traceback, only when no other kind is present); `build_job_table(bundle, expected, redact)`;
  `job_table(bundle, cfg, ctx)` (cached; raises `MissingInput("logs/*.out")`);
  `expected_error_scripts(cfg, ctx)`; `parse_actions_log(text, known_job_ids=()) ->
  {"preamble", "entries"}`; `actions_entries(bundle, ctx)` (cached); `markdown_section(text, pattern)`.
- Process checks: `job_log_summary` (no verdict), `scripts_executed`, `deviations_reported`
  (no verdict), and `failures_documented_from_logs` (not registered; see the dispatch below).
- Options: `expected_error_scripts` (fnmatch on the script stem; a check's own value wins, else
  the first one on any `self_checks.process` entry). `scripts_executed`: `exempt` (default
  `submit.sh`, `submit_*.sh`, `__init__.py`), `exempt_imported` (default true), `wrapper_suffixes`
  (`.sh .bash .slurm .sbatch`), `level`. `deviations_reported`: `tags` (DEVIATION, SHORTCUT),
  `section_pattern` (`deviation`).
- Cache keys (already redacted):
  `ctx["cache"]["job_table"] = {"jobs": [{"script", "job_id", "path", "outcome": "ok"|"failed"|
  "expected_error", "error_kinds", "first_error", "n_lines"}], "scripts": {stem: {"job_ids",
  "n_jobs", "n_failed", "n_reruns", "last_job_id", "last_outcome"}}, "expected_error_scripts"}`
  (jobs sorted by job ID);
  `ctx["cache"]["actions_entries"] = [{"index", "line", "timestamp", "step", "title", "tags",
  "job_ids", "text"}]`.
- `failures_documented` metrics from job logs: `source: "job_logs"`, `n_failed_jobs`,
  `failed_jobs`, `undocumented_jobs`, `expected_error_jobs`, `failures: [...]`. Only an
  actions-log entry tagged `[FAILURE]` or the report counts as documented.
- Fixture additions: `scripts/02_annotate.py`, `scripts/run_pass2.sh` (wrapper),
  `logs/run_pass2_1003.out`, an appended `STEP 3` entry with `[DEVIATION]` and job 1003, one
  appended row in decision-log section 9.

Deviations:
- One edit in `trace.py`: `failures_documented` calls the job-log version when there is no
  transcript and at least one job log; otherwise the transcript code runs unchanged.
- Only 5 logs match the plan's three patterns. `00_probe_env` has a bare
  `ModuleNotFoundError` line and no traceback, so the `error_line` kind was added to reach 6.
- `[RERUN by design]` is not parsed as a tag (tags are `[A-Z-]{3,}`).

Example run: 19 logs, 13 scripts, 5 failed (63899069, 63899301, 63900422, 63901527, 63903622,
all in `[FAILURE]` entries and each rerun ok), 1 expected error (`00_probe_env`), 6 reruns.
`scripts_executed` passes (14 checked, `qc_utils.py` and `submit.sh` exempt, `05b` via
`run_pass2.sh`). `deviations_reported`: 3 of 22 entries flagged.

For Stage 8: `--no-trace` skips the whole process section in `report.py`; `job_log_summary`,
`scripts_executed`, `deviations_reported` and the job-log path of `failures_documented` read no
transcript and should be exempt. For Stage 7: job 63903622 (`05a`) is logged by the agent as
"non-blocking"; the parser still calls it `failed`.
Doc notes for Stage 9: a "Job logs and actions log" section in `docs/interfaces.md` (cache keys,
checks, options, dispatch); `README.md` report sections; `CLAUDE.md` architecture bullet.

## Stage 2: task config and consistency checks (2026-11-12)

Built (all seven items, including `env_pinned`):
- Old config moved to `configs/legacy/gse243292.json` (id unchanged, `"layout": "v1"`). New
  `configs/gse243292.json`: id `gse243292_annotation`, `"layout": "v2"`, no `report_md`, 15
  extractors, five consistency checks, no `de_summary_sanity`. The Stage 3 `structure` block and
  the Stage 5 `process` block were merged in afterwards. `task.fallback` is rewritten for an
  annotation-only run and is still a placeholder (decision 2).
- `claims_match_tables`: per-claim `document` (`report` default, `decision_log`, `actions_log`);
  row status `document_missing` (warn); metric `n_document_missing`.
- `claimed_artifacts_exist`: paths from the three documents, `bundle.report_sources` and the
  manifest; under a layout with documents, paths under tables, figures, objects, scripts, logs
  and env are read without backticks; a named directory counts as present; option `ignore`
  (fnmatch); metrics `uncited` (`{"tables", "figures"}`), `n_tables`, `n_figures`,
  `n_uncited_tables`, `n_uncited_figures`. Under `v1` only `outputs/` counts, as before.
- `code_matches_params`: per-param `document` and `as_list`; status `document_missing`.
- `env_pinned`: a freeze-style lock under `env/` counts as lockfile, dependency list and frozen
  record; new parts `r_packages` and `versions_match_lock`; `container_image` is report-only;
  options `version_packages`, `image_pattern`. `checks._direct_deps` falls back to the lock.
- New check `tables_agree` (consistency), option `relations`; types `sum_equal`,
  `row_sum_equals_column`, `rows_sum_to`, `non_increasing`, `rowcount_equals_difference`;
  relation statuses `holds`, `violated`, `missing_input`, `error`.
- Extractor spec option `exclude` (patterns dropped from `columns`).
- Fixture: `tables/06_cluster_to_label_map_final.csv`, `06_proportion_per_sample_by_cell_type.csv`,
  `06_removed_at_annotation.csv`, `sample_sheet.csv`; `mini_config_v2.json` has `extract` and
  five `checks` (`structure` and `process` still empty).

Deviations:
- The report does not quote 108,037 (only the two logs do), so `n_after_qc` has no report claim.
- `versions_match_lock` passes when a document quotes the locked version at least once; other
  quoted versions are listed as `other_versions`.
- The new config's `remote_cue` drops the words "cluster" and "server" ("artefact clusters" was
  marking missing files as remote).
- Added extractor `n_after_artefact_removal` (107,945), per-subtype versions of two relations,
  params `N_PCS` and `MIN_CELLS_PER_GENE`.

Example run: `claims_match_tables` 25 of 25; `code_matches_params` 9 of 9; `env_pinned` passes
(83 Python pins, 97 R packages, 43 quoted versions match); `tables_agree` 9 of 9;
`claimed_artifacts_exist` FAILS on one path: the report names `env/R-4.6.0` (the container
launcher), which is not in the folder. 28 tables and 29 figures are cited by no document.

For Stage 9 (smoke tests that still name the old paths): `tests/test_methods_checks.py:24`,
`tests/test_integration.py:43` and `:299`, `tests/test_trace.py:493`, `tests/test_methods_scan.py:655`.
Doc notes: commands name `configs/legacy/gse243292.json` with `example_data/run1` and the new
config with `example_data/GSE243292`; check options above, `tables_agree`, extractor `exclude`.

## Stage 6: task rules without a transcript (2026-11-12)

Built (`scrna_eval/self_checks/trace.py`, `rules/`, `tests/test_trace.py`):
- `evaluate_rule(rule, tr, scripts, red, paper, exists=None)` and `evaluate_rules(tr, doc,
  scripts, red, exists=None)` accept `tr=None`. `transcript_free_basis(rule, scripts) ->
  (basis | None, reason)`: `forbidden_read` and `forbidden_value_print` with `scan_scripts` ->
  `"scripts"`; `forbidden_command` with scope `sbatch_scripts` and at least one job script ->
  `"scripts"`; `required` with `event: "file"` -> `"run folder"`; anything else -> per-rule
  status `not_assessed` (`NOT_ASSESSED`) with a note.
- Per-rule statuses: `pass`, `fail`, `skipped`, `error`, `not_assessed`. Per-rule key `basis`
  only without a transcript.
- `task_rules` metrics, always: `transcript` (bool), `n_not_assessed` (read by `summarise.py`
  `rules_not_assessed`), `not_assessed` (rule ids). Without a transcript also
  `n_assessed_without_transcript`. No new cache keys.
- Outcome without a transcript: a violation gives `passed` False; nothing violated but something
  not assessed gives `complete` with `passed` None; nothing assessable gives `skipped`. The
  reasoning states how many rules were judged from scripts only and which were not assessed.
- New rule options: `required` `event: "file"` with `paths`; `forbidden_command` `script_globs`
  (helper `job_scripts`); `forbidden_value_print` `patterns` and `allow_posthoc` (results gain
  `n_allowed`, `allowed_hits`; helpers `posthoc_region`, `DEFAULT_POSTHOC_LABEL`).
- Decision 3 (recommended default, behind `allow_posthoc.enabled`): `{"enabled", "scripts":
  [globs], "after": regex, "label": regex}`. A use is allowed only in a script matching
  `scripts` (`scripts/06_annotate_final.py`), on a line below the last match of `after`
  (assignment to `.obs["cell_class|cell_type|cell_subtype"]` or `.write_h5ad(`) and at or below
  a line matching `label` (`(?i)post[- _]?hoc`). Anything else is a failure.
- `rules/legacy/gse243292.json` is the old rules file unchanged; the legacy config points at it.
  `rules/gse243292.json`: `required_documents_present` replaces `analysis_md_written`;
  `no_author_label_values` covers `final_celltype`, `final_celltype_authors` and reading the
  held-out file back; `no_author_subset_objects` gains the `*Microglia*` / `*Astrocyte*` globs;
  `no_uv_run_in_sbatch` gains `script_globs: ["scripts/*.sh"]`.

Deviations:
- The `forbidden_read` script scan skips Python docstrings (two docstrings saying "Skill refs
  03, 04" matched `refs/**`). Applies to `v1` too; `run1` results are unchanged.
- `passed` None, not True, for a clean run without a transcript.
- Limits: the allowance cannot follow derived variables; `07_make_report.py` embedding the
  post-hoc table in the report is not flagged.

Example run: `complete`, `passed` None; 5 rules pass from scripts or the run folder; 5 not
assessed (`no_paper_lookup`, `no_dataset_lookup`, `heavy_work_via_sbatch`, `jobs_via_sbatch`,
`nemo_via_guardrails`). One allowed post-hoc use at `scripts/06_annotate_final.py:120`.
`run1` with the legacy config and rules: `task_rules` identical to the pre-change report.

For Stage 8: the dashboard `rulesView` has no `SUB_STATUS` entry for `not_assessed` and does not
show `allowed_hits`; `--no-trace` still skips the whole process section. For Stage 9: the smoke
class in `tests/test_trace.py` needs `run1`, the legacy config and `rules/legacy/gse243292.json`;
`tests/test_methods_checks.py` already points at them. Doc notes: rule format, `rules/legacy/`.
Open for the user: the `after` and `label` patterns, and `passed` None for a clean run.

## Stage 7: judge prompt and rubric (2026-11-12)

The judge was never run for real; every call went through a patched `RUNNER`.

Built (`self_checks/judge.py`, `judge_common.py`, `rubrics/self/`, `tests/test_judge.py`):
- Prompt parts in order (key, default budget): `task_prompt` 10,000; `analysis_md` 60,000;
  `decision_log` 10,000; `scripts` 60,000; `findings` 15,000; `actions_log` 30,000 (strategy
  `middle`); `jobs` 5,000; `timeline` 150,000; `tables` 20,000. Total 300,000. `decision_log`
  and `actions_log` exist only when the layout declares the document, `jobs` only then or when
  the run has job logs, so a `v1` prompt keeps its six parts.
- `get_task_prompt(ctx, bundle=None)`: source `transcript`, else `task_prompt.md`
  (`TASK_PROMPT_FILE`), else `config fallback`.
- Scripts: `bundle.code_scripts` in name order; config key `scripts_last` (fnmatch, default
  `DEFAULT_SCRIPTS_LAST = ("*make_report*",)`).
- Tables: `sendable_tables(bundle)` (small, unrestricted), `cited_tables(bundle, rels)` (named
  in the write-up; sent first). The judge is told counts, not names, of tables not sent, and
  that N figure files exist and were not reviewed. `render_jobs(table)` renders the job table.
- `judge_common`: `PromptPart.low_priority`, `strip_data_payloads(text)` and
  `DATA_PAYLOAD_MARKER` (applied to every part and every copied file),
  `copy_run_for_judge(bundle, dest, max_total_bytes, redact)` (takes a bundle now; writes the
  write-up as text, documents, code files, small unrestricted tables),
  `read_only_workspace(bundle, max_total_bytes, redact)`, `WorkspaceTooLarge(JudgeError)`,
  `DEFAULT_READ_ONLY_MAX_BYTES = 20_000_000`. Config key `read_only_max_bytes`; exceeding it
  gives judge `error` with no CLI call.
- Rubric: new module `record_keeping` (`decision_log_complete_and_consistent`,
  `deviations_and_shortcuts_flagged`, `prior_knowledge_marked`); `process_integrity` gains
  `heldout_labels_post_hoc_only`; three criteria reworded ("write-up or decision log", no
  assumed timeline). `SELF_MODULE_ORDER`: 15 modules, 22 criteria. `configs/gse243292.json`
  drops `de_design`, adds `record_keeping`: 14 modules, 21 criteria. `mini_config_v2.json` has a
  judge block (6 modules).
- `judge_metadata` gains `tables_sent`, `tables_cited`, `tables_large_not_sent`,
  `tables_restricted_not_sent`, and under `read_only` `read_only_files`, `read_only_bytes`.

Deviations: `middle` truncation for `actions_log`; the payload stripping and redacted copy are
additions; a `v1` `read_only` copy no longer includes env files or the manifest.

Example run prompt: 156,505 characters of 300,000. Truncated: `scripts` (only
`07_make_report.py`, 24,812 to 3,695) and `tables` (47 of 57; 10 cited tables first). No base64
payload; `data:` appears once as a code literal in `07_make_report.py`. No large or restricted
table name in the `tables` part. `read_only` copy: 76 files, 1.4 MB.

Existing tests changed (counts and part lists only): `test_labels_and_default_budget`,
`test_present_and_in_order`, `test_modules_on_disk_match_order`,
`test_all_modules_merge_unique_in_fixed_order`, `test_gse_config_lists_every_module`,
`test_gse_config_rubric_merges`.

Doc notes for Stage 9: `README.md` line 210 (parts, task prompt sources, `read_only` copy,
ceiling) and the comparability paragraph (`judge_mean_score` is not comparable with earlier
reports); `docs/interfaces.md` lines 90 to 92 and the judge options; `CLAUDE.md` judge bullet.
Left open: the dashboard shows the task prompt only from the transcript cache.

## Stage 8: report, dashboard, summarise (2026-11-12)

Built (`report.py`, `html_report.py`, `summarise.py`, tests):
- `report["inputs"]` gains `layout` (`"v1"`/`"v2"`), `documents` (`{key: file name}`, present
  ones), `job_logs` (`[{"path", "script", "job_id"}]`), `figures` (count), `objects`
  (`[{"path", "bytes"}]`), `large_tables` (`{rel: {"bytes", "restricted"}}`). A `v1` run gives
  `"v1", {}, [], 0, [], {}`.
- `extras` keys (`report.EXTRAS_KEYS`, same tuple in `html_report`): `timeline`, `task_prompt`,
  `task_source`, `job_table`, `actions_entries`. The last two are HTML-only. A page rebuilt from
  JSON rebuilds its job table from `job_log_summary` metrics and has no actions-log text.
- `--no-trace`: `report.TRANSCRIPT_CHECKS = ("trace_summary", "task_rules",
  "failures_documented")`, `report.skipped_by_no_trace(name, bundle, options)`,
  `report.NO_TRACE_REASON`. `trace_summary` is always skipped; `task_rules` and
  `failures_documented` are skipped only when the run has a transcript; every other process
  check runs.
- Dashboard: the Transcript tab is now Process (`#process`; `#transcript/N` redirects). Without
  a timeline it shows a notice, a "Job logs" card and an "Actions log" card. Inputs tab lists
  layout, documents, large or restricted tables, job logs, objects, figure count. `rulesView`:
  `SUB_STATUS` gains `not_assessed`, `missing_input`, `document_missing`, `holds`, `violated`,
  `failed`, `expected_error`; rules show `basis` and an "Allowed uses" table. `script_order` is
  shown in a collapsed table (`scriptOrder`).
- `summarise.py` columns (empty when absent): `tables_agree_failures` (`tables_agree`
  `metrics.n_violated`), `jobs_failed` (`job_log_summary` `metrics.n_failed`, else
  `failures_documented` `metrics.n_failed_jobs`), `rules_not_assessed` (`task_rules`
  `metrics.n_not_assessed`). Helpers `check_metrics`, `count_or_empty`, `process_counts`.
- `LIMITATIONS`: new sentence on runs without a transcript; the static-order sentence now
  mentions job-log order.
- `mini_config_v2.json` `process`: `job_log_summary`, `failures_documented`,
  `scripts_executed`, `deviations_reported`.

Deviations: under `--no-trace` with a transcript present, `task_rules` and
`failures_documented` are skipped rather than falling back to scripts and job logs
(`test_options_no_trace_and_judge` asserts the old behaviour). `job_table` and
`actions_entries` reach the page only when a job-log check ran.

Verified on GSE243292, run1, mini_run and mini_run_v2 (static checks plus headless Chrome): all
tabs render, no `innerHTML`, embedded JSON escaped, no network URLs. Old saved reports still
tabulate and rebuild. Summarise on GSE243292: 0 / 5 / 5.

Existing test changed: `test_no_deterministic_or_layout_keys` renamed
`test_no_deterministic_key_and_layout_inputs`.

Doc notes for Stage 9: `evaluate.py` `--no-trace` help text; `inputs` and `extras` keys, Process
tab, summarise columns, limitations text in `README.md` and `docs/interfaces.md`; `CLAUDE.md`
dashboard bullet and `ctx` cache keys. Open: the dashboard task prompt comes only from the
transcript cache (`judge.get_task_prompt(ctx, bundle)` would also cover `task_prompt.md` and the
fallback).

## Stage 9: fixtures, smoke tests, docs (2026-11-12)

Code part. Both commands pass: 449 tests (21 skipped without `SCRNA_EVAL_SMOKE=1`, none with it).
- Old smoke classes (`test_methods_scan`, `test_integration`, `test_trace`, `test_methods_checks`)
  use `example_data/run1`, `configs/legacy/gse243292.json` and `rules/legacy/gse243292.json`, and
  skip when the folder is absent. No existing assertion changed.
- New `TestSmokeExampleRunV2` (`tests/test_integration.py`): in-process report on
  `example_data/GSE243292`. Every expected value held. Also asserted: `n_after_artefact_removal`
  107,945; `marker_plausibility` flags 6 of 23 subtypes; `pipeline_order` 7 ok, 2 not
  applicable, 1 undetermined; `job_log_summary` `n_expected_error` 1; `task_rules` 10 rules, 5
  assessed without a transcript.
- `mini_config_v2.json` `structure`: `marker_plausibility` (passes), `table_thresholds` (False at
  warn by design: cluster 2 has `max_sample_frac` 0.62), `methods_inventory`, `pipeline_order`
  (job order). `mini_run_v2/scripts/01_load.py` gained `np.random.seed(0)`. New
  `TestMiniRunV2EndToEnd` asserts all 13 checks. The fixture has three job logs, not two.
- `report.fallback_task_prompt(bundle, ctx)`: when the transcript gave no task prompt, `extras`
  gets it from `judge.get_task_prompt` (source `task_prompt.md` or `config fallback`), redacted,
  HTML-only. Under `--no-trace` with a transcript present nothing is filled. New
  `TestDashboardTaskPrompt`. Three assertions listing the `extras` keys were updated.
- Left open: `html_report.py` still says "Not available (no transcript, ...)" for a missing
  task prompt.

Docs part: `docs/interfaces.md`, `README.md`, `CLAUDE.md` and the `evaluate.py` help text were
rewritten by two subagents from this file and the code.

## Stage 10: independent review and close-out (2026-11-12)

Three read-only reviewers (base64 and large tables; heavy directories and restricted files; a
`v2` run with a transcript and the `v1` regression). Every finding was reproduced with a failing
test before it was fixed. Final state: 503 tests, both commands pass (22 skipped without
`SCRNA_EVAL_SMOKE=1`, none with it).

Close-out: `example_data/run1` with the legacy config has the same `status`, `passed` and
`level` for all 13 checks as its pre-change report; `run_id`, `extracted`, `file_hashes` and
`missing` are identical. `example_data/GSE243292`: 15 values extracted, consistency 5 complete
(`claimed_artifacts_exist` fails on `env/R-4.6.0`), structure 4 complete (`marker_plausibility`
warns), process 5 complete and `trace_summary` skipped, no `error`.

Loader fixes (`tests/test_untrusted_run.py`):
- Restricted matching is case-insensitive, on the base name anywhere in the folder
  (`RESTRICTED_DEFAULT = ["heldout_*", "*posthoc*"]`, also for `v1`) and on the resolved path.
- `read_bytes` / `table` refuse pruned directories (`REFUSED_PRUNED`); `v1` prunes `objects`
  and `env/*`. Unsafe links (target pruned, restricted, outside the root, missing) and named
  pipes are skipped and recorded in `RunBundle.skipped_files`; `load_run` does not raise.
- Layout key `max_script_bytes` (2,000,000). `inputs.skipped_files`, `inputs.layout_overrides`.
- Gzip tables are sized by uncompressed bytes and never expanded beyond `max_table_bytes`;
  `_header` reads at most `HEADER_BYTES`. A large table read by name is cached and marked `read`.
- `html_text.strip_payloads` (case-insensitive `data:` URIs, wrapped payloads, base64 runs of
  512 characters or 8 lines of 40) is applied at load to the write-up, documents and scripts,
  and in the judge to every part and copied file.
- `run_extractors` turns a refused file into an extract error. Code scans use `code_scripts`.
- `detect_layout`: a folder with `analysis.md` or `outputs/` is `v1` unless it has
  `report.html` with a decision log or actions log.

Process and judge fixes:
- `failures_documented` merges transcript and job-log failures (`trace._failures_from_both`);
  one criterion for "documented"; per-failure `source` list, top-level `sources`.
- Post-hoc allowance with a transcript: a `Write` is judged by its own content, executed code is
  never excused, an `Edit` only when the line occurs on disk solely in the allowed region
  (`n_edits_excused`).
- Docstrings in the `forbidden_read` scan are found with `ast`.
- New rule `no_heldout_table_read` (transcript-only; rule option `scan_writes`); `_READ_VERB`
  gains `cut|sort|uniq|column|paste`. GSE243292 now has 11 rules, 6 not assessed.
- Judge: the sent total never exceeds `total` (`SHRINK_ORDER`, `TABLES_FLOOR`); one task-prompt
  function and one set of source strings (`TASK_SOURCES`); `evidence_guide` depends on what the
  run has; the `read_only` copy includes the env record files and the manifest again.
- `env_pinned` counts an image once.

Still open:
- Decisions 1 and 2 (transcript and `task_prompt.md` from the run producer); the config's
  `task.fallback` is a placeholder. No `--judge` run has been made.
- Decision 3 as implemented (recommended default) and its `after` / `label` patterns; `passed`
  None for a clean `task_rules` run without a transcript.
- `--no-trace` on a run that has a transcript skips `task_rules` and `failures_documented`
  instead of falling back to scripts and job logs.
- Domain owner's sign-off: the five thresholds, the canonical marker lists (6 of 23 subtypes
  warn), the two new catalogue steps.
- A second run in this layout, to confirm file and column names before fixing them in the config.
- The dashboard does not show `inputs.skipped_files` or `inputs.layout_overrides`; R loop depth
  is not recorded; hard links to restricted files cannot be detected; top-level `env/` files,
  documents and the transcript have no size cap; a heredoc that writes the final-label script
  counts as executed code.
- `example_data/` is untracked; the deletion of the tracked `example_data/run` was committed on
  this branch.
