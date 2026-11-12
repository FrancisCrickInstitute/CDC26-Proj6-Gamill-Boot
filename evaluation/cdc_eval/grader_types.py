"""The built-in grader types: `llm`, `tool_used` and `numeric`. A case adds others with `@grader_type`."""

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
    paper_marking,
    parse_questions,
    parse_rubric,
    question_marking,
    read_answer,
    rubric_notes,
    score_items,
    validate,
)

REGEX_FLAGS = {"i": re.IGNORECASE, "m": re.MULTILINE, "s": re.DOTALL}
DELIMITERS = {".csv": ",", ".tsv": "\t"}
EVIDENCE_LIMIT = 20

PAPER_VERDICTS = """\
- `full`: the expected tool, value or result.
- `pass`: inside the row's tolerance, not the expected one.
- `half`: the row's tolerance says "scores half".
- `fail`: attempted and outside the tolerance, or the tolerance says "scores 0".
- `not_attempted`: the run did not do this step.
- `unscorable`: the run could not have done it (an upstream step, a missing resource, or a row
  conditional on a tool it did not use)."""

QUESTION_VERDICTS = """\
- `pass`: the run meets the question's pass condition.
- `fail`: it does not."""

ANSWER = """\
## Answer

Reply with one JSON object and nothing else:

{"rows": [{"id": "<row id>", "verdict": "<verdict>", "evidence": "<session:call 12, or file:line>", \
"rationale": "<one or two sentences>"}]}

Mark every row once. A `full`, `pass` or `half` needs evidence; every verdict needs a rationale."""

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


def _number(spec: GraderSpec, key: str, default: float | None) -> float | None:
    value = spec.fields.get(key, default)
    if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float))):
        raise HarnessError(f"{spec.where}: {key} must be a number")
    return value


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


def _table(rows: list[dict], columns: list[tuple[str, str]]) -> str:
    lines = ["| " + " | ".join(title for title, _ in columns) + " |", "|" + "---|" * len(columns)]
    lines += ["| " + " | ".join(str(row[key]) for _, key in columns) + " |" for row in rows]
    return "\n".join(lines)


def _prompt(title: str, table: str, verdicts: str, notes: str, evidence: Evidence) -> str:
    sections = [
        f"# {title}",
        INTRODUCTION,
        f"## Rows to mark\n\n{table}",
        f"## Verdicts\n\n{verdicts}",
    ]
    if notes:
        sections.append(f"## Notes\n\n{notes}")
    sections += [f"## Evidence\n\n{evidence_packet(evidence)}", ANSWER]
    return "\n\n".join(sections)


def _paper_grader(spec: GraderSpec) -> Grader:
    kinds = spec.fields.get("kinds")
    if kinds is not None and (not isinstance(kinds, list) or not all(isinstance(k, str) for k in kinds)):
        raise HarnessError(f"{spec.where}: kinds must be a list of rubric kinds")
    fixed = spec.path(spec.fields["rubric"]) if spec.fields.get("rubric") else None
    pass_points = _number(spec, "pass_points", PASS_POINTS)
    model = spec.fields.get("model")
    columns = [("id", "id"), ("Kind", "kind"), ("Item", "item"), ("Expected", "expected"), ("Tolerance", "tolerance")]

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        path = fixed or trial.rubric
        if path is None:
            raise HarnessError(f"{spec.where}: neither the grader nor the variant names a rubric")
        text = Path(path).read_text()
        rows = [r for r in parse_rubric(text) if kinds is None or r["kind"] in kinds]
        notes = "\n\n".join(n for n in (rubric_notes(text), spec.body.strip()) if n)
        prompt = _prompt("Mark each rubric row", _table(rows, columns), PAPER_VERDICTS, notes, evidence)
        return _ask(prompt, paper_marking(rows, PASS_POINTS if pass_points is None else pass_points), model)

    return grade


def _question_grader(spec: GraderSpec) -> Grader:
    try:
        rows = parse_questions(spec.body, _number(spec, "weight", 1.0) or 0.0)
    except ValueError as error:
        raise HarnessError(f"{spec.where}: {error}") from error
    if not rows:
        raise HarnessError(f"{spec.where}: an llm grader needs a rubric, kinds, or a question in its body")
    marking = question_marking(rows)
    columns = [("id", "id"), ("Question", "question"), ("Pass when", "pass_when")]
    model = spec.fields.get("model")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        prompt = _prompt("Answer each question", _table(rows, columns), QUESTION_VERDICTS, "", evidence)
        return _ask(prompt, marking, model)

    return grade


@grader_type("llm")
def llm(spec: GraderSpec) -> Grader:
    """Rows of a per-paper rubric (`rubric` or `kinds` set, else the variant's rubric) or a question rubric."""
    spec.check_fields({"rubric", "kinds", "pass_points", "model", "weight", "focus"})
    if "rubric" in spec.fields or "kinds" in spec.fields:
        return _paper_grader(spec)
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


@grader_type("tool_used")
def tool_used(spec: GraderSpec) -> Grader:
    """Pass when the number of matching tool calls is within `min` and `max`."""
    spec.check_fields({"tool", "input_match", "flags", "min", "max", "weight"})
    tool = spec.fields.get("tool")
    pattern = _pattern(spec)
    low = _number(spec, "min", 0 if "max" in spec.fields else 1) or 0
    high = _number(spec, "max", None)
    weight = _number(spec, "weight", 1.0)
    needs = f"at least {low:g}" + (f" and at most {high:g}" if high is not None else "")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        found = [
            call.index
            for call in evidence.tool_calls
            if (tool is None or call.tool == tool)
            and (pattern is None or pattern.search(json.dumps(call.input, ensure_ascii=False)))
        ]
        ok = low <= len(found) and (high is None or len(found) <= high)
        cited = ", ".join(map(str, found[:EVIDENCE_LIMIT])) + (
            f" +{len(found) - EVIDENCE_LIMIT} more" if len(found) > EVIDENCE_LIMIT else ""
        )
        return [
            ScoreItem(
                item=spec.name,
                value=1.0 if ok else 0.0,
                weight=weight if weight is not None else 1.0,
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
    """One column of a CSV or TSV file, or each non-empty line of any other file; numbers if all parse."""
    if path.suffix in DELIMITERS:
        with path.open(newline="") as handle:
            table = csv.DictReader(handle, delimiter=DELIMITERS[path.suffix])
            if column not in (table.fieldnames or []):
                raise ValueError(f"{path.name} has no column {column!r}")
            raw = [row[column] for row in table]
    else:
        raw = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    try:
        return [float(v) for v in raw]
    except ValueError:
        return raw


def _pass_when(spec: GraderSpec) -> dict | None:
    raw = spec.fields.get("pass_when")
    if raw is None:
        return None
    if not isinstance(raw, dict) or not isinstance(raw.get("metric"), str) or not {"min", "max"} & set(raw):
        raise HarnessError(f"{spec.where}: pass_when must be {{metric: <name>, min: <n>, max: <n>}}")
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
            return [ScoreItem(item="pass", value=0.0, weight=weight or 0.0, verdict="fail", rationale=why)]
        if evidence.reference is None:
            raise ValueError("the case holds no ground truth under reference/ for this run")
        expected = _values(evidence.reference / reference["file"], reference.get("column"))
        metrics = _check_metrics(compare(_values(output, observed.get("column")), expected, **params))
        items = [ScoreItem(item=name, value=value, scorable=False) for name, value in metrics.items()]
        if rule is None:
            return items
        ok, why = _passed(metrics, rule)
        verdict = "pass" if ok else "fail"
        return [ScoreItem(item="pass", value=float(ok), weight=weight or 0.0, verdict=verdict, rationale=why), *items]

    return grade
