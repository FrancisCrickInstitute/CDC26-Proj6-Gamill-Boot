import json

from data.evaluations import load_run, load_runs, outcome, table_rows
from data.loader import MULTI_PAPER_DIR, SINGLE_PAPER_DIR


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
    rows = table_rows(load_runs(SINGLE_PAPER_DIR))
    assert rows, "no runs in docs/evaluations/"
    assert all(r["Model"] and r["Skills"] for r in rows)


def test_cost_eval_on_real_runs():
    """Tool calls, turns, tokens and the estimate come from modules/cost_eval/cost.py."""
    for run in load_runs(SINGLE_PAPER_DIR):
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
    for path in SINGLE_PAPER_DIR.glob("*/decisions.json"):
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

    cmp = load_json(SINGLE_PAPER_DIR / "comparison.json")
    assert cmp and len(cmp["runs"]) == 2
    assert {r["status"] for r in cmp["rows"]} <= {"same", "similar", "different", "only_a", "only_b"}
    html_text = str(comparison_view(cmp, table_rows(load_runs(SINGLE_PAPER_DIR))))
    assert all(r["step"] in html_text for r in cmp["rows"])


def test_split_sentences_keeps_code_whole():
    from components.evaluations import split_sentences

    text = "Labels were held out. It ran `adata.obs. Drop(cols)` once. Nothing else used them."
    assert split_sentences(text) == ["Labels were held out.", "It ran `adata.obs. Drop(cols)` once.", "Nothing else used them."]


def test_each_tab_reads_its_own_folder():
    """Single Paper reads docs/evaluations/single_paper/, Multi Paper reads docs/evaluations/multi_paper/."""
    for folder in (SINGLE_PAPER_DIR, MULTI_PAPER_DIR):
        runs = load_runs(folder)
        assert runs, f"no runs in {folder}"
        assert all((folder / r["Run"]).is_dir() for r in runs)


def test_umap_results(tmp_path):
    """A run with umap_integrated.parquet + metadata.parquet gets a Results button and a UMAP figure."""
    import pandas as pd

    from components.umap import OTHER_COLOUR, build_figure
    from data.results import colour_options, group_sizes, has_results, umap_frame

    run = _write_run(tmp_path, "r4", {})
    assert not has_results(run)
    ids = [f"c{i}" for i in range(6)]
    pd.DataFrame({"cell_id": ids, "UMAP_1": range(6), "UMAP_2": range(6)}).to_parquet(run / "umap_integrated.parquet")
    pd.DataFrame({"cell_id": ids, "cell_type": ["A", "A", "B", "B", "C", None]}).to_parquet(run / "metadata.parquet")
    assert has_results(run) and load_run(run)["has_results"]
    assert colour_options(run) == ["cell_type"]
    assert list(group_sizes(run, "cell_type").index[:2]) == ["A", "B"]
    df = umap_frame(run, "cell_type", None)
    assert len(df) == 6 and "Not recorded" in set(df["group"])
    fig = build_figure(df, ["A", "B"], labels=True)
    assert len(fig.data) == 1 + 2  # grey rest, two highlighted groups
    assert {a.text for a in fig.layout.annotations} == {"A", "B", "C", "Not recorded"}  # labels drawn above the dots
    every = build_figure(df, [], labels=False)  # nothing highlighted: every group has its own colour
    colours = {tr.name.split(" (")[0]: tr.marker.color for tr in every.data}
    assert set(colours) == {"A", "B", "C", "Not recorded"}
    assert len({colours[g] for g in "ABC"}) == 3 and colours["Not recorded"] == OTHER_COLOUR


def test_skills_report_sections():
    """The Skill Comparison tab finds all five sections in the report copied from the SKILLS branch."""
    from components.skills import REPORT_FILE, load_sections

    s = load_sections()
    assert s is not None, f"missing {REPORT_FILE}"
    for key in ("summary", "approach", "topics", "blindspots_intro", "recommendations"):
        assert s[key].strip(), key
    assert "| Dimension |" in s["approach"] and "### Topic coverage" not in s["approach"]
    assert "| Topic |" in s["topics"]
    assert [name.split(" ")[0] for name, _ in s["blindspots"]] == ["Custom", "Fable-5-1", "ClawBio"]
    shown = " ".join(str(v) for v in s.values())
    assert "Best practices" not in shown and "best-practices arm" not in shown
    assert "`scrnaseq-best-practices`" in shown  # plugin names in backticks are kept
    assert s["recommendations"].lstrip().startswith("Priority order")


def test_nested_skill_session_layout(tmp_path):
    """<tab>/<skill set>/<session>/: one session per skill set; the run is named after the skill set."""
    (tmp_path / "clawbio").mkdir()
    _write_run(tmp_path / "clawbio", "sess1", {"mode": "real"}, verdict={"verdict": "PASS", "model": "m", "skills": None})
    _write_run(tmp_path, "flat", {"skills": ["X"]})  # the old one-level layout still works
    rows = {r["Run"]: r for r in table_rows(load_runs(tmp_path))}
    assert set(rows) == {"clawbio", "flat"}
    assert rows["clawbio"]["Skills"] == "ClawBio" and rows["flat"]["Skills"] == "X"
    from data.evaluations import run_path

    assert run_path(tmp_path, "clawbio") == tmp_path / "clawbio" / "sess1"
    assert run_path(tmp_path, "../x") is None
