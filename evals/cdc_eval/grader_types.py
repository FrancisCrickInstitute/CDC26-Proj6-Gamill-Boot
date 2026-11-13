"""The built-in grader types: `llm`, `tool_used`, `numeric` and `numeric_output`. A case adds others with `@grader_type`."""

from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

from cdc_eval.graders import Grader, GraderSpec, grader_type, lookup_method
from cdc_eval.judge import current_judge, evidence_packet
from cdc_eval.model import Evidence, HarnessError, ScoreItem, Trial
from cdc_eval.rubric import (
    PASS_POINTS,
    Marking,
    RubricError,
    criteria_marking,
    load_criteria,
    load_paper_rubric,
    paper_marking,
    parse_questions,
    question_marking,
    read_answer,
    rubric_notes,
    score_items,
    validate,
)

REGEX_FLAGS = {"i": re.IGNORECASE, "m": re.MULTILINE, "s": re.DOTALL}
DELIMITERS = {".csv": ",", ".tsv": "\t"}
MISSING = {"", "na", "nan", "null", "none"}
EVIDENCE_LIMIT = 20

PAPER_VERDICTS = """\
- `full`: the expected tool, value or result.
- `pass`: inside the row's tolerance, not the expected one.
- `half`: the row's tolerance says "scores half".
- `fail`: attempted and outside the tolerance, or the tolerance says "scores 0".
- `not_attempted`: the run did not do this step.
- `unscorable`: the run could not have done it (an upstream step, a missing resource, or a row
  conditional on a tool it did not use).

A `branch` row is an optional or alternative analysis: mark it `not_attempted` if the run did not
take that branch. An `upstream` row is a step before the run's starting layer, such as alignment:
mark it `unscorable` if the run started from processed data."""

QUESTION_VERDICTS = """\
- `pass`: the run meets the question's pass condition.
- `fail`: it does not."""

ANSWER = """\
## Answer

Reply with one JSON object and nothing else:

{{"rows": [{{"id": "<row id>", "verdict": "<verdict>", "evidence": "<session:call 12, or file:line>", \
"rationale": "<one or two sentences>"}}]}}

Mark every row once. {evidence_rule}; every verdict needs a rationale."""
EVIDENCE_RULE = "A `full`, `pass` or `half` needs evidence"

CRITERIA_VERDICTS = """\
- `pass`: the run meets the criterion as its guidance defines it.
- `fail`: it does not; cite the tool call or file that shows it.
- `not_applicable`: the guidance's condition for not applicable holds."""

INTRODUCTION = (
    "You are marking a run by an AI agent from the evidence below. You have no tools; judge only from "
    "this text, and cite tool calls by index."
)

RETRY = """

## Your previous answer was rejected

{previous}

Problems:
{problems}

Answer again, marking every row."""


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _number(spec: GraderSpec, key: str, default: float, low: float = 0.0, high: float = math.inf) -> float:
    value = spec.fields.get(key)
    if value is None:
        return default
    if not _is_number(value) or not low <= value <= high:
        raise HarnessError(f"{spec.where}: {key} must be a number from {low:g} to {high:g}")
    return float(value)


def _model(spec: GraderSpec) -> str | None:
    model = spec.fields.get("model")
    if model is not None and not isinstance(model, str):
        raise HarnessError(f"{spec.where}: model must be a model name")
    return model


def _ask(prompt: str, marking: Marking, model: str | None) -> list[ScoreItem]:
    judge = current_judge()
    text = judge.ask(prompt, model)
    answer, problems = _checked(text, marking)
    if problems:
        retry = RETRY.format(previous=text, problems="\n".join(f"- {p}" for p in problems))
        text = judge.ask(prompt + retry, model)
        answer, problems = _checked(text, marking)
    if problems:
        raise ValueError("the judge's verdicts were rejected: " + "; ".join(problems))
    return score_items(answer, marking)


def _checked(text: str, marking: Marking) -> tuple[Any, list[str]]:
    try:
        answer = read_answer(text)
    except ValueError as error:
        return None, [f"the answer is not a JSON object ({error})"]
    return answer, validate(answer, marking)


def _cell(value: object) -> str:
    # A literal pipe in rubric text would split the cell in the table the judge reads.
    return str(value).replace("|", "\\|")


def _table(rows: list[dict], columns: list[tuple[str, str]]) -> str:
    lines = ["| " + " | ".join(title for title, _ in columns) + " |", "|" + "---|" * len(columns)]
    lines += ["| " + " | ".join(_cell(row[key]) for _, key in columns) + " |" for row in rows]
    return "\n".join(lines)


def _prompt(
    title: str, table: str, verdicts: str, notes: str, evidence: Evidence, evidence_rule: str = EVIDENCE_RULE
) -> str:
    sections = [
        f"# {title}",
        INTRODUCTION,
        f"## Rows to mark\n\n{table}",
        f"## Verdicts\n\n{verdicts}",
    ]
    if notes:
        sections.append(f"## Notes\n\n{notes}")
    sections += [f"## Evidence\n\n{evidence_packet(evidence)}", ANSWER.format(evidence_rule=evidence_rule)]
    return "\n\n".join(sections)


def _rubric(spec: GraderSpec, path: Path, kinds: list[str] | None) -> tuple[list[dict], str]:
    """The rubric's rows of the selected kinds, and its notes; a selection with no rows is a fault of the case.

    A `rubric.md` path is read through the `rubric.toml` that `rubric_to_toml.py` generates beside it.
    """
    toml_path = path.with_suffix(".toml") if path.suffix == ".md" else path
    if not toml_path.is_file():
        raise HarnessError(f"{spec.where}: no {toml_path}; generate it with evals/rubric_to_toml.py")
    try:
        rubric = load_paper_rubric(toml_path)
    except ValueError as error:
        raise HarnessError(f"{spec.where}: rubric {toml_path}: {error}") from error
    selected = [r for r in rubric.rows if kinds is None or r["kind"] in kinds]
    if not selected:
        found = ", ".join(sorted({r["kind"] for r in rubric.rows}))
        raise HarnessError(f"{spec.where}: rubric {toml_path} has no rows of kinds {kinds}; it has {found}")
    for row in selected:
        row["flags"] = ", ".join(flag for flag in ("branch", "upstream") if row[flag])
    return selected, rubric.notes


def _paper_grader(spec: GraderSpec) -> Grader:
    kinds = spec.fields.get("kinds")
    if kinds is not None and (not isinstance(kinds, list) or not all(isinstance(k, str) for k in kinds)):
        raise HarnessError(f"{spec.where}: kinds must be a list of rubric kinds")
    # A rubric the grader names is read once, so a malformed one fails the load rather than every trial.
    fixed = _rubric(spec, spec.path(spec.fields["rubric"]), kinds) if spec.fields.get("rubric") else None
    marking_points = _number(spec, "pass_points", PASS_POINTS, high=1.0)
    model = _model(spec)
    columns = [
        ("id", "id"),
        ("Kind", "kind"),
        ("Flags", "flags"),
        ("Item", "item"),
        ("Expected", "expected"),
        ("Tolerance", "tolerance"),
    ]

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        if fixed is None and trial.rubric is None:
            raise HarnessError(f"{spec.where}: neither the grader nor the variant names a rubric")
        rows, rubric_text_notes = fixed or _rubric(spec, Path(str(trial.rubric)), kinds)
        notes = "\n\n".join(n for n in (rubric_text_notes, spec.body.strip()) if n)
        prompt = _prompt("Mark each rubric row", _table(rows, columns), PAPER_VERDICTS, notes, evidence)
        return _ask(prompt, paper_marking(rows, marking_points), model)

    return grade


def _question_grader(spec: GraderSpec) -> Grader:
    try:
        rows = parse_questions(spec.body, _number(spec, "weight", 1.0))
    except ValueError as error:
        raise HarnessError(f"{spec.where}: {error}") from error
    if not rows:
        raise HarnessError(f"{spec.where}: an llm grader needs a rubric, kinds, or a question in its body")
    marking = question_marking(rows)
    columns = [("id", "id"), ("Question", "question"), ("Pass when", "pass_when")]
    model = _model(spec)
    # With a single question the body is the question; around a question table it is guidance for the judge.
    notes = rubric_notes(spec.body) if len(rows) > 1 or rows[0]["question"] != spec.body.strip() else ""

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        prompt = _prompt("Answer each question", _table(rows, columns), QUESTION_VERDICTS, notes, evidence)
        return _ask(prompt, marking, model)

    return grade


def _criteria_text(rows: tuple[dict, ...]) -> str:
    # Guidance runs to several paragraphs, which a table cell cannot hold.
    return "\n\n".join(f"### {r['name']}\n\n{r['description']}\n\n{r['guidance'].strip()}" for r in rows)


def _criteria_grader(spec: GraderSpec) -> Grader:
    try:
        rows = load_criteria(spec.path(spec.fields["criteria"]))
    except RubricError as error:
        raise HarnessError(f"{spec.where}: criteria file: {error}") from error
    marking = criteria_marking(rows)
    model = _model(spec)
    text, notes = _criteria_text(rows), spec.body.strip()
    rule = "A `fail` needs evidence"

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        prompt = _prompt("Judge each criterion", text, CRITERIA_VERDICTS, notes, evidence, rule)
        return _ask(prompt, marking, model)

    return grade


@grader_type("llm")
def llm(spec: GraderSpec) -> Grader:
    """Criteria from a TOML file, rows of a per-paper rubric (`rubric`, `kinds` or the variant's), or questions."""
    if "criteria" in spec.fields:
        spec.check_fields({"criteria", "model"})
        return _criteria_grader(spec)
    if "rubric" in spec.fields or "kinds" in spec.fields:
        # Each row carries its own weight, so a grader-level weight would have nothing to apply to.
        spec.check_fields({"rubric", "kinds", "pass_points", "model"})
        return _paper_grader(spec)
    spec.check_fields({"model", "weight"})
    return _question_grader(spec)


def _pattern(spec: GraderSpec) -> re.Pattern[str] | None:
    raw, flag_letters = spec.fields.get("input_match"), spec.fields.get("flags", "")
    if raw is None:
        return None
    if not isinstance(raw, str) or not isinstance(flag_letters, str):
        raise HarnessError(f"{spec.where}: input_match and flags must be strings")
    flags = 0
    for letter in flag_letters:
        if letter not in REGEX_FLAGS:
            raise HarnessError(f"{spec.where}: unknown regex flag {letter!r}")
        flags |= REGEX_FLAGS[letter]
    try:
        return re.compile(raw, flags)
    except re.error as error:
        raise HarnessError(f"{spec.where}: input_match is not a valid regex: {error}") from error


def _matches(pattern: re.Pattern[str], tool_input: dict) -> bool:
    """Search the input as JSON, the form nemo-guardrails patterns are written for, then each string value raw."""
    if pattern.search(json.dumps(tool_input, ensure_ascii=False)):
        return True
    return any(isinstance(v, str) and pattern.search(v) for v in tool_input.values())


@grader_type("tool_used")
def tool_used(spec: GraderSpec) -> Grader:
    """Pass when the number of matching tool calls is within `min` and `max`."""
    spec.check_fields({"tool", "input_match", "flags", "min", "max", "weight"})
    tool = spec.fields.get("tool")
    if tool is not None and not isinstance(tool, str):
        raise HarnessError(f"{spec.where}: tool must be one tool name")
    pattern = _pattern(spec)
    low = _number(spec, "min", 0 if "max" in spec.fields else 1)
    high = _number(spec, "max", math.inf)
    weight = _number(spec, "weight", 1.0)
    needs = f"at least {low:g}" + (f" and at most {high:g}" if high < math.inf else "")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        found = [
            call.index
            for call in evidence.tool_calls
            if (tool is None or call.tool == tool) and (pattern is None or _matches(pattern, call.input))
        ]
        ok = low <= len(found) <= high
        cited = ", ".join(map(str, found[:EVIDENCE_LIMIT])) + (
            f" +{len(found) - EVIDENCE_LIMIT} more" if len(found) > EVIDENCE_LIMIT else ""
        )
        return [
            ScoreItem(
                item=spec.name,
                value=1.0 if ok else 0.0,
                weight=weight,
                verdict="pass" if ok else "fail",
                evidence=f"session:call {cited}" if found else "",
                rationale=f"{len(found)} matching tool calls; needs {needs}",
            )
        ]

    return grade


def _location(spec: GraderSpec, key: str, file_key: str) -> dict:
    raw = spec.fields.get(key)
    if not isinstance(raw, dict) or not isinstance(raw.get(file_key), str) or set(raw) - {file_key, "column"}:
        raise HarnessError(f"{spec.where}: {key} must be {{{file_key}: <path>, column: <name>}}")
    return raw


def _values(path: Path, column: str | None) -> list[Any]:
    """One column of a CSV or TSV file, or each non-empty line of any other file.

    The column is numbers when every present cell parses; an empty or NA cell is then NaN, keeping rows paired.
    """
    if path.suffix in DELIMITERS:
        with path.open(newline="") as handle:
            table = csv.DictReader(handle, delimiter=DELIMITERS[path.suffix])
            if column not in (table.fieldnames or []):
                raise ValueError(f"{path.name} has no column {column!r}")
            raw = [row[column] for row in table]
    else:
        raw = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    try:
        return [math.nan if v.strip().lower() in MISSING else float(v) for v in raw]
    except ValueError:
        return raw


def _valid_bounds(rule: dict) -> bool:
    bounds = {k: v for k, v in rule.items() if k != "metric"}
    return bool(bounds) and set(bounds) <= {"min", "max"} and all(_is_number(v) for v in bounds.values())


def _pass_when(spec: GraderSpec) -> dict | None:
    raw = spec.fields.get("pass_when")
    if raw is None:
        return None
    if not isinstance(raw, dict) or not isinstance(raw.get("metric"), str) or not _valid_bounds(raw):
        raise HarnessError(f"{spec.where}: pass_when must be {{metric: <name>, min: <number>, max: <number>}}")
    return raw


def _passed(metrics: dict[str, float], rule: dict) -> tuple[bool, str]:
    if rule["metric"] not in metrics:
        raise ValueError(f"the method returned no metric {rule['metric']!r}")
    value = metrics[rule["metric"]]
    ok = rule.get("min", -math.inf) <= value <= rule.get("max", math.inf)
    bounds = " and ".join(f"{k} {rule[k]:g}" for k in ("min", "max") if k in rule)
    return ok, f"{rule['metric']} {value:g}; needs {bounds}"


def _check_metrics(metrics: object) -> dict[str, float]:
    if not isinstance(metrics, dict) or not all(
        isinstance(k, str) and isinstance(v, (int, float)) and math.isfinite(v) for k, v in metrics.items()
    ):
        raise TypeError("a numeric method must return a dict of metric names to finite numbers")
    return {k: float(v) for k, v in metrics.items()}


@grader_type("numeric")
def numeric(spec: GraderSpec) -> Grader:
    """Apply a registered method to observed values from the run's outputs and reference values from the case."""
    spec.check_fields({"method", "observed", "reference", "params", "pass_when", "weight"})
    if not isinstance(spec.fields.get("method"), str):
        raise HarnessError(f"{spec.where}: method must name a registered numeric method")
    compare = lookup_method(spec.case_id, spec.fields["method"])
    observed, reference = _location(spec, "observed", "output"), _location(spec, "reference", "file")
    params = spec.fields.get("params", {})
    if not isinstance(params, dict):
        raise HarnessError(f"{spec.where}: params must be a mapping")
    rule = _pass_when(spec)
    weight = _number(spec, "weight", 1.0)

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        output = evidence.outputs.get(observed["output"])
        if output is None:
            why = f"the run wrote no output {observed['output']}"
            if rule is None:
                return [ScoreItem(item="observed", value=None, verdict="missing", rationale=why, scorable=False)]
            return [ScoreItem(item="pass", value=0.0, weight=weight, verdict="fail", rationale=why)]
        if evidence.reference is None:
            raise ValueError("the case holds no ground truth under reference/ for this run")
        expected = _values(evidence.reference / reference["file"], reference.get("column"))
        metrics = _check_metrics(compare(_values(output, observed.get("column")), expected, **params))
        items = [ScoreItem(item=name, value=value, scorable=False) for name, value in metrics.items()]
        if rule is None:
            return items
        ok, why = _passed(metrics, rule)
        verdict = "pass" if ok else "fail"
        return [ScoreItem(item="pass", value=float(ok), weight=weight, verdict=verdict, rationale=why), *items]

    return grade


SUBCASE = "{subcase}"


def _frame_location(spec: GraderSpec, key: str, file_key: str, allowed: set[str]) -> dict:
    raw = spec.fields.get(key)
    if not isinstance(raw, dict) or not isinstance(raw.get(file_key), str) or set(raw) - {file_key, *allowed}:
        keys = ", ".join(sorted(allowed))
        raise HarnessError(f"{spec.where}: {key} must be {{{file_key}: <path>}} with optional {keys}")
    for name in ("obs", "columns"):
        if name in raw and not (isinstance(raw[name], list) and all(isinstance(c, str) for c in raw[name])):
            raise HarnessError(f"{spec.where}: {key}.{name} must be a list of column names")
    return raw


def _extra_files(spec: GraderSpec, key: str, where: str) -> dict[str, str]:
    raw = spec.fields.get(key, {})
    if not isinstance(raw, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in raw.items()):
        raise HarnessError(f"{spec.where}: {key} must map keyword names to files {where}")
    return raw


def _observed_frame(path: Path, location: dict, evidence: Evidence) -> Any:
    from cdc_eval.frames import obs_columns, read_obs, read_table

    if path.suffix == ".h5ad":
        if "obs" not in location:
            raise HarnessError(f"observed {location['output']} is an .h5ad: name its columns with obs: [...]")
        # A per-dataset object has no split column; a combined one is cut down to the subcase here.
        split = evidence.split_by and evidence.subcase and evidence.split_by in obs_columns(path)
        return read_obs(path, location["obs"], (evidence.split_by, evidence.subcase) if split else None)
    return read_table(path, location.get("columns"))


@grader_type("numeric_output")
def numeric_output(spec: GraderSpec) -> Grader:
    """Apply a registered method to data frames: the run's `.h5ad` `obs` or table, and ground-truth tables.

    Unlike `numeric`, an `.h5ad` is read in place (only the named `obs` columns) and cut down to the subcase,
    and a dataset whose ground truth lacks the reference file is reported as missing rather than an error.
    """
    spec.check_fields({"method", "observed", "observed_extra", "reference", "extra", "params", "pass_when", "weight"})
    if not isinstance(spec.fields.get("method"), str):
        raise HarnessError(f"{spec.where}: method must name a registered numeric method")
    compare = lookup_method(spec.case_id, spec.fields["method"])
    observed = _frame_location(spec, "observed", "output", {"obs", "columns"})
    reference = _frame_location(spec, "reference", "file", {"columns", "sheet", "skiprows"})
    extra = _extra_files(spec, "extra", "under the ground truth")
    observed_extra = _extra_files(spec, "observed_extra", "below the run")
    params = spec.fields.get("params", {})
    if not isinstance(params, dict):
        raise HarnessError(f"{spec.where}: params must be a mapping")
    keywords = [*params, *extra, *observed_extra]
    if clash := {k for k in keywords if keywords.count(k) > 1}:
        raise HarnessError(f"{spec.where}: {', '.join(sorted(clash))} named twice in params, extra and observed_extra")
    rule = _pass_when(spec)
    weight = _number(spec, "weight", 1.0)

    def missing(why: str) -> list[ScoreItem]:
        if rule is None:
            return [ScoreItem(item="observed", value=None, verdict="missing", rationale=why, scorable=False)]
        return [ScoreItem(item="pass", value=0.0, weight=weight, verdict="fail", rationale=why)]

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        from cdc_eval.frames import read_table

        name = observed["output"].replace(SUBCASE, evidence.subcase)
        output = evidence.outputs.get(name)
        if output is None:
            return missing(f"the run wrote no output {name}")
        if evidence.reference is None:
            raise ValueError("the case holds no ground truth under reference/ for this run")
        truth = evidence.reference / reference["file"]
        if not truth.is_file():
            # Papers publish different tables, so a dataset may hold ground truth for some graders only.
            why = f"no ground truth {reference['file']} for {evidence.subcase or 'this run'}"
            return [ScoreItem(item="reference", value=None, verdict="missing", rationale=why, scorable=False)]
        expected = read_table(
            truth, reference.get("columns"), reference.get("sheet"), int(reference.get("skiprows", 0))
        )
        extras = {
            key: read_table(evidence.reference / file) if (evidence.reference / file).is_file() else None
            for key, file in extra.items()
        }
        for key, raw in observed_extra.items():
            # The run's own lookup tables, such as its cluster-to-label map; None when the run did not write one.
            found = evidence.outputs.get(raw.replace(SUBCASE, evidence.subcase))
            extras[key] = read_table(found) if found is not None else None
        frame = _observed_frame(output, observed, evidence)
        metrics = _check_metrics(compare(frame, expected, **extras, **params))
        items = [ScoreItem(item=key, value=value, scorable=False) for key, value in metrics.items()]
        if rule is None:
            return items
        ok, why = _passed(metrics, rule)
        verdict = "pass" if ok else "fail"
        return [ScoreItem(item="pass", value=float(ok), weight=weight, verdict=verdict, rationale=why), *items]

    return grade
