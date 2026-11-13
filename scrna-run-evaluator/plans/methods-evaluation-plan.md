# Plan: evaluate workflow quality and tool selection

Status: implemented 2026-11-12, uncommitted on `main`. Open: catalogue sign-off and a `--judge` run
(see the hand-off notes at the end). Written 2026-11-12.

## Goal

Today the evaluator checks that a run is internally consistent and followed the task rules. How good
the analysis workflow is, and whether the packages chosen were appropriate, is covered only partly
by the optional LLM judge and not at all by the deterministic checks. This plan adds four things:

1. Enable the two rubric modules that exist but are not switched on (`clustering`,
   `normalisation_hvg`).
2. Add two judge rubric modules: `tool_selection` and `workflow_coherence`.
3. Add a deterministic `methods_inventory` check: which tool did each pipeline step, compared with
   a step/tool catalogue.
4. Add a deterministic `pipeline_order` check: step order and which matrix feeds which step.

The deterministic findings are also passed to the judge as an extra evidence block, so the new
rubric criteria are scored against facts rather than the write-up alone.

Out of scope: asking runs to emit diagnostics tables, Part 2 (comparison with the paper), and any
change to the agent's task prompt.

## Design decisions (fixed for all tasks)

| Decision | Choice | Reason |
|---|---|---|
| Registry section for the new checks | `structure` (existing) | No change to `SECTIONS`, `report.py`, `summarise.py` or the dashboard's section list. |
| Module for the new checks | new `scrna_eval/self_checks/methods.py`, appended to `registry.CHECK_MODULES` | `structure.py` stays about DE and markers. |
| Script parser | new `scrna_eval/methods_scan.py`, standard library `ast` for `.py`, regex fallback for `.R`/`.Rmd`/`.sh` | No third-party packages are allowed. |
| Catalogue | `scrna_eval/methods/scrna_default.json`, shipped with the package; a check option `catalogue` (repo-relative path) overrides it | Same pattern as `rules/gse243292.json`: policy is data, not code. |
| Severity | Every catalogue finding is `level="warn"` unless the catalogue entry says `"level": "fail"` | A fixed tool list encodes opinion; a justified unusual choice must not hard-fail. The judge weighs the justification. |
| Sharing the scan | `ctx["cache"]["methods_scan"]` (new reserved key), filled lazily by whichever check runs first | Scripts are parsed once; the judge reads the results from `ctx["results"]["structure"]`. |
| Judge evidence | new prompt part `findings` ("EVALUATOR FINDINGS"), inside UNTRUSTED delimiters, with its own budget key | It is derived from agent-written scripts (function names, string arguments), so it is untrusted like the rest. |

Invariants from `CLAUDE.md` that every task must keep: standard library only; Part 1 never reads
`refs/`; the raw transcript never reaches the judge or the report; `metrics` is JSON-serialisable
with no NaN; no test reaches the real `claude` CLI; `tests/fixtures/mini_run` is extended, not
restructured; `README.md` and `docs/interfaces.md` stay in sync with the code.

## How to run this plan (orchestrator instructions)

The orchestrator is the main Claude Code session. It does not write the code itself; it spawns one
subagent per task, checks the result, and moves on.

### Order and parallelism

```
Phase 0  (orchestrator)        baseline
Phase 1  T1.1 ─┐ in parallel   rubric modules           (items 1, 2)
Phase 2  T2.1 ─┘               script scanner + catalogue
Phase 3  T3.1 → T3.2           the two checks           (items 3, 4)
Phase 4  T4.1 ∥ T4.2           judge findings block; dashboard panel
Phase 5  T5.1 → (orchestrator) independent review; smoke run
```

- T1.1 and T2.1 touch disjoint files. Spawn both in one message so they run concurrently.
- T3.1 and T3.2 edit the same module and config, so they run one after the other.
- T4.1 and T4.2 touch disjoint files (`judge*.py` and its tests; `html_report.py` and its tests).
  Spawn both in one message. Only T4.1 edits `README.md` and `docs/interfaces.md` in this phase.
- Do not use worktree isolation; the tasks are sequenced so that concurrent ones never share a file.

### Spawning a task

Use the `Agent` tool with `subagent_type: "general-purpose"`. A subagent knows only what the prompt
says, so use this template and fill in the task ID:

```
You are implementing one task of a written plan in the repository
/Users/sbandyopadhyay/projects/results/crick-data-challenge/scrna-run-evaluator.

1. Read CLAUDE.md, then plans/methods-evaluation-plan.md sections "Design decisions",
   "Context budget rules" and "Task <ID>". Do only Task <ID>.
2. Read the files the task lists under "Read first", and nothing the budget rules forbid.
3. Implement the task, including its tests and its documentation changes.
4. Run `python -m unittest discover tests` and make it pass. Do not pass --judge to anything.
5. Do not commit. Report back: files changed, the public names you added (functions, check names,
   config keys, metric keys), test count before and after, any place you deviated from the plan
   and why, and anything the next task needs to know.

Results of earlier tasks you depend on: <paste the "public names" part of earlier reports>
```

### After each task (orchestrator)

1. Run `python -m unittest discover tests` yourself; do not rely on the subagent's claim.
2. Read the diff stat (`git diff --stat`) and check it only touches the files the task owns.
3. Record the reported public names in the "Hand-off notes" section at the end of this file, so
   later subagents get them in their prompt.
4. If the user has asked for commits, commit once per task on a branch (not `main`).
5. If a subagent reports it ran out of room or left work unfinished, spawn a new subagent for the
   remainder with a narrower brief. Do not finish the task in the main session.

### Context budget rules (for subagents)

Each task is sized to fit in about 100k tokens including reading. To stay inside that:

- Never open `example_data/run/logs/*.jsonl` (the transcript is very large) or anything under
  `results/`. Use `grep -c` or `wc -l` if a size is needed.
- Do not read `scrna_eval/self_checks/trace.py` (915 lines) or `scrna_eval/html_report.py`
  (780 lines) in full unless the task lists them. Grep for the symbol, then read the range.
- `docs/interfaces.md` is 306 lines and is the contract; read it once. Read `README.md` only at
  the point of editing it, and only the section being changed.
- Read test files by grepping for the class you need rather than reading whole modules.
- Run the full test suite at most three times; use `python -m unittest tests.<module>` while
  iterating.

## Phase 0: baseline (orchestrator, no subagent)

1. `python -m unittest discover tests` and note the test count.
2. `python evaluate.py --config configs/gse243292.json --submission example_data/run --no-html`
   and keep the report JSON as the "before" reference for Phase 5.
3. Create a branch if commits are wanted.

## Phase 1: judge rubric (items 1 and 2)

### Task T1.1: enable two modules, add two modules

Estimated size: 40k tokens. Depends on: nothing.

Read first: `scrna_eval/rubrics/self/*.json` (12 small files), `scrna_eval/judge_common.py` lines
290-345 (`SELF_MODULE_ORDER`, `load_rubric_module`, `merge_rubric`), `configs/gse243292.json`
(the `judge` block), and `grep -n "rubric" tests/*.py`.

Owns: `scrna_eval/rubrics/self/tool_selection.json`, `scrna_eval/rubrics/self/workflow_coherence.json`,
`scrna_eval/judge_common.py` (`SELF_MODULE_ORDER` only), `configs/gse243292.json` (`rubric_modules`
only), `tests/test_judge.py`, `README.md` and `docs/interfaces.md` (rubric parts only).

Steps:

1. Add `clustering` and `normalisation_hvg` to `self_checks.judge.rubric_modules` in
   `configs/gse243292.json`.
2. Create `tool_selection.json` with these criteria (same file shape as the existing modules):
   - `tools_fit_for_purpose`: is each package or method suited to the data (single-nucleus,
     multiple donors, the task's design) and to the step it is used for, and is it a maintained,
     established choice or else justified?
   - `tools_used_as_intended`: is each tool called the way its documentation intends: the right
     input matrix or layer (raw counts, normalised, scaled), the right batch or sample key, the
     documented flavour or mode, and no silent reliance on defaults that do not fit the data?
   - `alternatives_considered`: where a choice materially affects results (integration method,
     doublet method, DE framework, clustering resolution), does the write-up say why this option
     was chosen over common alternatives?
3. Create `workflow_coherence.json` with these criteria:
   - `step_order_sound`: are the steps in a defensible order (for example doublet detection on raw
     counts per sample before normalisation, feature selection before scaling and PCA, integration
     before the neighbour graph), with any departure explained?
   - `data_flow_consistent`: does each step receive the representation it needs (raw counts for
     count-based methods and pseudobulk, the integrated embedding for neighbours and clustering,
     unintegrated expression for DE), with no step silently run on the wrong matrix?
4. Insert both new modules into `SELF_MODULE_ORDER` after `de_design` and before `confounders`
   (`workflow_coherence` first, then `tool_selection`). Add both to the config's `rubric_modules`.
5. Tests: each new module loads; `merge_rubric` with all 14 modules gives unique criterion names
   in the fixed order; every `*.json` in `rubrics/self/` is named in `SELF_MODULE_ORDER`; every
   module listed in `configs/gse243292.json` exists; and every module in `rubrics/self/` is listed
   in `configs/gse243292.json` (this last test is what would have caught the two modules that
   were written but never enabled). None of these tests needs `SCRNA_EVAL_SMOKE`.
6. Docs: update the rubric module list and the criteria count in `README.md` and
   `docs/interfaces.md`. The shipped config now scores 16 criteria (was 11).

Acceptance: fast tests pass; `python -c` loading the config and calling `merge_rubric` on its
module list returns 16 criteria.

Note for the report back: say whether any test or doc asserted the old criteria count.

## Phase 2: script scanner and catalogue

### Task T2.1: `methods_scan.py` and `scrna_default.json`

Estimated size: 85k tokens. Depends on: nothing. Runs in parallel with T1.1.

Read first: `docs/interfaces.md` (RunBundle and Tests sections), `scrna_eval/run_loader.py`
(`scripts` field), all three `example_data/run/scripts/*.py` and one `.sh` (these are the realistic
input), `tests/fixtures/mini_run/scripts/01_analysis.py`.

Owns: `scrna_eval/methods_scan.py`, `scrna_eval/methods/scrna_default.json`,
`tests/test_methods_scan.py`. Does not touch the config, the registry, `README.md` or
`docs/interfaces.md` (T3.1 documents the scanner).

Part A, the scanner. Pure functions over `{relpath: text}`; no file access, no `bundle`.

- `scan_scripts(scripts: dict[str, str]) -> dict` returning
  `{"files": [...], "imports": [...], "calls": [...], "unparsed": {relpath: reason}}`.
- Python files (`.py`): `ast.parse`. Collect imports with their aliases, then resolve every call's
  dotted name through the alias table (`sc.pp.scrublet` becomes `scanpy.pp.scrublet`;
  `from pydeseq2.dds import DeseqDataSet` makes `DeseqDataSet(...)` resolve to
  `pydeseq2.dds.DeseqDataSet`). Each call record:
  `{"file", "line", "name" (resolved), "raw" (as written), "kwargs": {k: literal or "<expr>"}, "n_args"}`.
  Keyword values are kept only when they are literals (`ast.literal_eval` succeeds); anything else
  becomes the string `"<expr>"`. Strings are capped at 200 characters.
- Method calls on objects cannot be resolved (`adata.obs.groupby`); keep them with
  `name = raw` so catalogue patterns can still match on a suffix.
- A `SyntaxError` puts the file in `unparsed` and falls back to the regex scan below. Never raise.
- Other files: regex scan. R: `library(x)`, `require(x)`, `pkg::fn(`. Shell: record
  `python`/`Rscript`/`sbatch` invocations only. Mark these records `"approx": true`.
- Ordering: `calls` is sorted by (file name, line). Files sort lexically, so `00_`, `01_`, `02_`
  prefixes give pipeline order. Document that line order is a static approximation (a function
  defined early and called late is ordered by its definition).

Part B, the catalogue format and matcher.

```json
{
  "catalogue": "scrna_default", "version": 1,
  "steps": {
    "doublets": {
      "title": "Doublet detection",
      "tools": {
        "scrublet":      {"match": ["scanpy.pp.scrublet", "scrublet.Scrublet"], "status": "accepted"},
        "doubletdetection": {"match": ["doubletdetection.*"], "status": "accepted"},
        "scDblFinder":   {"match": ["scDblFinder::*", "library:scDblFinder"], "status": "accepted"}
      }
    }
  },
  "order_rules": [],
  "arg_rules": []
}
```

- `match` patterns are `fnmatch` globs against the resolved call name, or `import:<module>` /
  `library:<pkg>` for import-only evidence. `status` is `accepted`, `discouraged` (with a required
  `"why"` string) or `neutral`.
- `classify(scan, catalogue) -> dict` returning, per step,
  `{"tools": [{"tool", "status", "why"?, "evidence": [{"file", "line", "name"}]}], "found": bool}`,
  plus `"unclassified_packages"`: imported top-level packages that match no step and are not in a
  catalogue-level `"ignore_packages"` list (numpy, pandas, scipy, matplotlib, seaborn, pathlib,
  sys, os and similar).
- `load_catalogue(path) -> dict` validates the shape and raises `ValueError` with a clear message.

Part C, the shipped catalogue content. Steps, in pipeline order: `qc_metrics`, `ambient_rna`,
`doublets`, `normalisation`, `hvg`, `scaling_pca`, `integration`, `neighbours`, `clustering`,
`embedding`, `marker_detection`, `pseudobulk_aggregation`, `de_condition`, `composition`.
Cover at least the scanpy/scverse stack, harmonypy, scvi-tools, scanorama, bbknn, pydeseq2,
decoupler, and the Seurat/Bioconductor equivalents by `library:` name (Seurat, harmony, DESeq2,
edgeR, limma, scDblFinder, SoupX, DropletUtils, muscat, MAST). Leave `order_rules` and `arg_rules`
as empty lists; T3.2 fills them.

Two classification rules that matter:

- `scanpy.tl.rank_genes_groups` belongs to `marker_detection` with status `accepted`. It must not
  be classified as `de_condition`: the example run uses it for cluster markers and PyDESeq2 for
  the condition contrasts, which is correct. Whether a per-cell test was misused for condition DE
  is T3.1's policy question, not the matcher's.
- Because package suitability changes over time, give every `discouraged` entry a one-sentence
  `why`, and keep the list short and uncontroversial. The catalogue is reviewed by the user in
  Phase 5.

Tests (`tests/test_methods_scan.py`, all on inline strings, no fixture changes): alias resolution,
`from x import y`, literal and non-literal kwargs, syntax-error fallback, R and shell regex scan,
ordering across files, catalogue validation errors, classification including
`unclassified_packages`. One `SCRNA_EVAL_SMOKE=1` test scans `example_data/run/scripts` and
asserts the steps found include doublets=scrublet, integration=harmony, de_condition=pydeseq2,
marker_detection=rank_genes_groups.

Acceptance: fast tests pass; `SCRNA_EVAL_SMOKE=1 python -m unittest tests.test_methods_scan` passes.

## Phase 3: deterministic checks (items 3 and 4)

### Task T3.1: `methods_inventory` check

Estimated size: 85k tokens. Depends on: T2.1 (pass its public names in the prompt).

Read first: `docs/interfaces.md` (all), `scrna_eval/registry.py`, `scrna_eval/methods_scan.py`,
`scrna_eval/self_checks/structure.py` lines 1-100 (as the model for a structure check),
`tests/fixtures/mini_config.json`, and `grep -n "scripts\|file_hashes\|01_analysis" tests/*.py`
to see what the tests assert about the mini fixture's scripts.

Owns: `scrna_eval/self_checks/methods.py`, `scrna_eval/registry.py` (`CHECK_MODULES` only),
`configs/gse243292.json` and `tests/fixtures/mini_config.json` (`structure` list only),
`tests/test_methods_checks.py`, the mini fixture if extended, `README.md`, `docs/interfaces.md`.

Steps:

1. Create `scrna_eval/self_checks/methods.py`; append it to `CHECK_MODULES`.
2. Helper `get_scan(bundle, cfg, ctx) -> (scan, classification, catalogue)`: reads
   `bundle.scripts`, loads the catalogue (check option `catalogue`, a path relative to
   `ctx["root"]`, else the shipped default), stores the result in `ctx["cache"]["methods_scan"]`
   keyed by catalogue path, and reuses it. No scripts at all raises `MissingInput("scripts/")`.
3. `@register("structure", "methods_inventory")`. Options:
   - `catalogue`: optional path.
   - `required_steps`: list of step names the task needs. A required step with no tool found is a
     finding.
   - `expect_absent_ok`: `{step: reason}` for steps that are legitimately skipped, for the report.
   - `declared_packages`: default true. Compare imported packages with the direct dependencies in
     `pyproject.toml` (reuse `checks._direct_deps`; do not copy it): a package imported but not
     declared, or declared in the catalogue's step tools but never imported, is listed.
4. Findings and result:
   - `discouraged` tool used: finding with the catalogue's `why`.
   - required step missing: finding.
   - condition DE with no replicate-level tool: if `de_condition` has no accepted tool but
     `marker_detection` tools are present and `pseudobulk_aggregation` is absent, add the finding
     "no replicate-level DE tool found; per-cell marker test may have been used for condition DE".
   - `passed` is `True` with no findings, `False` with `level="warn"` when every finding is
     advisory, `False` with no level when any finding comes from a catalogue entry marked
     `"level": "fail"`. With no `required_steps` configured and no findings, `passed` is `True`.
   - `metrics`: `{"catalogue": {"name", "version", "sha256"}, "steps": {step: {"found", "tools":
     [...]}}, "findings": [{"kind", "step", "tool"?, "message", "evidence": [...]}],
     "unclassified_packages": [...], "undeclared_imports": [...], "unparsed": {...},
     "n_scripts", "n_calls"}`. Evidence lists are capped at 5 entries per tool with a count of the
     rest. All values JSON-serialisable.
   - `reasoning`: one or two sentences naming the tool per step and the number of findings.
5. Config: add to `structure` in `configs/gse243292.json`:
   `{"type": "methods_inventory", "required_steps": ["qc_metrics", "doublets", "normalisation",
   "hvg", "clustering", "marker_detection", "pseudobulk_aggregation", "de_condition"]}`.
   Add `"methods_inventory"` (no required steps) to `tests/fixtures/mini_config.json`.
6. Fixture: the mini script imports only `sys`, so on `mini_run` the check completes with every
   step not found and no findings. Assert exactly that in an end-to-end test through
   `build_report`. Do not edit `scripts/01_analysis.py` (its hash and parameters are asserted
   elsewhere). Test the interesting cases on temporary run folders built in the test
   (`tempfile.TemporaryDirectory`, write `scripts/x.py`, `load_run`).
7. Tests: accepted tools pass; a discouraged tool warns; a missing required step warns; the
   per-cell-DE finding fires and does not fire for the correct pseudobulk pattern; an override
   catalogue is honoured; an invalid catalogue gives `error`; no `scripts/` gives `skipped`;
   metrics survive `json.dumps(..., allow_nan=False)`; Part 1 invariant (the check never touches a
   `refs` path). Smoke test on `example_data/run`: `passed is True`, steps as in T2.1.
8. Docs: `docs/interfaces.md`: new check under "Config -> sections", the `methods_scan` reserved
   cache key, the scanner API and the catalogue format in a new "Methods scan" section, the new
   module in "Where to register". `README.md`: the check in the report-sections reference and one
   paragraph on editing the catalogue. Update the dashboard's one-line description of the
   `structure` section in `html_report.py` (`grep -n "Structural soundness"`), nothing else there.

Acceptance: fast tests and smoke tests pass; `python evaluate.py --config configs/gse243292.json
--submission example_data/run --no-html` shows `methods_inventory` complete in the JSON report.

### Task T3.2: `pipeline_order` check and catalogue rules

Estimated size: 80k tokens. Depends on: T3.1.

Read first: `scrna_eval/methods_scan.py`, `scrna_eval/self_checks/methods.py`,
`scrna_eval/methods/scrna_default.json`, `example_data/run/scripts/01_cluster.py` and
`02_annotate_de.py`, `tests/test_methods_checks.py` (helpers for building temporary runs).

Owns: `scrna_eval/self_checks/methods.py` (new check only), `scrna_eval/methods_scan.py` (rule
evaluation helpers), `scrna_eval/methods/scrna_default.json` (`order_rules`, `arg_rules`),
`configs/gse243292.json` and `tests/fixtures/mini_config.json` (`structure` list),
`tests/test_methods_checks.py`, `tests/test_methods_scan.py`, `README.md`, `docs/interfaces.md`.

Rule types (declarative, in the catalogue):

- `order_rules`: `{"id", "before": <step or call glob>, "after": <step or call glob>,
  "description", "level"?}`. Holds when the first occurrence of `before` precedes the first
  occurrence of `after` in scan order. Not applicable (reported, not failed) when either side is
  absent.
- `arg_rules`: `{"id", "call": <glob>, "kwarg": <name>, "expect": <filter>, "when"?: {kwarg:
  filter}, "missing": "violation" | "ok", "description", "level"?}`. Filters reuse the extractor
  filter syntax (`eq`, `in`, `startswith`, `regex`; see `scrna_eval/extractors.py`
  `apply_filter`). A kwarg whose value is `"<expr>"` is reported as `undetermined`, never as a
  violation.
- `presence_rules`: `{"id", "any_call": [globs], "or_kwarg": <name>, "description"}` for "a seed
  is set somewhere".

Rules to ship in `scrna_default.json` (all `warn`):

| id | Rule |
|---|---|
| `doublets_before_normalisation` | `doublets` before `normalisation` |
| `hvg_before_scaling_pca` | `hvg` before `scaling_pca` |
| `integration_before_neighbours` | `integration` before `neighbours` (when integration is present) |
| `neighbours_before_clustering` | `neighbours` before `clustering` |
| `seurat_v3_hvg_on_counts` | `scanpy.pp.highly_variable_genes` with `flavor` in `seurat_v3`, `seurat_v3_paper` must pass `layer` (raw counts) |
| `pseudobulk_on_counts` | `scanpy.get.aggregate` with `func="sum"` must pass a `layer`; decoupler pseudobulk likewise |
| `doublets_per_sample` | `scanpy.pp.scrublet` should pass `batch_key` |
| `hvg_batch_aware` | `scanpy.pp.highly_variable_genes` should pass `batch_key` when `integration` is present |
| `random_seed_set` | at least one `random_state=`/`seed=` literal kwarg, or a `numpy.random.seed` / `random.seed` call |

Check: `@register("structure", "pipeline_order")`, same `catalogue` option, plus `disable`: list of
rule ids to skip and `levels`: `{rule_id: "warn" | "fail"}` overrides. Uses `get_scan`.

- `metrics`: `{"rules": [{"id", "type", "status": "ok" | "violation" | "not_applicable" |
  "undetermined", "level", "description", "evidence": [...]}], "n_ok", "n_violation",
  "n_not_applicable", "n_undetermined", "order_basis": "static line order within lexically sorted
  scripts"}`.
- `passed`: `True` with no violations; `False` with `level="warn"` when all violations are warn
  level; `False` otherwise. When every rule is `not_applicable` (as on `mini_run`), `passed` is
  `None` with reasoning saying nothing could be assessed.

Tests: each rule type for ok, violation, not applicable and undetermined; `disable` and `levels`;
order across two files; the mini fixture end to end (`passed is None`). Smoke test on
`example_data/run`: no violations expected. If a shipped rule does fire on the example run, do not
tune the rule to make it pass; report the finding with its evidence so the orchestrator can decide
whether the rule or the run is wrong.

Docs: rule types and the shipped rules in `docs/interfaces.md`; the check and its limitation
(static order is a heuristic) in `README.md` and in the report's `limitations` list if that list is
built in `report.py` (`grep -n "limitations" scrna_eval/report.py`).

Acceptance: fast tests and smoke tests pass.

## Phase 4: surface the findings

### Task T4.1: give the judge the deterministic findings

Estimated size: 70k tokens. Depends on: T3.2. Runs in parallel with T4.2.

Read first: `scrna_eval/self_checks/judge.py` (all, 286 lines), `scrna_eval/judge_common.py`
lines 200-290 (`PromptPart`, `fit_parts`, `render_parts`, `untrusted_block`), `tests/test_judge.py`
(grep for `budget`, `LABELS`, `build_parts`, `EVIDENCE_GUIDE`).

Owns: `scrna_eval/self_checks/judge.py`, `scrna_eval/judge_common.py` if a helper is needed,
`configs/gse243292.json` (`judge.budget` only), `tests/test_judge.py`, `README.md`,
`docs/interfaces.md`.

Steps:

1. Add budget key `findings` (default 15,000 characters) to `DEFAULT_BUDGET`; add it to the
   shipped config's `budget`.
2. Add a prompt part `findings`, label `EVALUATOR FINDINGS`, placed after `scripts` and before
   `timeline`. Content: a compact text rendering of the `methods_inventory` and `pipeline_order`
   results taken from `ctx["results"]["structure"]` (step, tool, status; rule id, status,
   description; findings with file and line). When neither check ran or both were skipped or
   errored, the part is omitted with a reason, as other parts are.
3. Extend `EVIDENCE_GUIDE` with one entry: these are static-analysis findings from the evaluator
   over the SCRIPTS block, they may be incomplete or wrong, a tool or step not listed is not proof
   of absence, and the judge should verify against the scripts before relying on them.
4. The part goes through the shared redactor and `fit_parts` like every other part. Nothing from
   the raw transcript is added. Record `findings_source` in `judge_metadata`.
5. Tests: part present and in order when the checks ran; omitted with a reason when not; budget
   key validation accepts `findings`; truncation is recorded; the prompt contains no reference
   path. Keep `RUNNER` patched.
6. Docs: prompt block order in the `judge.py` module docstring, `README.md` and
   `docs/interfaces.md`; data-governance note that the findings block is also sent with `--judge`.

Acceptance: fast tests pass. Do not run `--judge`.

### Task T4.2: dashboard and summary table

Estimated size: 70k tokens. Depends on: T3.2. Runs in parallel with T4.1.

Read first: `scrna_eval/html_report.py`: grep for `SECTIONS`, `metrics`, `marker_plausibility`
and `h("table"` to find how a check's metrics are rendered, then read only those ranges;
`tests/test_html_report.py`; `summarise.py` (136 lines).

Owns: `scrna_eval/html_report.py`, `tests/test_html_report.py`, `summarise.py` and its tests.
Does not edit `README.md` or `docs/interfaces.md`; report any doc lines that need changing to the
orchestrator, who applies them after T4.1 finishes.

Steps:

1. First check how the two new checks render with no change (generate a report from
   `tests/fixtures/mini_run` and from a temporary run with real calls). If nested metrics already
   render legibly, keep changes minimal.
2. Add a "Methods" panel in the structure section: a table of step, tool(s), status, and first
   evidence location from `methods_inventory`; a table of rule, status and description from
   `pipeline_order`. Every value is rendered as text through the existing `h()` helper; no
   `innerHTML`; no network requests.
3. `summarise.py`: add columns `methods_findings` (count) and `order_violations` (count), empty
   when the check is absent, so older reports still tabulate.
4. Tests: the panel's data is present in the embedded JSON and `<`, `>`, `&` in a tool name or
   evidence string are escaped; `summarise` handles reports with and without the new checks.

Acceptance: fast tests pass; `python -m scrna_eval.html_report results/` rebuilds without error
on a report produced after T3.2.

## Phase 5: review and smoke run

### Task T5.1: independent review

Estimated size: 80k tokens. Depends on: all earlier tasks. Spawn a fresh `general-purpose` agent
that has not seen the implementation discussions, with this brief instead of the task template:

```
Review the uncommitted/branch changes in
/Users/sbandyopadhyay/projects/results/crick-data-challenge/scrna-run-evaluator against
CLAUDE.md ("Invariants to preserve", "Tests") and plans/methods-evaluation-plan.md
("Design decisions"). Use `git diff main --stat` then read the changed source files; skip
html_report.py unless something points you there. Do not open example_data/run/logs/*.jsonl.
Look specifically for: (a) any path by which the scanner or checks can raise instead of returning
skipped/error; (b) metrics that could hold NaN, sets, Paths or other non-JSON values; (c) catalogue
entries or rules that are scientifically wrong or would flag a correct standard scanpy/Seurat
workflow; (d) the rank_genes_groups marker/DE distinction; (e) agent-written strings reaching the
HTML unescaped or the judge prompt outside UNTRUSTED delimiters; (f) third-party imports;
(g) docs out of sync with code. Do not fix anything. Report findings ranked by severity with
file:line and a concrete failing input for each.
```

The orchestrator then spawns one fix subagent per confirmed finding group (same template, task
text = the findings), and re-runs the tests.

### Orchestrator close-out

1. `python -m unittest discover tests` and `SCRNA_EVAL_SMOKE=1 python -m unittest discover tests`.
2. `python evaluate.py --config configs/gse243292.json --submission example_data/run` and compare
   with the Phase 0 report: the pre-existing checks must have identical `status` and `passed`; the
   only additions are the two new structure checks.
3. Show the user the `methods_inventory` and `pipeline_order` results for the example run and the
   shipped catalogue (`scrna_eval/methods/scrna_default.json`) for review. The accepted and
   discouraged tool lists are a judgement call and need a domain owner's sign-off.
4. Ask the user before running with `--judge`. It sends run content to Anthropic and now scores 16
   criteria plus a findings block, so also check whether the default 240 s `--timeout` is still
   enough and report the result.

## Risks and open points

- Static analysis sees what the scripts say, not what ran. A script that was written but never
  submitted still counts. The process timeline could be cross-checked later (which scripts were
  actually passed to `sbatch`); not in this plan.
- Line order is an approximation of execution order. All order rules are `warn` for that reason.
- The catalogue will age. It carries a `version`, and its sha256 is recorded in each report so
  results stay comparable.
- R support is import-level only (no call arguments), so `arg_rules` are effectively
  Python-only. A run written in R gets an inventory but mostly `not_applicable` order rules.
- Adding 5 criteria changes `judge_mean_score`; reports produced before and after this change are
  not directly comparable on that number. Note this in `README.md` (T1.1).

## Hand-off notes (orchestrator fills in after each task)

| Task | Done | Public names added | Deviations |
|---|---|---|---|
| T1.1 | yes (138 tests) | Rubric modules `workflow_coherence` (`step_order_sound`, `data_flow_consistent`) and `tool_selection` (`tools_fit_for_purpose`, `tools_used_as_intended`, `alternatives_considered`). `SELF_MODULE_ORDER` and the shipped config now list 14 modules. | Shipped config scores 18 criteria, not 16: 11 before + 5 new + 2 from the newly enabled `clustering` and `normalisation_hvg`. Wherever this plan says "16 criteria" or "adding 5 criteria", read 18 and 7. |
| T2.1 | yes (163 tests) | `scrna_eval.methods_scan`: `scan_scripts(scripts) -> {"files", "imports", "calls", "unparsed"}`, `classify(scan, catalogue) -> {"steps": {step: {"title", "found", "tools"}}, "unclassified_packages"}`, `load_catalogue(path=DEFAULT_CATALOGUE)`, `validate_catalogue(data, source)`, `language_of`; constants `DEFAULT_CATALOGUE`, `STATUSES`, `LEVELS`, `STR_CAP`, `SEQ_CAP`, `EVIDENCE_CAP`, `EXPR`. Tool entry: `{"tool", "status", "why"?, "level"?, "import_only", "n_evidence", "evidence"}`; evidence row: `{"file", "line", "name", "kind", "approx"?}`. | `classify` nests steps under `"steps"`. `files` is a list of dicts. R scan also records bare `fn(` calls (Seurat matched by function name, no `library:Seurat`). `unclassified_packages` means "named by no catalogue pattern"; stdlib excluded automatically. On Python 3.11 `example_data/run/scripts/01_cluster.py` does not parse (nested f-string quotes) and falls back to regex, so `approx` records must be treated as "arguments unknown". Review items for Phase 5: `count_table` (neutral) makes `composition` show as found on a cluster-by-donor crosstab; `seurat_clusters` is accepted although `FindClusters` defaults to Louvain. |
| T3.1 | yes (184 tests) | Check `structure`/`methods_inventory`; options `catalogue`, `required_steps`, `expect_absent_ok`, `declared_packages`. `scrna_eval.self_checks.methods`: `get_scan(bundle, cfg, ctx) -> (scan, classification, catalogue)`, `scan_entry(bundle, cfg, ctx) -> {"scan", "classification", "catalogue", "info": {"name", "version", "sha256"}}`, helpers `_redact_tree`, `_redactor`; constants `CACHE_KEY`, `EVIDENCE_SHOWN`, `FINDING_*`. Cache: `ctx["cache"]["methods_scan"][str(catalogue_path)]` (not redacted; metrics are). Metrics: `catalogue`, `steps` (`{title, found, tools: [{tool, status, why?, level?, import_only, n_evidence, evidence, n_more_evidence}], absent_ok?}`), `findings` (`{kind, step, tool?, level, message, evidence}`), `required_steps`, `unclassified_packages`, `undeclared_imports`, `declared_tools_not_imported`, `dependencies`, `unparsed`, `n_scripts`, `n_calls`. | Edited `tests/test_integration.py` (mini structure section now "3 pass"). Dependency comparisons are report-only, never findings. Unknown step name in options gives `error`. Per-cell-DE rule fires when `de_condition` has no `accepted` tool (neutral does not count). Example run: `passed` True, 0 findings. |
| T3.2 | yes (221 tests) | Check `structure`/`pipeline_order`; options `catalogue`, `disable`, `levels`. `methods_scan.evaluate_rules(scan, classification, catalogue) -> list[dict]`; constants `RULE_TYPES`, `RULE_STATUSES`, `RULE_KEYS`, `MISSING_MODES`, `FILTER_OPS`, `ORDER_BASIS`. Catalogue keys `presence_rules`, arg-rule `when_step`. Rule row: `{id, type, status, level, description, detail, evidence, n_more_evidence}`. Metrics: `catalogue`, `rules`, `n_ok`, `n_violation`, `n_not_applicable`, `n_undetermined`, `disabled`, `order_basis`, `unparsed` (already redacted; `detail` and `evidence[].note` hold agent-written strings). 10 shipped rules (the 9 planned plus `pseudobulk_on_counts_decoupler`). | `passed` is `None` whenever no rule is ok or violated (not only all-not-applicable). Order rules use call positions only; import-only step is `undetermined`. `report.py` `LIMITATIONS` gained one line. Mini structure summary is now "3 pass, 1 reported". Catalogue `version` left at 1. Known false-warning cases for Phase 5 review: `seurat_v3_hvg_on_counts` and `pseudobulk_on_counts` test for a `layer` kwarg and warn when `X` itself holds counts; `doublets_per_sample` warns on single-sample data. Example run: 9 ok, 1 not applicable, 0 violations. |
| T4.1 | yes | Budget key `findings` (15,000); prompt part `findings` / label `EVALUATOR FINDINGS` after `scripts`, before `timeline`; `judge.FINDINGS_CHECKS`, `judge.render_findings(ctx) -> (text, source, omitted_reason)`; `judge_metadata.findings_source` (comma-separated check names or `None`); `inputs.judge_truncation.parts.findings`. | Omitted reason carries check states only, not their reasoning text (it goes into trusted notes). Duplicate check names: first result only. Head truncation cuts the rules section before the inventory. Reads only `ctx["results"]["structure"]`. |
| T4.2 | yes (235 tests with T4.1) | `summarise.py` columns `methods_findings`, `order_violations`; `summarise.methods_counts(structure_results)`. Dashboard: `methods-panel` card on the Overview and table views for the two checks in the Checks tab (inline JS `methodsPanel`, `methodsView`, `stepsTable`, `orderTable`, `findingsList`). | Panel is on the Overview (the dashboard has no per-section page). JS was exercised once under `osascript` with a stub DOM, not in a browser. Doc lines applied by the orchestrator to `README.md` and `docs/interfaces.md`. |
| T5.1 | review done; fixes done (267 tests); close-out comparison clean; `--judge` not run | Review found 11 items, 10 reproduced. Being fixed: lone surrogate in a script literal aborts the report write (high); malformed `pyproject.toml` gives `error`; unresolved variable names and Rmd prose match tool globs; `integration_before_neighbours` flags "plot, integrate, re-run neighbours"; positional arguments treated as missing (README said undetermined); `no_replicate_level_de` misses `pertpy.tl.PyDESeq2.compare_groups` and is suppressed by an unused import; `imports` ordering docstring. | Left for the owner's catalogue review (policy, not bugs): `random_seed_set` flags scanpy runs that rely on the default `random_state=0` and misses `scvi.settings.seed = 0`; `doublets_per_sample` flags a per-sample loop; `hvg_batch_aware` flags the Harmony quick-start; shipped `required_steps` warn on hand-rolled QC or pseudobulk; nebula/MAST neutral status makes `no_replicate_level_de` fire on donor-level mixed models; any `scanpy.get.aggregate` call suppresses that finding. `CLAUDE.md` does not yet mention `self_checks/methods.py` or the `methods_scan` cache key. |
