import json
import tomllib
from pathlib import Path

import jsonschema
import pytest

import rubric_to_toml as rt
import score_rubric as sr

REPO = Path(__file__).resolve().parents[2]
RESULTS = REPO / "papers" / "results"
RUBRICS = sorted(RESULTS.glob("*/*/rubric.md"))
SCHEMA = json.loads((RESULTS / "rubric.schema.json").read_text())

HEADER = "| id | Kind | Item | Expected | Tolerance | Weight | Source |\n|---|---|---|---|---|---|---|\n"


def rubric(*rows: str, notes: str = "") -> str:
    return "# Rubric: Test\n\nPreamble line one\nline two.\n\n" + HEADER + "\n".join(rows) + "\n\n" + notes


def test_pipes_inside_a_cell_stay_in_that_cell():
    text = rubric("| P8 | Param | Thresholds | FDR < 0.05 | |log2FC| 0.1–0.5 passes | 3 | step 1 |")
    row = rt.parse_markdown(text)["rows"][0]
    assert row["expected"] == "FDR < 0.05"
    assert row["tolerance"] == "|log2FC| 0.1–0.5 passes"


def test_escaped_pipe_is_unescaped():
    row = rt.parse_markdown(rubric(r"| T1 | Tool | A \| B | x | y | 1 | s |"))["rows"][0]
    assert row["item"] == "A | B"


def test_markers_become_fields_and_text_is_kept():
    text = rubric(
        "| T1 | Tool | Counting `[upstream]` | x | y | 1 | step 1 |",
        "| T2 | Tool | Thing | x | y | 1 | GT step 18 (branch) |",
        "| B1 | Result (branch) | Thing [paper≠code] | x | y | 2.5 | C: R1 |",
        "| P1 | Param | Heatmap `[branch-only]` | see [link](http://a) | y | 1 | s |",
    )
    rows = {r["id"]: r for r in rt.parse_markdown(text)["rows"]}
    assert rows["T1"]["upstream"] and not rows["T1"]["branch"]
    assert rows["T1"]["item"] == "Counting `[upstream]`"
    assert rows["T2"]["branch"]
    assert rows["B1"]["kind"] == "Result"
    assert rows["B1"]["kind_note"] == "(branch)" and rows["B1"]["branch"]
    assert rows["B1"]["tags"] == ["paper≠code"] and rows["B1"]["weight"] == 2.5
    assert rows["P1"]["branch"] and rows["P1"]["tags"] == ["branch-only"]


def test_notes_keep_continuation_lines():
    notes = "Notes:\n- First note\n  continued\n- Second\n"
    doc = rt.parse_markdown(rubric("| T1 | Tool | a | b | c | 1 | s |", notes=notes))
    assert doc["notes"] == ["First note\n  continued", "Second"]
    assert doc["preamble"] == ["Preamble line one line two."]


@pytest.mark.parametrize(
    "row, message",
    [
        ("| T1 | Tool | a | b | c | 1 |", "cells"),
        ("| T1 | Method | a | b | c | 1 | s |", "kind"),
        ("| T1 | Tool | a | b | c | heavy | s |", "weight"),
    ],
)
def test_malformed_rows_are_refused(row, message):
    with pytest.raises(rt.RubricError, match=message):
        rt.parse_markdown(rubric(row))


def test_duplicate_ids_are_refused():
    with pytest.raises(rt.RubricError, match="duplicate"):
        rt.parse_markdown(rubric("| T1 | Tool | a | b | c | 1 | s |", "| T1 | Tool | a | b | c | 1 | s |"))


@pytest.mark.parametrize("md", RUBRICS, ids=lambda p: p.parent.name)
def test_benchmark_toml_is_current_valid_and_complete(md):
    toml_path = md.with_suffix(".toml")
    assert toml_path.read_text() == rt.convert(md), "re-run evaluation/rubric_to_toml.py"
    doc = tomllib.loads(toml_path.read_text())
    jsonschema.validate(doc, SCHEMA)
    assert [r["id"] for r in doc["rows"]] == [r["id"] for r in sr.parse_rubric(md.read_text())]


def test_check_mode_reports_a_stale_file(tmp_path, capsys):
    md = tmp_path / "rubric.md"
    md.write_text(rubric("| T1 | Tool | a | b | c | 1 | s |"))
    assert rt.main([str(md), "--check"]) == 1
    assert rt.main([str(md)]) == 0
    assert rt.main([str(md), "--check"]) == 0
