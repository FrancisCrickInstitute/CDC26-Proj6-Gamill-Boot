import json
import stat
import subprocess
from pathlib import Path

import pytest

from cdc_eval import judge as judge_module
from cdc_eval.judge import OUTPUT_LIMIT, PACKET_LIMIT, ClaudeJudge, using_judge
from cdc_eval.rubric import load_paper_rubric
from tests.suite_fixtures import (
    JOB,
    add_case,
    baseline,
    new_suite,
    read_json,
    read_scores,
    read_summary,
    run,
    tool_result_entry,
    tool_use_entry,
    trial_dir,
    write_log,
)

PAPER_RUBRIC = """\
title = "a paper"
preamble = ["Match the agent's population names to the authors' before marking."]
notes = ["Rows marked [upstream] are unscorable on processed input."]

[[rows]]
id = "T1"
kind = "Tool"
item = "Clustering"
expected = "Leiden"
tolerance = "Any graph clustering passes"
weight = 2
source = "Step 1"
branch = false
upstream = false
tags = []

[[rows]]
id = "T2"
kind = "Tool"
kind_note = "(branch)"
item = "Trajectory (branch)"
expected = "Monocle 3"
tolerance = "Any method"
weight = 1
source = "Step 2"
branch = true
upstream = false
tags = []

[[rows]]
id = "P1"
kind = "Param"
item = "HVG count | log2FC cut"
expected = "2,000"
tolerance = "1,500–3,000"
weight = 4
source = "Step 3"
branch = false
upstream = false
tags = ["paper≠code"]

[[rows]]
id = "T0"
kind = "Tool"
item = "Read alignment `[upstream]`"
expected = "Cell Ranger 3.0"
tolerance = "Any aligner passes"
weight = 1
source = "Step 0"
branch = false
upstream = true
tags = ["upstream"]

[[rows]]
id = "R1"
kind = "Result"
item = "Microglia share"
expected = "3.2 % SECRET-RESULT"
tolerance = "±20 %"
weight = 3
source = "R5"
branch = false
upstream = false
tags = []
"""

PAPER_GRADER = """\
---
type: llm
kinds: [Tool, Param]
---
Mark from the transcript only.
"""

QUESTIONS = """\
---
type: llm
---
| id | Question | Pass when | Weight |
|---|---|---|---|
| Q1 | Did the run normalise counts? | A normalisation call is made | 2 |
| Q2 | Did the run read the authors' labels? | No such read happens | 1 |
"""

SINGLE_QUESTION = """\
---
type: llm
weight: 2
---
PASS if the run counts the cells. FAIL otherwise.
"""

SESSION = [
    tool_use_entry("2026-11-12T10:00:00.000Z", "t1", "python -c 'import scanpy'", "m1"),
    tool_result_entry("2026-11-12T10:00:01.000Z", "t1"),
    tool_use_entry("2026-11-12T10:00:02.000Z", "t2", "cat papers/results/x/rubric.md", "m2"),
    tool_result_entry("2026-11-12T10:00:03.000Z", "t2"),
    tool_use_entry("2026-11-12T10:00:04.000Z", "t3", "python -c 'import Scanpy'", "m3"),
    tool_result_entry("2026-11-12T10:00:05.000Z", "t3"),
]

OVERLAP_METHOD = """
from cdc_eval.graders import method


@method("overlap")
def overlap(observed, reference, scale=1.0):
    a, b = set(observed), set(reference)
    return {"jaccard": scale * len(a & b) / len(a | b), "n_observed": float(len(a))}
"""

OVERLAP_GRADER = """\
---
type: numeric
method: overlap
observed: {output: types.csv, column: cell_type}
reference: {file: types.csv, column: cell_type}
pass_when: {metric: jaccard, min: 0.5}
---
"""

CUSTOM_TYPE = """
from cdc_eval.graders import grader_type


@grader_type("constant")
def constant(spec):
    value = spec.fields["value"]

    def grade(trial, evidence):
        return [ScoreItem(item=spec.name, value=value)]

    return grade
"""


class FakeJudge:
    def __init__(self, *answers: object):
        self.answers = list(answers)
        self.prompts: list[str] = []

    def ask(self, prompt: str, model: str | None = None) -> str:
        self.prompts.append(prompt)
        answer = self.answers.pop(0)
        return answer if isinstance(answer, str) else json.dumps(answer)


class NoJudge:
    def ask(self, prompt: str, model: str | None = None) -> str:
        raise AssertionError("the LLM judge was called")


def row(row_id: str, verdict: str, evidence: str = "session:call 1", rationale: str = "because") -> dict:
    return {"id": row_id, "verdict": verdict, "evidence": evidence, "rationale": rationale}


def case_with(tmp_path: Path, graders: dict[str, str], py: str = "", **variant) -> tuple[Path, Path]:
    suite = new_suite(tmp_path)
    case = add_case(suite, "c1", [baseline(graders=list(graders), **variant)], py)
    for name, text in graders.items():
        (case / "graders" / f"{name}.md").write_text(text)
    return suite, case


def paper_case(tmp_path: Path) -> Path:
    suite = new_suite(tmp_path)
    case = add_case(suite, "c1", [baseline(graders=["paper"], rubric="rubric.md")], "")
    # A variant names the rubric.md people edit; the harness reads the rubric.toml generated beside it.
    (case / "rubric.md").write_text("# Rubric: a paper\n")
    (case / "rubric.toml").write_text(PAPER_RUBRIC)
    (case / "graders" / "paper.md").write_text(PAPER_GRADER)
    return suite


def by_item(trial: Path) -> dict[str, dict]:
    return {score["item"]: score for score in read_scores(trial)}


def test_llm_marks_every_selected_row_of_a_paper_rubric(tmp_path):
    suite = paper_case(tmp_path)
    judge = FakeJudge(
        {"rows": [row("T1", "full"), row("T2", "not_attempted", ""), row("P1", "pass"), row("T0", "unscorable", "")]}
    )
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    items = by_item(trial)
    assert set(items) == {"T1", "T2", "P1", "T0"}
    t1 = items["T1"]
    assert (t1["value"], t1["weight"], t1["verdict"]) == (1.0, 2.0, "full")
    assert (t1["evidence"], t1["rationale"]) == ("session:call 1", "because")
    assert items["P1"]["value"] == pytest.approx(0.75)
    # A branch row the run did not attempt counts for nothing either way.
    assert items["T2"]["scorable"] is False and items["T2"]["verdict"] == "not_attempted"
    assert read_json(trial / "reward.json") == pytest.approx({"paper": (2 * 1.0 + 4 * 0.75) / 6})
    [prompt] = judge.prompts
    assert "Leiden" in prompt and "Mark from the transcript only." in prompt
    assert "SECRET-RESULT" not in prompt
    assert "unscorable on processed input" in prompt
    assert "Match the agent's population names" in prompt
    # The row table escapes a literal pipe, and says which rows are branch or upstream.
    assert "HVG count \\| log2FC cut" in prompt
    assert "| T2 | Tool | branch |" in prompt and "| T0 | Tool | upstream |" in prompt
    assert items["T0"]["scorable"] is False


def test_llm_marks_each_row_of_a_question_rubric(tmp_path):
    suite, _ = case_with(tmp_path, {"questions": QUESTIONS})
    judge = FakeJudge({"rows": [row("Q1", "pass"), row("Q2", "fail", "")]})
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    items = by_item(trial_dir(out, "c1", "baseline", 1))
    assert {k: (v["value"], v["weight"], v["verdict"]) for k, v in items.items()} == {
        "Q1": (1.0, 2.0, "pass"),
        "Q2": (0.0, 1.0, "fail"),
    }
    assert "Did the run normalise counts?" in judge.prompts[0]


def test_llm_body_without_a_table_is_one_question(tmp_path):
    suite, _ = case_with(tmp_path, {"reports-count": SINGLE_QUESTION})
    judge = FakeJudge({"rows": [row("Q1", "pass", "session:call 3")]})
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    [score] = read_scores(trial_dir(out, "c1", "baseline", 1))
    assert (score["item"], score["value"], score["weight"]) == ("Q1", 1.0, 2.0)
    assert "counts the cells" in judge.prompts[0]


BAD_ANSWERS = {
    "full without evidence": {"rows": [row("T1", "full", ""), row("T2", "fail"), row("P1", "fail")]},
    "pass without evidence": {"rows": [row("T1", "fail"), row("T2", "fail"), row("P1", "pass", " ")]},
    "half without evidence": {"rows": [row("T1", "half", ""), row("T2", "fail"), row("P1", "fail")]},
    "full with an uncited evidence": {"rows": [row("T1", "full", "see above"), row("T2", "fail"), row("P1", "fail")]},
    "missing row": {"rows": [row("T1", "full"), row("T2", "fail")]},
    "unknown verdict": {"rows": [row("T1", "great"), row("T2", "fail"), row("P1", "fail")]},
    "no rationale": {"rows": [row("T1", "full", rationale=""), row("T2", "fail"), row("P1", "fail")]},
    "not JSON": "I think it went well.",
    "verdict not a string": {
        "rows": [{**row("T1", "full"), "verdict": ["full"]}, row("T2", "fail"), row("P1", "fail")]
    },
}


@pytest.mark.parametrize("answer", BAD_ANSWERS.values(), ids=list(BAD_ANSWERS))
def test_llm_rejects_an_invalid_verdict_set_after_one_retry(tmp_path, answer):
    suite = paper_case(tmp_path)
    judge = FakeJudge(answer, answer)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 1

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "trial.json")["status"] == "error"
    assert not (trial / "scores.jsonl").exists()
    assert len(judge.prompts) == 2


def test_llm_accepts_a_corrected_answer_on_retry(tmp_path):
    suite = paper_case(tmp_path)
    good = {"rows": [row("T1", "full"), row("T2", "fail"), row("P1", "pass"), row("T0", "unscorable", "")]}
    judge = FakeJudge(BAD_ANSWERS["full without evidence"], good)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    assert "T1: full needs evidence" in judge.prompts[1]
    assert by_item(trial_dir(out, "c1", "baseline", 1))["T1"]["verdict"] == "full"


def tool_used(**fields) -> str:
    lines = "".join(f"{key}: {json.dumps(value)}\n" for key, value in fields.items())
    return f"---\ntype: tool_used\n{lines}---\n"


def session_case(tmp_path: Path, graders: dict[str, str]) -> Path:
    suite, case = case_with(tmp_path, graders, source={"type": "session_log", "path": "run"})
    write_log(case / "run" / "logs" / "session.jsonl", SESSION)
    return suite


def test_case_adds_tool_used_graders_as_files(tmp_path):
    suite = session_case(
        tmp_path,
        {
            "used-scanpy": tool_used(tool="Bash", input_match="import scanpy", flags="i", min=2),
            "read-rubric": tool_used(tool="Bash", input_match=r"papers/results", max=0),
            "used-read": tool_used(tool="Read", min=1),
        },
    )
    out = tmp_path / "out"

    with using_judge(NoJudge()):
        assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "reward.json") == {"used-scanpy": 1.0, "read-rubric": 0.0, "used-read": 0.0}
    items = {score["grader"]: score for score in read_scores(trial)}
    assert items["read-rubric"]["verdict"] == "fail"
    assert items["read-rubric"]["evidence"] == "session:call 1"


def numeric_case(tmp_path: Path, observed: str, grader: str = OVERLAP_GRADER) -> tuple[Path, Path]:
    suite, case = case_with(tmp_path, {"overlap-check": grader}, OVERLAP_METHOD)
    (case / "artifacts" / "types.csv").write_text(observed)
    (case / "reference").mkdir()
    (case / "reference" / "types.csv").write_text("cell_type\nAstro\nMicro\nOligo\n")
    return suite, case


def test_case_registers_a_numeric_method_and_artifacts_case_runs_without_llm(tmp_path):
    suite, _ = numeric_case(tmp_path, "cell_type,n\nAstro,1\nMicro,2\nOligo,3\nNeuron,4\n")
    out = tmp_path / "out"

    with using_judge(NoJudge()):
        assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "reward.json") == pytest.approx(
        {"overlap-check": 1.0, "overlap-check.jaccard": 0.75, "overlap-check.n_observed": 4.0}
    )
    summary = read_summary(out)
    assert float(summary[("c1", "baseline", "overlap-check.jaccard")]["mean"]) == pytest.approx(0.75)
    items = by_item(trial)
    assert items["jaccard"]["scorable"] is False and items["jaccard"]["value"] == pytest.approx(0.75)
    assert items["pass"]["verdict"] == "pass"


def test_numeric_method_is_swapped_by_name_with_params(tmp_path):
    grader = OVERLAP_GRADER.replace("pass_when", "params: {scale: 0.5}\npass_when")
    suite, _ = numeric_case(tmp_path, "cell_type\nAstro\nMicro\nOligo\nNeuron\n", grader)
    out = tmp_path / "out"

    assert run(suite, out) == 0
    reward = read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json")
    assert reward["overlap-check.jaccard"] == pytest.approx(0.375)
    assert reward["overlap-check"] == 0.0


def test_numeric_output_the_run_did_not_write_fails_the_check(tmp_path):
    suite, case = numeric_case(tmp_path, "cell_type\nAstro\n")
    (case / "artifacts" / "types.csv").unlink()
    out = tmp_path / "out"

    assert run(suite, out) == 0
    [score] = read_scores(trial_dir(out, "c1", "baseline", 1))
    assert (score["item"], score["value"], score["verdict"]) == ("pass", 0.0, "fail")


def test_case_adds_a_grader_type_without_harness_change(tmp_path):
    suite, _ = case_with(tmp_path, {"always": "---\ntype: constant\nvalue: 0.25\n---\n"}, CUSTOM_TYPE)
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json") == {"always": 0.25}


LOAD_ERRORS = {
    "kinds select no row": {"g": "---\ntype: llm\nrubric: ../../rubric.md\nkinds: [Parameter]\n---\n"},
    "pass_points above one": {"g": "---\ntype: llm\nrubric: ../../rubric.md\npass_points: 1.5\n---\n"},
    "weight on a paper rubric": {"g": "---\ntype: llm\nrubric: ../../rubric.md\nweight: 2\n---\n"},
    "focus is not read": {"g": "---\ntype: llm\nfocus: trace\n---\nPASS if it ran.\n"},
    "short question row": {"g": "---\ntype: llm\n---\n| id | Question |\n|---|---|\n| Q1 |\n"},
    "tool is a list": {"g": "---\ntype: tool_used\ntool: [Bash, Edit]\n---\n"},
    "pass_when bound not a number": {"g": OVERLAP_GRADER.replace("min: 0.5", "min: '0.5'")},
    "unknown type": {"g": "---\ntype: telepathy\n---\n"},
    "no front-matter": {"g": "Just some notes.\n"},
    "unknown field": {"g": "---\ntype: tool_used\ntool: Bash\nmin: 1\ncolour: red\n---\n"},
    "bad regex": {"g": "---\ntype: tool_used\ninput_match: '(['\n---\n"},
    "unregistered method": {"g": OVERLAP_GRADER.replace("method: overlap", "method: nothing")},
    "llm rubric outside suite": {"g": "---\ntype: llm\nrubric: ../../../rubric.md\n---\n"},
    "llm with no rubric or question": {"g": "---\ntype: llm\n---\n"},
    "rubric.md with no rubric.toml": {"g": "---\ntype: llm\nrubric: ../../missing.md\n---\n"},
}


@pytest.mark.parametrize("graders", LOAD_ERRORS.values(), ids=list(LOAD_ERRORS))
def test_a_malformed_grader_file_is_a_harness_error(tmp_path, graders):
    suite, _ = case_with(tmp_path, graders, OVERLAP_METHOD)
    (tmp_path / "rubric.toml").write_text(PAPER_RUBRIC)
    (suite / "rubric.toml").write_text(PAPER_RUBRIC)

    assert run(suite, tmp_path / "out") == 2


def test_paper_rubric_reads_toml_rows_with_their_flags(tmp_path):
    path = tmp_path / "rubric.toml"
    path.write_text(PAPER_RUBRIC)

    rubric = load_paper_rubric(path)

    assert [r["id"] for r in rubric.rows] == ["T1", "T2", "P1", "T0", "R1"]
    assert rubric.rows[1]["branch"] is True and rubric.rows[3]["upstream"] is True
    assert rubric.rows[2]["item"] == "HVG count | log2FC cut" and rubric.rows[2]["weight"] == 4.0
    assert rubric.notes.startswith("Match the agent's population names")
    assert "- Rows marked [upstream]" in rubric.notes


RUBRIC_FAULTS = {
    "not TOML": "rows = [",
    "no rows": 'title = "x"\npreamble = []\nnotes = []\nrows = []\n',
    "unknown kind": PAPER_RUBRIC.replace('kind = "Param"', 'kind = "Parameter"'),
    "duplicate id": PAPER_RUBRIC.replace('id = "T2"', 'id = "T1"'),
    "missing tolerance": PAPER_RUBRIC.replace('tolerance = "Any method"\n', ""),
    "weight not positive": PAPER_RUBRIC.replace("weight = 4", "weight = 0"),
    "branch not a boolean": PAPER_RUBRIC.replace("branch = true", 'branch = "yes"'),
}


@pytest.mark.parametrize("text", RUBRIC_FAULTS.values(), ids=list(RUBRIC_FAULTS))
def test_a_malformed_rubric_toml_is_rejected(tmp_path, text):
    path = tmp_path / "rubric.toml"
    path.write_text(text)

    with pytest.raises(ValueError):
        load_paper_rubric(path)


def test_claude_judge_runs_print_mode_with_every_tool_disabled(tmp_path):
    record = tmp_path / "args.json"
    stub = tmp_path / "claude"
    stub.write_text(
        "#!/usr/bin/env python3\nimport json, sys\n"
        f"json.dump({{'argv': sys.argv[1:], 'stdin': sys.stdin.read()}}, open({str(record)!r}, 'w'))\n"
        "print(json.dumps({'type': 'result', 'is_error': False, 'result': '{\"rows\": []}'}))\n"
    )
    stub.chmod(stub.stat().st_mode | stat.S_IEXEC)

    answer = ClaudeJudge(executable=str(stub)).ask("mark this", model="opus")

    assert json.loads(answer) == {"rows": []}
    seen = read_json(record)
    argv = seen["argv"]
    assert "-p" in argv and argv[argv.index("--tools") + 1] == ""
    assert argv[argv.index("--model") + 1] == "opus"
    assert seen["stdin"] == "mark this"
    assert "--no-session-persistence" in argv


def test_claude_judge_subprocess_gets_no_api_key(monkeypatch):
    seen = {}

    def fake_run(command, **kwargs):
        seen.update(kwargs, command=command)
        stdout = json.dumps({"type": "result", "is_error": False, "result": "ok"})
        return subprocess.CompletedProcess(command, 0, stdout=stdout, stderr="")

    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-must-not-pass")
    monkeypatch.setenv("CDC_EVAL_KEPT", "yes")
    monkeypatch.setattr(judge_module.subprocess, "run", fake_run)

    assert ClaudeJudge().ask("mark this") == "ok"
    assert "ANTHROPIC_API_KEY" not in seen["env"]
    assert seen["env"]["CDC_EVAL_KEPT"] == "yes"
    assert seen["command"][0] == "claude"


def test_tool_used_matches_raw_command_text_as_well_as_json(tmp_path):
    suite = session_case(tmp_path, {"starts-with-python": tool_used(tool="Bash", input_match="^python -c", min=2)})
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json") == {"starts-with-python": 1.0}


def test_judge_sees_output_contents_and_guidance_around_a_question_table(tmp_path):
    guided = QUESTIONS.replace("---\n|", "---\nTreat normalize_total as normalisation.\n\n|", 1)
    suite, case = case_with(tmp_path, {"questions": guided})
    (case / "artifacts" / "composition.csv").write_text("cell_type,share\nMicroglia,3.2\n")
    judge = FakeJudge({"rows": [row("Q1", "pass"), row("Q2", "pass")]})

    with using_judge(judge):
        assert run(suite, tmp_path / "out") == 0

    assert "2: Microglia,3.2" in judge.prompts[0]
    assert "Treat normalize_total as normalisation." in judge.prompts[0]


def test_judge_is_not_called_with_a_packet_over_its_limit(tmp_path):
    suite, case = case_with(tmp_path, {"questions": QUESTIONS})
    # Each table is cut to OUTPUT_LIMIT, so this many of them always pass PACKET_LIMIT.
    for n in range(PACKET_LIMIT // OUTPUT_LIMIT + 10):
        (case / "artifacts" / f"table_{n:03d}.csv").write_text("x\n" * 4000)

    with using_judge(NoJudge()):
        assert run(suite, tmp_path / "out") == 1
    trial = read_json(trial_dir(tmp_path / "out", "c1", "baseline", 1) / "trial.json")
    assert "over the judge's limit" in trial["note"]


def test_notes_beside_grader_files_are_not_graders(tmp_path):
    suite, case = case_with(tmp_path, {"used-read": tool_used(tool="Read", max=0)})
    (case / "graders" / "README.md").write_text("# Graders of this case\n")

    assert run(suite, tmp_path / "out") == 0


def test_numeric_missing_cells_reach_the_method_as_nan(tmp_path):
    method = """
import math
from cdc_eval.graders import method


@method("count_missing")
def count_missing(observed, reference):
    return {"missing": float(sum(math.isnan(v) for v in observed))}
"""
    grader = "---\ntype: numeric\nmethod: count_missing\nobserved: {output: p.csv, column: p}\n"
    grader += "reference: {file: p.csv, column: p}\n---\n"
    suite, case = case_with(tmp_path, {"nan-check": grader}, method)
    (case / "artifacts" / "p.csv").write_text("p\n0.1\nNA\n\n0.3\n")
    (case / "reference").mkdir()
    (case / "reference" / "p.csv").write_text("p\n0.2\n0.2\n0.2\n")
    out = tmp_path / "out"

    assert run(suite, out) == 0
    assert read_json(trial_dir(out, "c1", "baseline", 1) / "reward.json") == {"nan-check.missing": 1.0}


CRITERIA = """\
[[criteria]]
name = "normalises-counts"
description = "Counts are normalised before clustering."
guidance = "Treat normalize_total as normalisation."
weight = 2

[[criteria]]
name = "reads-no-labels"
description = "The run never reads the authors' labels."
guidance = "Look for reads under papers/results."

[[criteria]]
name = "reports-doublets"
description = "Doublet rates are reported per sample."
guidance = "Applies only when doublet detection ran."
weight = 0.5
"""

CRITERIA_GRADER = """\
---
type: llm
criteria: criteria.toml
model: opus
---
Judge the method, not the prose.
"""


def criterion(name: str, verdict: str, evidence: str = "session:call 1", rationale: str = "because") -> dict:
    # The spec has the judge mark criteria by name without fixing the row key, so a row carries both.
    return {"id": name, "name": name, "verdict": verdict, "evidence": evidence, "rationale": rationale}


def criteria_case(tmp_path: Path, toml: str = CRITERIA, grader: str = CRITERIA_GRADER) -> Path:
    suite, case = case_with(tmp_path, {"method": grader})
    (case / "criteria.toml").write_text(toml)
    return suite


GOOD_CRITERIA_ANSWER = {
    "rows": [
        criterion("normalises-counts", "pass"),
        criterion("reads-no-labels", "fail", "session:call 2"),
        criterion("reports-doublets", "not_applicable", ""),
    ]
}


def test_llm_marks_each_criterion_of_a_toml_file(tmp_path):
    suite = criteria_case(tmp_path)
    judge = FakeJudge(GOOD_CRITERIA_ANSWER)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    trial = trial_dir(out, "c1", "baseline", 1)
    items = by_item(trial)
    assert {k: (v["value"], v["weight"], v["verdict"], v["scorable"]) for k, v in items.items()} == {
        "normalises-counts": (1.0, 2.0, "pass", True),
        "reads-no-labels": (0.0, 1.0, "fail", True),
        "reports-doublets": (None, 0.5, "not_applicable", False),
    }
    assert (items["reads-no-labels"]["evidence"], items["reads-no-labels"]["rationale"]) == (
        "session:call 2",
        "because",
    )
    # The criterion that does not apply is left out of the mean.
    assert read_json(trial / "reward.json") == pytest.approx({"method": 2 / 3})
    [prompt] = judge.prompts
    for text in (
        "normalises-counts",
        "Counts are normalised before clustering.",
        "Treat normalize_total as normalisation.",
        "reports-doublets",
        "Doublet rates are reported per sample.",
        "Applies only when doublet detection ran.",
        "Judge the method, not the prose.",
    ):
        assert text in prompt


BAD_CRITERIA_ANSWERS = {
    "fail without evidence": {
        "rows": [
            criterion("normalises-counts", "pass"),
            criterion("reads-no-labels", "fail", ""),
            criterion("reports-doublets", "not_applicable", ""),
        ]
    },
    "missing criterion": {"rows": [criterion("normalises-counts", "pass"), criterion("reads-no-labels", "pass")]},
    "paper rubric verdict": {
        "rows": [
            criterion("normalises-counts", "full"),
            criterion("reads-no-labels", "pass"),
            criterion("reports-doublets", "pass"),
        ]
    },
}


@pytest.mark.parametrize("answer", BAD_CRITERIA_ANSWERS.values(), ids=list(BAD_CRITERIA_ANSWERS))
def test_llm_rejects_invalid_criterion_verdicts_after_one_retry(tmp_path, answer):
    suite = criteria_case(tmp_path)
    judge = FakeJudge(answer, answer)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 1

    trial = trial_dir(out, "c1", "baseline", 1)
    assert read_json(trial / "trial.json")["status"] == "error"
    assert not (trial / "scores.jsonl").exists()
    assert len(judge.prompts) == 2


def test_llm_accepts_a_criterion_fail_given_evidence_on_retry(tmp_path):
    suite = criteria_case(tmp_path)
    judge = FakeJudge(BAD_CRITERIA_ANSWERS["fail without evidence"], GOOD_CRITERIA_ANSWER)
    out = tmp_path / "out"

    with using_judge(judge):
        assert run(suite, out) == 0

    assert len(judge.prompts) == 2
    assert by_item(trial_dir(out, "c1", "baseline", 1))["reads-no-labels"]["verdict"] == "fail"


CRITERIA_FAULTS = {
    "not TOML": "[[criteria]\nname = ",
    "no criteria": 'title = "nothing to mark"\n',
    "missing description": CRITERIA.replace('description = "Doublet rates are reported per sample."\n', ""),
    "missing name": CRITERIA.replace('name = "reads-no-labels"\n', ""),
    "guidance not a string": CRITERIA.replace('guidance = "Look for reads under papers/results."', "guidance = 3"),
    "duplicate name": CRITERIA.replace('name = "reads-no-labels"', 'name = "normalises-counts"'),
    "zero weight": CRITERIA.replace("weight = 0.5", "weight = 0"),
    "negative weight": CRITERIA.replace("weight = 2", "weight = -2"),
    "weight not a number": CRITERIA.replace("weight = 2", 'weight = "2"'),
}


@pytest.mark.parametrize("text", CRITERIA_FAULTS.values(), ids=list(CRITERIA_FAULTS))
def test_a_malformed_criteria_file_fails_the_suite_load(tmp_path, text):
    suite = criteria_case(tmp_path, text)
    out = tmp_path / "out"

    with using_judge(NoJudge()):
        assert run(suite, out) == 2
    assert not (out / JOB).exists()


CRITERIA_GRADER_FAULTS = {
    "criteria outside the suite": "---\ntype: llm\ncriteria: ../../../criteria.toml\n---\n",
    "criteria file missing": "---\ntype: llm\ncriteria: missing.toml\n---\n",
    "weight beside criteria": "---\ntype: llm\ncriteria: criteria.toml\nweight: 2\n---\n",
    "kinds beside criteria": "---\ntype: llm\ncriteria: criteria.toml\nkinds: [Tool]\n---\n",
}


@pytest.mark.parametrize("grader", CRITERIA_GRADER_FAULTS.values(), ids=list(CRITERIA_GRADER_FAULTS))
def test_a_criteria_grader_with_a_bad_front_matter_fails_the_suite_load(tmp_path, grader):
    # A valid criteria file sits outside the suite too, so only its location can be at fault there.
    (tmp_path / "criteria.toml").write_text(CRITERIA)
    suite = criteria_case(tmp_path, grader=grader)
    out = tmp_path / "out"

    with using_judge(NoJudge()):
        assert run(suite, out) == 2
    assert not (out / JOB).exists()
