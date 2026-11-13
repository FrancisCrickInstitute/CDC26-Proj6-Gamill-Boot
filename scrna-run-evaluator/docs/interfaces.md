# scrna_eval interfaces

The internal contract between the loader, checks, judge and report.
Everything is stdlib-only (no pandas).

## Flow

```
evaluate.py main()
  cfg = json.loads(--config); check_config(cfg)     # schema_version must be 2
  looks_like_run(folder)?  no -> argparse error (exit 2)
  resolve_layout(cfg, folder, cfg.get("report_md"))  # unknown layout name or key -> exit 2
  scrna_eval.report.run(cfg, folder, output, options, ROOT, config_path, refs_root)
                        bundle = load_run(folder, cfg.get("report_md"), layout=cfg.get("layout"),
                                          run_label=options.get("run_label"))
                        ctx    = build_context(...)          # runs extractors, builds ctx["redact"]
                        run_self_checks(cfg, bundle, ctx)    # consistency -> structure -> process
                                                             #   -> prime_trace_cache -> llm_judge
                        reference_status(cfg, ROOT, refs_root, disabled)
                        write {config_id}__{run_id}_report.json
                        write {config_id}__{run_id}_report.html  # html_report.write_html(report, path, extras)
                        print summary, return exit_code(report)
```

## Run-folder layouts (`scrna_eval.run_loader`)

A layout says which files a run folder holds and how the loader treats them. `LAYOUTS` defines two:
`v2` is the documented format, and `v1` is the older layout, which is still read.

| Layout key | `v2` | `v1` | Meaning |
|---|---|---|---|
| `report` | `report.html` | `analysis.md` | file name of the write-up |
| `report_format` | `html` | `md` | `html`: converted to text with `html_text.html_to_text`; `md`: used as is |
| `documents` | `{"decision_log": "decision_log.md", "actions_log": "actions_reasons_log.txt"}` | `{}` | extra documents, `{key: file}`; read as text and used as claim sources |
| `table_dirs` | `["tables"]` | `["outputs"]` | directories whose table files are indexed |
| `max_table_bytes` | 2,000,000 | `None` | a table larger than this (a `.gz` table: by its uncompressed size) is listed in `large_tables` and not put in `tables` |
| `max_script_bytes` | 2,000,000 | 2,000,000 | a file under `scripts/` larger than this is not read; `None` means no limit |
| `restricted` | `["heldout_*", "*posthoc*"]` | `["heldout_*", "*posthoc*"]` | `fnmatch` patterns of files that are never read, matched without regard to case against the relative path and against the file name, anywhere in the run folder; in a table directory such a file is listed and sized |
| `listed_dirs` | `{"figures": "figures", "objects": "objects"}` | `{}` | `{bundle field: directory}`; files are listed with sizes and never opened |
| `prune` | `["objects", "figures", "env/*"]` | `["objects", "env/*"]` | `fnmatch` patterns (case-insensitive) of directories that are never walked and in which no file is ever read |
| `env_dir` | `env` | `None` | the top-level files of this directory join `bundle.env` |
| `env_expected` | `["env/python_requirements.lock.txt", "env/R_packages.lock.tsv"]` | `["pyproject.toml", "uv.lock"]` | environment files reported under `inputs.missing` when absent |
| `expects_manifest` | `False` | `True` | whether an absent `results_manifest.json` is reported under `inputs.missing` |

A `v2` run also holds `scripts/` and `logs/<script>_<jobid>.out`; both are read under either
layout when present, as are `logs/*.jsonl` transcripts and `results_manifest.json`.

`resolve_layout(cfg, root, report_md=None) -> dict` returns a copy of the layout with a `name` key
(`"v1"` or `"v2"`). The first argument is the config, or its `layout` value directly:

- a layout name (`"v1"`, `"v2"`);
- an object of overrides with an optional `base` name, for example
  `{"base": "v2", "max_table_bytes": 500000}`; every key of the table above can be overridden;
- absent: the folder decides (`detect_layout(root) -> "v1" | "v2"`). A folder with `analysis.md`
  or an `outputs/` directory is `v1`, unless it has `report.html` together with `decision_log.md`
  or `actions_reasons_log.txt`. Otherwise `report.html`, `decision_log.md`,
  `actions_reasons_log.txt` or a `tables/` directory that holds at least one file means `v2`;
  anything else is `v1`.

`layout_overrides(layout) -> dict` returns the keys of a resolved layout whose value differs from
the named base layout, with the value in use. A config may loosen a layout (for example
`{"base": "v2", "restricted": [], "prune": []}`); the report shows it as `inputs.layout_overrides`.

An unknown layout name or override key raises `ValueError`; the CLI turns that into an argparse
error (exit 2). The config key `report_md` (or the `report_md` argument) overrides the layout's
write-up file name, and sets `report_format` to `html` when the name ends in `.html` or `.htm` and
to `md` otherwise. `configs/gse243292.json` sets `"layout": "v2"` and has no `report_md`;
`configs/legacy/gse243292.json` sets `"layout": "v1"` and `"report_md": "analysis.md"`.

`scrna_eval.html_text` converts the HTML write-up: `html_to_text(html: str | bytes) -> str`,
`html_sources(html) -> list[str]`, `sources_in_text(text) -> list[str]` and
`strip_data_uris(html) -> str`. The content of `style`, `script`, `title` and `head` elements and
every `data:` URI are dropped, and the converted text goes through `strip_payloads`.

`strip_payloads(text) -> str` is the one function that removes embedded payloads from text; it
replaces each with `PAYLOAD_MARKER`. It removes `data:` URIs (any letter case, MIME type optional,
payload wrapped over several lines) and base64 with no `data:` prefix: an unbroken run of 512 or
more base64 characters (`BASE64_RUN_CHARS`), or 8 or more consecutive lines of at least 40 such
characters each (`BASE64_BLOCK_LINES`, `BASE64_LINE_CHARS`; the line breaks may be written `\n`,
as in a notebook). A run made only of upper-case or only of lower-case letters (a sequence) is
kept. The loader applies it to the write-up (both formats), every document and every script;
`judge_common.strip_data_payloads` is the same function, and `task_prompt.md` goes through it. `sources_in_text` returns the `[tables/...]` and `[figures/...]`
source markers found in the text; the loader stores them in `bundle.report_sources`.

## CLI (`evaluate.py`)

| Flag | Effect | `options` key |
|---|---|---|
| `--run-label LABEL` | names the run; the run ID becomes `LABEL-<hash>` (see `run_id` under "RunBundle") | `run_label` (default `None`) |
| `--judge`, `--model`, `--timeout` | run the Claude Code judge; model alias; subprocess timeout in seconds | `judge`, `model`, `timeout` |
| `--no-trace` | the transcript is not parsed. `trace_summary` is `skipped("disabled by --no-trace")`, and so are `task_rules` and `failures_documented` when the run has a transcript; every other process check runs. The judge gets no timeline and takes the task text from `task_prompt.md` in the run folder, else the config's fallback (see "The `--no-trace` rule" under "ctx") | `no_trace` |
| `--judge-code-access {excerpts,read_only}` | overrides `self_checks.judge.code_access` | `judge_code_access` (`None` = config, default `excerpts`) |
| `--refs DIR` | Part 2 looks for `DIR/<last component of reference.dir>/`. Default (flag absent): `reference.dir` relative to the evaluator root, i.e. `refs/<task>/` | passed as `refs_root` |
| `--no-reference` | `reference = skipped("disabled by --no-reference")` | `no_reference` |
| `--no-html` | no `_report.html` dashboard (`scrna_eval.html_report`) | `html` (default `True`) |

Exit codes (`scrna_eval.report.exit_code`): **3** if `inputs.manifest_missing` is non-empty;
else **2** if `--judge` was given and `llm_judge.status == "error"`; else **0**. 3 wins over 2.
The report is written in every case. Usage/config errors (argparse, bad `schema_version`, a bad
redaction pattern, a folder that is not a run) also exit 2.

`manifest_missing(bundle)`: for each top-level `results_manifest.json` entry that is an object
with a `file` or `glob` string, `"<key>: <path>"` is listed when the `file` is not a regular file
in the run (or the `glob` matches nothing; listed as `"<key>: <glob> (no matching files)"`).
Exempt: entries with `"remote": true` or `"location": "remote"`, and absolute paths. No manifest
or an unparseable one gives `[]` (the latter appears in `inputs.missing`).

`build_report(..., extras=dict)` fills `extras` from `ctx["cache"]` with the keys of
`report.EXTRAS_KEYS` that are set (`html_report.EXTRAS_KEYS` is the same tuple):

| `extras` key | Source | Present when |
|---|---|---|
| `timeline` | the transcript | the run has a transcript and `--no-trace` is not set |
| `task_prompt`, `task_source` | `ctx["cache"]` (the transcript); else `report.fallback_task_prompt(bundle, ctx)` | see below |
| `job_table` | `jobs.job_table` | a check that builds the job table ran (see "Job logs and actions log") |
| `actions_entries` | `jobs.actions_entries` | a check that parses the actions log ran |

`report.fallback_task_prompt(bundle, ctx) -> (text, source) | None` supplies the task prompt for
the dashboard when the trace cache holds none (no transcript, a transcript without a task
prompt, or `--no-trace`). It calls `judge.get_task_prompt(ctx, bundle)`, so the sources are those of the judge:
`task_prompt.md` in the run folder (source `task_prompt.md`), then the config's `task.fallback`
(source `config fallback`). The text is redacted with `ctx["redact"]`, and the transcript is not
read. It returns `None`, and `extras` gets no task prompt, when the cache already holds one, when
no task text exists and when `task_prompt.md` cannot be read. Under `--no-trace` on a run that has
a transcript the page therefore shows what the judge is given, labelled with its source. `build_report` calls it only when `extras` is a dict, before the file hashes and the
redaction record are taken, so a `task_prompt.md` read here is in `inputs.file_hashes` and its
redactions are counted.

All values are already redacted. They go into the HTML dashboard only, never the JSON. A page
rebuilt from a saved JSON report (`python -m scrna_eval.html_report`) has none of them; it rebuilds
its job table from the `job_log_summary` metrics when the report has that check, and has no
actions-log text. The dashboard renders every value as text (no `innerHTML`), and the embedded JSON
escapes `<`, `>` and `&`, so report content cannot inject markup. A failure to write the HTML
prints a warning and does not change the exit code.

Report filename: `report_filename(config_id, run_id)` = `{config_id}__{run_id}_report.json`, with
characters outside `[A-Za-z0-9._-]` replaced by `_`.

`check_config(cfg)` raises `ValueError` unless the config is a JSON object with
`"schema_version": 2` (scBench-style `answer.json` configs are rejected); the CLI turns that into
an argparse error (exit 2). `looks_like_run(folder, report_md="analysis.md")` is true when the
folder has a `tables/`, `outputs/`, `scripts/` or `logs/` directory, or one of the files
`results_manifest.json`, `report.html`, `analysis.md`, `decision_log.md` or the configured
write-up name. It accepts a folder of either layout.

Top-level config keys read by the evaluator: `schema_version`, `id`, `layout` (see "Run-folder
layouts"), `report_md`, `task` (`{"from_transcript": bool, "fallback": str}`), `extract`,
`self_checks` (`meta`, `task_rules`, `checks`, `structure`, `process`, `judge`), `redaction` and
`reference`.

## Config -> sections

| Config key (`self_checks.*`) | Registry section / report key | Entries | `cfg` passed to the check |
|---|---|---|---|
| `checks` | `consistency` | list of `"name"` or `{"type": name, ...}` | the entry as a dict, always with `type` |
| `structure` | `structure` | same | same |
| `process` | `process` | same | same |
| `judge` | `llm_judge` | one dict, name = `judge.get("type", "self_judge")` | the judge dict, with `type` filled in |

Check options live in the entry dict itself. For example, `configs/gse243292.json` puts
`claims` inside `{"type": "claims_match_tables", "claims": [...]}` and `params` inside
`{"type": "code_matches_params", "params": [...]}`. The full config is still in `ctx["config"]`.

The registered checks are below, with the module that registers each. A name listed in a config
with no registered function reports `status: error, reasoning: "not implemented"`.

| Section | Check | Module (`scrna_eval/self_checks/`) | Options |
|---|---|---|---|
| consistency | `claims_match_tables` | `checks.py` | `claims` |
| consistency | `claimed_artifacts_exist` | `checks.py` | `extensions`, `remote_cue`, `ignore` |
| consistency | `code_matches_params` | `checks.py` | `params` |
| consistency | `env_pinned` | `checks.py` | `frozen_mention`, `version_packages`, `image_pattern` |
| consistency | `tables_agree` | `checks.py` | `relations` |
| consistency | `de_summary_sanity` | `checks.py` | used by the `v1` configs only |
| structure | `marker_plausibility` | `structure.py` | `canonical_markers`, `aliases`, `file`, `group_col`, `gene_col`, `rank_col`, `top_n`, `label_map`, `level` |
| structure | `table_thresholds` | `structure.py` | `thresholds` |
| structure | `de_structure` | `structure.py` | used by the `v1` configs only |
| structure | `methods_inventory` | `methods.py` | `catalogue`, `required_steps`, `expect_absent_ok`, `declared_packages` |
| structure | `pipeline_order` | `methods.py` | `catalogue`, `disable`, `levels`, `order_basis` |
| process | `trace_summary` | `trace.py` | none |
| process | `task_rules` | `trace.py` | `rules` |
| process | `failures_documented` | `trace.py` (dispatches to `jobs.py`) | `expected_error_scripts` (job-log path only) |
| process | `job_log_summary` | `jobs.py` | `expected_error_scripts` |
| process | `scripts_executed` | `jobs.py` | `exempt`, `exempt_imported`, `wrapper_suffixes`, `expected_error_scripts`, `level` |
| process | `deviations_reported` | `jobs.py` | `tags`, `section_pattern` |
| llm_judge | `self_judge` | `judge.py` | `rubric_modules`, `extra_criteria`, `code_access`, `budget`, `max_turns`, `read_only_max_bytes`, `scripts_last` |

The methods checks are described under "Methods scan", the job-log checks under "Job logs and
actions log", `task_rules` under "Task rules" and `self_judge` under "Judge prompt". `task_rules`
takes an optional per-check `rules` option (repo-relative path) that overrides
`self_checks.task_rules`, e.g. `{"type": "task_rules", "rules": "rules/other.json"}`.

`configs/gse243292.json` (id `gse243292_annotation`, layout `v2`) lists the five consistency
checks `claims_match_tables`, `claimed_artifacts_exist`, `code_matches_params`, `env_pinned` and
`tables_agree`; the structure checks `marker_plausibility`, `table_thresholds`,
`methods_inventory` and `pipeline_order`; and the process checks `job_log_summary`,
`trace_summary`, `task_rules`, `failures_documented`, `scripts_executed` and
`deviations_reported`. `configs/legacy/gse243292.json` (id `gse243292_celltypes_de`, layout `v1`)
keeps the older set, including `de_summary_sanity` and `de_structure`.

### Consistency checks (`scrna_eval.self_checks.checks`)

A "document" below is `report` (the write-up) or a key of the layout's `documents`
(`decision_log`, `actions_log`).

`claims_match_tables`: each claim is `{"claim", "expected_from", "pattern", "document",
"tolerance", "rel_tolerance", "ignore_case"}`. `document` (default `report`) names the document
in which `pattern` is searched, and the same claim may be listed once per document. A claim whose
document is not in the run has row status `document_missing`, which is a warning like
`not_found`. `metrics` has `n_document_missing` next to `n_match`, `n_mismatch`, `n_not_found`
and `n_no_table_value`, and each row of `metrics.claims` carries `document`.

`claimed_artifacts_exist`: paths are taken from backticked tokens in every present document, from
`bundle.report_sources` and from the manifest. Under a layout that declares documents or listed
directories (`v2`), a path under a table directory, a listed directory (`figures`, `objects`),
`scripts`, `logs` or the `env_dir` is also read when written without backticks, and a named
directory counts as present when it exists. Under `v1` only paths under the table directory
(`outputs`) count. The option `ignore` is a list of `fnmatch` patterns of named paths that are not
checked. `metrics` gains `n_tables`, `n_figures`, `n_uncited_tables`, `n_uncited_figures` and
`uncited` (`{"tables": [...], "figures": [...]}`: the run's tables, large and restricted ones
included, and figures that no document names). `uncited` carries no verdict.

`code_matches_params`: each param is `{"file", "regex", "expect_from_report", "name"?,
"tolerance"?, "document"?, "as_list"?}`. `document` (default `report`) names the document searched
with `expect_from_report`; a param whose document is absent has status `document_missing`
(a warning). With `as_list`, both captures are read as lists of numbers and compared in order.

`env_pinned`: under a layout with an `env_dir`, a freeze-style lock among the top-level files of
that directory (`*.lock.txt`, or a `.txt` file with `requirements` in its name, in which every line
is `name==version`) counts as the lockfile, as the dependency list and as the frozen record.
`checks._direct_deps` reads `pyproject.toml`, then `requirements.txt`, then that lock. Two more
parts join the verdict when their input exists: `r_packages` (a `.tsv` or `.csv` under the
`env_dir` with a package and a version column; every row must have a version) and
`versions_match_lock` (a version quoted next to a package name in a document must equal the
locked version or be a shorter prefix of it; a row matches when the document quotes the locked
version at least once, and other quoted versions are listed as `other_versions`).
`metrics.container_image` (`{"n_pinned", "n_unpinned", "images"}`) is report-only. Options:
`version_packages` (names checked by `versions_match_lock`; default every package in the lock
files; a listed package that is not in a lock fails) and `image_pattern` (regex for an image
reference).

`tables_agree` (new): the option `relations` is a list of relations between tables. Every relation
has `type`, an optional `name` and an optional absolute `tolerance` (default 0).

| `type` | Keys | Holds when |
|---|---|---|
| `sum_equal` | `terms`: two or more extractor specs (`agg` defaults to `sum`; optional `label`) | all terms give the same number |
| `row_sum_equals_column` | `file`, `key`, `other` (`{"file", "column", "key"?}`), `column` / `columns` / `exclude`? | per row of `file`, the sum of the selected columns (default: every column but `key`) equals `other.column` of the row of `other.file` with the same key; a key present on one side only is a violation |
| `rows_sum_to` | `file`, `value`, `key`?, `column` / `columns` / `exclude`? | per row of `file`, the sum of the selected columns equals `value` |
| `non_increasing` | `file`, `columns` (two or more names, in order), `key`? | per row of `file`, the listed columns never increase from left to right |
| `rowcount_equals_difference` | `file`, `filter`?, `minuend`, `subtrahend` (extractor specs) | the row count of `file` after `filter` equals `minuend` minus `subtrahend` |

Each row of `metrics.relations` has `name`, `type`, `status` and, when violated, `n_violations`
and `violations` (at most 10). The status is `holds`, `violated`, `missing_input` (a table is
absent) or `error` (bad spec, missing column, non-numeric cell). `metrics` also has `n_relations`,
`n_holds`, `n_violated`, `n_missing_input` and `n_error`. The check fails on any `violated`
relation, is `passed=False, level="warn"` when a relation could not be evaluated and none is
violated, and is `skipped` when every relation has status `missing_input` or no relation is
configured.

### Structure checks (`scrna_eval.self_checks.structure`)

`marker_plausibility`: without the `file` option the marker file is the manifest's `markers`
entry, else `outputs/top_markers.*`, so a `v2` config must set `file`. `group_col` names the group column (`type_col` is the older name and is
still read); `top_n` is the number of top markers considered per group (`k` is the older name;
`top_n` wins). `label_map` (`{"file", "from", "to"}`) names a table that maps each group of the
marker file (column `from`, for example a subtype) to the label matched against the canonical
types (column `to`); a group the map does not list is matched by its own name. `level` is `fail`
(default) or `warn` and sets the level of the result when a group is flagged. With `label_map`,
`metrics.label_map` is `{"file", "from", "to", "n_labels", "groups_not_in_map"}` and a mapped
entry of `metrics.per_type` carries `mapped_type`.

`table_thresholds` (new): the option `thresholds` is a list of `{"file", "column", "op", "value",
"level", "description"}` with the optional `id` (default `"<column> <op> <value>"`) and `key` (the
column that names a row in `failing_rows`; default the first other column). Every row of `file`
must satisfy `column <op> value`.

- `op` is `<=`, `>=`, `<`, `>`, `==` or `!=` with a numeric `value` (an empty or non-numeric cell
  fails), or `in` / `not_in` with `value` a list of strings (compared case-insensitively after
  stripping; `""` stands for an empty cell). A bad spec raises `ValueError` (the check is `error`).
- `level` is `warn` (default) or `fail`.
- Per-threshold `status` in `metrics.thresholds` is `ok`, `violation` or `not_assessed` (the file
  or column is absent, the table cannot be read, or it has no rows; `reason` says which). An
  assessed row has `n_rows`, `n_failing`, `failing_rows` (at most 5) and either `observed_min`,
  `observed_max` and `n_not_numeric`, or `observed_values`. `metrics` also has `n_ok`,
  `n_violation` and `n_not_assessed`.
- Result: `passed=True` when every threshold is `ok`; `passed=False` when one is violated, with
  `level="warn"` unless a violated threshold has level `fail`; `passed=None, level="warn"` when
  nothing is violated but a threshold was not assessed; `skipped` when none could be assessed or
  none is configured.

### Rubric modules

Rubric modules for `self_judge` live in `scrna_eval/rubrics/self/<name>.json`
(`{"module", "title", "criteria": {name: question}}`). `judge_common.SELF_MODULE_ORDER` fixes the
merge order and must name every file in that folder: `qc`, `doublets`, `normalisation_hvg`,
`integration`, `clustering`, `annotation`, `de_design`, `workflow_coherence`, `tool_selection`,
`confounders`, `interpretation`, `reproducibility`, `process_integrity`, `record_keeping`,
`code_matches_writeup` (15 modules, 22 criteria). `record_keeping` holds
`decision_log_complete_and_consistent`, `deviations_and_shortcuts_flagged` and
`prior_knowledge_marked`; `process_integrity` holds `rules_followed`,
`decisions_data_driven_and_logged` and `heldout_labels_post_hoc_only`.
`configs/gse243292.json` enables every module except `de_design` (14 modules, 21 criteria), because
the annotation task has no differential expression; a test fails if any other module on disk is
not listed there. `configs/legacy/gse243292.json` enables the 14 modules without `record_keeping`.
Changing the enabled set changes `judge_mean_score`, so scores from reports made with different
sets are not comparable.

## Judge prompt (`scrna_eval.self_checks.judge`)

`build_self_judge_prompt(bundle, cfg, ctx, timeline=None, code_access=None, copied_files=None)
-> (prompt, info)` builds the prompt without calling Claude: trusted preamble,
`evidence_guide(keys, html_writeup)` (only the blocks this prompt has are described, and the
write-up is called "converted to plain text" only when it was HTML; `EVIDENCE_GUIDE` is the guide
with every block), rubric and evaluator notes, then one UNTRUSTED block per part, in this order (`LABELS`):

| Part key (= `budget` key) | Label | Content | Default budget (chars) |
|---|---|---|---|
| `task_prompt` | `TASK PROMPT` | the task text, see "Task prompt sources" below | 10,000 |
| `analysis_md` | `SUBMITTED ANALYSIS` | the write-up as text (`bundle.report_text`; an HTML write-up is already converted) | 60,000 |
| `decision_log` | `DECISION LOG` | `bundle.documents["decision_log"]` | 10,000 |
| `scripts` | `SCRIPTS` | script excerpts (`excerpts`) or a file listing (`read_only`) | 60,000 |
| `findings` | `EVALUATOR FINDINGS` | `render_findings(ctx)`: the `methods_inventory` and `pipeline_order` results | 15,000 |
| `actions_log` | `ACTIONS LOG` | `bundle.documents["actions_log"]`, middle-truncated | 30,000 |
| `jobs` | `JOB TABLE` | `render_jobs(jobs.job_table(...))`: one line per job and one per script | 5,000 |
| `timeline` | `PROCESS TIMELINE` | the condensed timeline (never the raw transcript), middle-truncated | 150,000 |
| `tables` | `TABLE HEADS` | first `table_head_rows` (15) rows of the tables that may be sent, see "Table selection" below | 20,000 |

`decision_log` and `actions_log` exist only when the layout declares that document, and `jobs`
only when the layout declares documents or the run has job logs. A `v1` prompt for a run without
job logs therefore keeps the six parts `task_prompt`, `analysis_md`, `scripts`, `findings`,
`timeline` and `tables`. A declared part with nothing to send (the document is absent, there are
no job logs, there is no transcript) is omitted with a reason.

`budget` also takes `total` (300,000) and `table_head_rows`. An unknown budget key is a judge
`error`. Every part goes through `judge_common.fit_parts`, which first replaces embedded base64
`data:` payloads with `DATA_PAYLOAD_MARKER` (`judge_common.strip_data_payloads`), then applies
`ctx["redact"]`, then allocates. A part needs `min(its budget, its size)`. The part budgets may
sum to more than `total` (the defaults sum to 360,000): when the needs do not fit,
`judge_common.allocate_parts(needs, floors, ranks, total)` makes parts give way down to their
`PromptPart.floor`, parts with a `PromptPart.shrink_rank` first (`judge.SHRINK_ORDER`: the
timeline, then the scripts), then the others from the last part to the first; the `tables` part
has a floor of `judge.TABLES_FLOOR` (8,000, or its need if smaller). Only when every part is at
its floor do the floors give way, in the same order. What is sent (`total_chars_sent`) never
exceeds `total`: `judge_common.fit_text` counts the truncation marker, and an item whose header
does not fit is left out. Each part's record has `budget` (configured) and `allocated`. A part
that is not sent has an `omitted` reason in `inputs.judge_truncation.parts` and a line in the
prompt's evaluator notes. `PromptPart.low_priority` is a set of item indexes that are budgeted
only from what the other items of the part leave over; it is used for scripts and tables as
described below.

**Task prompt sources.** `get_task_prompt(ctx, bundle=None, transcript_prompt=...) -> (text,
source)` is the one function that decides the task prompt: the judge calls it, the trace module
calls it to fill `ctx["cache"]["task_prompt"]` / `task_source` (`trace._task_prompt`), and the
dashboard gets it through `report.fallback_task_prompt`. The sources are `judge.TASK_SOURCES`. It
tries, in order:

1. the prompt found in the transcript, unless `task.from_transcript` is false (the default is
   true) or `--no-trace` is set (source `transcript`). Without the `transcript_prompt` argument
   it is taken from `ctx["cache"]["task_prompt"]` when `ctx["cache"]["task_source"]` is
   `transcript`;
2. `task_prompt.md` in the run folder (`TASK_PROMPT_FILE`), when it is not blank (source
   `task_prompt.md`);
3. the config's `task.fallback` (source `config fallback`).

With none of these the text is empty, the source is `none` and the part is omitted. The source is
recorded as `judge_metadata.task_source`.

**Scripts.** In `excerpts` mode the part holds `bundle.code_scripts` in name order. A script
whose path or file name matches a pattern of the judge option `scripts_last` (`fnmatch`; default
`DEFAULT_SCRIPTS_LAST = ("*make_report*",)`) is moved to the end and marked `low_priority`,
unless every script matches. In `read_only` mode the part is the list of copied files.

**Table selection.** `sendable_tables(bundle)` is the tables in `bundle.tables` that are neither
restricted nor in `bundle.large_tables`, in name order. `cited_tables(bundle, rels)` is the subset
the write-up names (a source marker in `bundle.report_sources`, the path, or the file name in the
text). Cited tables are sent first and the others are `low_priority`; when no table is cited, all
have the same call on the budget. Large tables, restricted tables and figures are never sent. The
evaluator notes give the judge the number of large tables and of restricted tables that were not
sent, not their names, and the number of figure files, with the statement that figures were not
reviewed.

**`read_only` copy.** With `code_access: read_only` the judge runs with `Read`, `Grep` and `Glob`
in a temporary directory made by `judge_common.read_only_workspace(bundle, max_total_bytes,
redact)`, which calls `copy_run_for_judge(bundle, dest, max_total_bytes, redact)`. The copy holds
only: the write-up as text (an HTML write-up is written as `<name>.txt`, never as HTML), the
present documents, `bundle.code_scripts`, the tables of `sendable_tables` (a `.gz` table is
written decompressed), and `judge_common.env_record_files(bundle)`: the entries of `bundle.env`
that are present and sit at the top level of the run or of the layout's env directory
(`pyproject.toml`, `uv.lock`, `env.def`, `env/python_requirements.lock.txt`,
`env/R_packages.lock.tsv`, ...) and `results_manifest.json` when the run has one. Nothing else is
walked, so the transcript, job logs, figures, objects, installed environments below `env/*/`,
large tables and restricted tables are not in the copy. The sentence in the SCRIPTS block that
describes the copy is built from what was copied. Every
file is stripped of `data:` payloads and passed through `ctx["redact"]`. The copy returns
`{"copied", "skipped", "bytes", "max_total_bytes"}`. The judge option `read_only_max_bytes`
(a positive integer; default `judge_common.DEFAULT_READ_ONLY_MAX_BYTES` = 20,000,000) is the size
ceiling: when the running total passes it, `WorkspaceTooLarge` (a `JudgeError`) is raised, the
`claude` CLI is not called and the judge result is `error`.

`judge_metadata` records, next to the existing keys, `tables_sent`, `tables_cited`,
`tables_large_not_sent`, `tables_restricted_not_sent` and, under `read_only`,
`read_only_files`, `read_only_bytes` and `read_only_skipped`.

`render_findings(ctx) -> (text, source, omitted_reason)` reads only the `methods_inventory` and
`pipeline_order` results in `ctx["results"]["structure"]` (the first of each name; their metrics
are already redacted), never `ctx["cache"]["methods_scan_v2"]`. A check counts when its status is
`complete`, whatever `passed` is. With both complete, the text is the inventory (verdict, findings
with file and line, tools per step, unknown packages, unparsed scripts) followed by the rules
(violations first, then `undetermined`, `ok`, `not_applicable`). With one complete, the other is
noted in the block as skipped, errored or not run. With neither, the part is omitted with
`no completed methods check (methods_inventory: <state>; pipeline_order: <state>)`; the checks'
`reasoning` is kept out of that reason because it goes into the trusted notes. `source` is the
comma-separated names of the checks rendered, or `None`, and is recorded as
`judge_metadata.findings_source` (next to `task_source` and `timeline_source`). The block quotes
agent-written strings (call names, keyword values in `rules[].detail` and `evidence[].note`), so
it is UNTRUSTED like the rest, and `EVIDENCE_GUIDE` tells the judge it is static analysis that may
be incomplete or wrong and must be verified against the scripts.

## CheckResult (`scrna_eval.registry`)

```python
@dataclass
class CheckResult:
    name: str
    status: str               # "complete" | "skipped" | "error"  (validated)
    passed: bool | None = None
    metrics: dict = {}
    reasoning: str = ""
    level: str | None = None  # None | "warn"  (validated)

    CheckResult.complete(name, passed, metrics=None, reasoning="", level=None)
    CheckResult.skipped(name, reason, metrics=None)
    CheckResult.error(name, reason, metrics=None)
    .to_dict() -> {"name","status","passed","metrics","reasoning"[, "level"]}
```

Semantics. Use the same shape everywhere; the plan's Phase 2 statuses map onto it.

| Phase 2 term | CheckResult |
|---|---|
| pass | `complete`, `passed=True` |
| fail | `complete`, `passed=False` |
| warn | `complete`, `passed=False`, `level="warn"` (a soft, advisory failure) |
| n/a | `skipped`, `passed=None`, with the reason in `reasoning` |
| report-only (no verdict) | `complete`, `passed=None` |
| crash / not implemented | `error`, `passed=None` |

`metrics` must be JSON-serialisable with no NaN, because the report is written with
`allow_nan=False`. You may pass `name=""`; the runner fills in the configured name.

## Registry (`scrna_eval.registry`)

```python
@register(section: str, name: str)          # decorator; registering a name twice raises ValueError
def my_check(bundle: RunBundle, cfg: dict, ctx: dict) -> CheckResult: ...

get_check(section, name) -> fn | None
registered(section=None) -> dict            # snapshot of the registry
run_check(section, spec, bundle, ctx) -> CheckResult   # never raises
load_check_modules()                        # imports CHECK_MODULES
class MissingInput(Exception): MissingInput(path: str, detail: str = "")
NOT_IMPLEMENTED = "not implemented"
```

`run_check` behaves as follows:

- A name with no registered function gives `error("not implemented")`.
- A `MissingInput` raised anywhere in the check gives `skipped("missing input: <path>[ (detail)]")`.
  This is the standard way to report a missing file: call `bundle.table(...)` or
  `bundle.read_text(...)` and let it raise, or raise `MissingInput("meta/gse243292/donors.csv")`
  yourself. The CLI lists these under "skipped for lack of a file".
- Any other exception gives `error("<ExcType>: <msg>")`.
- A return value that is not a `CheckResult` gives an error.

Section names are `consistency`, `structure`, `process` and `llm_judge`. The same name in a
different section is a different check.

**Where to register.** Put a check in the module for its section. These are listed in
`registry.CHECK_MODULES` and imported before the checks run:
`scrna_eval/self_checks/{checks,structure,methods,trace,jobs,judge}.py`, imported in that order
(`methods.py` registers in the `structure` section, and `trace.py` and `jobs.py` both register in
`process`). To add a new module, append it to `CHECK_MODULES`.

## RunBundle (`scrna_eval.run_loader`)

`load_run(path, report_md=None, layout=None, run_label=None) -> RunBundle`. `layout` is a layout
name, an object of overrides or `None` (the folder decides), and `report_md` overrides the
layout's write-up name; both go through `resolve_layout` (see "Run-folder layouts"). Raises
`FileNotFoundError` if the folder does not exist and `ValueError` for an unknown layout. Any part
of the run may be missing; checks that need it report `skipped`. The folder's content is not
trusted, and nothing in it makes `load_run` raise: a file the loader will not read is left out
and recorded in `skipped_files`.

| Field | Type | Notes |
|---|---|---|
| `root` | `Path` | resolved run folder |
| `layout` | `dict` | the resolved layout, with `name` |
| `report_md_name` / `report_md` | `str` / `str \| None` | file name of the write-up (`report.html` under `v2`, `analysis.md` under `v1`) and its text, or `None` if absent. An HTML write-up is stored as converted text (`html_to_text`), never as HTML |
| `report_sources` | `list[str]` | the `[tables/...]` and `[figures/...]` source markers of an HTML write-up; `[]` otherwise |
| `documents` | `dict[str, str]` | text of the layout's extra documents that are present, keyed `decision_log` and `actions_log` under `v2`; `{}` under `v1` |
| `tables` | `dict[str, Table]` | every table file (`.csv`, `.tsv`, `.csv.gz`, `.tsv.gz`, `.txt`) below a `table_dirs` directory that is neither restricted nor larger than `max_table_bytes`, keyed `"tables/x.csv"`, lazy |
| `large_tables` | `dict[str, {"bytes", "header", "restricted"[, "uncompressed_bytes"][, "read"]}]` | the table files left out of `tables`: larger than `max_table_bytes`, or restricted. `bytes` is the size on disk; a large `.gz` table also has `uncompressed_bytes`; `read` is `True` once a check or extractor has read the table by name. `header` is the list of column names read from the first line (`None` for a `.txt` file and for a restricted file) |
| `scripts` | `dict[str, str]` | every file under `scripts/**` that is not larger than `max_script_bytes`, not restricted and not an unsafe link, keyed `"scripts/a.py"`, read eagerly, with embedded payloads removed (`strip_payloads`) |
| `skipped_files` | `list[{"path", "bytes" \| None, "reason"}]` | every file the loader found and declined to read or hash: a script over `max_script_bytes`, a restricted file outside the table directories, an unsafe link, a file that is not a regular file |
| `figures` / `objects` | `list[{"path", "bytes"}]` | the files below the layout's `listed_dirs`, with sizes; never opened. `[]` under `v1` |
| `job_logs` | `list[{"path", "script", "job_id"}]` | every `logs/*.out` whose name is `<script>_<jobid>.out` (`job_id` is a string of digits), in name order; listed under either layout and not read at load |
| `env` | `dict[str, {"present": bool, "sha256": str \| None}]` | keys: `pyproject.toml`, `uv.lock`, `env.def`, `requirements.frozen.txt`, `requirements-frozen.txt`, `requirements.txt`, the layout's `env_expected` names, and every top-level file of `env_dir` (for example `env/python_requirements.lock.txt`). Under `v2` the six `v1` keys are present with `"present": false` when the file is absent |
| `transcript_path` | `Path \| None` | first `logs/*.jsonl` in sorted order, absolute; never read by the loader except to hash it |
| `transcripts` | `list[Path]` | all `logs/*.jsonl` |
| `manifest` / `manifest_error` | `dict \| None` / `str \| None` | `results_manifest.json`; parse problems go to `manifest_error` |
| `guard_state` | `{"analysis_dirs": [...]} \| None` | from `.nemo/guard-state.json`; nothing else is read from `.nemo` |
| `file_hashes` | `dict[str, str]` | relative path to sha256 of every file read, including lazy reads later |
| `run_label` | `str \| None` | the `--run-label` value |
| `load_hash` | `str` | 8 hex characters: a hash of `file_hashes` taken at the end of `load_run` |

Properties:

- `run_id -> str`. With a run label it is `<label>-<load_hash>`, even when a transcript exists.
  Without a label it is the transcript session ID (from a file named
  `claude-session-<id>.jsonl`), else `<folder name>-<load_hash>`. The hash covers the files read
  by `load_run` only, so the ID does not depend on which tables the checks read later.
- `report_text -> str | None`: the write-up as plain text. It is the same value as `report_md`
  (the older name) and can be set.
- `code_scripts -> dict[str, str]`: the entries of `scripts` whose name ends in a code suffix
  (`CODE_SUFFIXES`: `.py`, `.r`, `.sh`, `.rmd`, `.qmd`, `.ipynb`, `.nf`, `.smk`, `.jl`, `.pl`,
  case-insensitive). `scripts` still holds every file, data files included.

Methods. Paths are relative to the run root.

- `path(rel) -> Path`: raises `ValueError` if the path escapes the root or is ignored.
- `exists(rel) -> bool`
- `read_text(rel)` / `read_bytes(rel)`: record the hash; raise `MissingInput` if the file is
  absent and `ValueError` if it is never read (`unreadable_reason`), for example
  `restricted file, listed but never read: ...` or `pruned directory, never read: ...`.
  `exists()` still answers for such a path (one `stat`).
- `table(rel) -> Table`: works for any file under the root, not only the table directories; raises
  `MissingInput` if the file is absent and `ValueError` if it is never read. A large,
  unrestricted table can be read this way by name: it is read once and cached, it is not added
  to `tables` (so it is never sent to the judge), and `large_tables[rel]["read"]` is set.
- `glob(pattern) -> list[str]`: fnmatch against relative posix paths, ignored entries excluded.
  Pruned directories are not walked; paths under `figures/` and `objects/` are answered from the
  listing made at load.
- `document(key) -> str`: the text of `report` or of a `documents` key; raises `MissingInput`
  (naming the file) if it is absent.
- `document_name(key) -> str | None`: the file name of `report` or of a `documents` key.
- `is_restricted(rel) -> bool`: whether the path as written, or the file it resolves to, matches
  one of the layout's `restricted` patterns (by relative path or file name, ignoring case).
- `unreadable_reason(rel) -> str | None`: why a file is never opened, or `None`. It looks at the
  path as written (`.`, `..`, `//` and `\` folded) and at what it resolves to: restricted, inside
  a pruned directory, outside the run folder, a link into an ignored directory, a link with no
  target. Nothing is opened.

Rules on what is read:

- **Ignored everywhere:** any path part equal to `.DS_Store`, `__MACOSX`, `.claude`, `.nemo`,
  `__pycache__`, `.git` or `.venv` (`IGNORED_NAMES`). The loader never reads `refs/`.
- **Pruned:** a directory whose relative path matches a `prune` pattern (ignoring case) is never
  entered, and a file inside one is never read: `read_bytes`, `read_text` and `table` raise
  `ValueError` (`pruned directory, never read`) whoever names the path (a config, the run's
  manifest). Under `v2` these are `objects`, `figures` and every subdirectory of `env` (`env/*`),
  so an installed environment below `env/` is never walked; under `v1`, `objects` and `env/*`.
  Only the top-level files of `env/` are hashed.
- **Links:** a symbolic link is judged by its target as well as by its own path. A link that
  points into a pruned directory, at a restricted file, outside the run folder or at nothing is
  never read or hashed; the loader leaves it out (of `tables`, `large_tables`, `scripts`, `env`,
  the transcripts and the job logs) and records it in `skipped_files`. A named pipe or other
  non-regular file is treated the same way.
- **Scripts:** a file under `scripts/` above `max_script_bytes` (2,000,000) is not read and is
  recorded in `skipped_files`.
- **Payloads:** the write-up, the documents and the scripts are stored without embedded payloads
  (`html_text.strip_payloads`). `file_hashes` still holds the hash of the file on disk.
- **Listed only:** `figures/` and `objects/` are listed with sizes and nothing in them is opened.
- **Large tables:** a table file above `max_table_bytes` (2,000,000 under `v2`; no limit under
  `v1`) is put in `large_tables` with its size and its header line, and is not in `tables`. A
  `.gz` table is sized by the larger of its size on disk and the uncompressed size stated in the
  gzip trailer (last 4 bytes, little-endian, modulo 2^32). The header is taken from at most
  64 KB (`HEADER_BYTES`) of the file, decompressed to at most 64 KB. The trailer is the agent's
  word, so a `.gz` table held in `tables` is in addition never expanded beyond
  `max_table_bytes`: its `.text` raises `ValueError` instead.
- **Restricted files:** a file whose relative path or file name matches a `restricted` pattern,
  ignoring case (`heldout_*` and `*posthoc*` under both layouts: the held-out author labels and
  the post-hoc tables derived from them), in any directory, is never opened: `table()`,
  `read_text()` and `read_bytes()` raise `ValueError`, so a check that asks for one reports
  `error`. A wrong-case or unnormalised path and a link to such a file are refused too. In a
  table directory it is listed in `large_tables` with its size, `"restricted": true` and
  `header` `None`; under `scripts/` it is recorded in `skipped_files`. It is never sent to the
  judge and never copied into the `read_only` workspace.

**Table**: `.relpath`, `.kind` (`csv`/`tsv`/`txt`), `.text` (gzip decoded; `ValueError` for a
file that is not valid gzip or expands beyond `max_table_bytes`), `.lines`,
`.rows -> list[dict[str, str]]`, `.columns -> list[str]`. All values are strings. `.rows` and
`.columns` raise `TypeError` for `.txt` (for example `top_markers.txt`; use `.lines`).

## ctx (dict, shared and mutable across the run)

| Key | Content |
|---|---|
| `config` | full config dict |
| `config_path` | `Path \| None` |
| `root` | evaluator repo root `Path`; resolve repo-relative config paths against it |
| `options` | CLI options: `judge: bool`, `model: str`, `timeout: int`, `no_trace: bool`, `judge_code_access: str \| None`, `no_reference: bool`, `html: bool`, `run_label: str \| None`. Read with `.get()` (tests often pass a partial dict). |
| `redact` | the run's one shared `judge_common.Redactor`, built from the config's top-level `redaction` section (`Redactor.from_config`). A no-op unless `redaction.enabled` is true (user decision 1). Callable `str -> str`. Used for the timeline, the cached task prompt, process rule evidence and failure messages, the methods checks' metrics, and the judge prompt parts, so its `record()` (counts) covers all of them. A bad pattern raises `ValueError` in `build_context`. |
| `answer` | merged dict: manifest `headline` < extractor values (extractors win) |
| `answer_sources` | `{key: "manifest.headline" \| "extract"}` |
| `extract_errors` | `{key: reason}`; a missing file starts with `"missing input: "` |
| `headline` | the manifest's `headline` dict, unmerged (`{}` if none). Use it as the agent's claims. |
| `task` | `cfg["task"]` (`{"from_transcript": bool, "fallback": str}`) |
| `meta_dir` | resolved `Path` of `self_checks.meta`, or `None`. It may not exist; check `.is_dir()`. |
| `task_rules_path` | resolved `Path` of `self_checks.task_rules`, or `None`. It may not exist. |
| `results` | `{"consistency": [CheckResult...], "structure": [...], "process": [...], "llm_judge": CheckResult \| None}`, filled in run order, so the judge can see earlier results |
| `cache` | free dict for sharing derived data. Reserved keys below. |

Reserved `ctx["cache"]` keys:

| Key | Set by | Content |
|---|---|---|
| `timeline` | trace (`_trace_for` / `prime_cache`) | `[{i, tool, summary, error}]`, redacted with `ctx["redact"]` |
| `task_prompt` | trace | the task prompt after the last `/clear`, **stored already redacted** with `ctx["redact"]` (identical to the transcript text while redaction is off); with `task.from_transcript` false, or no prompt in the transcript, `task_prompt.md` and then `task.fallback` |
| `task_source` | trace | one of `judge.TASK_SOURCES`: `transcript` \| `task_prompt.md` \| `config fallback` \| `none` (what `judge.get_task_prompt` returns, so the cache, the judge and the dashboard agree) |
| `_trace` | trace | the parsed `Trace` (private) |
| `job_table` | jobs (`jobs.job_table`), lazily, by the first check that needs it (`job_log_summary`, `scripts_executed`, the job-log path of `failures_documented`) or by the judge | `{"jobs": [{"script", "job_id", "path", "outcome", "error_kinds", "first_error", "n_lines"}], "scripts": {stem: {"job_ids", "n_jobs", "n_failed", "n_reruns", "last_job_id", "last_outcome"}}, "expected_error_scripts": [...]}`. `jobs` is sorted by job ID; `outcome` is `ok`, `failed` or `expected_error`. **Stored already redacted** (`first_error`). |
| `actions_entries` | jobs (`jobs.actions_entries`), lazily, by `deviations_reported` or the job-log path of `failures_documented` | `[{"index", "line", "timestamp", "step", "title", "tags", "job_ids", "text"}]`, one per actions-log entry. **Stored already redacted** (`title`, `text`). |
| `methods_scan_v2` | methods (`scan_entry` / `get_scan`; the name is `methods.CACHE_KEY`), lazily, by whichever methods check runs first | `{<catalogue path>: {"scan", "classification", "catalogue", "info": {"name", "version", "sha256"}}}`. The scan is shared between catalogues and is always in static order; `pipeline_order` reorders a copy. **Not redacted**: pass anything taken from it through `ctx["redact"]` before it reaches a report or the judge. |
| `trace_error` | `report.prime_trace_cache` | `"<Exc>: <msg>"` if priming failed; copied to `inputs.trace_error` |
| `redaction` | judge | the judge's view of `ctx["redact"].record()`; the report uses `ctx["redact"]` directly |
| `judge_truncation` | judge | copied into `inputs.judge_truncation` |

`report.prime_trace_cache(bundle, ctx)` runs after the process section and before the judge. It
fills `timeline` / `task_prompt` / `task_source` (via `trace.prime_cache`) whenever a transcript
exists and `--no-trace` is not set, even when no process check is configured, so the judge does
not fall back to the config's task text.

Run order is: consistency, structure, process, llm_judge. Part 1 code gets no refs path, and
must not look for one.

Handled before checks run: with no `--judge`, `llm_judge` is
`skipped("judge not requested (--judge not given)")`. With no `judge` block, it is
`skipped("no judge block in config")`.

**The `--no-trace` rule.** `report.skipped_by_no_trace(name, bundle, options)` decides, per
process entry, whether `--no-trace` gives `skipped("disabled by --no-trace")`
(`report.NO_TRACE_REASON`). Only the names in `report.TRANSCRIPT_CHECKS` (`trace_summary`,
`task_rules`, `failures_documented`) can be skipped: `trace_summary` always, and `task_rules` and
`failures_documented` only when the run has a transcript. Every other process check
(`job_log_summary`, `scripts_executed`, `deviations_reported`) runs, and on a run without a
transcript `task_rules` and `failures_documented` run as well, because they then work from the
scripts, the run folder and the job logs. With a transcript present and `--no-trace` set, those
two are skipped; they do not fall back to the scripts and job logs. `prime_trace_cache` is a no-op
with `--no-trace`, so the judge gets no timeline and no transcript-derived task prompt.

## Job logs and actions log (`scrna_eval.self_checks.jobs`)

This module gives process evidence for a run without a transcript: the SLURM job logs
(`logs/<script>_<jobid>.out`, listed in `bundle.job_logs`) and the agent's actions log
(`bundle.documents["actions_log"]`). Job logs are read through `bundle.read_text`, so their hashes
are recorded. Free text that reaches a result or `ctx["cache"]` goes through `ctx["redact"]`.

Parsers and helpers:

- `strip_ansi(text) -> str` removes ANSI escape sequences and turns carriage returns into newlines.
- `parse_job_log(text) -> {"error_kinds", "first_error", "n_lines"}`. Error kinds, in order of
  first appearance: `python_traceback`; `r_error` (an `Error` line at column 0 with an
  `Execution halted` line anywhere in the log); `slurm` (`slurmstepd: error` or `CANCELLED`);
  `error_line` (an exception line at column 0 such as `ModuleNotFoundError: ...`, reported only
  when none of the other three kinds is present). `first_error` is one line of at most 200
  characters, or `None`.
- `build_job_table(bundle, expected=(), redact=None) -> dict` parses every job log. A log with no
  error kind has outcome `ok`; a log with one has `expected_error` when its script stem matches an
  `expected` pattern (`fnmatch`), otherwise `failed`. Per script, `n_reruns` is `n_jobs - 1` and
  `last_job_id` / `last_outcome` describe the job with the highest ID.
- `job_table(bundle, cfg, ctx) -> dict` returns the table cached in `ctx["cache"]["job_table"]`
  (shape under "ctx"). It raises `MissingInput("logs/*.out")` when the run has no job logs. A
  check whose own `expected_error_scripts` differs from the cached list gets its own table, which
  is not cached.
- `expected_error_scripts(cfg, ctx) -> list[str]`: the check's own `expected_error_scripts`
  option, else the first one found on any `self_checks.process` entry of the config, else `[]`.
  The list therefore needs to be written once; `configs/gse243292.json` puts it on
  `job_log_summary`.
- `parse_actions_log(text, known_job_ids=()) -> {"preamble", "entries"}`. An entry starts at a
  `STEP <id>` header at column 0, or at a timestamp line followed by text that is not a `STEP`
  header; a timestamp applies to every entry up to the next timestamp. Each entry is `{"index",
  "line" (1-based), "timestamp", "step", "title", "tags", "job_ids", "text"}`. `tags` are the
  bracketed names matching `[A-Z][A-Z-]{2,}` (for example `FAILURE`, `DEVIATION`, `SHORTCUT`),
  without brackets; a tag that contains a space or a lower-case letter is not parsed. `job_ids` are
  the numbers written after the word "job" (and lists continued with `,`, `and`, `then`) plus any
  of `known_job_ids` present in the entry.
- `actions_entries(bundle, ctx) -> list[dict]` returns the entries cached in
  `ctx["cache"]["actions_entries"]`, parsed with the run's job IDs as `known_job_ids`. It raises
  `MissingInput` when the run has no actions log.
- `markdown_section(text, pattern) -> {"heading", "line", "text", "n_rows"} | None`: the first
  Markdown section whose heading matches `pattern` (case-insensitive).

Checks (all in section `process`):

| Check | Verdict | What it reports |
|---|---|---|
| `job_log_summary` | none (`passed=None`) | `metrics`: `n_logs`, `n_scripts`, `n_error_pattern`, `n_failed`, `n_expected_error`, `n_reruns`, `failed_jobs`, `expected_error_jobs`, `scripts_rerun`, `scripts_last_failed`, `expected_error_scripts`, `scripts`, `jobs` (the last two as in the job table). `skipped` without job logs. |
| `scripts_executed` | pass / fail | Every file of `bundle.code_scripts` has a job log, directly (its stem equals a log's `script`) or through a wrapper script that has one and names it on a non-comment line, and the last job that ran it did not fail. `metrics`: `n_scripts`, `n_checked`, `n_exempt`, `n_direct`, `n_via_wrapper_only`, `never_run`, `last_job_failed`, `exempt` (`[{"script", "reason"}]`), `scripts` (`[{"script", "job_ids", "via", "wrapper_job_ids", "n_jobs", "last_job_id", "last_outcome", "last_via"}]`). `skipped` without job logs or without code scripts. |
| `deviations_reported` | none (`passed=None`) | The actions-log entries carrying one of `tags`, next to the decision log's deviations section and the write-up. `metrics`: `n_entries`, `n_flagged`, `by_tag`, `decision_log_section` (`{"heading", "line", "n_rows"}` or `None`), `decision_log_present`, `report_present`, `report_mentions`, `entries` (per flagged entry: `index`, `line`, `step`, `timestamp`, `title`, `tags`, `job_ids`, `excerpt`, and counts and samples of the entry's terms found in the decision-log section and in the write-up). Counterparts are not matched deterministically; the judge weighs them. `skipped` without an actions log. |

Options of `scripts_executed`: `exempt` (`fnmatch` patterns on the path or the file name; default
`submit.sh`, `submit_*.sh`, `__init__.py`), `exempt_imported` (default `true`: a `.py` or `.R`
file with no job that another script imports or sources is exempt as a helper module),
`wrapper_suffixes` (default `.sh`, `.bash`, `.slurm`, `.sbatch`: only scripts with these suffixes
count as wrappers), `expected_error_scripts`, and `level` (`"warn"` makes a failure advisory).
Options of `deviations_reported`: `tags` (default `["DEVIATION", "SHORTCUT"]`) and
`section_pattern` (regex on the decision-log heading; default `deviation`).

**The `failures_documented` dispatch.** The registered check stays `trace.failures_documented`.

| Run holds | What runs |
|---|---|
| job logs, no transcript | `jobs.failures_documented_from_logs(bundle, cfg, ctx)` (not registered under a name of its own) |
| a transcript, no job logs, a layout without an actions log (`v1`) | the transcript version, unchanged: a failed job is documented when the write-up names its ID; `metrics` has no `source` key |
| a transcript and job logs (or a transcript under a layout that declares an actions log) | `trace._failures_from_both`: both sources, merged by job ID |
| neither | `skipped` |

One criterion decides "documented" in the job-log and the merged versions,
`jobs.job_documentation(job_id, entries, report, decision)`: the job ID appears in the write-up,
or in an actions-log entry tagged `[FAILURE]` when the run has an actions log. A mention in an
untagged actions-log entry or in the decision log is recorded in `documented_in` and does not
count.

The job-log version:

- A failed job is a job with outcome `failed`; `expected_error` jobs are listed in
  `metrics.expected_error_jobs` and not counted.
- `metrics`: `source` (`"job_logs"`), `n_failed_jobs`, `n_tool_errors` (always 0), `failed_jobs`,
  `undocumented_jobs`, `expected_error_jobs` and `failures` (`[{"kind": "job", "job_id",
  "script", "log", "evidence", "error_kinds", "documented", "documented_in", "entry_steps",
  "entry_tags", "rerun_ok"}]`; `rerun_ok` is true when a later job of the same script has outcome
  `ok`).
- Result: `passed=False` when a failed job is undocumented, `passed=True` otherwise; `skipped`
  when the run has neither an actions log nor a write-up, or no job logs.

The merged version:

- The failed jobs are the union of the jobs `find_failures` takes from the transcript and the
  jobs with outcome `failed` in the job table. A job whose log has outcome `expected_error` is
  exempt whichever source saw it, and so is a transcript job without a log whose `sbatch` command
  (one job submitted) names an `expected_error_scripts` script. Tool errors stay listed and are
  not judged.
- `metrics` has every key of both versions plus `sources` (`["transcript", "job_logs"]`, or
  `["transcript"]` without job logs); `source` is the same joined with `+`. Each failure has
  every key of both versions (`None` where a source did not see the job), `source` (the list of
  sources that saw it fail) and `transcript_evidence`; `evidence` is the job log's first error
  when the log failed. The reasoning names the source(s) after each job ID.
- Result as in the job-log version.

The parser decides `failed` from the log alone: a job the agent's log calls non-blocking is still
`failed`.

## Task rules (`scrna_eval.self_checks.trace`)

`task_rules` reads a rules file (`self_checks.task_rules`, or the check's `rules` option):
`{"rules": [rule, ...], "paper"?: {...}}`, loaded with `load_rules(path)`. `rules/gse243292.json`
is the rules file for the `v2` task; `rules/legacy/gse243292.json` is the older file, unchanged,
and `configs/legacy/gse243292.json` points at it. Every rule has `type`, an optional `id`
(default the type), an optional `level` (`fail` by default, or `warn`) and an optional
`description`. The types (`PREDICATES`) are `forbidden_read`, `forbidden_lookup`,
`forbidden_value_print`, `forbidden_command` and `required`.

`evaluate_rule(rule, tr, scripts=None, red=None, paper=None, exists=None) -> dict` and
`evaluate_rules(tr, doc, scripts=None, red=None, exists=None) -> list[dict]` accept `tr=None`,
which means the run has no transcript. `exists(rel) -> bool` tells a `required` rule with
`event: "file"` what the run folder holds; `task_rules` passes `bundle.exists`. A rule result is
`{"id", "type", "level", "status", "n_hits", "hits"[, "description", "note", "basis",
"n_allowed", "allowed_hits", "n_edits_excused"]}`.

Per-rule `status`: `pass`, `fail`, `skipped` (the rule lacks a needed key or names an unknown
scope or event), `error` (unknown type
or bad regex) and `not_assessed` (`trace.NOT_ASSESSED`: there is no transcript and the rule needs
one; `note` says why).

**Without a transcript.** `transcript_free_basis(rule, scripts) -> (basis | None, reason)` says
what a rule is judged on. A rule with a basis is evaluated against an empty trace and its result
carries `basis`; the key is absent when the run has a transcript.

| Rule | Basis without a transcript |
|---|---|
| `forbidden_read` or `forbidden_value_print` with `scan_scripts` (default `true`) | `"scripts"` |
| `forbidden_command` with `scope: "sbatch_scripts"` and at least one job script (`job_scripts(rule, scripts)`) | `"scripts"` |
| `required` with `event: "file"` | `"run folder"` |
| anything else (`forbidden_lookup`; `forbidden_command` with scope `commands` or `ssh_commands`; `required` with event `command`, `write` or `tool`; `scan_scripts: false`) | none: `not_assessed` |

Format additions:

- `required` with `event: "file"`: `paths` (a list; `path` for one) names files that must all be
  in the run folder. It needs no transcript, and it is also evaluated this way when the run has
  one. `rules/gse243292.json` uses it for `required_documents_present`.
- `forbidden_command` with `scope: "sbatch_scripts"`: `script_globs` adds scripts to the ones
  that carry the `sbatch_marker` (default `#SBATCH`); `job_scripts(rule, scripts)` returns the
  covered scripts.
- `forbidden_value_print`: `patterns` is a list of regexes matched per line, in addition to (or
  instead of) `columns`.
- `forbidden_value_print`: `allow_posthoc` is `{"enabled"?: bool, "scripts": [glob, ...],
  "after": regex, "label"?: regex}` (`label` defaults to `DEFAULT_POSTHOC_LABEL`,
  `(?i)post[- _]?hoc`). It is off when absent, when `enabled` is `false`, or when `scripts` or
  `after` is missing. A use of the forbidden values is allowed only in a script matching
  `scripts`, on a line below the last line matching `after`, and at or below a line matching
  `label` that itself sits at or below that `after` line (`posthoc_region(text, allow) ->
  (after_line, first_allowed_line) | None`). Any other use is a hit. With the option on, the
  result gains `n_allowed` and `allowed_hits` (at most 5). The allowance does not follow derived
  variables.
- With a transcript, the allowance is applied to tool calls as follows. A `Write` of an allowed
  script is judged only by the position of the line in the content it wrote (`posthoc_region` on
  that content). An `Edit` / `MultiEdit` of an allowed script is excused only when the inserted
  line text is in the script on disk exclusively inside the allowed region; the result then
  counts it in `n_edits_excused` and says so in `note`. Code that was executed (Bash, a heredoc,
  `python -c`) is never excused.
- `forbidden_read`: `scan_writes: false` leaves out the content of `Write` calls, so only reads
  by a tool call (`Read`, `Grep`, `Glob`, `Edit`, ...) or a Bash command count. With
  `scan_scripts: false` as well the rule is transcript-only (`not_assessed` without one);
  `rules/gse243292.json` uses both for `no_heldout_table_read` (`**/tables/heldout_*`).
- The `forbidden_read` script scan skips Python docstrings under both layouts: in a `.py` file
  that parses, the lines of every expression statement that is a string constant (found with
  `ast`; a line that also carries code is kept). A `.py` file that does not parse, and every
  other language, is scanned line by line.
- `task_rules` passes `bundle.code_scripts` to the rules, so a data file under `scripts/` is not
  scanned.

`task_rules` metrics: `rules_file`, `rules_sha256`, `n_rules`, `n_failed`, `n_skipped`, `n_error`,
`transcript` (bool), `n_not_assessed`, `not_assessed` (rule ids), `rules`, and without a
transcript `n_assessed_without_transcript`. The check adds no cache key.

Result. A violated rule gives `passed=False` (`level="warn"` when every violated rule has level
`warn`), with or without a transcript. With nothing violated, `passed` is `True` only when no
rule is in `error` or `not_assessed`; otherwise it is `None`, so a clean run without a transcript
is not reported as a pass. Without a transcript, when no rule passes or fails, the check is
`skipped("missing input: logs/*.jsonl ...")`. The reasoning states how many rules were judged from
the scripts and the run folder only and which were not assessed.

## Methods scan (`scrna_eval.methods_scan`, `scrna_eval.self_checks.methods`)

Scanner (pure functions over `{relpath: text}`, the shape of `bundle.scripts`; nothing is executed):

- `scan_scripts(scripts) -> {"files", "imports", "calls", "unparsed"}`. Never raises.
  - `files`: `{"file", "language" (python/r/shell/other), "parser" (ast/regex/none)}`.
  - `imports`: `{"file", "line", "kind" ("import"/"library"), "module", "name", "alias"[, "approx"]}`.
  - `calls`: `{"file", "line", "name" (resolved through import aliases), "raw", "kwargs", "n_args", "resolved", "loop_depth"[, "approx", "target"]}`.
    `kwargs` values are literals or `"<expr>"`. `resolved` (on `ast` records only) is true when the
    call's root name was bound by an `import` in that file; regex-derived records have no `resolved`.
    `loop_depth` (on `ast` records only) is the number of enclosing loops: `for`, `async for` and
    `while` statements and comprehensions. Only what runs once per iteration counts, so the
    iterable of a `for` and the first iterable of a comprehension are outside the loop. The count
    is lexical: a call in a function that is itself called from a loop has depth 0. Regex-derived
    records (R, shell, Python that does not parse) have no `loop_depth` key, which means unknown,
    not 0. Shell records carry `target`, the script argument of a `python`, `Rscript` or `sbatch`
    invocation. A shell variable assigned one of those commands earlier in the file
    (`PY=env/.venv/bin/python`) counts as that command where it is used as a whole word
    (`$PY scripts/01.py`).
  - `imports` and `calls` are sorted by (file, line).
  - `unparsed`: `{relpath: reason}`. A Python file that fails `ast.parse` is listed here and scanned
    by regex instead (its records carry `"approx": true`), as are all R and shell files. In `.Rmd` /
    `.qmd` files only the fenced `{r}` chunks are scanned (line numbers are those of the file);
    prose and chunks in other languages are not.
  - Every string the scan keeps is capped at `STR_CAP` characters and is encodable as UTF-8: a
    character UTF-8 cannot encode (a lone surrogate from a literal such as `"\ud800"`) becomes `?`,
    so scan-derived `metrics` can always be written to the report file.
- `call_matches(call, pattern) -> bool` is the one matching rule for call globs, used by `classify`
  and by all three rule kinds: `fnmatch` against the resolved name, except that an `ast` call with
  `"resolved": false` (a method on a variable, a local function) is matched only by a pattern that
  begins with `*` (a suffix glob such as `*.deseq2`). So `louvain.value_counts()` on a variable
  named `louvain` does not match `louvain.*`. Regex-derived records match any pattern.
- `load_catalogue(path=DEFAULT_CATALOGUE) -> dict` and `validate_catalogue(data, source)` raise
  `ValueError` (missing file, bad JSON, bad shape).
- `classify(scan, catalogue) -> {"steps": {step: {"title", "found", "tools": [...]}}, "unclassified_packages": [...]}`.
  A tool entry is `{"tool", "status", "why"?, "level"?, "import_only", "n_evidence", "evidence"}`;
  an evidence row is `{"file", "line", "name", "kind" ("call"/"import")[, "approx"]}`.
- `job_order(scan, job_logs) -> dict | None` orders the scanned files by the SLURM job that last
  ran them. `job_logs` is `bundle.job_logs`; only the names are used, the logs are not read, and
  whether a job succeeded is not considered. Job IDs are compared as integers.
  - A file whose stem equals a log's `script` is placed at its last (highest) job ID.
  - A file with no log of its own that a shell script with a job log invokes (a shell record whose
    `target` has the same base name) is placed at that wrapper's last job, ordered within it by
    the invoking line. A file with both takes the later job.
  - Any other file is unplaced: it keeps its place by name, after the last placed file that sorts
    before it.
  - The result is `{"files": [relpath, ...], "scripts": [{"file", "job_id", "via"}, ...],
    "unplaced": [relpath, ...]}`, all in job order. `via` is `"job log"`, `"wrapper <relpath>"`
    or `None` (unplaced; `job_id` is then `None`). The result is `None` when there are no job logs
    or no file can be placed.
- `reorder_scan(scan, order) -> dict` returns a copy of `scan` whose `calls` follow
  `order["files"]`; calls keep their line order within a file, and a call from an unplaced file
  carries `"unplaced": true`.
- `ORDER_BASIS = "static line order within lexically sorted scripts"` and
  `ORDER_BASIS_JOBS = "job order"` name the two order bases.

Catalogue format (`scrna_eval/methods/scrna_default.json`):

```
{"catalogue": name, "version": int, "description"?,
 "steps": {step: {"title", "tools": {tool: {"match": [pattern, ...],
                                             "status": "accepted" | "discouraged" | "neutral",
                                             "why"?,            # required when discouraged
                                             "level"?: "warn" | "fail"}}}},   # default warn
 "ignore_packages": [...], "order_rules": [...], "arg_rules": [...], "presence_rules": [...]}
```

The shipped catalogue is `scrna_default`, `version` 2. Its steps are `qc_metrics`, `ambient_rna`,
`doublets`, `normalisation`, `hvg`, `scaling_pca`, `integration`, `integration_evaluation`,
`neighbours`, `clustering`, `embedding`, `marker_detection`, `reference_annotation`,
`pseudobulk_aggregation`, `de_condition` and `composition`. Version 2 added two steps, whose tools
all have status `accepted`: `integration_evaluation` (tools `scib_metrics`, `scib`, `lisi`,
`kbet`), after `integration`, and `reference_annotation` (tools `celltypist`, `singler`,
`azimuth`, `seurat_transfer`, `scanpy_ingest`), after `marker_detection`. It also added `tables`,
`zarr`, `loompy`, `openpyxl`, `rhdf5`, `HDF5Array`, `hdf5r`, `DelayedArray`, `anndataR`, `arrow`
and `jsonlite` to `ignore_packages`, and `"loop_ok": true` to the `doublets_per_sample` rule.

Steps are in pipeline order. A `match` pattern is an `fnmatch` glob against the resolved call name
(matched with `call_matches`, above), or `import:<module>` / `library:<pkg>` for import-only evidence. The three rule lists are optional
(default `[]`), are validated by `validate_catalogue`, and rule ids must be unique across them.

Rules (`evaluate_rules(scan, classification, catalogue) -> [rule result, ...]`, order rules first,
then arg, then presence). Every rule has `id`, `description` and an optional `level` (`warn` by
default). A result is `{"id", "type" (order/arg/presence), "status", "level", "description",
"detail", "evidence"}` with `status` one of `ok`, `violation`, `not_applicable`, `undetermined`.

- `order_rules`: `{"id", "before", "after", "after_match"?: "first" | "any", "description",
  "level"?}`. Each side is a catalogue step
  name, else an `fnmatch` glob against the resolved call name. The rule holds when the first call
  of `before` precedes the first call of `after` in scan order. Scan order is static line order
  within lexically sorted scripts (`ORDER_BASIS`), or, when `pipeline_order` has reordered the scan
  with `job_order` / `reorder_scan`, scripts by the job that last ran them and line order within a
  script (`ORDER_BASIS_JOBS`). With `"after_match": "any"` (default `"first"`) it also holds
  when any call of `after` follows the first call of `before`; the evidence then quotes that later
  call. The shipped `integration_before_neighbours` uses `"any"`, so a neighbour graph built before
  integration (to plot the batch effect) and rebuilt after it is `ok`. A step is located by calls matching the call patterns of its
  tools, never by an `import:`/`library:` line. Either side absent: `not_applicable`. A step known
  only from an import, both sides matching the same call, or an out-of-order result resting on a
  regex-derived (`approx`) record or on a call from a script with no job log (`unplaced`, under
  job order): `undetermined`. Evidence rows: `{"file", "line", "name",
  "role": "before" | "after"[, "approx"]}`.
- `arg_rules`: `{"id", "call": glob, "kwarg", "expect"?: filter, "when"?: {kwarg: filter},
  "when_step"?: step, "missing": "violation" | "ok", "positional_ok"?: int, "loop_ok"?: bool, "description", "level"?}`. Filters use the
  extractor filter syntax (below); a literal list value matches when any item does. For each call
  matching `call` whose `when` keywords are all passed and match: `kwarg` must be passed, and match
  `expect` if there is one (with no `expect`, any passed value is `ok`, a non-literal included); a
  keyword that is not passed, or is a literal `None`, follows `missing`. A call whose `when` keyword
  is absent or does not match is outside the rule. `undetermined` whenever the answer depends on
  something not visible: an `approx` record (arguments unknown), a `"<expr>"` value that `when` or
  `expect` must test, or a `**kwargs` call that does not name the keyword. The rule is `violation`
  if any call is, else `undetermined` if any call is, else `ok`; `not_applicable` when no call is
  inside the rule or `when_step` names a step with no tool found. Positional arguments are not
  inspected, so by default a keyword that is absent counts as not passed. `positional_ok` (a
  non-negative integer) is the number of positional arguments up to which `kwarg` cannot have been
  passed positionally, i.e. the zero-based position of that parameter in the tool's signature: when
  `kwarg` is absent and the call has more positional arguments than that, the call is
  `undetermined`. Leave it out when the parameter is keyword-only. The shipped
  `pseudobulk_on_counts_decoupler` sets 3 (`layer` is the fourth parameter of
  `decoupler.pp.pseudobulk` and the fifth of the older `decoupler.get_pseudobulk`; the lower value
  is used for both). With `"loop_ok": true` and `"missing": "violation"`, a call that does not
  pass `kwarg` and is written inside a loop (`loop_depth` > 0) is `undetermined`, not `violation`,
  because the loop may do the same job one group at a time. A record with no `loop_depth` counts
  as depth 0. The shipped `doublets_per_sample` sets it. Evidence rows (the calls with the rule's status): `{"file", "line", "name", "status",
  "note"[, "approx"]}`.
- `presence_rules`: `{"id", "any_call": [globs], "or_kwarg": name | [names], "description",
  "level"?}`. `ok` when any call matches `any_call` or passes a literal, non-null `or_kwarg`;
  `not_applicable` when the scripts show no catalogued tool at all; otherwise `undetermined` if an
  `or_kwarg` is passed as a non-literal, a call uses `**kwargs`, or an R or unparsed Python file
  holds calls (shell records do not count); otherwise `violation`.

Shipped rules (`scrna_default.json`, all `warn`):

| id | type | Rule |
|---|---|---|
| `doublets_before_normalisation` | order | step `doublets` before step `normalisation` |
| `hvg_before_scaling_pca` | order | step `hvg` before step `scaling_pca` |
| `integration_before_neighbours` | order | step `integration` before step `neighbours` |
| `neighbours_before_clustering` | order | step `neighbours` before step `clustering` |
| `seurat_v3_hvg_on_counts` | arg | `scanpy.pp.highly_variable_genes` with `flavor` `seurat_v3` / `seurat_v3_paper` passes `layer` |
| `pseudobulk_on_counts` | arg | `scanpy.get.aggregate` with `func="sum"` passes `layer` |
| `pseudobulk_on_counts_decoupler` | arg | `decoupler.*pseudobulk` passes `layer` |
| `doublets_per_sample` | arg | `scanpy*.pp.scrublet` passes `batch_key`; `loop_ok`, so a call inside a loop without it is `undetermined` |
| `hvg_batch_aware` | arg | `scanpy.pp.highly_variable_genes` passes `batch_key`, when step `integration` is found |
| `random_seed_set` | presence | a literal `random_state=` / `seed=`, or a call to `numpy.random.seed`, `random.seed`, `torch.manual_seed` or `set.seed` |

Check helpers (`scrna_eval.self_checks.methods`):

- `scan_entry(bundle, cfg, ctx) -> {"scan", "classification", "catalogue", "info"}` and
  `get_scan(bundle, cfg, ctx) -> (scan, classification, catalogue)`. The catalogue is the check
  option `catalogue` (a path relative to `ctx["root"]`), else the shipped default. Results are kept
  in `ctx["cache"]["methods_scan_v2"]` (`methods.CACHE_KEY`; the suffix marks call records that
  carry `loop_depth`). The code files (`bundle.code_scripts`; a data file under `scripts/` is not scanned) are scanned once per run, whatever the catalogue. No scripts raises `MissingInput("scripts/")` (the check is
  `skipped`); a missing or invalid catalogue raises `ValueError` (the check is `error`).

`methods_inventory` (`structure`):

- Options: `catalogue`; `required_steps` (step names; a name not in the catalogue is an `error`);
  `expect_absent_ok` (`{step: reason}`: no finding for that step, and the reason is reported as
  `steps[step].absent_ok`); `declared_packages` (default `true`).
- Findings, each `{"kind", "step", "tool"?, "level", "message", "evidence"}`:
  `discouraged_tool` (level from the catalogue entry, default `warn`), `required_step_missing`,
  `no_replicate_level_de` (`de_condition` has no tool with status `accepted` that is called, i.e.
  not `import_only`; `marker_detection` has a tool and `pseudobulk_aggregation` has none). A `neutral` tool makes a step `found` but is
  not an accepted tool. `no_replicate_level_de` is not raised when `de_condition` is a key of
  `expect_absent_ok`: a task that declares condition DE out of scope is not told that its marker
  test lacks replicates. `configs/gse243292.json` lists `ambient_rna`, `pseudobulk_aggregation`
  and `de_condition` there.
- Result: `passed=True` with no findings; `passed=False, level="warn"` when every finding has level
  `warn`; `passed=False` with no level when any finding has level `fail`.
- `metrics`: `catalogue` (`{name, version, sha256}`), `steps`
  (`{step: {"title", "found", "tools": [...], "absent_ok"?}}`; tools as in `classify` with
  `evidence` cut to 5 rows and `n_more_evidence`), `findings`, `required_steps`,
  `unclassified_packages`, `undeclared_imports`, `unparsed`, `n_scripts`, `n_calls`, and with
  `declared_packages`: `declared_tools_not_imported` and `dependencies` (`{"source"[, "note"]}`).
  `undeclared_imports` is the Python top-level imports (standard library and the run's own
  modules excluded) that are not direct dependencies (`checks._direct_deps`), so a transitive
  dependency imported directly (e.g. `numpy`) is listed; `declared_tools_not_imported` is the
  direct dependencies the catalogue knows as a tool package that no script imports. Both are
  report-only and never findings. Scan-derived strings in `metrics` and `reasoning` go through
  `ctx["redact"]`.

`pipeline_order` (`structure`):

- Options: `catalogue`; `disable` (rule ids to leave out); `levels` (`{rule_id: "warn" | "fail"}`,
  overriding the catalogue); `order_basis` (`"auto"`, the default, or `"static"`; any other value
  is an `error`). A rule id that is not in the catalogue is an `error`.
- Order basis. With `"auto"` and a non-`None` `job_order(scan, bundle.job_logs)`, the rules are
  evaluated on `reorder_scan(scan, order)`: scripts by the job ID of the last job that ran them,
  line order within a script. This is submission order, not a trace of execution. With no job
  logs, no script that can be placed, or `"static"`, files are taken in name order. Job order
  depends only on `bundle.job_logs`, so it also applies to a `v1` folder that has
  `logs/<script>_<jobid>.out` files.
- `metrics`: `catalogue` (`{name, version, sha256}`), `rules` (the `evaluate_rules` results minus the
  disabled ones, with the effective `level`, `evidence` cut to 5 rows and `n_more_evidence`),
  `n_ok`, `n_violation`, `n_not_applicable`, `n_undetermined`, `disabled`, `order_basis`
  (`"job order"` or `"static line order within lexically sorted scripts"`), `unparsed`, and, under
  job order only, `script_order` (`[{"file", "job_id", "via"}]` in job order, as returned by
  `job_order`). Redacted like the inventory.
- Result: `passed=False, level="warn"` when every violated rule has level `warn`; `passed=False`
  with no level when a violated rule has level `fail`; `passed=True` with no violation and at least
  one rule `ok`; `passed=None` (report-only) when no rule is `ok` or violated, i.e. every rule is
  `not_applicable` or `undetermined` (as on `mini_run`). No scripts: `skipped`.
- Both order bases are heuristics (see the scanner's limits); the report's `limitations` list
  says so.

## Extractors (`scrna_eval.extractors`)

Spec format: `{"file", "agg": sum|mean|count|value|rowcount, "column" | "columns" (glob or list
of globs), "exclude", "filter"}`. `exclude` (a glob or a list of globs) is used with `columns`
and drops the matching columns from the selection. Do not name a restricted table in a spec: the
table is not read, and the `ValueError` that `bundle.table()` raises becomes that key's entry in
`extract_errors` (`cannot read: restricted file, listed but never read: ...`); the report is
still written.

Filter values: a scalar means string equality, a list means membership, and a dict means one of
`eq`, `ne`, `in`, `startswith` or `regex`. When a filter has several keys, all must match (AND).

Numbers: ints stay ints; a `,` thousands separator is accepted. `value` needs exactly one row and
one column to remain.

API:

- `extract_one(bundle, spec)` raises `MissingInput` or `ExtractError`.
- `run_extractors(bundle, specs) -> (values, errors)` never raises. A `file` the bundle refuses
  to read (restricted, in a pruned directory, outside the run folder) is that key's error
  (`cannot read: ...`).
- `build_answer(bundle, specs) -> (answer, sources, errors)`.

Reusable helpers: `to_number`, `apply_filter(rows, flt)`, `select_columns(columns, spec)`.

## Report

```
{schema_version: 2, evaluation_id, run_id, submission, evaluated_at_utc,
 inputs: {layout, layout_overrides, report_md, documents, tables, large_tables, skipped_files,
          scripts, job_logs, figures, objects,
          transcript, manifest, env, guard_state, missing, manifest_missing, extracted,
          extract_sources, extract_errors, redaction, judge_truncation, file_hashes[, trace_error]},
 self_checks: {consistency: [..], structure: [..], process: [..], llm_judge: {..}},
 reference: {status: "skipped", reason},
 limitations: [..]}
```

`inputs` keys that describe the run folder:

| Key | Content | `v1` run |
|---|---|---|
| `layout` | the layout name, `"v2"` or `"v1"` | `"v1"` |
| `report_md` | file name of the write-up, or `None` if absent | `analysis.md` |
| `documents` | `{key: file name}` of the extra documents that are present | `{}` |
| `tables` | sorted paths of `bundle.tables` | paths under `outputs/` |
| `layout_overrides` | the layout keys whose value differs from the named layout, with the value in use (`run_loader.layout_overrides`), for example `{"restricted": [], "prune": []}` | `{}` |
| `large_tables` | `{path: {"bytes", "restricted"[, "uncompressed_bytes"][, "read"]}}` for the tables that are indexed and not loaded; the header is not stored. `uncompressed_bytes` is present for a `.gz` table; `"read": true` is present when a check or extractor read the table by name (filled at the end of the run) | `{}` |
| `skipped_files` | `bundle.skipped_files`: `[{"path", "bytes", "reason"}]` for the files the loader declined to read | `[]` |
| `scripts` | sorted paths of `bundle.scripts` | same |
| `job_logs` | `[{"path", "script", "job_id"}]` | `[]` unless the folder has `logs/<script>_<jobid>.out` files |
| `figures` | the number of figure files (a count, not a list) | `0` |
| `objects` | `[{"path", "bytes"}]` | `[]` |
| `transcript` | relative path of the first transcript, or `None` | same |
| `env` | `bundle.env` | the six `v1` keys |

`inputs.missing` (`report.missing_inputs`) follows the layout: the write-up name, each declared
document that is absent, the table directory when the run has no table at all, `scripts/`,
`logs/*.jsonl`, the manifest (when it does not parse, or when it is absent and the layout has
`expects_manifest`), each absent `env_expected` file, and the config's `meta` directory and
`task_rules` file when they do not exist. A `v2` run is therefore not told that it lacks
`analysis.md`, `pyproject.toml` or a manifest. The list is informational.

`limitations` is `report.LIMITATIONS`, six sentences. One says that the methods checks read the
scripts statically and that step order is the line order of the scripts, or the order of the SLURM
job logs when the run has them. One says that without a transcript the process checks rest on the
agent's own actions log and the job logs, so what the agent did outside a logged job or did not
write down is not seen, and task rules that need the transcript are reported as not assessed.

The plan's `process` dict (`{task_prompt_hash, n_tool_calls, rules, failures}`) is not a separate
shape. It maps onto `process` CheckResults: `trace_summary.metrics` holds
`{task_prompt_hash, n_tool_calls, ...}`, `task_rules.metrics.rules` holds the rules, and
`failures_documented.metrics.failures` holds the failures. The filename is
`{config_id}__{run_id}_report.json` (see CLI above).

`inputs.redaction` is always present: `Redactor.record()` of `ctx["redact"]` plus `scope` (where
it was applied; `[]` when nothing was). With the shipped configs it is
`{"status": "none applied", "enabled": false, "patterns": [], "counts": {}, "reason": ..., "scope": []}`.
When redaction is enabled, `status` is `applied`, `patterns` names the rules and `counts` totals
replacements across the timeline, task prompt, rule evidence and judge prompt.

`summarise.py [paths...] [--format markdown|csv]` tabulates reports, one row each; a non-v2 report becomes a row with `error` set.
The columns (`summarise.COLUMNS`) are `report`, `evaluation_id`, `run_id`, `submission`,
`evaluated_at_utc`, `consistency`, `structure`, `process`, `failed_checks`,
`tables_agree_failures`, `methods_findings`, `order_violations`, `jobs_failed`,
`rules_not_assessed`, `llm_judge`, `judge_mean_score`, `reference`, `manifest_missing`,
`redaction` and `error`. The count columns are:

| Column | Value |
|---|---|
| `tables_agree_failures` | `metrics.n_violated` of `consistency/tables_agree` |
| `methods_findings` | `len(metrics.findings)` of `structure/methods_inventory` |
| `order_violations` | `metrics.n_violation` of `structure/pipeline_order` |
| `jobs_failed` | `metrics.n_failed` of `process/job_log_summary`, else `metrics.n_failed_jobs` of `process/failures_documented` |
| `rules_not_assessed` | `metrics.n_not_assessed` of `process/task_rules` |

Each is empty when the check is absent, did not complete or lacks the count, so older reports
still tabulate. The helpers are `check_metrics(results, name)`, `count_or_empty(v)`,
`methods_counts(structure)` and `process_counts(process)`.

The HTML dashboard's Methods panel reads `metrics.steps`, `metrics.findings`,
`metrics.required_steps` and `metrics.catalogue` of `methods_inventory`, and `metrics.rules`,
`metrics.order_basis` and `metrics.script_order` of `pipeline_order`. Its Process tab (`#process`)
reads the `extras` keys, and, without a `job_table` in `extras`, the `jobs` and `scripts` metrics
of `job_log_summary`; its Inputs tab reads the `inputs` keys above. Those shapes are part of the
dashboard contract. An unexpected shape falls back to the generic metrics grid.

The Part 2 stub is `scrna_eval.reference.refs_loader.reference_status(cfg, root, refs_root=None,
disabled=False)`. It returns one of these reasons:

- `no reference block in config`
- `no reference directory <dir>/`
- `no paper.md in reference directory <dir>/`
- `Part 2 not implemented`
- `disabled by --no-reference`

## Tests and fixtures

- `tests/fixtures/mini_run_v2/`: a synthetic run in the `v2` layout, with no transcript.
  - `report.html`, `decision_log.md` and `actions_reasons_log.txt`. The write-up carries the
    source markers `tables/06_nuclei_flow_per_sample.csv` and `figures/01_load/qc_violins.png`.
  - 3 samples. `tables/06_nuclei_flow_per_sample.csv` totals: 2,500 loaded, 200 doublets, 2,250
    after QC, 2,225 after artefact-cluster removal, 2,200 final. Final nuclei by cell type in
    `tables/06_nuclei_per_sample_by_cell_type.csv`: Exc 1,280, Inh 550, Ast 370.
  - Other tables: `06_cluster_to_label_map_final.csv`,
    `06_proportion_per_sample_by_cell_type.csv`, `06_removed_at_annotation.csv`,
    `sample_sheet.csv`, and `s3_label_map.csv`, `s3_markers_by_subtype.csv` and
    `s3_cluster_qc.csv` for the structure checks. The fixture has no large or restricted table and
    no `objects/`; tests that need one work on a temporary copy.
  - `scripts/01_load.py`, `scripts/02_annotate.py` and the wrapper `scripts/run_pass2.sh`.
  - `logs/01_load_1001.out` (a Python traceback: outcome `failed`), `logs/01_load_1002.out`
    (`ok`) and `logs/run_pass2_1003.out` (`ok`).
  - The actions log has `STEP 0` to `STEP 3`: `STEP 1` is tagged `[FAILURE]` and `[RERUN]` and
    names jobs 1001 and 1002; `STEP 3` is tagged `[DEVIATION]` and names job 1003.
  - `env/python_requirements.lock.txt` and `env/R_packages.lock.tsv`.

  Its run ID is `mini_run_v2-<8 hex>`. Extend the fixture, but don't restructure it:
  `tests/test_foundation.py` and the other test modules assert its numbers.
- `tests/fixtures/mini_config_v2.json` (id `mini_v2`, `"layout": "v2"`): the config for
  `mini_run_v2`. It has an `extract` block, the five consistency checks (`claims_match_tables`,
  `claimed_artifacts_exist`, `code_matches_params`, `env_pinned`, `tables_agree`), four structure
  checks (`marker_plausibility`, `table_thresholds`, `methods_inventory`, `pipeline_order`), four
  process checks (`job_log_summary`, `failures_documented`, `scripts_executed`,
  `deviations_reported`) and a judge block with 6 rubric modules. It names no `task_rules` file,
  no `meta` directory and no `reference` block.
- `tests/fixtures/mini_run/`: a synthetic run in the older `v1` layout, with a transcript.
  - 4 donors, 1,500 nuclei (Astrocyte 360, Microglia 100, Neuron 1040).
  - `de_summary.csv`: 3 tested rows plus 1 skipped row.
  - `top_markers.txt`
  - `scripts/01_analysis.{py,sh}` (`DOUBLET_SCORE_MAX = 0.25`, `MIN_NUCLEI = 10`)
  - env files (no frozen requirements)
  - a 21-line transcript, session `00000000-0000-4000-8000-000000000001`. It holds a pre-clear
    prompt, `/clear`, the task prompt, Read/Write/Bash calls, `sbatch` job 1234567 failing
    (`is_error: true`) and job 1234568.
  - `analysis.md` claims all of the above and names remote-only paths (`annotated.h5ad`,
    `de/...`, `umap.png`).

  Extend the fixture, but don't restructure it. `tests/test_foundation.py` asserts its current
  numbers.
- `tests/fixtures/mini_config.json`: the config for `mini_run` (`schema_version` 2; it has no
  `layout` key, so the folder decides and the layout is `v1`).
  - `meta`: `tests/fixtures/meta/mini/` (absent; add `donors.csv` there if a test needs it).
  - `task_rules`: `tests/fixtures/rules/mini.json`.
  - `reference.dir`: `refs/mini` (absent).
- When registering test-only checks, use unique names (for example `_wpN_test_*`), because the
  registry is global. Don't write tests that assert a real check is "not implemented".
- Call `build_report(cfg, load_run(MINI), ROOT, options)` to test one end to end. For the `v2`
  fixture pass the layout as `report.run` does:
  `load_run(MINI_V2, cfg.get("report_md"), layout=cfg.get("layout"))`.
- Tests that read an example run are skipped unless `SCRNA_EVAL_SMOKE=1` is set and the folder
  exists. `example_data/` is not tracked in git. There are two smoke targets:

  | Run folder | Layout | Config | Rules file | Test modules that read it |
  |---|---|---|---|---|
  | `example_data/GSE243292` | `v2`, no transcript | `configs/gse243292.json` | `rules/gse243292.json` | `test_integration.py` (`TestSmokeExampleRunV2`), `test_foundation.py`, `test_self_checks.py`, `test_jobs.py` |
  | `example_data/run1` | `v1`, with a transcript | `configs/legacy/gse243292.json` | `rules/legacy/gse243292.json` | `test_integration.py` (`TestSmokeExampleRun`), `test_self_checks.py`, `test_trace.py`, `test_methods_scan.py`, `test_methods_checks.py` |

  `TestMiniRunV2EndToEnd` in `tests/test_integration.py` runs `mini_run_v2` end to end and needs
  no example data. Commands:

  ```bash
  python -m unittest discover tests                       # fast; fixtures only
  SCRNA_EVAL_SMOKE=1 python -m unittest discover tests    # also both example runs
  python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292
  python evaluate.py --config configs/legacy/gse243292.json --submission example_data/run1
  ```
- Never let a test reach the real `claude` CLI: patch `judge_common.RUNNER` (the judge test
  modules replace it with a refusing stub at import) and never pass `--judge` to a subprocess.
