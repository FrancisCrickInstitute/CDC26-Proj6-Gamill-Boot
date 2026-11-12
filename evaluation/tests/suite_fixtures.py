"""Builders and readers for throwaway suites under tmp_path, shared by the harness test files."""

import csv
import json
from pathlib import Path

from cdc_eval.cli import main

JOB = "job"
TASK = "Count the cells."
ARTIFACTS = {"type": "artifacts", "path": "artifacts"}

GRADER_IMPORTS = """\
import json
from pathlib import Path

from cdc_eval.graders import register
from cdc_eval.model import ScoreItem
"""

ALWAYS_HALF = """
@register("always_half")
def always_half(trial, evidence):
    return [
        ScoreItem(item="a", value=0.5),
        ScoreItem(item="b", value=1.0, weight=3.0, verdict="full", evidence="x:1", rationale="why"),
    ]
"""


def constant_grader(name: str, value: float) -> str:
    return f"""
@register({name!r})
def {name}(trial, evidence):
    return [ScoreItem(item="only", value={value!r})]
"""


def new_suite(tmp_path: Path) -> Path:
    suite = tmp_path / "suite"
    suite.mkdir()
    (suite / "suite.json").write_text(json.dumps({"name": "demo", "nemo_allowed_roots": ["/nemo/x/evals"]}))
    return suite


def baseline(**fields) -> dict:
    return {"id": "baseline", "source": ARTIFACTS, "graders": ["always_half"], **fields}


def set_variants(case: Path, variants: list[dict]) -> None:
    (case / "variants.json").write_text(json.dumps(variants))


def add_case(suite: Path, case_id: str, variants: list[dict], graders: str = ALWAYS_HALF) -> Path:
    case = suite / "cases" / case_id
    (case / "graders").mkdir(parents=True)
    (case / "graders" / "checks.py").write_text(GRADER_IMPORTS + graders)
    (case / "artifacts").mkdir()
    (case / "artifacts" / "answer.txt").write_text("42\n")
    (case / "task.md").write_text(TASK)
    set_variants(case, variants)
    return case


def run(suite: Path, out: Path) -> int:
    return main(["run", str(suite), "--out", str(out), "--job-id", JOB])


def trial_dir(out: Path, case_id: str, variant_id: str, repeat: int) -> Path:
    return out / JOB / case_id / variant_id / f"{repeat:02d}"


def read_json(path: Path):
    return json.loads(path.read_text())


def read_scores(trial: Path) -> list[dict]:
    return [json.loads(line) for line in (trial / "scores.jsonl").read_text().splitlines() if line.strip()]


def read_summary(out: Path) -> dict[tuple[str, str, str], dict[str, str]]:
    with (out / JOB / "summary.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    keyed = {(row["case_id"], row["variant_id"], row["metric"]): row for row in rows}
    assert len(keyed) == len(rows), "summary.csv repeats a case/variant/metric row"
    return keyed


def snapshot(trial: Path) -> dict[str, bytes]:
    return {path.name: path.read_bytes() for path in trial.iterdir() if path.is_file()}
