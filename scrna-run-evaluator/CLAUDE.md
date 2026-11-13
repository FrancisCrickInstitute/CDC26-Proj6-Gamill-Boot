# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

An evaluator for the folder a Claude Code agent leaves behind after an scRNA-seq analysis. The primary input is the `v2` run layout (`report.html`, `decision_log.md`, `actions_reasons_log.txt`, `tables/`, `figures/`, `objects/`, `scripts/`, `logs/<script>_<jobid>.out`, `env/*.lock.*`, usually no Claude Code transcript); the older `v1` layout (`analysis.md`, `outputs/`, `pyproject.toml`, transcript) is still read. It does not launch the agent and does not recompute results from AnnData. Standard library only, Python >= 3.11 (uses `tomllib`); there is no install step, no dependency file and no linter config. Do not add third-party packages (no pandas).

`README.md` is the user-facing reference (CLI flags, exit codes, report sections, run-folder layout, data governance). `docs/interfaces.md` is the internal contract (loader, registry, `ctx`, report shape, fixtures); read it before changing any of those, and keep both in sync with code changes.

## Commands

```bash
# Evaluate a run (writes results/{config_id}__{run_id}_report.{json,html})
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292            # v2 layout
python evaluate.py --config configs/legacy/gse243292.json --submission example_data/run1          # v1 layout, legacy config and rules
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292 --judge    # calls the real `claude` CLI

# Tests
python -m unittest discover tests                        # fast; uses tests/fixtures/mini_run and mini_run_v2
SCRNA_EVAL_SMOKE=1 python -m unittest discover tests     # also runs against example_data/GSE243292 and example_data/run1
python -m unittest tests.test_foundation                 # one module
python -m unittest tests.test_foundation.TestExtractors  # one class
python -m unittest tests.test_foundation -k Extractor    # by name pattern

# Other entry points
python summarise.py results/ [--format csv]              # one row per *_report.json
python -m scrna_eval.html_report results/                # rebuild HTML from saved JSON (no timeline, task prompt or actions-log text)
```

## Architecture

Flow: `evaluate.py` validates the config (`schema_version` must be 2) and the folder, then `scrna_eval.report.run` does everything: `load_run` -> `build_context` (extractors, redactor) -> `run_self_checks` -> `reference_status` -> write JSON + HTML -> return the exit code.

- **Config-driven checks via a global registry** (`scrna_eval/registry.py`). A check is `fn(bundle, cfg, ctx) -> CheckResult` decorated with `@register(section, name)`. The config (`configs/*.json`, `self_checks.{checks,structure,process,judge}`) lists which names run; a listed name with no registered function reports `error: not implemented`. Check modules must be listed in `registry.CHECK_MODULES` to be imported. Sections run in fixed order: `consistency` (`self_checks/checks.py`, including `tables_agree`), `structure` (`structure.py`, including `table_thresholds`; `methods.py` for `methods_inventory` and `pipeline_order`, on top of the static scanner `methods_scan.py` and the catalogue `methods/scrna_default.json`), `process` (`trace.py` for `trace_summary`, `task_rules`, `failures_documented`; `jobs.py` for `job_log_summary`, `scripts_executed`, `deviations_reported` and the job-log and actions-log parsers), `llm_judge` (`judge.py`).
- **Process checks without a transcript.** `failures_documented` in `trace.py` hands over to `jobs.failures_documented_from_logs` when there is no transcript and at least one job log. `task_rules` then judges each rule from the scripts or the run folder where `trace.transcript_free_basis` allows it and reports the rest as `not_assessed` (`passed` None when nothing is violated). `--no-trace` skips only what `report.skipped_by_no_trace` names: `trace_summary` always, `task_rules` and `failures_documented` only when a transcript exists. Rules files are `rules/gse243292.json` (new config) and `rules/legacy/gse243292.json` (legacy config, unchanged).
- **One result shape.** Everything returns `CheckResult` (`status` complete/skipped/error, `passed` true/false/None, optional `level="warn"`). There is deliberately no overall pass/fail for a run. `run_check` never raises: a `MissingInput` exception becomes `skipped("missing input: ...")`, which is the standard way to handle an absent file (let `bundle.table()` / `bundle.read_text()` raise); any other exception becomes `error`.
- **Layouts and `RunBundle`** (`run_loader.py`). `LAYOUTS` defines `v1` and `v2`; `resolve_layout` takes the config's `layout` key (a name, or `{"base": ..., <override>}`) or, with no key, picks `v2` when the folder has `report.html` or `tables/`. `RunBundle` is the only way to read the run folder. Every part of a run is optional. It confines paths to the run root, skips ignored dirs, and records a sha256 of every file read into the report. Under `v2` it also holds `documents` (decision log, actions log), `job_logs` (indexed, read lazily by `jobs.py`), `figures` and `objects` (path and size only), `large_tables` (over `max_table_bytes`: size and header; restricted: size only) and all top-level files of `env/`. `bundle.table()` and `read_bytes()` raise `ValueError` for a restricted table.
- **`html_text.py`** converts `report.html` to plain text at load (`html_to_text`, bytes in, `data:` URIs, `<style>` and `<script>` dropped), so `bundle.report_md` / `report_text` is always text and checks never see HTML.
- **`ctx`** is a shared mutable dict across the run: merged claim values (`answer` = manifest `headline` overridden by extractor values), earlier `results` (so the judge can see them), the single shared `redact` callable, and `cache` with reserved keys: `timeline`, `task_prompt`, `task_source` (set by `trace.py`, only from a transcript), `job_table`, `actions_entries` (set by `jobs.py`, already redacted), `methods_scan_v2` (the shared script scan, `methods.CACHE_KEY`), and `judge_truncation`. The judge and the HTML dashboard consume them.
- **Judge** (`judge_common.py` + `self_checks/judge.py`) shells out to `claude -p --json-schema` using the subscription login, with `ANTHROPIC_API_KEY` removed from the subprocess env. The rubric is assembled from JSON modules in `scrna_eval/rubrics/self/`; criterion names in the answer must match exactly or the result is `error`. All run content goes into the prompt inside UNTRUSTED delimiters with size budgets, as parts in this order: `task_prompt` (transcript, else `task_prompt.md` in the run folder, else the config's `task.fallback`, which is a placeholder in `configs/gse243292.json`), `analysis_md` (the write-up as text), `decision_log`, `scripts`, `findings`, `actions_log`, `jobs` (the parsed job table), `timeline`, `tables` (heads of small unrestricted tables, cited ones first). `decision_log` and `actions_log` exist only when the layout declares the document and `jobs` only then or when the run has job logs, so a `v1` prompt keeps six parts. `read_only` mode works on a reduced text copy built by `judge_common.copy_run_for_judge` with a size ceiling (`read_only_max_bytes`).
- **Part 2 (comparison with the paper) is a stub.** `scrna_eval/reference/*` are placeholders except `refs_loader.reference_status`, which always returns `skipped` with a reason. `refs/` and `meta/gse243292/donors.csv` do not exist yet.
- **HTML dashboard** (`html_report.py`) is one self-contained page with no network requests. The `extras` keys (`report.EXTRAS_KEYS`: `timeline`, `task_prompt`, `task_source`, `job_table`, `actions_entries`) appear only in the HTML, never the JSON. The Process tab (formerly Transcript) shows the timeline when there is one, otherwise a "Job logs" card and an "Actions log" card; without a transcript prompt, `report.fallback_task_prompt` fills `task_prompt` / `task_source` in `extras` from `task_prompt.md` or the config fallback; a page rebuilt from JSON rebuilds the job table from the `job_log_summary` metrics. Values are rendered as text (no `innerHTML`) and the embedded JSON escapes `<`, `>`, `&`; keep it that way, since report content is agent-written.

## Invariants to preserve

- Part 1 code never reads or is given a `refs/` path; Part 1 results must not change whether `refs/` exists.
- The raw transcript is never sent to the judge or written into the report, only the condensed timeline.
- Restricted tables (the layout's `restricted` patterns: `tables/heldout_*`, `tables/*POSTHOC*`) are never read, parsed, copied or sent; they are listed and sized only.
- Base64 from the write-up (`data:` URIs in `report.html`) never reaches a check, the report or the judge.
- Heavy directories are never walked: `objects/`, `figures/` and every subdirectory of `env/` (the layout's `prune` list).
- A failed judge is `error`, never silently a pass.
- Reports are written with `allow_nan=False`: `metrics` must be JSON-serialisable with no NaN.
- Exit codes: 3 (manifest names a missing file) wins over 2 (judge error with `--judge`, or usage/config error); the report is written first in every case.
- Redaction is off by default by decision; when enabled, the one `Redactor` in `ctx["redact"]` must be used everywhere so its counts cover the whole run.

## Tests

- No test may reach the real `claude` CLI: patch `judge_common.RUNNER` and never pass `--judge` to a subprocess.
- `tests/fixtures/mini_run` (layout `v1`, `mini_config.json`) is a synthetic run whose exact numbers are asserted in `tests/test_foundation.py`. Extend it; do not restructure it. `tests/fixtures/mini_run_v2` (layout `v2`, `mini_config_v2.json`) is its counterpart for the new layout, used by most test modules. `*.h5ad` is gitignored, so a test that needs `objects/` or an `env/` subdirectory builds it in a temporary folder.
- The registry is global, so test-only checks need unique names (e.g. `_wpN_test_*`). Do not write tests asserting that a real check is "not implemented".
- Smoke tests are skipped unless `SCRNA_EVAL_SMOKE=1` and the folder exists. Targets: `example_data/GSE243292` with `configs/gse243292.json`, and `example_data/run1` with `configs/legacy/gse243292.json`. `example_data/` is untracked.
- `build_report(cfg, load_run(MINI), ROOT, options)` runs one evaluation end to end in-process (`load_run(MINI_V2, layout="v2")` for the `v2` fixture).

## Data handling

`results/` and `submissions/` are gitignored, and `example_data/` is untracked (cluster paths, a username). Reports and the HTML dashboard quote the job logs, the actions log and, when present, the transcript (cluster paths, usernames, job IDs), so treat them as internal. `--judge` sends the write-up text, decision log, actions log, job table, scripts and small table heads to Anthropic through Claude Code; figures, objects, large tables and restricted tables are not sent.
