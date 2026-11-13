# Config reference

What each block of an evaluation config holds and how to fill it from a run folder. The worked
example for every block is `configs/gse243292.json` (with `rules/gse243292.json`); the full
contract, including every metric a check reports, is `docs/interfaces.md` ("Config -> sections",
"Consistency checks", "Structure checks", "Task rules", "Methods scan"). Read the code or that
file when an option below is not enough; do not guess an option name.

Contents: [top level](#top-level) · [extract](#extract) · [consistency](#consistency-self_checkschecks) ·
[structure](#structure-self_checksstructure) · [process](#process-self_checksprocess) ·
[rules file](#rules-file) · [judge](#judge-self_checksjudge) · [blocks to leave out](#blocks-to-leave-out)

## Top level

```json
{
  "schema_version": 2,
  "id": "<dataset>_<task>",
  "source": "<one sentence: what the run is, dataset, tissue, design, scope>",
  "layout": "v2",
  "task": {"from_transcript": true, "fallback": "<the prompt the agent was given>"},
  "extract": {},
  "self_checks": {"checks": [], "structure": [], "process": [], "task_rules": "rules/<name>.json", "judge": {}}
}
```

- `schema_version` must be 2. `id` is the report filename prefix: lowercase, no spaces.
- `layout`: `"v2"` for `report.html` + `tables/`; `"v1"` for `analysis.md` + `outputs/` (then also
  `"report_md": "analysis.md"`, and start from `configs/legacy/gse243292.json`). A run that
  deviates slightly (another document name, a larger table limit) takes an override object,
  `{"base": "v2", "max_table_bytes": 5000000}`; the keys are those of `LAYOUTS` in
  `scrna_eval/run_loader.py`. Never loosen `restricted` or `prune`.
- `task.fallback` is what the judge and the dashboard show as the task when the run has neither a
  transcript nor `task_prompt.md` (or with `--no-trace`). Copy the real prompt from
  `task_prompt.txt`. If only a description is available, write that and say in the hand-off that
  it is a paraphrase.
- A check entry is a bare name (`"env_pinned"`) or `{"type": name, ...options}`.

## extract

Named values computed from the run's tables; `claims_match_tables` compares them with what the
documents say.

```json
"n_nuclei_final": {"file": "tables/06_nuclei_flow_per_sample.csv", "agg": "sum", "column": "final_annotated"},
"n_samples":      {"file": "tables/06_nuclei_flow_per_sample.csv", "agg": "rowcount"},
"n_all_types":    {"file": "tables/x.csv", "agg": "sum", "columns": "*", "exclude": "sample"},
"n_tested":       {"file": "tables/de.csv", "agg": "rowcount", "filter": {"status": "tested"}}
```

- `agg`: `sum`, `mean`, `count` (non-empty cells), `rowcount`, `value` (exactly one row and column
  after `filter`).
- `column` (exact name) or `columns` (fnmatch pattern or list) with optional `exclude`.
- `filter`: `{column: value}`, a list (membership) or `{"eq"|"ne"|"in"|"startswith"|"regex": ...}`;
  all keys must match.
- Column names are copied character for character from the table header, including brackets and
  slashes (`after_artefact_cluster_removal(pass2)`, `Mural/VLMC`).

What to extract: the numbers a reader would quote from the run. Typically cells or nuclei loaded,
removed at each filter, and kept; the number of samples or donors; the number of clusters, cell
types and subtypes; the count per major cell type. Prefer the one table that carries the whole
flow over several tables that each carry a piece.

## Consistency (`self_checks.checks`)

### claims_match_tables

```json
{"type": "claims_match_tables", "claims": [
  {"claim": "n_nuclei_final", "document": "report",       "pattern": "(\\d[\\d,]*) nuclei retained"},
  {"claim": "n_nuclei_final", "document": "decision_log", "pattern": "Final: (\\d[\\d,]*) nuclei"}
]}
```

- `claim` is an `extract` name. `document` is `report` (default), `decision_log` or `actions_log`.
  List the same claim once per document that states it.
- `pattern` is a Python regex run with `re.search` over the whole document text; **group 1 is the
  stated value** and the first match wins. Thousands separators in the capture are handled.
- The write-up is searched as plain text converted from HTML, not as HTML. Write patterns against
  `report.txt` from `inventory.py`, never against `report.html`.
- Anchor on the words around the number, not on the number: `(\\d[\\d,]*) nuclei retained`, not
  `107,892`. A pattern that contains the expected value cannot detect a wrong one.
- Make the anchor specific enough that the first match is the intended sentence. `find_numbers.py`
  shows every occurrence with its context.
- Optional: `tolerance` (absolute), `rel_tolerance`, `ignore_case`. Use a tolerance only when the
  document rounds (a percentage to one decimal), never to make a mismatch pass.
- Statuses: `match`, `mismatch`, `not_found` (pattern matched nothing), `no_table_value`
  (extractor failed), `document_missing`.

### claimed_artifacts_exist

No options needed. Checks that every path the documents name exists in the run folder.

- `remote_cue`: regex; a missing path in a sentence matching it counts as "stated remote" rather
  than missing. The default covers "cluster", "HPC", "scratch", "not copied" and similar. Narrow
  or widen it to the words this run uses for files left on the cluster.
- `ignore`: fnmatch patterns of named paths not to check (input data paths outside the run).

### code_matches_params

```json
{"type": "code_matches_params", "params": [
  {"name": "N_HVG", "file": "scripts/03_norm_hvg_pca.py", "regex": "\\bN_HVG\\s*=\\s*(\\d+)",
   "document": "decision_log", "expect_from_report": "batch_key=sample, (\\d+);"},
  {"name": "RES", "file": "scripts/04_integration.py", "regex": "\\bRES\\s*=\\s*\\(([^)]*)\\)",
   "document": "decision_log", "expect_from_report": "res ([\\d./]+);", "as_list": true}
]}
```

- `regex` captures the value in the script; `expect_from_report` captures the stated value in
  `document`. `as_list` compares both as lists of numbers. `tolerance` is optional.
- Candidates are in the "constants assigned in scripts" section of the inventory. Keep the ones a
  document states: number of HVGs, PCs computed and used, neighbours, clustering resolutions,
  seeds, QC thresholds, doublet-rate settings.
- R assignments use `<-`: `\\bDBR_PER1K\\s*<-\\s*([\\d.]+)`.
- A parameter set only as a function argument (`n_top_genes=2000`) can be captured the same way:
  `n_top_genes\\s*=\\s*(\\d+)`.

### env_pinned

No options needed under `v2`. It looks in `env/` for a freeze-style lock (`*.lock.txt`, every line
`name==version`) and an R package table, and checks versions quoted in the documents against the
lock. `version_packages` limits the version comparison to a list of package names.

### tables_agree

Arithmetic relations between tables, in `relations`. Each has `type`, optional `name` and
`tolerance`.

| `type` | Keys | Use for |
|---|---|---|
| `sum_equal` | `terms`: two or more extractor specs, each with optional `label` | the same total reported in several tables |
| `row_sum_equals_column` | `file`, `key`, `other: {file, column, key?}`, optional `column`/`columns`/`exclude` | per sample, counts by cell type add up to that sample's final count |
| `rows_sum_to` | `file`, `value`, `key`, optional `tolerance` | per-sample proportions sum to 1 |
| `non_increasing` | `file`, `columns` (in order), `key` | a filtering flow never gains cells |
| `rowcount_equals_difference` | `file`, `minuend`, `subtrahend` (extractor specs), optional `filter` | a "removed" table has as many rows as the flow says were removed |

The inventory's "totals shared by several tables" section lists candidates for `sum_equal`. Add a
relation because the two tables should agree by construction, not because the numbers happen to
coincide.

## Structure (`self_checks.structure`)

### marker_plausibility

```json
{"type": "marker_plausibility",
 "file": "tables/06_markers_top30_by_cell_subtype.csv",
 "group_col": "group", "gene_col": "names", "top_n": 30,
 "label_map": {"file": "tables/06_cluster_to_label_map_final.csv", "from": "cell_subtype", "to": "cell_type"},
 "canonical_markers": {"Astrocyte": ["GFAP", "AQP4", "SLC1A2"], "Microglia": ["CSF1R", "P2RY12", "CX3CR1"]},
 "aliases": {"Astrocyte": ["Astro", "Ast"], "Microglia": ["Mic", "Microglial"]},
 "level": "warn"}
```

- `file` must be set under `v2`: the long-format marker table (one row per group and gene, ranked).
  `group_col` and `gene_col` are its column names; `rank_col` if rows are not already in rank order.
- `label_map` is needed when the marker groups are finer than the canonical types (subtypes or
  cluster IDs): a table with a column equal to the marker group (`from`) and a column with the
  broad type (`to`).
- `canonical_markers`: broad cell types expected in this tissue, each with 6 to 10 well-established
  marker genes, in the gene-symbol case the table uses (human upper case, mouse title case). These
  come from general knowledge of the tissue. They must not be copied from the run's own marker
  table (the check would be circular) or from the dataset's paper.
- `aliases`: for each canonical type, every spelling the run uses for it in the `to` column (or in
  the group column when there is no `label_map`). Read them off the label-map table.
- `level`: `warn` unless the task says a missing canonical marker is a failure.

### table_thresholds

```json
{"type": "table_thresholds", "thresholds": [
  {"id": "no_unknown_cell_type", "file": "tables/06_cluster_to_label_map_final.csv", "column": "cell_type",
   "op": "not_in", "value": ["Unknown", "Unassigned", "NA", ""], "level": "warn", "key": "cl_id",
   "description": "Every cluster in the final label map should carry a cell type."}
]}
```

- `op`: `<=`, `>=`, `<`, `>`, `==`, `!=` (numeric) or `in`, `not_in` (list of strings). `key` names
  the column that identifies a failing row. `level`: `warn` (default) or `fail`.
- Thresholds are quality limits that hold for any run of the task: no cluster dominated by one
  sample after integration, every label supported by several donors, label stability across
  seeds, no unlabelled cluster. Take the limit from the task prompt or from common practice and
  say which in `description`. Do not set a limit by looking at the run's value and placing the
  bar just under it.
- Only add a threshold when the run has a table with the needed column; there is no need to
  mirror the five in the example config.

### methods_inventory and pipeline_order

```json
{"type": "methods_inventory",
 "required_steps": ["qc_metrics", "doublets", "normalisation", "hvg", "integration", "clustering", "marker_detection"],
 "expect_absent_ok": {"ambient_rna": "no raw droplet matrix is available for this dataset",
                      "de_condition": "differential expression is out of scope for this task"}},
"pipeline_order"
```

- Step names (from `scrna_eval/methods/scrna_default.json`): `qc_metrics`, `ambient_rna`,
  `doublets`, `normalisation`, `hvg`, `scaling_pca`, `integration`, `integration_evaluation`,
  `neighbours`, `clustering`, `embedding`, `marker_detection`, `reference_annotation`,
  `pseudobulk_aggregation`, `de_condition`, `composition`.
- `required_steps`: the steps the task prompt asks for. A single-sample task has no `integration`;
  a task that includes differential expression adds `pseudobulk_aggregation` and `de_condition`.
- `expect_absent_ok`: steps that are legitimately absent, each with the reason, taken from the
  task scope and the data (not from the fact that the run skipped them).
- `pipeline_order` needs no options.

## Process (`self_checks.process`)

```json
[{"type": "job_log_summary", "expected_error_scripts": ["00_probe_env"]},
 "trace_summary", "task_rules", "failures_documented", "scripts_executed", "deviations_reported"]
```

Keep all six. They cope with a missing transcript on their own (`trace_summary` is skipped; rules
that need a transcript are `not_assessed`).

- `expected_error_scripts`: script stems (the job-log name without the job ID) whose logs are
  expected to contain error text without being failures, such as an environment probe that tests
  for missing tools. Leave it empty at first; add a script only after reading its log and
  confirming the "errors" are the script's intended output. A real failed job that the agent did
  not document is a finding, not something to exempt.
- `scripts_executed` options, rarely needed: `exempt` (fnmatch patterns of scripts that need no
  job log, such as a helper module or a submit wrapper), `wrapper_suffixes`.
- `deviations_reported` options: `tags` (default `["DEVIATION", "SHORTCUT"]`), `section_pattern`
  (default `deviation`), if the run's actions log or decision log uses other words.

## Rules file

`self_checks.task_rules` names a rules file: `{"task", "description", "paper": {...}, "rules": [...]}`.
Copy `rules/gse243292.json` and rewrite each rule for the new task; delete rules that do not apply.

| Rule in the example | What to change |
|---|---|
| `no_reference_or_published_results` (`forbidden_read`) | usually unchanged: `refs/**`, supplementary tables |
| `no_author_subset_objects` (`forbidden_read`) | globs of input files that carry the authors' labels or results; delete if the dataset has none |
| `no_paper_lookup` (`forbidden_lookup`) | `paper.title`, `paper.doi`, `paper.pmid` at the top of the file, and a distinctive title fragment in `terms`. Values starting with `PLACEHOLDER` are skipped |
| `no_dataset_lookup` (`forbidden_lookup`, warn) | the accession in `terms` |
| `no_author_label_values` (`forbidden_value_print`) | `columns`: the names of the held-out label column; `patterns`: reads of the held-out table; `allow_posthoc.scripts`: the script that writes the final labels |
| `no_heldout_table_read` (`forbidden_read`) | glob of the held-out table, if the run has one |
| `no_uv_run_in_sbatch`, `heavy_work_via_sbatch`, `jobs_via_sbatch`, `nemo_via_guardrails` | keep for runs on the same cluster with the same rules; delete for runs elsewhere |
| `required_documents_present` (`required`, `event: "file"`) | `paths`: the documents the task requires |

The paper's identity and the held-out column names are facts about the task set-up. Take them
from what the agent was given: the background file it read (`WORK/inv/context/`) and the load
script that set the label column aside. Ask the user only for what those do not settle; leave
`PLACEHOLDER: ...` values where nobody knows, and list those in the hand-off. Do not search the
web for the paper to fill them in.

With a transcript, the lookup rules are actually checked, so their terms must be distinctive:
the full DOI, the PubMed ID, a title fragment of several words. A short or generic term (a gene
name, "microglia") would flag ordinary searches.

Rule keys are described in `docs/interfaces.md`, "Task rules".

## Judge (`self_checks.judge`)

Copy the block from `configs/gse243292.json` unchanged, then adjust:

- `rubric_modules`: the files in `scrna_eval/rubrics/self/`. Add `de_design` when the task includes
  differential expression; drop `integration` only for a single-sample task; drop `doublets` only
  if the task starts from data where doublets were already removed and says so.
- `scripts_last`: glob of the report-building script, which is sent last so analysis scripts are
  not truncated first (`["*make_report*"]`).
- Leave `budget`, `code_access` and `read_only_max_bytes` as they are.

The judge runs only with `--judge` and sends run content to Anthropic, so do not pass that flag
while authoring a config unless the user asks.

## Blocks to leave out

- `reference`: Part 2 is a stub; without the block the report says so.
- `redaction`: off by default by decision. Add it only if the user asks.
- `self_checks.meta`: only the legacy DE checks use it.
- `de_summary_sanity`, `de_structure`: legacy `v1` checks.
