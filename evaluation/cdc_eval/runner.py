"""Expand a suite into trials, grade them and write the result files."""

from __future__ import annotations

import json
import math
import sys
from collections.abc import Iterator
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path

from cdc_eval.evidence import check_source, resolve
from cdc_eval.graders import lookup
from cdc_eval.loader import load_suite
from cdc_eval.model import ERROR, FINISHED, SKIPPED, Case, FetchItem, HarnessError, ScoreItem, Source, Trial, Variant
from cdc_eval.report import write_reports
from cdc_eval.results import EVIDENCE_FILE, Scores, write_evidence, write_json, write_summary, write_trial_scores
from cdc_eval.subcases import Split, split_by_dataset

SCORE_FILES = ("scores.jsonl", "reward.json")


@dataclass(frozen=True)
class Outcome:
    status: str
    note: str = ""
    subcases: tuple[str, ...] = ()
    unscored_datasets: tuple[str, ...] = ()

    def record(self) -> dict:
        return {
            "status": self.status,
            "note": self.note,
            "subcases": list(self.subcases),
            "unscored_datasets": list(self.unscored_datasets),
        }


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


def _source_record(source: Source) -> dict:
    return {
        "type": source.type,
        "path": str(source.path) if source.path else None,
        "fetch": [{"remote": item.remote, "to": item.to} for item in source.fetch],
        "split_by": source.split_by,
    }


def _source_from_record(record: dict) -> Source:
    fetch = tuple(FetchItem(item["remote"], item["to"]) for item in record.get("fetch", []))
    path = Path(record["path"]) if record["path"] else None
    return Source(record["type"], path, fetch, record.get("split_by", "dataset"))


def _trial_record(suite_dir: Path, variant: Variant, trial: Trial, outcome: Outcome) -> dict:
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
        "source": _source_record(variant.source),
        "graders": list(variant.graders),
        **outcome.record(),
    }


def _check_item(item: ScoreItem) -> None:
    if not isinstance(item.weight, (int, float)) or not math.isfinite(item.weight) or item.weight < 0:
        raise ValueError(f"item {item.item}: weight {item.weight!r} must be a finite number >= 0")
    if not item.scorable:
        # An item outside the score may carry a raw metric, such as a p-value or a count.
        if item.value is not None and (not isinstance(item.value, (int, float)) or not math.isfinite(item.value)):
            raise ValueError(f"item {item.item}: value {item.value!r} must be a finite number or None")
        return
    if not isinstance(item.value, (int, float)) or not 0 <= item.value <= 1:
        raise ValueError(f"item {item.item}: value {item.value!r} must be a number in [0, 1]")


def _check_items(items: object) -> list[ScoreItem]:
    if not isinstance(items, list) or not all(isinstance(i, ScoreItem) for i in items):
        raise TypeError("a grader must return a list of ScoreItem")
    for item in items:
        _check_item(item)
    return items


def _grade(case: Case, graders: list[str], source: Source, trial: Trial) -> Outcome:
    """Resolve the source to evidence, run the graders on each subcase and write the trial's score files."""
    # An unreadable source is a fault of the suite; anything else that goes wrong below is this trial's alone.
    check_source(source)
    scores: Scores = {}
    split = Split(())
    try:
        # Removed first, so a re-grade whose source fails to resolve keeps no tool calls from an earlier grading.
        (trial.dir / EVIDENCE_FILE).unlink(missing_ok=True)
        evidence = resolve(source)
        write_evidence(trial.dir, evidence)
        split = split_by_dataset(evidence, case.dir, trial.dir, source.split_by)
        write_json(trial.dir / "columns.json", split.columns)
        for subcase in split.evidences:
            for name in graders:
                items = _check_items(lookup(case.id, name)(trial, subcase))
                scores[(subcase.subcase, name)] = [replace(item, subcase=subcase.subcase) for item in items]
        write_trial_scores(trial.dir, scores)
    except Exception as error:  # noqa: BLE001 - a grader is case-supplied code and may raise anything
        # Scores of an earlier grading would otherwise outlive the failure.
        for name in SCORE_FILES:
            (trial.dir / name).unlink(missing_ok=True)
        note = f"grading failed with {type(error).__name__}: {error}"
        return Outcome(ERROR, note, tuple(split.subcases), split.unscored)
    note = "" if split.evidences else "no dataset of this combined run has ground truth in the case"
    return Outcome(FINISHED, note, tuple(split.subcases), split.unscored)


def _planned(cases: tuple[Case, ...]) -> Iterator[tuple[Case, Variant, int]]:
    for case in cases:
        for variant in case.variants:
            for repeat in range(1, variant.repeats + 1):
                yield case, variant, repeat


def _run_trial(case: Case, variant: Variant, trial: Trial) -> Outcome:
    if variant.source.type == "agent_run":
        return Outcome(SKIPPED, "agent runs are not launched by this version")
    return _grade(case, list(variant.graders), variant.source, trial)


def run_suite(suite_dir: Path, out_dir: Path | None = None, job_id: str | None = None) -> bool:
    """Run every trial of the suite; returns False if any trial ended in error."""
    suite = load_suite(suite_dir)
    job_dir = (out_dir or suite.dir / "results") / (job_id or datetime.now().strftime("%Y%m%dT%H%M%S"))
    if job_dir.exists():
        raise HarnessError(f"job directory {job_dir} already exists")
    # Checked before the job directory exists, so a source that cannot be read leaves no half-written job.
    for _, variant, _ in _planned(suite.cases):
        if variant.source.type != "agent_run":
            check_source(variant.source)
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
            variant.rubric,
        )
        outcome = _run_trial(case, variant, trial)
        ok = ok and outcome.status != ERROR
        # A finished trial carries a note only when it scored nothing, which exit status 0 would hide.
        if outcome.note and outcome.status != SKIPPED:
            print(f"{case.id}/{variant.id}/{repeat:02d}: {outcome.note}", file=sys.stderr)
        write_json(trial_dir / "trial.json", _trial_record(suite.dir, variant, trial, outcome))
    write_summary(job_dir)
    write_reports(job_dir)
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
    case = load_suite(Path(record["suite_dir"])).case(record["case_id"])
    trial = Trial(
        case_id=record["case_id"],
        variant_id=record["variant_id"],
        repeat=record["repeat"],
        model=record["model"],
        effort=record["effort"],
        prompt=record["prompt"],
        settings=Path(record["settings"]) if record["settings"] else None,
        dir=trial_dir,
        rubric=Path(record["rubric"]) if record.get("rubric") else None,
    )
    outcome = _grade(case, record["graders"], _source_from_record(record["source"]), trial)
    if outcome.status == ERROR:
        print(f"{trial_dir}: {outcome.note}", file=sys.stderr)
    write_json(trial_dir / "trial.json", {**record, **outcome.record()})
    write_summary(trial_dir.parents[2])
    write_reports(trial_dir.parents[2])
    return outcome.status == FINISHED
