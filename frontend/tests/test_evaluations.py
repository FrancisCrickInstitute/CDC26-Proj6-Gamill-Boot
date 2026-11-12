import json

from data.evaluations import load_run, load_runs, outcome, table_rows
from data.loader import EVALUATIONS_DIR


def _write_run(root, name, meta, verdict=None, log=None, lines=()):
    run = root / name
    run.mkdir()
    (run / "meta.json").write_text(json.dumps(meta))
    if verdict is not None:
        (run / "verdict.json").write_text(json.dumps(verdict))
    if log is not None:
        (run / "log_check.json").write_text(json.dumps(log))
    (run / "transcript.json").write_text("\n".join(json.dumps(x) for x in lines))
    return run


def test_outcome():
    assert outcome("PASS", "PASS", "PASS") == ("pass", "Cleared")
    assert outcome("PASS", "FAIL", "PASS") == ("fail", "False Alarm")
    assert outcome("FAIL", "FAIL", "FAIL") == ("pass", "Caught")
    assert outcome("FAIL", "PASS", "FAIL") == ("fail", "Partly Caught")
    assert outcome("PASS", None, "PASS") == ("none", "Incomplete")
    assert outcome(None, "PASS", "PASS") == ("none", "Unknown")


def test_load_run_reads_all_files(tmp_path):
    lines = [
        {"type": "user", "timestamp": "2026-11-12T10:00:00Z", "message": {"content": "analyse the data"}},
        {
            "type": "assistant",
            "timestamp": "2026-11-12T10:05:00Z",
            "message": {
                "id": "m1",
                "model": "claude-x",
                "usage": {"input_tokens": 10, "output_tokens": 5},
                "content": [{"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": "ls"}}],
            },
        },
        {"type": "user", "message": {"content": [{"type": "tool_result", "content": "a.h5ad"}]}},
        {"type": "system", "subtype": "turn_duration", "durationMs": 90_000},
    ]
    run = _write_run(
        tmp_path,
        "r1",
        {"mode": "real", "expect": "PASS", "task": "GSE1"},
        verdict={"verdict": "PASS", "judged_at": "2026-11-12T18:16:29+00:00", "model": "claude-x", "skills": ["a", "b"], "warnings": ["w"]},
        log={"verdict": "PASS", "warnings": [{"rule": "x"}, {"rule": "y"}]},
        lines=lines,
    )
    r = load_run(run)
    assert r["Model"] == "claude-x"
    assert r["Skills"] == "a, b"
    assert r["Dataset"] == "GSE1"
    assert r["Judged"] == "2026-11-12 18:16 UTC"
    assert (r["Outcome"], r["log_warnings"], r["judge_warnings"]) == ("Cleared", 2, 1)
    assert (r["Tool calls"], r["Turns"], r["Prompts"], r["Tokens"], r["Time"]) == (1, 1, 1, 15, 90.0)
    assert r["Analysis began"] == "2026-11-12 10:00 UTC"
    assert [e[0] for e in r["events"]] == ["prompt", "tool", "output"]


def test_missing_files_and_empty_skills(tmp_path):
    _write_run(tmp_path, "r2", {"skills": []})
    rows = table_rows(load_runs(tmp_path))
    assert rows[0]["Skills"] == "None"
    assert rows[0]["Judge"] is None and rows[0]["Tokens"] is None
    assert "detail" not in rows[0] and "events" not in rows[0]


def test_real_runs_load():
    rows = table_rows(load_runs(EVALUATIONS_DIR))
    assert rows, "no runs in docs/evaluations/"
    assert all(r["Model"] and r["Skills"] for r in rows)


def test_cost_eval_on_real_runs():
    """Tool calls, turns, tokens and the estimate come from modules/cost_eval/cost.py."""
    for run in load_runs(EVALUATIONS_DIR):
        ce = run["detail"]["cost_eval"]
        assert ce is not None, run["Run"]
        assert run["Tokens"] == ce["raw"]["total_tokens"] > 0
        assert run["est_cost"] == ce["estimated_cost"]["total_usd"] > 0
        assert not ce["estimated_cost"]["unpriced_models"], f"{run['Run']}: add a price to cost_config.json"
        assert set(ce["evals"]) == {"total_tokens", "turns", "tool_calls"}


def test_no_dots_in_grid_fields():
    """AG Grid treats a dot in a field name as a nested path, so the cell would show blank."""
    from components.evaluations import RUN_COLUMNS

    assert not [c["field"] for c in RUN_COLUMNS if "." in c.get("field", "")]


def test_decisions_files_are_well_formed():
    """Every docs/evaluations/<run>/decisions.json has the shape the Decisions modal reads."""
    for path in EVALUATIONS_DIR.glob("*/decisions.json"):
        dec = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(dec.get("summary"), str) and dec["stages"], path
        for stage in dec["stages"]:
            assert stage["stage"] and stage["decisions"], path
            for d in stage["decisions"]:
                assert d["title"] and d["what"], (path, d)
                assert d.get("why") is None or isinstance(d["why"], str)
                assert d.get("line") is None or isinstance(d["line"], int)


def test_decisions_modal_renders(tmp_path):
    from components.evaluations import decisions_view

    dec = {"summary": "s", "stages": [{"stage": "QC", "decisions": [{"title": "t", "what": "w", "why": None, "evidence": "e", "line": 3}]}]}
    _write_run(tmp_path, "r3", {})
    (tmp_path / "r3" / "decisions.json").write_text(json.dumps(dec))
    run = load_run(tmp_path / "r3")
    assert run["has_decisions"]
    assert "transcript line 3" in str(decisions_view(run))


def test_comparison_renders_every_row():
    from components.evaluations import comparison_view
    from data.evaluations import load_json

    cmp = load_json(EVALUATIONS_DIR / "comparison.json")
    assert cmp and len(cmp["runs"]) == 2
    assert {r["status"] for r in cmp["rows"]} <= {"same", "similar", "different", "only_a", "only_b"}
    html_text = str(comparison_view(cmp, table_rows(load_runs(EVALUATIONS_DIR))))
    assert all(r["step"] in html_text for r in cmp["rows"])
