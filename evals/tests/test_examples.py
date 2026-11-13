"""The example suite is documentation: it must load and its no-LLM case must grade, but no eval run includes it."""

from pathlib import Path

from cdc_eval.evidence import resolve
from cdc_eval.graders import lookup
from cdc_eval.loader import load_suite
from cdc_eval.model import SOURCE_TYPES
from tests.suite_fixtures import JOB, read_json, run_only, trial_dir

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "example-suite"


def grader_types(case_dir: Path) -> set[str]:
    found = set()
    for path in (case_dir / "graders").glob("*.md"):
        head = path.read_text().split("---")[1]
        found |= {line.split(":", 1)[1].strip() for line in head.splitlines() if line.startswith("type:")}
    return found


def test_example_suite_loads_and_shows_every_source_and_grader_type():
    suite = load_suite(EXAMPLE)

    assert {v.source.type for case in suite.cases for v in case.variants} == set(SOURCE_TYPES)
    assert set().union(*(grader_types(case.dir) for case in suite.cases)) == {
        "llm",
        "tool_used",
        "numeric",
        "cheat_rules",
        "cost",
    }
    assert any((case.dir / "graders" / "checks.py").is_file() for case in suite.cases)
    assert any(v.source.fetch for case in suite.cases for v in case.variants)
    assert len(suite.hidden_paths) > 1


def test_example_artifacts_case_grades_per_dataset_without_an_llm(tmp_path):
    assert run_only(EXAMPLE, tmp_path, "artifacts/baseline") == 0

    trial = trial_dir(tmp_path, "artifacts", "baseline", 1)
    assert read_json(trial / "trial.json")["subcases"] == ["GSE000001", "GSE000002"]
    reward = read_json(trial / "reward.json")
    assert reward["GSE000001/cell-types"] == 1.0
    assert reward["GSE000001/wrote-composition"] == 1.0
    assert (tmp_path / JOB / "summary.csv").is_file()


def test_example_session_log_case_grades_with_the_rule_and_cost_graders(tmp_path):
    case = load_suite(EXAMPLE).case("session-log")
    evidence = resolve(case.variant("baseline").source)

    rules = {i.item: i for i in lookup(case.id, "cheat-rules")(None, evidence)}
    # The example run lists /data and never decompresses or reads the dataset's file.
    assert (rules["verdict"].verdict, rules["loaded_data"].verdict) == ("fail", "fail")
    assert rules["read_published"].verdict == "pass"
    cost = {i.item: i for i in lookup(case.id, "cost")(None, evidence)}
    assert cost["turns"].value == evidence.turns > 0
