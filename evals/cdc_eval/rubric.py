"""Rubric tables, the verdicts a judge may give on them, and the checks a judge's answer must pass."""

from __future__ import annotations

import json
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

from cdc_eval.model import ScoreItem

KINDS = ("Tool", "Param", "Result", "Conclusion")
ROW_TEXT = ("id", "kind", "item", "expected", "tolerance", "source")
ROW_FLAGS = ("branch", "upstream")
ROW_ID = re.compile(r"^[A-Z]+[0-9]+$")
NEEDS_EVIDENCE = ("full", "pass", "half")
# A citation the judge was asked for: `session:call <index>` or `<file>:<line>`.
CITATION = re.compile(r"session:call \d+|[^\s:]+:\d+")
# Rubrics do not say what a pass is worth relative to the exact method; 0.75 is the harness default.
PASS_POINTS = 0.75


@dataclass(frozen=True)
class Marking:
    """Rows to mark and what each verdict is worth; a verdict worth None leaves the row out of the score."""

    rows: tuple[dict, ...]
    points: dict[str, float | None]
    needs_evidence: tuple[str, ...] = NEEDS_EVIDENCE

    def worth(self, row: dict, verdict: str) -> float | None:
        # Branch rows count only when attempted.
        if row.get("branch") and verdict == "not_attempted":
            return None
        return self.points[verdict]


def _cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


class RubricError(ValueError):
    """A rubric TOML that does not follow `papers/results/rubric.schema.json`."""


@dataclass(frozen=True)
class PaperRubric:
    """A `papers/results/*/rubric.toml`, laid out by `papers/results/rubric.schema.json`."""

    title: str
    rows: tuple[dict, ...]
    # The preamble and the notes after the table, which carry scoring rules that apply to several rows.
    notes: str


def _paper_row(row: object, index: int) -> dict:
    if not isinstance(row, dict):
        raise RubricError(f"row {index + 1} is not a table")
    where = row.get("id", f"row {index + 1}")
    for key in ROW_TEXT:
        if not isinstance(row.get(key), str):
            raise RubricError(f"{where}: {key} must be a string")
    for key in ROW_FLAGS:
        if not isinstance(row.get(key), bool):
            raise RubricError(f"{where}: {key} must be true or false")
    if not ROW_ID.match(row["id"]):
        raise RubricError(f"{where}: id must be capital letters then digits")
    if row["kind"] not in KINDS:
        raise RubricError(f"{where}: kind {row['kind']!r} is not one of {', '.join(KINDS)}")
    weight = row.get("weight")
    if isinstance(weight, bool) or not isinstance(weight, (int, float)) or not weight > 0:
        raise RubricError(f"{where}: weight must be a number above 0")
    return {**row, "weight": float(weight)}


def load_paper_rubric(path: Path) -> PaperRubric:
    """Read and check a rubric TOML; any fault in it is a RubricError naming the row."""
    try:
        data = tomllib.loads(path.read_text())
    except tomllib.TOMLDecodeError as error:
        raise RubricError(f"not valid TOML: {error}") from error
    rows = data.get("rows")
    if not isinstance(rows, list) or not rows:
        raise RubricError("no [[rows]]")
    checked = [_paper_row(row, i) for i, row in enumerate(rows)]
    ids = [r["id"] for r in checked]
    if len(set(ids)) < len(ids):
        raise RubricError(f"duplicate row ids: {sorted({i for i in ids if ids.count(i) > 1})}")
    preamble, notes = data.get("preamble", []), data.get("notes", [])
    if not all(isinstance(x, list) and all(isinstance(s, str) for s in x) for x in (preamble, notes)):
        raise RubricError("preamble and notes must be lists of strings")
    text = "\n\n".join([*preamble, "\n".join(f"- {n}" for n in notes)]).strip()
    return PaperRubric(str(data.get("title", "")), tuple(checked), text)


def rubric_notes(text: str) -> str:
    """A grader body's text outside its question table: guidance for the judge."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("|")).strip()


def paper_marking(rows: list[dict], pass_points: float = PASS_POINTS) -> Marking:
    points: dict[str, float | None] = {
        "full": 1.0,
        "pass": pass_points,
        "half": 0.5,
        "fail": 0.0,
        "not_attempted": 0.0,
        "unscorable": None,
    }
    return Marking(tuple(rows), points)


def _question(header: list[str], line: str, weight: float) -> dict:
    cells = _cells(line)
    if len(cells) != len(header):
        raise ValueError(f"question row has {len(cells)} cells, expected {len(header)}: {line[:80]}")
    named = dict(zip(header, cells, strict=True))
    return {
        "id": named["id"],
        "question": named["question"],
        "pass_when": named.get("pass when", ""),
        "weight": float(named["weight"]) if named.get("weight") else weight,
    }


def parse_questions(body: str, weight: float) -> list[dict]:
    """Rows of a `| id | Question | Pass when | Weight |` table, or the whole body as question Q1.

    Only a table headed `id | Question` is read as questions; any other table is part of a single question.
    """
    lines = [line for line in body.splitlines() if line.lstrip().startswith("|")]
    header = [c.lower() for c in _cells(lines[0])] if lines else []
    if header[:2] != ["id", "question"]:
        return [{"id": "Q1", "question": body.strip(), "pass_when": "", "weight": weight}] if body.strip() else []
    rows = [_question(header, line, weight) for line in lines[2:]]
    ids = [r["id"] for r in rows]
    if len(set(ids)) < len(ids):
        raise ValueError("question ids must be unique")
    return rows


CRITERION_TEXT = ("name", "description", "guidance")


def _criterion(raw: object, index: int) -> dict:
    if not isinstance(raw, dict):
        raise RubricError(f"criterion {index + 1} is not a table")
    where = raw.get("name", f"criterion {index + 1}")
    for key in CRITERION_TEXT:
        if not isinstance(raw.get(key), str) or not raw[key].strip():
            raise RubricError(f"{where}: {key} must be a non-empty string")
    weight = raw.get("weight", 1.0)
    if isinstance(weight, bool) or not isinstance(weight, (int, float)) or not weight > 0:
        raise RubricError(f"{where}: weight must be a number above 0")
    return {**raw, "id": raw["name"], "weight": float(weight)}


def load_criteria(path: Path) -> tuple[dict, ...]:
    """The `[[criteria]]` tables of a TOML file, each with `name`, `description`, `guidance` and an optional weight."""
    try:
        data = tomllib.loads(path.read_text())
    except tomllib.TOMLDecodeError as error:
        raise RubricError(f"not valid TOML: {error}") from error
    raw = data.get("criteria")
    if not isinstance(raw, list) or not raw:
        raise RubricError("no [[criteria]]")
    rows = tuple(_criterion(item, i) for i, item in enumerate(raw))
    names = [r["name"] for r in rows]
    if len(set(names)) < len(names):
        raise RubricError(f"duplicate criterion names: {sorted({n for n in names if names.count(n) > 1})}")
    return rows


def criteria_marking(rows: tuple[dict, ...]) -> Marking:
    # A failed criterion is a finding against the run, so it is the verdict that must cite the evidence.
    return Marking(rows, {"pass": 1.0, "fail": 0.0, "not_applicable": None}, needs_evidence=("fail",))


def question_marking(rows: list[dict]) -> Marking:
    return Marking(tuple(rows), {"pass": 1.0, "fail": 0.0})


def read_answer(text: str) -> object:
    """The JSON object in a judge's answer, which may be wrapped in prose or a code fence."""
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("the answer holds no JSON object")
    return json.loads(text[start : end + 1])


def _row_problems(answer_row: dict, marking: Marking) -> list[str]:
    row_id, verdict = answer_row.get("id"), answer_row.get("verdict")
    if not isinstance(verdict, str) or verdict not in marking.points:
        return [f"{row_id}: verdict {verdict!r} is not one of {', '.join(marking.points)}"]
    problems = []
    if not str(answer_row.get("rationale") or "").strip():
        problems.append(f"{row_id}: no rationale")
    if verdict in marking.needs_evidence and not CITATION.search(str(answer_row.get("evidence") or "")):
        problems.append(f"{row_id}: {verdict} needs evidence (session:call index, or file:line)")
    return problems


def _answer_rows(answer: object) -> list[dict] | None:
    """The answer's rows, or None unless it is an object whose rows are objects with a string id."""
    if not isinstance(answer, dict) or not isinstance(answer.get("rows"), list):
        return None
    rows = answer["rows"]
    if not all(isinstance(r, dict) and isinstance(r.get("id"), str) for r in rows):
        return None
    return rows


def _coverage_problems(wanted: list[str], given: list[str]) -> list[str]:
    problems = [f"{i}: not a row to mark" for i in given if i not in wanted]
    problems += [f"{i}: marked more than once" for i in sorted({i for i in given if given.count(i) > 1})]
    return problems + [f"{i}: no verdict" for i in wanted if i not in given]


def validate(answer: object, marking: Marking) -> list[str]:
    """Problems that make a judge's answer unusable; an empty list means every row is marked once, with cause."""
    rows = _answer_rows(answer)
    if rows is None:
        return ['the answer must be an object with a "rows" list of objects, each with a string "id"']
    wanted = [r["id"] for r in marking.rows]
    problems = _coverage_problems(wanted, [r["id"] for r in rows])
    for answer_row in rows:
        if answer_row["id"] in wanted:
            problems += _row_problems(answer_row, marking)
    return problems


def score_items(answer: dict, marking: Marking) -> list[ScoreItem]:
    """One score item per row, from an answer that `validate` accepted."""
    by_id = {r["id"]: r for r in answer["rows"]}
    items = []
    for row in marking.rows:
        given = by_id[row["id"]]
        value = marking.worth(row, given["verdict"])
        items.append(
            ScoreItem(
                item=row["id"],
                value=value,
                weight=row["weight"],
                verdict=given["verdict"],
                evidence=str(given.get("evidence") or ""),
                rationale=str(given["rationale"]),
                scorable=value is not None,
            )
        )
    return items
