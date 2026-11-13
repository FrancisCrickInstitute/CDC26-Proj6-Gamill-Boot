---
name: make-eval-config
description: Write the evaluation config JSON (and its rules file) that evaluate.py needs for an scRNA-seq agent run folder, starting from the run folder and the agent's transcript in its logs/. Use this whenever the user has a new run folder, a run for a different paper or dataset, or a run from a new agent and wants to evaluate it, asks how to get or create a config for a run, says "make a config for this run", "set up the evaluator for <folder>", "evaluate this new run" when no config in configs/ fits it, or when an existing config gives many "missing input" or "not found" results because the run's table names or wording differ.
---

# Make an evaluation config from a run folder

`evaluate.py` needs a config that names this run's tables, columns, scripts and the wording of
its documents. Nothing generates that file, because half of it is judgment: which numbers matter,
which tables should agree, which markers the tissue should show. This skill is the procedure,
with three helper scripts for the mechanical parts.

Outputs:

- `configs/<id>.json`
- `rules/<id>.json`
- a first evaluation report, and a short hand-off saying what the config covers and what it
  could not cover

`references/config-reference.md` has the shape and options of every block. Read it before
writing the config. `configs/gse243292.json` and `rules/gse243292.json` are the worked example.

## Two things to hold on to

**The config describes the task, not the run's results.** The evaluator exists to catch a run
whose write-up disagrees with its own tables, or whose analysis is unsound. A config tuned until
this run passes catches nothing. So patterns anchor on the words around a number, never on the
number; thresholds come from the task or from common practice, never from the run's value;
canonical markers come from knowledge of the tissue, never from the run's marker table; a failed
job is exempted only when its log shows the errors are intended. When the first evaluation shows a
mismatch, work out whether the config is wrong or the run is. If the run is, leave it failing and
report it.

**The evaluator's reading limits apply to you too.** Read the run through the helper scripts,
which use the evaluator's loader. Do not open tables matching `heldout_*` or `*posthoc*` (the
authors' labels and post-hoc comparisons), do not walk `objects/`, `figures/` or the
subdirectories of `env/`, and do not name restricted tables in the config. Do not look up the
dataset's paper or use `refs/`: Part 1 of the evaluation must not depend on published results.

## Before starting

The only input needed is **the run folder on local disk**, with the agent's Claude Code
transcript in `RUN/logs/*.jsonl`. If the folder is still on the cluster, get it copied first
(the NEMO skill does that; this skill does not reach the cluster). Do not ask the user for
anything else up front: the transcript carries the set-up, and step 1 extracts it.

From the transcript (step 1 writes each of these to `WORK/inv/`):

| Needed for | Where it comes from |
|---|---|
| scope, `required_steps`, `expect_absent_ok`, rules | `task_prompt.txt`: the prompt the agent was given |
| changes of scope during the run | `later_user_messages.txt`. Messages beginning "This session is being continued" are compaction summaries written by the agent, not instructions; skip them |
| paper title, DOI, PubMed ID for `no_paper_lookup`; accession for `no_dataset_lookup` | `context/`: the agent's own reads of the background and readme files it was pointed at |
| input files that carry the authors' labels (`no_author_subset_objects`), the authors' label column (`no_author_label_values`) | `context/` (the file list and metadata sections), then the load script, which shows which column the agent set aside |
| cluster rules (`sbatch`, the guardrails helper, `uv run`) | the prompt's compute section; keep those rules only if it names the same cluster set-up |
| config id `<accession>_<task>` | the accession in the prompt, the task in a word (`gse243292_annotation`) |

Use the background file for the study's identity, files and metadata only. It also summarises
the paper's findings: do not let those shape thresholds, markers or expectations, because Part 1
must not depend on published results.

Only when something is still missing after step 1, ask, in one message, for exactly that. Typical
cases: no transcript at all (then also ask for the task prompt, or a `task_prompt.md` in the run
folder, and say that copying the session file into `RUN/logs/` would answer most questions); more
than one transcript (only the first by name is parsed; ask which is the main session); a
background file the agent never read in full. Where an answer is not available, write
`PLACEHOLDER: ...` in the rules file and list it in the hand-off.

If an existing config in `configs/` is for the same task and the run uses the same table names,
there is nothing to write: run the evaluator with that config and stop.

## Procedure

Commands run from the repository root. `SK` is this skill's `scripts/` directory, and `WORK` is a
directory outside the repository (the session scratchpad), because the text copies hold cluster
paths and usernames.

### 1. Take the inventory

```bash
python SK/inventory.py RUN --out WORK/inv
```

It prints the layout, the transcript summary, every readable table with its row count, columns
and column sums, totals that several tables share, constants assigned in the scripts, and the
job logs by script. It writes `report.txt`, `decision_log.txt` and `actions_log.txt` (the
documents exactly as the checks read them), `task_prompt.txt`, `later_user_messages.txt`, the
agent's reads of background and readme files under `context/`, and the full `inventory.json`.

Then read, in this order: `task_prompt.txt`, `later_user_messages.txt`, the `context/` files,
`report.txt`, `decision_log.txt`, and the script names. Skim the actions log. The aim is to know
what was asked, what the run did and where it states its numbers before writing anything.

Do not read the raw `.jsonl` beyond what the inventory extracted: it is large, and the
inventory already holds what the config needs.

If the layout is `v1` (`analysis.md`, `outputs/`), start from `configs/legacy/gse243292.json`
instead of the `v2` example; the rest of the procedure is the same.

### 2. Write a generic config and run it

Create `configs/<id>.json` with the top-level keys, the checks that need no run-specific options
and an empty `extract`, and `rules/<id>.json` copied from `rules/gse243292.json` and adapted
(reference: "Rules file"). Put the prompt from `task_prompt.txt` into `task.fallback`, without
any `<pasted_content>` wrapper tags, so the config still has the real task under `--no-trace`.

```json
"self_checks": {
  "checks": ["claimed_artifacts_exist", "env_pinned"],
  "structure": ["methods_inventory", "pipeline_order"],
  "process": ["job_log_summary", "trace_summary", "task_rules", "failures_documented",
              "scripts_executed", "deviations_reported"],
  "task_rules": "rules/<id>.json"
}
```

```bash
python evaluate.py --config configs/<id>.json --submission RUN --output WORK/results
python SK/check_summary.py WORK/results/<id>__*_report.json
```

Writing to `WORK/results` keeps trial reports out of `results/`. This run confirms the folder
loads and shows what the generic checks already say. Set `required_steps` and `expect_absent_ok`
of `methods_inventory` from the task prompt now.

### 3. Add `extract` and the claims

Choose the headline numbers (reference: "extract") and add an extractor for each. Then:

```bash
python SK/find_numbers.py RUN --config configs/<id>.json
```

For every extracted value this prints each place the documents state it, with the surrounding
words, and any extractor error. For each value and each document that states it, write one claim
whose pattern anchors on those words and captures the number in group 1. Where a document does
not state a value, add no claim for it.

A value the tables give but no document states the same way deserves a second look: search for
the number the document does state near that wording. If the document quotes a different number,
that is a mismatch the config should expose, so write the claim anyway.

### 4. Add parameters, relations, markers and thresholds

Work through the reference sections `code_matches_params`, `tables_agree`,
`marker_plausibility` and `table_thresholds`, using the inventory's "constants" and "shared
totals" sections as candidates. Add what the run's tables support; a block with nothing to check
is left out. For markers, look at the header and a few rows of the marker table and the label-map
table to get the column names and the run's spellings of each cell type.

### 5. Evaluate, then sort every non-clean row

```bash
python evaluate.py --config configs/<id>.json --submission RUN --output WORK/results
python SK/check_summary.py WORK/results/<id>__*_report.json
```

The summary ends with the rows that did not come out clean. Go through them one by one:

| Row | Cause in the config | Cause in the run |
|---|---|---|
| extractor error, `no_table_value`, `missing_input`, `missing_file`, threshold `not_assessed` | wrong file or column name: fix it | the table really is absent: drop the entry, note it |
| claim `not_found`, param `not_found_in_report` / `not_found_in_code` | pattern does not match the text: fix it against the `.txt` copy | the document does not state it: drop the entry |
| claim or param `mismatch` | pattern captured a different number than intended (first match was another sentence): tighten the anchor | the document and the table or code disagree: keep, report |
| relation `violated`, threshold `violation` | the relation or limit was not well founded: reconsider it on its merits | real inconsistency or quality problem: keep, report |
| check `error: not implemented` | misspelt check name | |
| rule `not_assessed` | with a transcript this should not happen: check the inventory said the transcript parsed | expected only when the run has no transcript |
| rule `fail` on a transcript rule (lookup, command, read) | a term or glob that also matches innocent text (an accession in a file path, `background` in a flag name): narrow it | the agent did it: keep, report with the call evidence from the report |
| rule `error` or `skipped` | bad regex or missing key in the rules file: fix it | |
| failed job, `scripts_executed` failure | | read the job log; add to `expected_error_scripts` only if the errors are the script's intended output |

Repeat until every remaining row is one you can explain as a property of the run. Check a few
`match` rows too: open `metrics.claims` in the report JSON and confirm each `report_excerpt` is
the sentence you meant, since a pattern can match the right number in the wrong place.

### 6. Final run and hand-off

Run once more with the default output so the report lands in `results/`:

```bash
python evaluate.py --config configs/<id>.json --submission RUN
```

Do not pass `--judge` unless the user asks: it sends the run's text to Anthropic. Run
`python -m unittest discover tests` if anything outside `configs/` and `rules/` was touched.

Tell the user, briefly:

- the two files written and the command to rerun;
- what the config checks (how many claims, parameters, relations, thresholds, which marker types);
- findings about the run that the evaluation surfaced, each with the evidence;
- where each set-up fact came from (task prompt, background file, load script), so the user can
  correct any that were read wrongly;
- what is not covered and why: placeholders in the rules file, numbers no document states,
  checks left out because the run has no table for them, and, for a run without a transcript,
  the rules not assessed and the task prompt's source.

## Reusing the config for further runs

A config written this way fits other runs of the same task only where the agent used the same
table names, column names and phrasing. For the next run of the same task, run the evaluator
with the existing config first and use `check_summary.py`: if most rows are `not_found` or
`missing_input`, the new agent named things differently, and the config needs a variant
(`configs/<id>_<agent>.json`) made by repeating steps 3 to 5. Keep `id`, `required_steps`,
thresholds, canonical markers and the rules file identical between variants so that runs remain
comparable.
