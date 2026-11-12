"""Rubric tables, the verdicts a judge may give on them, and the checks a judge's answer must pass."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass

from cdc_eval.model import ScoreItem

PAPER_ROW = re.compile(r"^\|\s*[A-Z]+\d+\s*\|")
NEEDS_EVIDENCE = ("full", "pass", "half")
# Rubrics do not say what a pass is worth relative to the exact method; 0.75 is the harness default.
PASS_POINTS = 0.75


@dataclass(frozen=True)
class Marking:
    """Rows to mark and what each verdict is worth; a verdict worth None leaves the row out of the score."""

    rows: tuple[dict, ...]
    points: dict[str, float | None]

    def worth(self, row: dict, verdict: str) -> float | None:
        # Branch rows count only when attempted.
        if row.get("branch") and verdict == "not_attempted":
            return None
        return self.points[verdict]


def _cells(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def parse_rubric(text: str) -> list[dict]:
    """Rows of a `papers/results/*/rubric.md` table."""
    rows = []
    for line in text.splitlines():
        if not PAPER_ROW.match(line):
            continue
        cells = _cells(line)
        if len(cells) < 7:
            raise ValueError(f"rubric row has {len(cells)} cells, expected 7: {line[:80]}")
        # A literal | inside a cell can only be in the free-text columns; give the surplus to Expected.
        rows.append(
            {
                "id": cells[0],
                "kind": cells[1].split()[0],
                "item": cells[2],
                "expected": " | ".join(cells[3:-3]).strip(),
                "tolerance": cells[-3],
                "weight": float(cells[-2]),
                "source": cells[-1],
                "branch": "(branch)" in cells[1] + cells[2],
            }
        )
    if not rows:
        raise ValueError("no rubric rows found")
    return rows


def rubric_notes(text: str) -> str:
    """The rubric's text outside its table, which carries scoring rules that apply to several rows."""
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
    if verdict in NEEDS_EVIDENCE and not str(answer_row.get("evidence") or "").strip():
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
