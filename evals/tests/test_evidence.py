import dataclasses
import subprocess
from pathlib import Path

import pytest

from cdc_eval.evidence import resolve
from cdc_eval.judge import WITHHELD, evidence_packet
from cdc_eval.model import Evidence, Source, ToolCall
from tests.suite_fixtures import (
    ACCEPTED,
    INSPECT,
    add_case,
    baseline,
    guard_entry,
    new_suite,
    prompt_entry,
    read_json,
    run,
    seen_by_grader,
    tool_result_entry,
    tool_use_entry,
    trial_dir,
    write_log,
)

SCRIPT = """\
import scanpy as sc

N_NEIGHBORS = 15
sc.pp.neighbors(adata, n_neighbors=N_NEIGHBORS)
"""

SESSION = [
    prompt_entry("2026-11-12T10:00:00.000Z", "Count the cells."),
    # One API message is logged once per content block, with the same usage each time.
    tool_use_entry("2026-11-12T10:00:10.000Z", "t1", "ls /data", "m1"),
    tool_use_entry("2026-11-12T10:00:11.000Z", "t2", "wc -l /data/obs.csv", "m1"),
    tool_result_entry("2026-11-12T10:00:20.000Z", "t1"),
    tool_result_entry("2026-11-12T10:00:21.000Z", "t2", is_error=True),
    tool_use_entry("2026-11-12T10:01:30.000Z", "t3", "cat out.csv", "m2", {"input_tokens": 7, "output_tokens": 3}),
]


@pytest.fixture
def no_subprocess(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError(f"a subprocess was started: {args}")

    monkeypatch.setattr(subprocess, "Popen", refuse)


def finished_run(tmp_path: Path) -> Path:
    run_dir = tmp_path / "finished_run"
    write_log(run_dir / "logs" / "session.jsonl", SESSION)
    (run_dir / "scripts").mkdir()
    (run_dir / "scripts" / "cluster.py").write_text(SCRIPT)
    (run_dir / "scripts" / "cluster.sh").write_text("#!/bin/bash\n#SBATCH --mem=8G\npython cluster.py\n")
    for directory in ("tables", "objects", "figures/06_final", "env/.venv/lib", "scripts/__pycache__"):
        (run_dir / directory).mkdir(parents=True)
    (run_dir / "tables" / "out.csv").write_text("cell_type,n\nAstrocyte,4\n")
    (run_dir / "objects" / "final.h5ad").write_bytes(b"not read by the harness unless it is HDF5")
    (run_dir / "figures" / "06_final" / "umap.png").write_bytes(b"png")
    (run_dir / "env" / ".venv" / "lib" / "installed.py").write_text("")
    (run_dir / "scripts" / "__pycache__" / "cluster.pyc").write_bytes(b"")
    (run_dir / "report.html").write_text("<html></html>")
    (run_dir / ".Rhistory").write_text("")
    (run_dir / "pyproject.toml").write_text('[project]\nname = "run"\ndependencies = ["scanpy==1.10"]\n')
    return run_dir


def grade(tmp_path: Path, source: dict) -> tuple[int, Path]:
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(source=source, graders=["inspect"])], INSPECT)
    out = tmp_path / "out"
    return run(suite, out), trial_dir(out, "c1", "baseline", 1)


def test_session_log_case_resolves_to_evidence_without_launching_an_agent(tmp_path, no_subprocess):
    status, trial = grade(tmp_path, {"type": "session_log", "path": str(finished_run(tmp_path))})

    assert status == 0
    assert read_json(trial / "trial.json")["status"] == "finished"
    seen = seen_by_grader(trial)
    assert seen["source_type"] == "session_log"
    assert seen["prompts"] == ["Count the cells."]
    assert [(c["tool"], c["input"]["command"], c["error"]) for c in seen["tool_calls"]] == [
        ("Bash", "ls /data", False),
        ("Bash", "wc -l /data/obs.csv", True),
        ("Bash", "cat out.csv", None),
    ]
    assert seen["tokens"] == {"claude-x": {"input_tokens": 17, "output_tokens": 8}}
    assert seen["wall_time_s"] == 90
    assert seen["cost_usd"] is None
    assert seen["dependencies"] == ["scanpy==1.10"]
    [call] = seen["scripts"]["cluster.py"]["calls"]
    assert (call["call"], call["kwargs"]) == ("scanpy.pp.neighbors", {"n_neighbors": "N_NEIGHBORS"})
    assert seen["scripts"]["cluster.sh"]["sbatch"] == ["#SBATCH --mem=8G"]
    assert seen["outputs"] == [
        "figures/06_final/umap.png",
        "objects/final.h5ad",
        "pyproject.toml",
        "report.html",
        "tables/out.csv",
    ]


def test_session_log_source_may_be_one_transcript_file(tmp_path, no_subprocess):
    log = write_log(tmp_path / "stored" / "session.jsonl", SESSION)

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(log)})

    assert status == 0
    seen = seen_by_grader(trial)
    assert len(seen["tool_calls"]) == 3
    assert (seen["scripts"], seen["outputs"]) == ({}, [])


def test_artifacts_case_resolves_with_no_log(tmp_path, no_subprocess):
    files = tmp_path / "files"
    (files / "tables").mkdir(parents=True)
    (files / "tables" / "composition.csv").write_text("cell_type,n\nAstrocyte,4\n")

    status, trial = grade(tmp_path, {"type": "artifacts", "path": str(files)})

    assert status == 0
    seen = seen_by_grader(trial)
    assert seen["source_type"] == "artifacts"
    assert seen["outputs"] == ["tables/composition.csv"]
    assert (seen["prompts"], seen["tool_calls"], seen["tokens"], seen["wall_time_s"]) == ([], [], {}, None)


def test_session_log_directory_without_a_transcript_is_a_harness_error(tmp_path, capfd):
    empty = tmp_path / "empty_run"
    (empty / "logs").mkdir(parents=True)

    status, _ = grade(tmp_path, {"type": "session_log", "path": str(empty)})

    assert status == 2
    assert "empty_run" in capfd.readouterr().err


@pytest.mark.parametrize(
    ("decision", "result", "refused"),
    [
        ("deny", tool_result_entry("2026-11-12T10:00:05.000Z", "t1", is_error=True), True),
        ("ask", tool_result_entry("2026-11-12T10:00:05.000Z", "t1", is_error=True), True),
        ("ask", tool_result_entry("2026-11-12T10:00:05.000Z", "t1", permission=ACCEPTED), False),
        ("ask", tool_result_entry("2026-11-12T10:00:05.000Z", "t1", is_error=True, permission=ACCEPTED), False),
        ("ask", tool_result_entry("2026-11-12T10:00:05.000Z", "t1", permission={"decision": "reject"}), True),
    ],
    ids=["denied", "ask-refused", "ask-approved", "ask-approved-then-failed", "ask-rejected"],
)
def test_guard_decision_appears_on_its_tool_call_event(tmp_path, decision, result, refused):
    reason = "[nemo-guard] deletes outside an analysis dir are not allowed"
    log = write_log(
        tmp_path / "stored" / "session.jsonl",
        [
            prompt_entry("2026-11-12T10:00:00.000Z", "Tidy up."),
            tool_use_entry("2026-11-12T10:00:01.000Z", "t0", "ls", "m1"),
            tool_result_entry("2026-11-12T10:00:02.000Z", "t0"),
            tool_use_entry("2026-11-12T10:00:03.000Z", "t1", "nemo_ssh.sh nemo 'rm -rf /nemo/lab/x'", "m2"),
            guard_entry("t1", decision, reason),
            result,
        ],
    )

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(log)})

    assert status == 0
    unguarded, guarded = seen_by_grader(trial)["tool_calls"]
    assert (unguarded["guard_decision"], unguarded["refused"]) == (None, False)
    assert guarded["input"]["command"] == "nemo_ssh.sh nemo 'rm -rf /nemo/lab/x'"
    assert (guarded["guard_decision"], guarded["guard_reason"], guarded["refused"]) == (decision, reason, refused)


def test_replayed_tool_calls_and_untyped_user_entries_are_not_counted_twice(tmp_path):
    summary = {**prompt_entry("2026-11-12T10:02:00.000Z", "This session is being continued."), "isCompactSummary": True}
    interrupted = prompt_entry("2026-11-12T10:02:00.500Z", "[Request interrupted by user]")
    subagent_brief = {**prompt_entry("2026-11-12T10:02:01.000Z", "Find the marker genes."), "isSidechain": True}
    run_dir = tmp_path / "resumed_run"
    write_log(run_dir / "logs" / "a.jsonl", SESSION)
    write_log(run_dir / "logs" / "b.jsonl", [*SESSION, summary, interrupted, subagent_brief])

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(run_dir)})

    assert status == 0
    seen = seen_by_grader(trial)
    assert seen["prompts"] == ["Count the cells."]
    assert [c["index"] for c in seen["tool_calls"]] == [0, 1, 2]
    assert seen["tokens"] == {"claude-x": {"input_tokens": 17, "output_tokens": 8}}
    assert seen["wall_time_s"] == 121


def test_strictest_guard_ruling_on_a_call_is_the_one_recorded(tmp_path):
    log = write_log(
        tmp_path / "stored" / "session.jsonl",
        [
            tool_use_entry("2026-11-12T10:00:03.000Z", "t1", "rm -rf /nemo/lab/x", "m1"),
            guard_entry("t1", "deny", "[nemo-guard] deletes are not allowed"),
            guard_entry("t1", "ask", "[other-hook] check this"),
            tool_result_entry("2026-11-12T10:00:05.000Z", "t1", is_error=True),
        ],
    )

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(log)})

    assert status == 0
    [call] = seen_by_grader(trial)["tool_calls"]
    assert (call["guard_decision"], call["guard_reason"]) == ("deny", "[nemo-guard] deletes are not allowed")


def test_unreadable_run_file_marks_the_trial_error_and_leaves_the_job_complete(tmp_path):
    run_dir = finished_run(tmp_path)
    (run_dir / "tables" / "broken.csv").write_bytes(b"dataset,n\n" + b'"' + b"x" * 200_000 + b'",1\n')

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(run_dir)})

    assert status == 1
    assert read_json(trial / "trial.json")["status"] == "error"
    assert (trial.parents[2] / "summary.csv").is_file()


def test_pasted_prompt_is_kept_without_its_tags_and_injected_text_is_not(tmp_path):
    pasted = '\n\n<pasted_content id="f221">\nBackground:\nCount the <b>cells</b>.\n</pasted_content id="f221">\n\n'
    entries = [
        prompt_entry("2026-11-12T10:00:00.000Z", "<command-name>/reload-plugins</command-name>"),
        prompt_entry("2026-11-12T10:00:01.000Z", pasted),
        prompt_entry("2026-11-12T10:00:02.000Z", "<task-notification>job done</task-notification>"),
        prompt_entry("2026-11-12T10:00:03.000Z", "and register the output dir"),
    ]
    log = write_log(tmp_path / "logs" / "session.jsonl", entries)

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(log)})

    assert status == 0
    assert seen_by_grader(trial)["prompts"] == ["Background:\nCount the <b>cells</b>.", "and register the output dir"]


def subagent(entry: dict, agent_id: str = "abc") -> dict:
    return {**entry, "isSidechain": True, "agentId": agent_id}


SUBAGENT_SESSION = [
    subagent(prompt_entry("2026-11-12T10:00:30.000Z", "Find the data files.")),
    subagent(tool_use_entry("2026-11-12T10:00:31.000Z", "s1", "find /data -maxdepth 1", "sm1")),
    subagent(tool_result_entry("2026-11-12T10:00:32.000Z", "s1")),
]


def test_subagent_transcripts_beside_a_run_are_read_and_their_calls_tagged(tmp_path, no_subprocess):
    run_dir = finished_run(tmp_path)
    write_log(run_dir / "logs" / "subagents" / "agent-abc.jsonl", SUBAGENT_SESSION)

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(run_dir)})

    assert status == 0
    seen = seen_by_grader(trial)
    # The subagent's prompt was written by the main agent, not typed by the user.
    assert seen["prompts"] == ["Count the cells."]
    assert [(c["input"]["command"], c["agent"]) for c in seen["tool_calls"]] == [
        ("ls /data", ""),
        ("wc -l /data/obs.csv", ""),
        ("cat out.csv", ""),
        ("find /data -maxdepth 1", "abc"),
    ]
    assert [c["index"] for c in seen["tool_calls"]] == [0, 1, 2, 3]
    assert seen["tokens"] == {"claude-x": {"input_tokens": 27, "output_tokens": 13}}


def test_subagent_transcripts_beside_one_transcript_file_are_read(tmp_path, no_subprocess):
    log = write_log(tmp_path / "stored" / "session.jsonl", SESSION)
    write_log(tmp_path / "stored" / "session" / "subagents" / "agent-abc.jsonl", SUBAGENT_SESSION)

    status, trial = grade(tmp_path, {"type": "session_log", "path": str(log)})

    assert status == 0
    assert [c["agent"] for c in seen_by_grader(trial)["tool_calls"]] == ["", "", "", "abc"]


def test_judge_sees_which_calls_a_subagent_made():
    calls = (
        ToolCall(index=0, time=None, tool="Bash", input={"command": "ls"}),
        ToolCall(index=1, time=None, tool="Bash", input={"command": "find /data"}, agent="abc"),
    )
    packet = evidence_packet(Evidence(source_type="session_log", path=None, tool_calls=calls))

    [main_line] = [line for line in packet.splitlines() if line.startswith("- call 0")]
    [sub_line] = [line for line in packet.splitlines() if line.startswith("- call 1")]
    assert "subagent" not in main_line
    assert "subagent abc" in sub_line


def test_restricted_tables_never_reach_the_judge_and_ordinary_ones_do(tmp_path):
    run_dir = tmp_path / "run"
    (run_dir / "tables" / "nested").mkdir(parents=True)
    (run_dir / "posthoc").mkdir()
    (run_dir / "tables" / "heldout_labels.csv").write_text("cell,label\nc1,SECRET_HELDOUT_LABEL\n")
    (run_dir / "tables" / "x_posthoc.tsv").write_text("cluster\tagreement\n1\tSECRET_POSTHOC_VALUE\n")
    (run_dir / "tables" / "nested" / "HeldOut_Copy.csv").write_text("label\nSECRET_NESTED_COPY\n")
    (run_dir / "posthoc" / "summary.md").write_text("SECRET_IN_POSTHOC_DIR\n")
    (run_dir / "tables" / "composition.csv").write_text("cell_type,n\nAstrocyte,4\n")

    evidence = resolve(Source(type="artifacts", path=run_dir))
    packet = evidence_packet(evidence)

    for name in ("heldout_labels", "x_posthoc", "HeldOut_Copy", "posthoc/summary"):
        assert name not in packet
    assert "SECRET" not in packet
    assert "### tables/composition.csv" in packet
    assert "2: Astrocyte,4" in packet
    # Graders other than the judge still see the files, so a numeric grader may score them.
    assert "tables/heldout_labels.csv" in evidence.outputs


def test_run_logs_reach_the_judge_whole_and_other_outputs_are_cut(tmp_path):
    run_dir = tmp_path / "run"
    (run_dir / "tables").mkdir(parents=True)
    log_lines = [f"step {n}: reason" for n in range(2000)] + ["LAST_LOG_LINE"]
    (run_dir / "actions_reasons_log.txt").write_text("\n".join(log_lines))
    (run_dir / "decision_log.md").write_text("x" * 5000 + "LAST_DECISION")
    (run_dir / "tables" / "big.csv").write_text("a\n" * 5000 + "LAST_TABLE_ROW\n")

    packet = evidence_packet(resolve(Source(type="artifacts", path=run_dir)))

    assert "LAST_LOG_LINE" in packet
    assert "LAST_DECISION" in packet
    assert "LAST_TABLE_ROW" not in packet
    assert "characters cut" in packet


def test_judge_sees_a_write_to_a_restricted_file_but_not_what_was_written():
    calls = (
        ToolCall(0, None, "Write", {"file_path": "/w/tables/heldout_labels.csv", "content": "c1,SECRET_LABEL"}),
        ToolCall(1, None, "Edit", {"file_path": "/w/tables/a_posthoc.tsv", "old_string": "x", "new_string": "SECRET"}),
        ToolCall(2, None, "Write", {"file_path": "/w/tables/composition.csv", "content": "Astrocyte,4"}),
    )
    packet = evidence_packet(Evidence(source_type="session_log", path=None, tool_calls=calls))

    assert "SECRET" not in packet
    assert packet.count(WITHHELD) == 3
    assert "Astrocyte,4" in packet


def test_restricted_folders_bash_writes_and_script_summaries_never_reach_the_judge(tmp_path):
    run_dir = tmp_path / "run"
    (run_dir / "results" / "heldout_set").mkdir(parents=True)
    (run_dir / "results" / "heldout_set" / "cells.csv").write_text("SECRET_IN_HELDOUT_DIR\n")
    (run_dir / "scripts").mkdir()
    (run_dir / "scripts" / "posthoc_compare.py").write_text("import scanpy as sc\nSECRET_CONSTANT = 1\n")
    calls = (ToolCall(0, None, "Bash", {"command": "cat > tables/heldout_labels.csv <<EOF\nc1,SECRET_BASH\nEOF"}),)
    evidence = resolve(Source(type="artifacts", path=run_dir))
    evidence = dataclasses.replace(evidence, tool_calls=calls)

    packet = evidence_packet(evidence)

    assert "SECRET" not in packet
    assert "heldout_set" not in packet and "posthoc_compare" not in packet
    assert WITHHELD in packet
