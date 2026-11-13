"""Result files of a trial and of a job."""

from __future__ import annotations

import csv
import json
import statistics
from dataclasses import asdict, dataclass
from pathlib import Path

from cdc_eval.model import FINISHED, Evidence, HarnessError, ScoreItem

SUMMARY_FIELDS = ["case_id", "variant_id", "metric", "n_trials", "mean", "sd", "min", "max"]
EVIDENCE_FILE = "evidence.json"


Scores = dict[tuple[str, str], list[ScoreItem]]


def rewards(scores: Scores) -> dict[str, float]:
    """Weighted mean of each grader's scorable items, per subcase, and each raw metric as `<grader>.<item>`.

    A grader with no scorable item has no mean; a metric is a non-scorable item that carries a value.
    """
    out: dict[str, float] = {}
    for (subcase, grader), items in scores.items():
        key = f"{subcase}/{grader}" if subcase else grader
        mean = _weighted_mean(items)
        if mean is not None:
            out[key] = mean
        out.update({f"{key}.{i.item}": i.value for i in items if not i.scorable and i.value is not None})
    return out


def _weighted_mean(items: list[ScoreItem]) -> float | None:
    scorable = [(i.value, i.weight) for i in items if i.scorable and i.value is not None]
    weight = sum(w for _, w in scorable)
    return sum(v * w for v, w in scorable) / weight if weight else None


def write_trial_scores(trial_dir: Path, scores: Scores) -> None:
    lines = [json.dumps({"grader": grader, **asdict(item)}) for (_, grader), items in scores.items() for item in items]
    (trial_dir / "scores.jsonl").write_text("".join(line + "\n" for line in lines))
    (trial_dir / "reward.json").write_text(json.dumps(rewards(scores), indent=2) + "\n")


def write_json(path: Path, record: dict) -> None:
    path.write_text(json.dumps(record, indent=2) + "\n")


def write_evidence(trial_dir: Path, evidence: Evidence) -> None:
    """Keep what the run did beside its scores, so a report can show it after the source is gone."""
    record = {
        "tool_calls": [asdict(call) for call in evidence.tool_calls],
        "tokens": evidence.tokens,
        "turns": evidence.turns,
        "error_turns": evidence.error_turns,
        "error_turn_tokens": evidence.error_turn_tokens,
        "wall_time_s": evidence.wall_time_s,
    }
    write_json(trial_dir / EVIDENCE_FILE, record)


@dataclass(frozen=True)
class Spread:
    n: int
    mean: float
    # None for a single trial, which has no spread.
    sd: float | None
    min: float
    max: float


def spread(series: list[float]) -> Spread:
    sd = statistics.stdev(series) if len(series) > 1 else None
    return Spread(len(series), statistics.fmean(series), sd, min(series), max(series))


def load_json(path: Path) -> dict:
    """A result file's JSON object; a file that does not parse to one is a `HarnessError`."""
    try:
        record = json.loads(path.read_text())
    except json.JSONDecodeError as error:
        raise HarnessError(f"{path} is not valid JSON: {error}") from error
    if not isinstance(record, dict):
        raise HarnessError(f"{path} does not hold a JSON object")
    return record


def reward_series(job_dir: Path) -> dict[tuple[str, str, str], list[float]]:
    """Each metric's values over the finished trials of the job, keyed by case, variant and metric."""
    values: dict[tuple[str, str, str], list[float]] = {}
    for trial_file in sorted(job_dir.glob("*/*/*/trial.json")):
        trial = load_json(trial_file)
        reward_file = trial_file.with_name("reward.json")
        if trial["status"] != FINISHED or not reward_file.is_file():
            continue
        for metric, value in load_json(reward_file).items():
            values.setdefault((trial["case_id"], trial["variant_id"], metric), []).append(value)
    return values


def write_summary(job_dir: Path) -> None:
    """Rebuild `summary.csv` from the reward files of every finished trial in the job."""
    with (job_dir / "summary.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(SUMMARY_FIELDS)
        for (case_id, variant_id, metric), series in sorted(reward_series(job_dir).items()):
            s = spread(series)
            writer.writerow([case_id, variant_id, metric, s.n, s.mean, "" if s.sd is None else s.sd, s.min, s.max])
