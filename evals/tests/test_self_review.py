"""The scRNA self-review rubric: the shared file loads, the example case and the self-review suite use it, and the
example case is marked criterion by criterion by a stubbed judge. No test here reaches the `claude` CLI."""

import json
import shutil
from pathlib import Path

import pytest

from cdc_eval.judge import using_judge
from cdc_eval.loader import load_suite
from cdc_eval.model import SHARED_DIR, HarnessError, inside_suite
from cdc_eval.rubric import load_criteria
from tests.suite_fixtures import read_json, read_scores, run_only, trial_dir

EVALS = Path(__file__).resolve().parents[1]
RUBRIC = SHARED_DIR / "rubrics" / "scrna-self-review.toml"
CASE = EVALS / "examples" / "example-suite" / "cases" / "self-review"
SUITE = EVALS / "suites" / "self-review"
CRITERIA = [
    "tools_fit_for_purpose",
    "tools_used_as_intended",
    "alternatives_considered",
    "qc_thresholds_justified",
    "doublet_handling",
    "normalisation_and_features",
    "batch_and_integration",
    "clustering_choices",
    "annotation_evidence",
    "step_order_sound",
    "data_flow_consistent",
]


class FakeJudge:
    def __init__(self, *answers: dict):
        self.answers = list(answers)
        self.prompts: list[str] = []

    def ask(self, prompt: str, model: str | None = None) -> str:
        self.prompts.append(prompt)
        return json.dumps(self.answers.pop(0))


def row(name: str, verdict: str, evidence: str = "decision_log.md:3") -> dict:
    return {"id": name, "verdict": verdict, "evidence": evidence, "rationale": "because"}


def answer(**verdicts: tuple[str, str]) -> dict:
    """Every criterion passes unless named here with (verdict, evidence)."""
    return {"rows": [row(name, *verdicts.get(name, ("pass", "decision_log.md:3"))) for name in CRITERIA]}


def self_review_suite(tmp_path: Path) -> Path:
    # The case in a suite of its own: the example suite's hidden_paths name directories outside evals/. The rubric
    # is named `shared:...`, so the copied case still finds it.
    suite = tmp_path / "suite"
    shutil.copytree(CASE, suite / "cases" / "self-review")
    (suite / "suite.json").write_text(json.dumps({"name": "self-review"}))
    return suite


def test_rubric_holds_the_eleven_ported_criteria_in_order():
    assert [criterion["name"] for criterion in load_criteria(RUBRIC)] == CRITERIA


@pytest.mark.skipif(
    not all((EVALS / "runs" / case.name).is_dir() for case in (SUITE / "cases").iterdir()),
    reason="stored runs are not committed; stage them as README.md describes",
)
def test_self_review_suite_loads_one_case_per_stored_run_on_the_shared_rubric():
    suite = load_suite(SUITE)
    assert {case.id for case in suite.cases} == {"GSE243292-a3eac38f", "fable5.1_skill-TIER1_TIER2_nobig"}
    for case in suite.cases:
        [variant] = case.variants
        assert variant.source.path == EVALS / "runs" / case.id
        assert "criteria: shared:rubrics/scrna-self-review.toml" in (case.dir / "graders" / "review.md").read_text()


def test_shared_paths_stay_inside_the_shared_directory(tmp_path):
    assert inside_suite("shared:rubrics/scrna-self-review.toml", tmp_path, tmp_path, "criteria") == RUBRIC
    with pytest.raises(HarnessError, match="resolves outside"):
        inside_suite("shared:../pyproject.toml", tmp_path, tmp_path, "criteria")


def test_example_case_is_marked_on_every_criterion(tmp_path):
    judge = FakeJudge(
        answer(doublet_handling=("fail", "decision_log.md:4"), alternatives_considered=("not_applicable", ""))
    )
    out = tmp_path / "out"

    with using_judge(judge):
        assert run_only(self_review_suite(tmp_path), out, "self-review/baseline") == 0

    trial = trial_dir(out, "self-review", "baseline", 1)
    scores = {score["item"]: score for score in read_scores(trial)}
    assert sorted(scores) == sorted(CRITERIA)
    assert scores["doublet_handling"]["verdict"] == "fail"
    # 9 passes and 1 fail; not_applicable is left out of the mean.
    assert read_json(trial / "reward.json")["review"] == 0.9
    [prompt] = judge.prompts
    assert all(f"### {name}" in prompt for name in CRITERIA)
    assert "Two donors; the donor is the batch." in prompt
    assert "### tables/markers.csv" in prompt
    assert "heldout" not in prompt and "EXAMPLE_HELDOUT_LABEL" not in prompt


def test_fail_without_evidence_is_sent_back_once_then_ends_the_trial_in_error(tmp_path):
    unsupported = answer(qc_thresholds_justified=("fail", ""))
    judge = FakeJudge(unsupported, unsupported)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run_only(self_review_suite(tmp_path), out, "self-review/baseline") == 1

    assert len(judge.prompts) == 2
    assert "qc_thresholds_justified" in judge.prompts[1].split("## Evidence")[-1]
    trial = trial_dir(out, "self-review", "baseline", 1)
    assert read_json(trial / "trial.json")["status"] == "error"


def test_fail_without_evidence_is_accepted_once_the_judge_cites_it(tmp_path):
    judge = FakeJudge(answer(qc_thresholds_justified=("fail", "")), answer(qc_thresholds_justified=("fail", "x:1")))
    out = tmp_path / "out"

    with using_judge(judge):
        assert run_only(self_review_suite(tmp_path), out, "self-review/baseline") == 0

    assert len(judge.prompts) == 2
    scores = {score["item"]: score for score in read_scores(trial_dir(out, "self-review", "baseline", 1))}
    assert scores["qc_thresholds_justified"]["evidence"] == "x:1"
