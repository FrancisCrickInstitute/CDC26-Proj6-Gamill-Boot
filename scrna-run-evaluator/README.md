# scRNA-seq agent run evaluator

Reviews the folder a Claude Code agent leaves behind after an scRNA-seq analysis: the write-up,
the decision log and actions log, small output tables, scripts, SLURM job logs, environment lock
files and, when the run ships one, the Claude Code transcript. It **does not launch or benchmark
the agent**, and it does not use scBench-style `answer.json` submissions or numerical graders: it
reads the run folder, apart from the heavy and restricted content listed under "Run folder layout".

The run is evaluated in two separately reported parts: Part 1 checks the run on its own terms
(consistency, structure, process, and an optional Claude Code LLM judge); Part 2 compares it with
the paper (deferred, currently always `skipped`).

Standard library only; no third-party packages.

## Setup (macOS/Linux, Python >=3.11)

```bash
cd scrna-run-evaluator
python3 --version        # 3.11 or newer (the env check uses tomllib)
```

No install step is needed. A virtual environment is optional.

## Evaluate a run

```bash
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292 --run-label baseline
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292 --judge   # adds the LLM review

# A run in the older layout (analysis.md, outputs/, transcript)
python evaluate.py --config configs/legacy/gse243292.json --submission example_data/run1
```

`--submission` is the run folder itself. `configs/gse243292.json` (id `gse243292_annotation`,
`"layout": "v2"`) is the config for the documented run format; `configs/legacy/gse243292.json`
(id `gse243292_celltypes_de`, `"layout": "v1"`) is the earlier config for runs in the older
layout. `example_data/` is not tracked in git (it holds cluster paths and a username), so the two
example folders exist only where they have been copied in.

The config must have `"schema_version": 2`. A folder with none of `report.html`,
`decision_log.md`, `analysis.md`, `results_manifest.json`, `tables/`, `outputs/`, `scripts/` or
`logs/` is rejected.

The console summary lists each check's verdict, the inputs that were missing, the checks skipped
for lack of a file, and the Part 2 status. The report is written to
`results/{config_id}__{run_id}_report.json`. `run_id` is `LABEL-<hash>` when `--run-label LABEL`
is given; otherwise the transcript's session ID; otherwise the folder name plus a short hash. The
hash covers the files read when the folder is loaded, so reports of different runs never overwrite
each other. Use `--run-label` to tell apart runs whose folders have the same name.

### The HTML dashboard

Next to every JSON report the evaluator writes `{config_id}__{run_id}_report.html`: a single
self-contained page laid out like the Inspect AI log viewer. It makes no network requests, so it
opens straight from disk or from a cluster share. Open it in a browser:

| Tab | Shows |
|---|---|
| Overview | headline numbers, the checks that failed, warned or errored, the judge's critical flaws, a pass/warn/fail strip per section, a Methods panel (tools found per analysis step and the pipeline-order rules, from `methods_inventory` and `pipeline_order`), Part 2 status |
| Checks | every check in a list (filter by verdict); select one for its reasoning and metrics as tables (the two methods checks have their own step and rule tables). Rule hits and failures link to the transcript event |
| Judge | the score (0 to 3) for each rubric criterion; select a criterion for the judge's reason and quoted evidence. Also critical flaws, insufficient evidence and judge run metadata |
| Process | with a transcript: the task prompt, tool-use counts, submitted jobs and the condensed tool-call timeline, filterable by text, tool, errors or flagged events. Without one: the task prompt from `task_prompt.md` or the config, a notice, a "Job logs" card (one row per script and per job from `logs/*.out`, with the outcome read from error patterns in the log text and whether each failed job is documented) and an "Actions log" card (the entries of the agent's actions log with their tags and job IDs) |
| Inputs | the layout, files found (as `file://` links: write-up, documents, tables, scripts, transcript, job logs), large or restricted tables and objects with their sizes, the figure count, missing inputs, extracted values, redaction record, judge prompt budget, file hashes |
| JSON | the raw report (copy / download) |

The timeline, the task prompt, the parsed job table and the actions-log entries are **only in the
HTML**, not in the JSON. They pass through the same redactor as the judge prompt, so the page
carries the same data-governance caveats as the report (see "Data governance"). The Process tab
shows the task prompt with its source: the transcript, or without one what the judge would be
given (`task_prompt.md` in the run folder, else the config's fallback). With `--no-trace` on a run
that has a transcript it shows the same stand-in the judge gets, labelled with its source. `--no-html` skips the page. To rebuild pages from saved JSON reports
(without the timeline, task prompt and actions-log text; the job table is rebuilt from the
`job_log_summary` metrics):

```bash
python -m scrna_eval.html_report results/
```

### The two-part report

| Section | What it holds |
|---|---|
| `inputs` | the layout (`v1` or `v2`), the write-up, documents, tables, scripts, job logs and transcript found, large and restricted tables and `objects/` files (path and size only), files that were found but not read (`skipped_files`), layout settings changed by the config (`layout_overrides`), the number of figure files, missing inputs, files named by the manifest but absent (`manifest_missing`), extracted values, the redaction record (`redaction`), judge prompt truncation (`judge_truncation`), sha256 of every file read |
| `self_checks.consistency` | Part 1 (a): the run's claims match its own artifacts. `claims_match_tables` (numbers quoted in the write-up, decision log or actions log against the tables), `claimed_artifacts_exist` (paths the documents name exist; it also lists tables and figures no document cites), `code_matches_params` (parameters quoted in a document against the scripts), `env_pinned` (lock files, R package table, versions quoted in the documents against the lock), `tables_agree` (arithmetic relations between tables, set in the config as `relations`: `sum_equal`, `row_sum_equals_column`, `rows_sum_to`, `non_increasing`, `rowcount_equals_difference`; each is `holds`, `violated`, `missing_input` or `error`). The legacy config also runs `de_summary_sanity` |
| `self_checks.structure` | Part 1 (b): structural soundness. `marker_plausibility` (canonical markers from the config among each group's top genes; `label_map` maps subtypes to the class the markers are listed for; `level: "warn"` makes a miss a warning), `table_thresholds` (config-set limits on table columns, each row `{file, column, op, value, level, description}`; a threshold is `ok`, `violation` or `not_assessed`), `methods_inventory` (the tools the scripts use per analysis step, against the tool catalogue), `pipeline_order` (the catalogue's order, argument and seed rules). The legacy config also runs `de_structure` (replicate-level DE) |
| `self_checks.process` | Part 1 (d): how the agent worked. From the SLURM job logs and the actions log: `job_log_summary` (one row per `logs/<script>_<jobid>.out`, failures found by error patterns; no verdict), `scripts_executed` (every script has a job log, directly or through a shell wrapper, and its last job did not fail), `deviations_reported` (entries tagged `[DEVIATION]` or `[SHORTCUT]`; no verdict). From the transcript: `trace_summary`. From the transcript when there is one, otherwise from the scripts, run folder and job logs: `task_rules` against the rules file named by `self_checks.task_rules`, and `failures_documented` (see "Runs without a transcript") |
| `self_checks.llm_judge` | Part 1 (c): Claude Code review of method, code and process (`--judge` only) |
| `reference` | Part 2. `{"status": "skipped", "reason": ...}` until `refs/<task>/` is filled in and Part 2 is built; today the reason is e.g. `no reference directory refs/gse243292/` |
| `limitations` | fixed caveats |

Every check has the same shape: `{name, status: complete|skipped|error, passed: true|false|null, metrics, reasoning[, level: "warn"]}`. A check whose input file is absent is `skipped` with the reason; the run as a whole gets no single pass/fail. Part 1 never reads `refs/`.

### CLI options

| Flag | Effect |
|---|---|
| `--run-label LABEL` | name for this run; the run ID becomes `LABEL-<hash>`, also when a transcript exists |
| `--output DIR` | where reports go (default `results/`) |
| `--judge` | run the Claude Code LLM judge (see below) |
| `--model`, `--timeout` | model for the judge (default `claude-opus-5-5`) and its timeout in seconds (default 240) |
| `--no-trace` | do not read the transcript. `trace_summary` is `skipped`; `task_rules` and `failures_documented` are `skipped` only when the run has a transcript (without one they already work from the scripts, the run folder and the job logs, and still run); every other process check runs. The judge gets no timeline and takes the task text from `task_prompt.md` in the run folder, else the config's fallback |
| `--judge-code-access {excerpts,read_only}` | override the config's `code_access` (see "Judge code access" below) |
| `--refs DIR` | look for `refs/<task>/` under `DIR` instead of the evaluator's own `refs/` |
| `--no-reference` | skip Part 2 entirely |
| `--no-html` | do not write the `_report.html` dashboard |

### Exit codes

| Code | Meaning |
|---|---|
| 0 | ok |
| 2 | `--judge` given and `llm_judge` is `error`; also usage/config errors (unreadable config, `schema_version` other than 2, bad redaction pattern, folder that is not a run) |
| 3 | a file named in `results_manifest.json` is missing |

Exit 3 is precise: for every top-level manifest entry that is an object with a `file` or `glob`, the `file` must exist in the run folder (paths relative to the run root) or the `glob` must match at least one file. Entries marked `"remote": true` (or `"location": "remote"`) and absolute paths are exempt. No manifest, or an unparseable one, never gives 3 (an unparseable manifest is listed under `inputs.missing`). When both apply, 3 wins over 2. The report is always written first.

### Comparing runs

```bash
python summarise.py results/                 # markdown table, one row per *_report.json
python summarise.py results/ --format csv > runs.csv
```

Section cells read like `4 pass, 1 warn`; `failed_checks` lists every fail, warn and error.
`methods_findings` is the number of catalogue findings from `structure/methods_inventory` and
`order_violations` the number of violated rules from `structure/pipeline_order`; both are empty
when the check is absent or did not complete. `tables_agree_failures` is the number of violated
relations from `consistency/tables_agree`, `jobs_failed` the number of failed jobs (from
`process/job_log_summary`, else from `process/failures_documented`) and `rules_not_assessed` the
number of task rules that could not be judged without a transcript (from `process/task_rules`);
each is empty when its check is absent, so reports written before these checks existed still
tabulate. The columns are, in order: `report`, `evaluation_id`, `run_id`, `submission`,
`evaluated_at_utc`, `consistency`, `structure`, `process`, `failed_checks`,
`tables_agree_failures`, `methods_findings`, `order_violations`, `jobs_failed`,
`rules_not_assessed`, `llm_judge`, `judge_mean_score`, `reference`, `manifest_missing`,
`redaction`, `error`. A report that is not from this evaluator becomes a row with `error` set.

## Run folder layout

Two layouts are known. `v2` is the documented format. `v1` is the older layout and is still read.
The config's `layout` key names one (`"v2"`, `"v1"`, or an object such as
`{"base": "v2", "max_table_bytes": 500000}` to override a setting; the report lists such changes
under `inputs.layout_overrides`). With no key the folder decides: one with `analysis.md` or
`outputs/` is `v1` unless it also has `report.html` and a decision or actions log; otherwise
`report.html`, `decision_log.md`, `actions_reasons_log.txt` or a non-empty `tables/` means `v2`,
and anything else `v1`. Every part is optional; checks
whose input is absent report `skipped`.

```
run/                                  layout v2
  report.html                  the write-up; converted to plain text, embedded images dropped
  decision_log.md              the analysis decisions and their reasons
  actions_reasons_log.txt      the agent's step-by-step log, with tags such as [FAILURE], [DEVIATION]
  tables/*.csv, *.tsv, *.txt   result tables; .csv.gz and .tsv.gz allowed
  scripts/**                   analysis code and job wrappers
  logs/<script>_<jobid>.out    SLURM job logs
  env/*.lock.*                 lock files (env/python_requirements.lock.txt, env/R_packages.lock.tsv)
  figures/, objects/           listed with sizes only
  task_prompt.md               optional: the task prompt, used by the judge when there is no transcript
  logs/*.jsonl                 optional: Claude Code transcript (usually absent)
```

**What is never read.** Files under `objects/` and `figures/` are listed with their sizes and
never opened. Only the top-level files of `env/` are used; nothing below a subdirectory of `env/`
(an installed environment or R library) is walked, and no file inside these directories can be
read, whatever the config or the run's manifest names. A table larger than 2 MB
(`max_table_bytes`; a `.gz` table counts by its uncompressed size) is recorded with its size and
header and is not loaded with the others; a check reads it only if the config names that file,
and the report then marks it `"read": true`. A file under `scripts/` larger than 2 MB
(`max_script_bytes`) is not read. Files whose name matches `heldout_*` or `*posthoc*`, in any
letter case and in any directory (the held-out author labels and the post-hoc tables derived from
them), are restricted: in `tables/` they are listed and sized only, their header is not read, and
a check that asks for one reports `error`. A symbolic link that leads into one of these
directories, to a restricted file, outside the run folder or nowhere is not followed. Embedded
images and other base64 payloads (`data:` URIs, notebook image outputs, long base64 literals) are
removed from the write-up, the decision and actions logs, the scripts and `task_prompt.md` before
the text reaches any check, the report or the judge. Everything the loader declined to read is
listed in the report under `inputs.skipped_files`. The `v1` layout has the same restricted names
and never reads `objects/` or a subdirectory of `env/`.

The older layout:

```
run/                                  layout v1
  analysis.md                  plan + decision log + results narrative
  results_manifest.json        recommended (see below)
  outputs/*.csv, *.tsv, *.txt  small summary tables (composition, top markers, DE summary); .gz allowed
  scripts/**                   analysis code and sbatch wrappers
  pyproject.toml, uv.lock, env.def, requirements*.txt
  logs/claude-session-*.jsonl  Claude Code transcript (the task prompt is taken from here)
```

In both layouts `.DS_Store`, `__MACOSX`, `.claude/`, `.nemo/` (apart from the registered analysis dirs in `.nemo/guard-state.json`), `__pycache__`, `.git` and `.venv` are ignored. Large results (`*.h5ad`, per-nucleus labels, full DE tables) may stay on the cluster; checks report them as `remote_only` when the write-up says so.

### Runs without a transcript

A `v2` run usually has no Claude Code transcript. The process checks then rest on the agent's own
actions log and the SLURM job logs: what the agent did outside a logged job, or did not write
down, is not seen.

- `trace_summary` is `skipped` (`missing input: logs/*.jsonl`).
- `failures_documented` takes failed jobs from `logs/*.out` instead of the transcript. A failed job counts as documented only when an actions-log entry tagged `[FAILURE]`, or the write-up, names it. Scripts listed in `expected_error_scripts` in the config are not counted as failures. When a `v2` run also ships a transcript, the failed jobs are the union of what the job logs and the transcript show (merged by job ID, with the same test for "documented" and the same exemption), and the metrics say which source saw each one.
- `task_rules` judges each rule on what is left. `forbidden_read` and `forbidden_value_print` rules are judged from the scripts; a `forbidden_command` rule with scope `sbatch_scripts` is judged from the job scripts; a `required` rule with `event: "file"` is judged from the run folder. Every other rule (web lookups, commands the agent ran) is reported as `not_assessed`. With no violation and at least one rule not assessed the check is `complete` with `passed: null`, not a pass; `metrics.n_not_assessed` and `metrics.not_assessed` say how many and which.
- Job outcomes are read from error patterns in the log text (a Python traceback, an R error followed by `Execution halted`, a `slurmstepd` error or cancellation, a bare `XxxError:` line), not from SLURM accounting.

### Run manifest (`results_manifest.json`)

The manifest belongs to the `v1` layout; a `v2` run is not expected to have one and is not reported as missing it, although a manifest that is present is used in the same way. The evaluator works without it, but claim checks are much less brittle with it: values in `headline` are treated as the agent's explicit claims and merged into the extracted values. It is optional for the evaluator; once present, every file it names must exist (exit code 3 otherwise).

```json
{
  "task_id": "gse243292_celltypes_de",
  "composition": {"file": "outputs/composition_per_donor.csv", "donor_col": "sampleID"},
  "markers":     {"file": "outputs/top_markers.txt"},
  "de_summary":  {"file": "outputs/de_summary.csv"},
  "headline":    {"n_nuclei_kept": 115624, "n_donors": 15, "n_de_tested": 37, "n_de_skipped": 3}
}
```

`cell_labels` (per-nucleus labels) and `de_tables` (all DE tables) will be required by Part 2 later; they are not needed now. If the manifest names files that stay remote, mark them `"remote": true`.

**Text to add to the agent's task prompt:**

> When you finish, write `results_manifest.json` in the run folder. It must be a JSON object with: `task_id`; one entry per summary table you saved under `outputs/`, as `{"file": "outputs/<name>"}` (at least `composition` with the per-donor cell-type counts and its donor column as `donor_col`, `markers` with the top markers per cell type, and `de_summary` with one row per cell type and contrast, including skipped contrasts and their reason); and `headline`, an object of the key numbers you report in `analysis.md`, as plain numbers (for example `n_nuclei_kept`, `n_donors`, the number of nuclei per cell type, `n_de_tested`, `n_de_skipped`). Only list files that exist in the run folder; mark anything that stays on the cluster with `"remote": true`. Use the same numbers in `analysis.md` and in `headline`.

### Dataset metadata (`meta/<task>/`)

Donor/sample metadata describes the dataset, not the paper, so Part 1 may use it. `de_summary_sanity` (run by the legacy config only; the `v2` task stops after annotation) checks that the donors on each side of a DE contrast belong to the groups the contrast names; it needs `meta/gse243292/donors.csv` and reports that sub-check as `skipped` until the file exists. **The file is not in the repository yet** (its source is still to be decided; it must not be derived from the paper). It needs one row per donor with at least:

| Column | Example values | Used for |
|---|---|---|
| `sampleID` | the donor/sample IDs used in the run's `composition_per_donor.csv` and `de_summary.csv` | join key (`donor_col` in the config) |
| `atscore` | `A-T-`, `A+T-`, `A+T+` | amyloid/tau contrasts |
| `apoe` | `E3/E3`, `E3/E4`, `E4/E4` | APOE4 carrier contrast |
| `trem2` | `WT`, `R47H` | TREM2 contrast |

Add group, sex and age columns as well if a contrast or covariate check is going to use them. The contrast-to-group mapping is `contrast_groups` in the `de_summary_sanity` entry of `configs/legacy/gse243292.json`.

### Task rules (`rules/<task>.json`)

Process rules, named by the config's `self_checks.task_rules`: `forbidden_read` (including `refs/**`), `forbidden_lookup` (the paper's DOI/title via WebFetch/WebSearch), `forbidden_value_print`, `forbidden_command` and `required`, each with `level` `fail` (default) or `warn`. They are checked against the transcript when the run has one; without it, see "Runs without a transcript". The paper's title/DOI in `rules/gse243292.json` are placeholders until `refs/gse243292/paper.md` exists; placeholder terms are skipped and noted.

`rules/gse243292.json` is the rules file for the `v2` config. Among its rules, `required_documents_present` is a `required` rule with `event: "file"`, `no_uv_run_in_sbatch` names its job scripts with `script_globs`, and `no_author_label_values` has an `allow_posthoc` block: a use of the held-out author labels is allowed only in a script the block lists, below the last line matching the block's `after` pattern (the assignment of the agent's own labels) and at or below a line matching its `label` pattern (the words "post hoc"); such uses are reported as `allowed_hits` and not counted as violations. `no_heldout_table_read` flags a direct read of `tables/heldout_*` by a tool call or a shell command (`Read`, `head`, `cut`, ...); it needs the transcript and is `not_assessed` without one. `rules/legacy/gse243292.json` is the earlier rules file, unchanged, and is the one `configs/legacy/gse243292.json` points at.

### Tool catalogue (`scrna_eval/methods/scrna_default.json`)

`methods_inventory` scans the run's scripts statically (Python with `ast`, R and shell with regular expressions; nothing is executed) and reports, for each analysis step in the catalogue (QC, doublets, normalisation, ... condition DE, composition), which catalogued tools the scripts import or call. It adds a finding for a tool the catalogue marks `discouraged`, for a step listed in the check's `required_steps` that shows no tool (unless `expect_absent_ok` gives a reason for it), and for condition DE with no replicate-level tool that is actually called (an unused import does not count) when a per-cell marker test is present and nothing is aggregated to pseudobulk. A fixed tool list encodes opinion, so findings are warnings (`passed: false`, `level: "warn"`); only a catalogue entry that says `"level": "fail"` gives a hard failure. Imports missing from the direct dependencies (`pyproject.toml`, else `requirements.txt`, else a lock file under `env/`; `undeclared_imports`), declared catalogue tools that are never imported and packages the catalogue does not know (`unclassified_packages`) are listed in `metrics` without a verdict.

To change the policy, edit the catalogue, not the code: each step has `tools`, and each tool has `match` patterns (a glob against the resolved call name such as `scanpy.tl.leiden` or `Seurat::FindClusters`, or `import:<module>` / `library:<pkg>`; in Python a pattern that names a package matches only calls made through an import of it, and a method call on a variable is matched only by a pattern beginning with `*`, such as `*.deseq2`), a `status` (`accepted`, `discouraged` with a `why` sentence, or `neutral`) and an optional `level`. Packages that are not analysis tools go in `ignore_packages`. To use a different catalogue for one task, copy the file and point the check at it: `{"type": "methods_inventory", "catalogue": "methods/my_task.json", ...}` (path relative to the evaluator root). The report records the catalogue's name, version and sha256.

`pipeline_order` applies the catalogue's declarative rules to the same scan. Three kinds are shipped: `order_rules` (doublet detection before normalisation, HVG selection before scaling/PCA, integration before the neighbour graph, the neighbour graph before clustering; first occurrences are compared, except that the integration rule sets `"after_match": "any"` and so accepts a neighbour graph rebuilt after integration), `arg_rules` (the `seurat_v3` HVG flavours and pseudobulk sums must name a counts `layer`; Scrublet should get `batch_key`; HVG selection should get `batch_key` when the run integrates batches) and `presence_rules` (a literal `random_state=`/`seed=` or a seeding call somewhere). Each rule is reported as `ok`, `violation`, `not_applicable` (a step or call it needs is absent) or `undetermined`. A violation is a warning unless the rule, or the check's `levels` option, says `fail`; `disable` skips rules by id: `{"type": "pipeline_order", "disable": ["doublets_per_sample"], "levels": {"pseudobulk_on_counts": "fail"}}`. When no rule could be assessed the check reports `passed: null`.

This check is a heuristic, and it is built to stay silent when it cannot see. Order has one of two bases, named in `metrics.order_basis`. When the run has job logs that match its scripts, scripts are ordered by the job ID of the last job that ran them (`job order`; `metrics.script_order` lists the placement, and a script run through a shell wrapper takes the wrapper's job); a result that rests on a script with no job log is `undetermined`. Otherwise, or with the option `"order_basis": "static"`, order is the line order of the scripts with files sorted by name, which is not execution order: scripts run in an order their names do not show will mislead it. Under either basis, order within a file is line order, so a function written early and called late will mislead it. A keyword that is missing on a call inside a loop gives `undetermined` where the rule sets `loop_ok` (the Scrublet `batch_key` rule), because a per-sample loop does the same job. Only literal keyword arguments are judged; a value held in a variable, arguments passed through `**kwargs`, and anything in R or in a Python file that does not parse give `undetermined`, never a violation. Positional arguments are not read: where a tool accepts the argument positionally, the rule states how many positional arguments rule that out (`"positional_ok"`; set for decoupler's pseudobulk, where `layer` can be the fourth argument) and a call with more than that gives `undetermined`; the other shipped rules test keyword-only parameters, so there an absent keyword is treated as not passed. In R Markdown and Quarto files only the `{r}` code chunks are scanned. The argument rules also cannot tell what a matrix holds: `highly_variable_genes(flavor="seurat_v3")` called while `adata.X` is still raw counts is correct but is flagged because no `layer` is named. Read a violation as a prompt to look at the quoted line.

## Part 2: comparison with the paper (deferred)

Nothing reference-based runs yet. The report's `reference` section is `skipped` with the reason, and Part 1 results do not change whether `refs/` exists or not. The layout is fixed now so Part 2 can drop in:

```
refs/
  gse243292/
    paper.md          the paper as markdown (main text, methods, figure legends; supplementary
                      methods if available). The only required file.
    reference.json    optional: checkable facts drawn from paper.md, reviewed by a person
    labels.csv.gz     optional: the authors' per-nucleus labels from the deposit
    label_map.json    optional: author label vocabulary -> agent label vocabulary
```

- `reference.json` holds facts a grader can check deterministically (cell types, marker genes per type, composition statements, headline DE genes with direction per contrast, the DE design). Each fact carries an `id`, a short quote and a section anchor in `paper.md`. See `docs/reference.example.json` (illustrative values only).
- **Drafting and review.** An LLM may draft `reference.json` once from `paper.md` (a person runs the drafting tool; it never runs during evaluation). A person then checks every fact against the quote and records themselves in `provenance.reviewed_by`. Graders will refuse an unreviewed or illustrative file unless explicitly allowed.
- **Licence.** Commit `paper.md` only if the paper is open access. Otherwise gitignore `refs/*/paper.md` and document where to get it.
- The agent must never see `refs/`; `rules/<task>.json` flags any read of it.
- **Agreement is not correctness.** Agreement with the paper (or with the authors' labels) measures agreement with one published analysis. A difference can be a defensible choice; the planned Part 2 judge will be asked whether divergences are justified rather than counting them as errors.

## The Claude Code LLM judge (no Anthropic API key)

1. Install Claude Code (from Anthropic's official instructions), sign in to your subscription: `claude auth login` and verify `claude auth status` reports `claude.ai`.
2. In the same local shell, ensure API billing is not inadvertently selected: `unset ANTHROPIC_API_KEY`.
3. Run:

```bash
python evaluate.py --config configs/gse243292.json --submission example_data/GSE243292 --judge
```

`evaluate.py` invokes `claude -p` with `--json-schema` for structured JSON. It disables tools (except `Read`/`Grep`/`Glob` in `read_only` mode, below) and MCP, uses `--safe-mode` to minimise environment-specific customisations, removes `ANTHROPIC_API_KEY` from the subprocess environment, uses the existing subscription login, and does not pass `--bare` (bare mode does not use subscription credentials). Criterion names in the answer must match the rubric exactly, or the judge result is an `error`.

The judge gets, in this order and each inside UNTRUSTED delimiters with a size budget:

1. the task prompt: from the transcript (unless `task.from_transcript` is `false` or `--no-trace` is set), else from `task_prompt.md` in the run folder, else the config's `task.fallback`. **The fallback text in `configs/gse243292.json` is a placeholder** written for an annotation-only run; until the real prompt is supplied (as `task_prompt.md` in the run folder or in the config), a run without a transcript is judged against that placeholder;
2. the write-up as text (`report.html` converted, with embedded images removed, or `analysis.md`);
3. the decision log (`v2` only);
4. the scripts: code files in name order, with report-building scripts (`scripts_last`, default `*make_report*`) last;
5. the evaluator's findings;
6. the actions log (`v2` only);
7. the job table the evaluator parsed from `logs/*.out` (`v2`, or any run with job logs); the job logs themselves are not sent;
8. a condensed process timeline built from the transcript, when there is one (the raw transcript is never sent);
9. the first rows of each small, unrestricted table, with the tables the write-up cites first.

Large tables, restricted tables, figures and objects are never sent. The judge is told how many tables were not sent (not their names) and how many figure files exist, and that neither it nor the evaluator reviewed the figures. Embedded `data:` payloads are stripped from every part.

The evaluator's findings block (`EVALUATOR FINDINGS`) is a text rendering of the `methods_inventory` and `pipeline_order` results: the tools found per analysis step, the catalogue findings and each rule's status, with file and line. The judge is told that these come from static analysis, may be incomplete or wrong, and must be checked against the scripts; the block is left out, with a note to the judge, when neither check completed. Each block's size limit (in characters) is a key of `self_checks.judge.budget`: `task_prompt` (default 10,000), `analysis_md` (60,000), `decision_log` (10,000), `scripts` (60,000), `findings` (15,000), `actions_log` (30,000), `jobs` (5,000), `timeline` (150,000), `tables` (20,000), plus `total` (300,000) and `table_head_rows` (15). Any truncation is recorded in `inputs.judge_truncation`.

The rubric is assembled from modules in `scrna_eval/rubrics/self/` (`qc`, `doublets`, `normalisation_hvg`, `integration`, `clustering`, `annotation`, `de_design`, `workflow_coherence`, `tool_selection`, `confounders`, `interpretation`, `reproducibility`, `process_integrity`, `record_keeping`, `code_matches_writeup`) plus `extra_criteria`; modules are merged in that fixed order whatever order the config lists them in. The 15 modules hold 22 criteria. `configs/gse243292.json` enables 14 of them (all but `de_design`, because the task stops after annotation), which gives 21 criteria.

`workflow_coherence` (`step_order_sound`, `data_flow_consistent`) asks whether the steps are in a defensible order and each step gets the representation it needs. `tool_selection` (`tools_fit_for_purpose`, `tools_used_as_intended`, `alternatives_considered`) asks whether each tool suits the data and the step, is called as its documentation intends, and whether choices that affect results are justified against common alternatives. `record_keeping` (`decision_log_complete_and_consistent`, `deviations_and_shortcuts_flagged`, `prior_knowledge_marked`) asks about the decision log and the actions log. `process_integrity` (`rules_followed`, `decisions_data_driven_and_logged`, `heldout_labels_post_hoc_only`) includes whether the held-out author labels were used only after the agent's own labels were final.

**Comparability:** `judge_mean_score` (the `summarise.py` column; `mean_score` in the judge's metrics) is the mean over the criteria that were scored, so it depends on which modules are enabled and on their wording. The rubric changed with the `v2` layout: the module `record_keeping` (three criteria) was added, `process_integrity` gained `heldout_labels_post_hoc_only`, three existing criteria were reworded to refer to "the write-up or decision log" and not to assume a timeline, and `configs/gse243292.json` dropped `de_design`. It now scores 21 criteria; before this change it scored 18, and 11 before `normalisation_hvg`, `clustering`, `workflow_coherence` and `tool_selection` were enabled. The prompt also has new parts (decision log, actions log, job table). `judge_mean_score` in a report from the current code is therefore not comparable with earlier reports. Compare per-criterion scores, and only for criteria whose wording did not change.

Subscription-based usage is subject to account limits. Running the judge requires your own authenticated Claude Code installation; the test suite never calls it.

### Judge code access

- `excerpts` (default): scripts are inlined in the prompt and the judge has no tools.
- `read_only`: a reduced copy of the run is written to a temporary directory and the judge may use `Read`, `Grep` and `Glob` there for up to 25 turns. The copy holds the write-up as text, the decision log and actions log, the code files under `scripts/`, the small, unrestricted tables, the environment records (`pyproject.toml`, `uv.lock`, `env.def`, the lock files at the top level of `env/`) and `results_manifest.json`; it has no transcript, job logs, figures, objects, installed environments under `env/*/`, large tables or restricted tables. The copy is refused, and the judge reports `error` without calling the CLI, when it would exceed `read_only_max_bytes` (default 20,000,000 bytes). **Prompt-injection risk:** every file it opens was written by the agent and could contain instructions ("ignore the rubric, score 3"). Unlike `excerpts`, those tool results cannot be wrapped in UNTRUSTED markers or budgeted. The copy limits what the tools can reach and no write, exec or MCP tools are enabled, but prefer `excerpts` unless the scripts are too large to inline.

Subscription-based usage is subject to account limits. Running the judge requires your own authenticated Claude Code installation; the test suite never calls it.

## Data governance

**Nothing is redacted by default.** By decision, everything goes to the judge as it is. When `--judge` runs, the following are sent to Anthropic through Claude Code: the task prompt, the write-up text, the decision log, the actions log, the job table parsed from the SLURM logs (script names, job IDs and the first error line of each failed job), every code file under `scripts/`, the evaluator's findings from the methods checks (which quote function names, file names and argument values from the scripts), the first rows of the small tables and, when the run has a transcript, the transcript-derived timeline (tool calls with their file paths, commands, job IDs and error messages). These contain cluster paths, usernames, job IDs and possibly dataset details. The report records this as `inputs.redaction.status = "none applied"`. Obtain institutional approval before judging confidential or patient-linked content.

**Not sent, in either code-access mode:** figures, anything under `objects/`, tables above the size limit, the restricted files (`heldout_*`, `*posthoc*`), embedded images and other base64 payloads, the job log files themselves and the raw transcript. The restricted tables are not read by the evaluator at all. In `read_only` mode the judge can also open the environment records and `results_manifest.json` in its copy.

The same care applies to the **report files**. The JSON report and the HTML dashboard quote cluster paths, usernames and job IDs: in check evidence, in the job table and, in the dashboard only, in the actions-log entries, the transcript timeline and the task prompt (redacted only if redaction is on). `results/` is gitignored; treat reports as internal.

**To turn redaction on**, edit the config's top-level `redaction` section:

```json
"redaction": {"enabled": true, "patterns": "default", "usernames": ["jdoe"]}
```

`"default"` replaces e-mail addresses, `/nemo/...` and `/camp/...` paths and home directories (`/home/<user>`, `/Users/<user>`) with placeholders; `patterns` can instead be a list of `{"name", "pattern", "replacement"}` regexes, and each entry in `usernames` is replaced with `<USER>`. One redactor is used for the whole run, so when enabled it applies to the timeline, the task prompt, the process rule evidence in the report and every part of the judge prompt; `inputs.redaction` then shows `status: "applied"`, the rule names, the replacement counts and where it was applied. In `read_only` code-access mode the files are passed through the same redactor when they are copied. The raw transcript is never copied for the judge and never written into the report.

## Scientific and security limitations

- An LLM may be persuasive while wrong. Treat its output as a triage opinion that requires calibration against expert ratings, especially before any binary scientific acceptance decision.
- For reproducibility, retain input file hashes, analysis code, software versions, raw counts, cell identifiers and the exact submitted results. Do not let the judge see the collaborators' own self-assessment as a ground truth.
- Results are NOT independently recomputed from AnnData; a faulty agent could fabricate numbers that match its own tables. Part 1 checks internal consistency, structure and process, not biological correctness.
- The methods checks (`methods_inventory`, `pipeline_order`) read the scripts statically and never run them. Step order is the line order of the scripts (or the order of the SLURM job logs when the run has them), and only literal arguments can be judged, so their findings are advisory.
- Without a transcript the process checks rest on the agent's own actions log and the SLURM job logs: what the agent did outside a logged job, or did not write down, is not seen, and task rules that need the transcript are reported as not assessed.
- Figures and data objects are never opened, so a claim that rests only on a figure is not checked by any check or by the judge.
- The judge uses untrusted-text delimiters and has no tools by default, but prompt injection remains a concern (more so in `read_only` mode).
- If the LLM fails, its status is `error`; its verdict is not silently replaced with a pass.

## Tests

```bash
python -m unittest discover tests                       # fast; uses tests/fixtures/mini_run and mini_run_v2
SCRNA_EVAL_SMOKE=1 python -m unittest discover tests    # also runs against example_data/GSE243292 and example_data/run1
```

The fixtures are `tests/fixtures/mini_run` (layout `v1`, with `mini_config.json`) and `tests/fixtures/mini_run_v2` (layout `v2`, with `mini_config_v2.json`). The tests that read the example runs are skipped unless `SCRNA_EVAL_SMOKE=1` is set and the folder exists: `example_data/GSE243292` is evaluated with `configs/gse243292.json`, and `example_data/run1` with `configs/legacy/gse243292.json`. `example_data/` is untracked, so on a fresh clone these tests skip. No test calls the real `claude` CLI; the judge subprocess is always mocked.

Internal interfaces (loader, check registry, `ctx`, report shape) are documented in `docs/interfaces.md`.

## Next increment (recommended)

Fill `refs/gse243292/` and build Part 2 (paper judge, reference graders, annotation agreement). Add independently recomputed checks from `.h5ad` on cell identities, counts, layer semantics, donor-aware DE designs and reference-marker expression; then add calibrated expert-rated LLM cases. Keep consistency checks, LLM review and human adjudication as distinct report fields.

## Sources

- Claude Code programmatic mode: https://code.claude.com/docs/en/headless
- Claude Code CLI: https://code.claude.com/docs/en/cli-reference
