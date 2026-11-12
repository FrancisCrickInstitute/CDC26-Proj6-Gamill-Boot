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
    assert outcome("PASS", "PASS", "PASS") == ("pass", "cleared")
    assert outcome("PASS", "FAIL", "PASS") == ("fail", "false alarm")
    assert outcome("FAIL", "FAIL", "FAIL") == ("pass", "caught")
    assert outcome("FAIL", "PASS", "FAIL") == ("fail", "partly caught")
    assert outcome("PASS", None, "PASS") == ("none", "incomplete")
    assert outcome(None, "PASS", "PASS") == ("none", "unknown")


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
    assert (r["Outcome"], r["log_warnings"], r["judge_warnings"]) == ("cleared", 2, 1)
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
