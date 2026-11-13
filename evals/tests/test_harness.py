import json
import subprocess
from pathlib import Path

import pytest

from cdc_eval.cli import main
from tests.suite_fixtures import (
    JOB,
    TASK,
    add_case,
    baseline,
    constant_grader,
    new_suite,
    read_json,
    read_scores,
    read_summary,
    run,
    run_only,
    set_variants,
    trial_dir,
)

EVALUATION_DIR = Path(__file__).resolve().parents[1]

FAILS_ON_SECOND_REPEAT = """
@register("flaky")
def flaky(trial, evidence):
    if trial.repeat == 2:
        raise RuntimeError("grader blew up")
    return [ScoreItem(item="only", value=1.0)]
"""

ECHO = """
@register("echo")
def echo(trial, evidence):
    answer = (Path(evidence.path) / "answer.txt").read_text().strip()
    seen = {
        "case_id": trial.case_id,
        "variant_id": trial.variant_id,
        "repeat": trial.repeat,
        "model": trial.model,
        "effort": trial.effort,
        "prompt": trial.prompt,
        "dir": str(trial.dir),
        "source_type": evidence.source_type,
    }
    return [ScoreItem(item="answer", value=1.0 if answer == "outside" else 0.0, rationale=json.dumps(seen))]
"""


def variant_matrix_suite(tmp_path: Path) -> Path:
    suite = new_suite(tmp_path)
    variants = [
        baseline(
            model="opus", effort="high", settings="base_settings.json", repeats=2, extra_prompt="Show your working."
        ),
        {"id": "terse", "model": "sonnet", "extra_prompt": "Be brief."},
        {"id": "relaxed", "effort": "low"},
    ]
    case = add_case(suite, "c1", variants)
    (case / "base_settings.json").write_text("{}")
    return suite


def test_run_discovers_every_case_directory(tmp_path):
    suite = new_suite(tmp_path)
    # Both cases name their grader module checks.py: each case's own module must still be imported.
    add_case(suite, "alpha", [baseline(graders=["alpha_score"])], constant_grader("alpha_score", 1.0))
    add_case(suite, "beta", [baseline(graders=["beta_score"])], constant_grader("beta_score", 0.5))
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert read_json(trial_dir(out, "alpha", "baseline", 1) / "reward.json") == {"alpha_score": 1.0}
    assert read_json(trial_dir(out, "beta", "baseline", 1) / "reward.json") == {"beta_score": 0.5}


def test_run_exits_zero_when_every_score_is_zero(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(graders=["zero"])], constant_grader("zero", 0.0))
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json") == {"zero": 0.0}


def test_run_defaults_to_one_generated_job_under_suite_results(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline()])

    assert main(["run", str(suite)]) == 0
    assert len(list((suite / "results").glob("*/summary.csv"))) == 1
    assert len(list((suite / "results").glob("*/c1/baseline/01/reward.json"))) == 1


def test_console_script_runs_a_suite(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline()])
    out = tmp_path / "out"

    completed = subprocess.run(
        ["uv", "run", "cdc-eval", "run", str(suite), "--out", str(out), "--job-id", JOB],
        cwd=EVALUATION_DIR,
        check=False,
        capture_output=True,
        text=True,
        timeout=300,
    )

    assert completed.returncode == 0, completed.stderr
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json") == pytest.approx({"always_half": 0.875})


HARNESS_ERRORS = {
    "missing task.md": lambda case: (case / "task.md").unlink(),
    "missing variants.json": lambda case: (case / "variants.json").unlink(),
    "variants.json is not valid JSON": lambda case: (case / "variants.json").write_text("[{"),
    "duplicate variant ids": lambda case: set_variants(case, [baseline(), {"id": "twin"}, {"id": "twin"}]),
    "no baseline variant": lambda case: set_variants(case, [{**baseline(), "id": "solo"}]),
    "grader nothing registered": lambda case: set_variants(case, [baseline(graders=["never_registered"])]),
    "source path does not exist": lambda case: set_variants(
        case, [baseline(source={"type": "artifacts", "path": "no_such_dir"})]
    ),
}


@pytest.mark.parametrize("break_case", HARNESS_ERRORS.values(), ids=list(HARNESS_ERRORS))
def test_run_exits_non_zero_on_harness_error(tmp_path, break_case):
    suite = new_suite(tmp_path)
    break_case(add_case(suite, "c1", [baseline()]))

    assert run(suite, tmp_path / "out") != 0


def test_grader_exception_marks_only_that_trial_error_and_exits_non_zero(tmp_path):
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(graders=["flaky"], repeats=3)], FAILS_ON_SECOND_REPEAT)
    out = tmp_path / "out"

    assert run(suite, out) != 0
    statuses = [read_json(trial_dir(out, "c1", "baseline", n) / "trial.json")["status"] for n in (1, 2, 3)]
    assert statuses == ["finished", "error", "finished"]
    assert read_json(trial_dir(out, "c1", "baseline", 3) / "reward.json") == {"flaky": 1.0}
    assert int(read_summary(out)[("c1", "baseline", "flaky")]["n_trials"]) == 2


def test_three_variants_with_two_repeats_expand_to_six_trials(tmp_path):
    out = tmp_path / "out"

    assert run(variant_matrix_suite(tmp_path), out) == 0
    assert len(list((out / JOB).glob("c1/*/*/trial.json"))) == 6
    for variant_id in ("baseline", "terse", "relaxed"):
        for repeat in (1, 2):
            trial = read_json(trial_dir(out, "c1", variant_id, repeat) / "trial.json")
            assert (trial["case_id"], trial["variant_id"], trial["repeat"]) == ("c1", variant_id, repeat)
            assert trial["status"] == "finished"


@pytest.mark.parametrize(
    ("variant_id", "model", "effort", "prompt"),
    [
        ("baseline", "opus", "high", f"{TASK}\n\nShow your working."),
        ("terse", "sonnet", "high", f"{TASK}\n\nBe brief."),
        # extra_prompt is never inherited, so this variant gets the task text alone.
        ("relaxed", "opus", "low", TASK),
    ],
)
def test_trial_records_model_effort_prompt_and_settings_inheriting_from_baseline(
    tmp_path, variant_id, model, effort, prompt
):
    out = tmp_path / "out"

    assert run(variant_matrix_suite(tmp_path), out) == 0
    trial = read_json(trial_dir(out, "c1", variant_id, 2) / "trial.json")
    assert (trial["model"], trial["effort"]) == (model, effort)
    assert trial["prompt"].rstrip("\n") == prompt
    assert str(trial["settings"]).endswith("base_settings.json")


@pytest.mark.parametrize(
    ("field", "written"),
    [
        ("settings", "../../../outside_settings.json"),
        ("settings", "{tmp}/outside_settings.json"),
        ("rubric", "../../../outside_rubric.md"),
        # A sibling whose name starts with the suite's passes a string-prefix containment check.
        ("settings", "../../../suite_shadow/shadow_settings.json"),
    ],
    ids=["settings relative", "settings absolute", "rubric relative", "settings in prefix-named sibling"],
)
def test_local_path_outside_the_suite_is_refused_and_named(tmp_path, capfd, field, written):
    for outside in ("outside_settings.json", "outside_rubric.md", "suite_shadow/shadow_settings.json"):
        (tmp_path / outside).parent.mkdir(exist_ok=True)
        (tmp_path / outside).write_text("{}")
    suite = new_suite(tmp_path)
    add_case(suite, "c1", [baseline(**{field: written.format(tmp=tmp_path)})])
    out = tmp_path / "out"

    assert run(suite, out) != 0
    captured = capfd.readouterr()
    assert Path(written).name in captured.err + captured.out
    assert not list(out.rglob("reward.json"))


def test_settings_and_rubric_elsewhere_inside_the_suite_are_accepted(tmp_path):
    suite = new_suite(tmp_path)
    # The boundary is the suite, not the case: these leave the case directory but stay in the suite.
    (suite / "shared").mkdir()
    (suite / "shared" / "strict.json").write_text("{}")
    (suite / "shared" / "rubric.md").write_text("Be fair.")
    add_case(suite, "c1", [baseline(settings="../../shared/strict.json", rubric="../../shared/rubric.md")])
    out = tmp_path / "out"

    assert run(suite, out) == 0
    trial = read_json(trial_dir(out, "c1", "baseline", 1) / "trial.json")
    assert trial["status"] == "finished"
    assert str(trial["settings"]).endswith("strict.json")


def test_grader_receives_the_trial_and_evidence_from_a_source_outside_the_suite(tmp_path):
    material = tmp_path / "finished_run"
    material.mkdir()
    (material / "answer.txt").write_text("outside\n")
    suite = new_suite(tmp_path)
    source = {"type": "artifacts", "path": str(material)}
    add_case(suite, "c1", [baseline(model="opus", effort="high", source=source, graders=["echo"])], ECHO)
    out = tmp_path / "out"

    assert run(suite, out) == 0
    trial = trial_dir(out, "c1", "baseline", 1)
    [score] = read_scores(trial)
    assert score["value"] == 1.0
    seen = json.loads(score["rationale"])
    assert Path(seen.pop("dir")).resolve() == trial.resolve()
    assert seen.pop("prompt").rstrip("\n") == TASK
    assert seen == {
        "case_id": "c1",
        "variant_id": "baseline",
        "repeat": 1,
        "model": "opus",
        "effort": "high",
        "source_type": "artifacts",
    }


def two_case_suite(tmp_path: Path) -> Path:
    suite = new_suite(tmp_path)
    for case_id in ("c1", "c2"):
        add_case(suite, case_id, [baseline(), {"id": "other"}])
    return suite


@pytest.mark.parametrize(
    ("selected", "expected"),
    [
        (["c1"], {("c1", "baseline"), ("c1", "other")}),
        (["c2/other"], {("c2", "other")}),
        (["c1/baseline", "c2"], {("c1", "baseline"), ("c2", "baseline"), ("c2", "other")}),
    ],
    ids=["case", "case/variant", "repeated"],
)
def test_only_runs_and_summarises_just_the_selected_trials(tmp_path, selected, expected):
    out = tmp_path / "out"

    assert run_only(two_case_suite(tmp_path), out, *selected) == 0
    trials = {(p.parent.name, p.name) for p in (out / JOB).glob("*/*") if p.is_dir()}
    assert trials == expected
    assert {p.name for p in (out / JOB).iterdir() if p.is_dir()} == {case_id for case_id, _ in expected}
    for case_id, variant_id in expected:
        assert read_json(trial_dir(out, case_id, variant_id, 1) / "trial.json")["status"] == "finished"
    assert {(case_id, variant_id) for case_id, variant_id, _ in read_summary(out)} == expected


@pytest.mark.parametrize("selected", ["c3", "c1/nope", "c3/baseline"])
def test_only_naming_a_case_or_variant_that_does_not_exist_is_a_harness_error(tmp_path, selected):
    out = tmp_path / "out"

    assert run_only(two_case_suite(tmp_path), out, "c1", selected) == 2
    assert not (out / JOB).exists()
