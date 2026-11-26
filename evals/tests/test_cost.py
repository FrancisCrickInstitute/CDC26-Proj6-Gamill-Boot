"""The `cost` grader type: tokens, turns, tool calls and failed calls from a session log, with levels and limits."""

from pathlib import Path

import pytest

from cdc_eval.cost import level
from tests.suite_fixtures import (
    add_case,
    baseline,
    new_suite,
    read_json,
    read_scores,
    run,
    tool_result_entry,
    tool_use_entry,
    trial_dir,
    write_log,
)

USAGE = {"input_tokens": 10, "output_tokens": 20, "cache_creation_input_tokens": 30, "cache_read_input_tokens": 40}
LEVELS = """\
levels:
  total_tokens: {level_5: [200, 400], level_4: [150, 500], level_3: [100, 600], level_2: [50, 700]}
  turns: {level_5: [3, 3], level_4: [2, 4], level_3: [1, 5], level_2: [0, 6]}
limits:
  tool_calls: 2
"""


def error_entry(time: str, call_id: str, text: str) -> dict:
    content = [{"type": "tool_result", "tool_use_id": call_id, "is_error": True, "content": text}]
    return {"type": "user", "timestamp": time, "message": {"content": content}}


def text_entry(time: str, message_id: str, text: str) -> dict:
    """Claude Code logs each content block of a response as its own entry, repeating the response's usage."""
    message = {"id": message_id, "model": "claude-x", "usage": USAGE, "content": [{"type": "text", "text": text}]}
    return {"type": "assistant", "timestamp": time, "message": message}


def session(run_dir: Path) -> None:
    """Three responses of 100 tokens; the first is logged twice; the second call fails and the third deals with it."""
    write_log(
        run_dir / "logs" / "session.jsonl",
        [
            text_entry("2026-11-13T10:00:00Z", "m1", "Listing first."),
            tool_use_entry("2026-11-13T10:00:00Z", "c1", "ls", "m1", USAGE),
            tool_result_entry("2026-11-13T10:00:01Z", "c1"),
            tool_use_entry("2026-11-13T10:00:02Z", "c2", "false", "m2", USAGE),
            error_entry("2026-11-13T10:00:03Z", "c2", "Exit code 1\nfailed"),
            tool_use_entry("2026-11-13T10:00:04Z", "c3", "true", "m3", USAGE),
            tool_result_entry("2026-11-13T10:00:05Z", "c3"),
        ],
    )


def cost_suite(tmp_path: Path, fields: str = LEVELS, source: dict | None = None) -> Path:
    suite = new_suite(tmp_path)
    source = source or {"type": "session_log", "path": "run"}
    case = add_case(suite, "costly", [baseline(source=source, graders=["cost"])], graders="")
    session(case / "run")
    (case / "graders" / "cost.md").write_text(f"---\ntype: cost\n{fields}---\n")
    return suite


def graded(tmp_path: Path, **kwargs) -> tuple[dict, dict]:
    assert run(cost_suite(tmp_path, **kwargs), tmp_path / "out") == 0
    trial = trial_dir(tmp_path / "out", "costly", "baseline", 1)
    return read_json(trial / "reward.json"), {s["item"]: s for s in read_scores(trial)}


def test_raw_numbers_count_each_response_once_and_the_turn_after_a_failure(tmp_path):
    reward, _ = graded(tmp_path)

    assert reward["cost.total_tokens"] == 300
    assert reward["cost.cache_read_input_tokens"] == 120
    assert (reward["cost.turns"], reward["cost.tool_calls"]) == (3, 3)
    assert (reward["cost.error_tool_calls"], reward["cost.error_turns"]) == (1, 1)
    assert reward["cost.error_turn_tokens"] == 100
    assert reward["cost.error_turn_share"] == pytest.approx(1 / 3)
    assert reward["cost.errors.command_failed"] == 1
    assert reward["cost.errors.other"] == 0


def test_levels_and_limits_are_the_score(tmp_path):
    reward, scores = graded(tmp_path)

    # total_tokens 300 is level 5 (1.0), turns 3 is level 5 (1.0), tool_calls 3 is over its limit of 2 (0.0).
    assert (scores["total_tokens_level"]["verdict"], scores["turns_level"]["verdict"]) == ("level 5", "level 5")
    assert scores["tool_calls_limit"]["verdict"] == "fail"
    assert reward["cost"] == pytest.approx(2 / 3)
    assert "tool_calls_level" not in scores


def test_without_levels_or_limits_only_raw_numbers_are_recorded(tmp_path):
    reward, _ = graded(tmp_path, fields="")

    assert "cost" not in reward
    assert reward["cost.total_tokens"] == 300


def test_subagent_tokens_and_calls_are_counted(tmp_path):
    suite = cost_suite(tmp_path, fields="")
    log = suite / "cases" / "costly" / "run" / "logs" / "subagents" / "agent-a1.jsonl"
    write_log(log, [{**tool_use_entry("2026-11-13T10:00:06Z", "s1", "pwd", "s-m1", USAGE), "isSidechain": True}])
    assert run(suite, tmp_path / "out") == 0

    reward = read_json(trial_dir(tmp_path / "out", "costly", "baseline", 1) / "reward.json")
    assert (reward["cost.total_tokens"], reward["cost.turns"], reward["cost.tool_calls"]) == (400, 4, 4)


@pytest.mark.parametrize(
    ("value", "expected"),
    [(70, 5), (50, 5), (85, 5), (100, 4), (25, 2), (19, 1), (161, 1)],
)
def test_level_is_the_highest_range_holding_the_value(value, expected):
    ranges = {"level_5": [50, 85], "level_4": [40, 110], "level_3": [30, 135], "level_2": [20, 160]}
    assert level(value, ranges) == expected


@pytest.mark.parametrize(
    ("fields", "message"),
    [
        ("levels: {turns: {level_5: [1, 2]}}\n", "must be null or have exactly"),
        (
            "levels: {turns: {level_5: [1, 9], level_4: [2, 8], level_3: [0, 9], level_2: [0, 9]}}\n",
            "level_4 must contain the whole level_5 range",
        ),
        ("levels: {turns: {level_5: [5, 1], level_4: [0, 9], level_3: [0, 9], level_2: [0, 9]}}\n", "min <= max"),
        ("limits: {dollars: 3}\n", "limits must map some of"),
        ("limits: {turns: lots}\n", "limits.turns must be a number or null"),
        ("weight: -1\n", "weight must be a number >= 0"),
    ],
)
def test_bad_fields_fail_the_load(tmp_path, fields, message, capsys):
    assert run(cost_suite(tmp_path, fields=fields), tmp_path / "out") == 2
    assert message in capsys.readouterr().err


def test_an_artifacts_source_ends_the_trial_in_error(tmp_path):
    assert run(cost_suite(tmp_path, source={"type": "artifacts", "path": "run"}), tmp_path / "out") == 1

    record = read_json(trial_dir(tmp_path / "out", "costly", "baseline", 1) / "trial.json")
    assert "cost reads a session log" in record["note"]
