"""Expand a suite into trials, grade them and write the result files."""

from __future__ import annotations

import json
import math
import sys
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path

from cdc_eval.graders import lookup
from cdc_eval.loader import load_suite
from cdc_eval.model import ERROR, FINISHED, SKIPPED, Case, Evidence, HarnessError, ScoreItem, Source, Trial, Variant
from cdc_eval.results import write_json, write_summary, write_trial_scores

SCORE_FILES = ("scores.jsonl", "reward.json")
RECORD_KEYS = (
    "suite_dir",
    "case_id",
    "variant_id",
    "repeat",
    "model",
    "effort",
    "prompt",
    "settings",
    "source",
    "graders",
)


def _trial_record(suite_dir: Path, variant: Variant, trial: Trial, status: str, note: str) -> dict:
    return {
        "suite_dir": str(suite_dir),
        "case_id": trial.case_id,
        "variant_id": trial.variant_id,
        "repeat": trial.repeat,
        "model": trial.model,
        "effort": trial.effort,
        "prompt": trial.prompt,
        "settings": str(trial.settings) if trial.settings else None,
        "rubric": str(variant.rubric) if variant.rubric else None,
        "analysis_dir": variant.analysis_dir,
        "source": {"type": variant.source.type, "path": str(variant.source.path) if variant.source.path else None},
        "graders": list(variant.graders),
        "status": status,
        "note": note,
    }


def _check_item(item: ScoreItem) -> None:
    if not isinstance(item.weight, (int, float)) or not math.isfinite(item.weight) or item.weight < 0:
        raise ValueError(f"item {item.item}: weight {item.weight!r} must be a finite number >= 0")
    if not item.scorable and item.value is None:
        return
    if not isinstance(item.value, (int, float)) or not 0 <= item.value <= 1:
        raise ValueError(f"item {item.item}: value {item.value!r} must be a number in [0, 1]")


def _check_items(items: object) -> list[ScoreItem]:
    if not isinstance(items, list) or not all(isinstance(i, ScoreItem) for i in items):
        raise TypeError("a grader must return a list of ScoreItem")
    for item in items:
        _check_item(item)
    return items


def _grade(case_id: str, graders: list[str], evidence: Evidence, trial: Trial) -> tuple[str, str]:
    """Run the graders and write the trial's score files; returns the trial status and a note."""
    scores: dict[str, list[ScoreItem]] = {}
    try:
        for name in graders:
            scores[name] = _check_items(lookup(case_id, name)(trial, evidence))
        write_trial_scores(trial.dir, scores)
    except Exception as error:  # noqa: BLE001 - a grader is case-supplied code and may raise anything
        # Scores of an earlier grading would otherwise outlive the failure.
        for name in SCORE_FILES:
            (trial.dir / name).unlink(missing_ok=True)
        return ERROR, f"grading failed with {type(error).__name__}: {error}"
    return FINISHED, ""


def _planned(cases: tuple[Case, ...]) -> Iterator[tuple[Case, Variant, int]]:
    for case in cases:
        for variant in case.variants:
            for repeat in range(1, variant.repeats + 1):
                yield case, variant, repeat


def _run_trial(case: Case, variant: Variant, trial: Trial) -> tuple[str, str]:
    if variant.source.type == "agent_run":
        return SKIPPED, "agent runs are not launched by this version"
    return _grade(case.id, list(variant.graders), Evidence(variant.source.type, variant.source.path), trial)


def run_suite(suite_dir: Path, out_dir: Path | None = None, job_id: str | None = None) -> bool:
    """Run every trial of the suite; returns False if any trial ended in error."""
    suite = load_suite(suite_dir)
    job_dir = (out_dir or suite.dir / "results") / (job_id or datetime.now().strftime("%Y%m%dT%H%M%S"))
    if job_dir.exists():
        raise HarnessError(f"job directory {job_dir} already exists")
    ok = True
    for case, variant, repeat in _planned(suite.cases):
        trial_dir = job_dir / case.id / variant.id / f"{repeat:02d}"
        trial_dir.mkdir(parents=True)
        trial = Trial(
            case.id,
            variant.id,
            repeat,
            variant.model,
            variant.effort,
            case.prompt(variant),
            variant.settings,
            trial_dir,
        )
        status, note = _run_trial(case, variant, trial)
        if status == ERROR:
            ok = False
            print(f"{case.id}/{variant.id}/{repeat:02d}: {note}", file=sys.stderr)
        write_json(trial_dir / "trial.json", _trial_record(suite.dir, variant, trial, status, note))
    write_summary(job_dir)
    print(job_dir)
    return ok


def _check_record(record: object, record_file: Path) -> None:
    if not isinstance(record, dict):
        raise HarnessError(f"{record_file} is not a trial record")
    missing = [key for key in RECORD_KEYS if key not in record]
    source = record.get("source")
    if missing or not isinstance(source, dict) or not {"type", "path"} <= set(source):
        raise HarnessError(
            f"{record_file} is not a complete trial record (missing {', '.join(missing) or 'source fields'})"
        )


def _read_record(trial_dir: Path) -> dict:
    record_file = trial_dir / "trial.json"
    if not record_file.is_file():
        raise HarnessError(f"{trial_dir} is not a trial directory: no trial.json")
    try:
        record = json.loads(record_file.read_text())
    except json.JSONDecodeError as error:
        raise HarnessError(f"{record_file} is not valid JSON: {error}") from error
    _check_record(record, record_file)
    if record.get("status") == SKIPPED:
        raise HarnessError(f"{trial_dir} was skipped and has nothing to grade")
    return record


def score_trial(trial_dir: Path) -> bool:
    """Re-grade one trial as its `trial.json` records it; the agent is not run again."""
    trial_dir = trial_dir.resolve()
    record = _read_record(trial_dir)
    # Loading the suite registers the case's graders; the trial itself comes from the record.
    load_suite(Path(record["suite_dir"])).case(record["case_id"])
    source = Source(record["source"]["type"], Path(record["source"]["path"]) if record["source"]["path"] else None)
    trial = Trial(
        case_id=record["case_id"],
        variant_id=record["variant_id"],
        repeat=record["repeat"],
        model=record["model"],
        effort=record["effort"],
        prompt=record["prompt"],
        settings=Path(record["settings"]) if record["settings"] else None,
        dir=trial_dir,
    )
    status, note = _grade(record["case_id"], record["graders"], Evidence(source.type, source.path), trial)
    if status == ERROR:
        print(f"{trial_dir}: {note}", file=sys.stderr)
    write_json(trial_dir / "trial.json", {**record, "status": status, "note": note})
    write_summary(trial_dir.parents[2])
    return status == FINISHED
