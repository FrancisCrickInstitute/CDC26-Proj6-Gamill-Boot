import statistics
from pathlib import Path

import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import (
    ALWAYS_HALF,
    JOB,
    add_case,
    baseline,
    new_suite,
    read_json,
    read_scores,
    read_summary,
    run,
    snapshot,
    trial_dir,
)

UNSCORABLE = """
@register("partly_scorable")
def partly_scorable(trial, evidence):
    return [
        ScoreItem(item="judged", value=0.4),
        ScoreItem(item="not_applicable", value=None, weight=5.0, scorable=False),
    ]


@register("nothing_scorable")
def nothing_scorable(trial, evidence):
    return [ScoreItem(item="not_applicable", value=None, scorable=False)]
"""

BY_REPEAT = """
VALUES = {"baseline": [0.2, 0.4, 0.9], "steady": [0.5, 0.5, 0.5]}


@register("accuracy")
def accuracy(trial, evidence):
    return [ScoreItem(item="only", value=VALUES[trial.variant_id][trial.repeat - 1])]
"""


def reference_grader(expected_file: Path) -> str:
    return f"""
@register("matches_reference")
def matches_reference(trial, evidence):
    return [ScoreItem(item="only", value=float(Path({str(expected_file)!r}).read_text()))]
"""


def graded_trial(tmp_path: Path) -> Path:
    suite = new_suite(tmp_path)
    graders = ["always_half", "partly_scorable", "nothing_scorable"]
    add_case(suite, "c1", [baseline(graders=graders)], ALWAYS_HALF + UNSCORABLE)
    assert run(suite, tmp_path / "out") == 0
    return trial_dir(tmp_path / "out", "c1", "baseline", 1)


def test_scores_jsonl_holds_one_object_per_score_item(tmp_path):
    rows = read_scores(graded_trial(tmp_path))

    assert len(rows) == 5
    by_item = {(row["grader"], row["item"]): row for row in rows}
    explicit = {"value": 1.0, "weight": 3.0, "verdict": "full", "evidence": "x:1", "rationale": "why", "scorable": True}
    defaults = {"value": 0.5, "weight": 1.0, "verdict": "", "evidence": "", "rationale": "", "scorable": True}
    assert by_item[("always_half", "b")].items() >= explicit.items()
    assert by_item[("always_half", "a")].items() >= defaults.items()
    unscorable = by_item[("nothing_scorable", "not_applicable")]
    assert (unscorable["value"], unscorable["scorable"]) == (None, False)


def test_reward_json_is_the_weighted_mean_of_each_grader_scorable_items(tmp_path):
    reward = read_json(graded_trial(tmp_path) / "reward.json")

    # nothing_scorable is absent; partly_scorable ignores its heavier unscorable item.
    assert reward == pytest.approx({"always_half": 0.875, "partly_scorable": 0.4})


def test_summary_reports_mean_and_sample_spread_per_case_variant_metric(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(graders=["accuracy"], repeats=3), {"id": "steady"}], BY_REPEAT)
    out = tmp_path / "out"

    assert run(suite, out) == 0
    header = (out / JOB / "summary.csv").read_text().splitlines()[0]
    assert header == "case_id,variant_id,metric,n_trials,mean,sd,min,max"
    summary = read_summary(out)
    assert set(summary) == {("c1", "baseline", "accuracy"), ("c1", "steady", "accuracy")}
    varied = summary[("c1", "baseline", "accuracy")]
    assert int(varied["n_trials"]) == 3
    # Tolerance leaves room for rounding in the file and still separates sample (0.361) from population (0.294) sd.
    assert {key: float(varied[key]) for key in ("mean", "sd", "min", "max")} == pytest.approx(
        {"mean": 0.5, "sd": statistics.stdev([0.2, 0.4, 0.9]), "min": 0.2, "max": 0.9}, abs=1e-3
    )
    steady = summary[("c1", "steady", "accuracy")]
    assert (float(steady["mean"]), float(steady["sd"])) == pytest.approx((0.5, 0.0), abs=1e-3)


def test_summary_sd_is_empty_for_a_single_trial(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline()])
    out = tmp_path / "out"

    assert run(suite, out) == 0
    row = read_summary(out)[("c1", "baseline", "always_half")]
    assert int(row["n_trials"]) == 1
    assert float(row["mean"]) == pytest.approx(0.875, abs=1e-3)
    assert row["sd"] == ""


def test_score_regrades_one_trial_from_its_trial_json_and_refreshes_the_summary(tmp_path):
    suite = new_suite(tmp_path)
    expected = suite / "cases" / "c1" / "reference" / "expected.txt"
    case = add_case(suite, "c1", [baseline(graders=["matches_reference"], repeats=2)], reference_grader(expected))
    expected.parent.mkdir()
    expected.write_text("0.25")
    out = tmp_path / "out"
    assert run(suite, out) == 0
    first, second = trial_dir(out, "c1", "baseline", 1), trial_dir(out, "c1", "baseline", 2)
    metric = ("c1", "baseline", "matches_reference")
    assert float(read_summary(out)[metric]["mean"]) == pytest.approx(0.25, abs=1e-3)
    prompt_before = read_json(first / "trial.json")["prompt"]
    sibling_before = snapshot(second)

    expected.write_text("0.75")
    # A re-grade that rebuilt the trial from the suite, not from trial.json, would record this text.
    (case / "task.md").write_text("A different task.")
    assert main(["score", str(first)]) == 0

    assert read_json(first / "reward.json") == pytest.approx({"matches_reference": 0.75})
    assert [row["value"] for row in read_scores(first)] == [0.75]
    assert read_json(first / "trial.json")["prompt"] == prompt_before
    assert snapshot(second) == sibling_before
    row = read_summary(out)[metric]
    assert int(row["n_trials"]) == 2
    assert (float(row["mean"]), float(row["sd"])) == pytest.approx((0.5, statistics.stdev([0.75, 0.25])), abs=1e-3)


def test_score_leaves_an_agent_run_sibling_skipped_and_unscored(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(), {"id": "live", "source": {"type": "agent_run"}}])
    out = tmp_path / "out"
    assert run(suite, out) == 0
    live = trial_dir(out, "c1", "live", 1)
    live_before = snapshot(live)

    assert main(["score", str(trial_dir(out, "c1", "baseline", 1))]) == 0

    assert snapshot(live) == live_before
    assert read_json(live / "trial.json")["status"] == "skipped"
    assert not (live / "reward.json").exists()
