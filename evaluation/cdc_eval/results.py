"""Result files of a trial and of a job."""

from __future__ import annotations

import csv
import json
import statistics
from dataclasses import asdict
from pathlib import Path

from cdc_eval.model import FINISHED, ScoreItem

SUMMARY_FIELDS = ["case_id", "variant_id", "metric", "n_trials", "mean", "sd", "min", "max"]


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


def write_summary(job_dir: Path) -> None:
    """Rebuild `summary.csv` from the reward files of every finished trial in the job."""
    values: dict[tuple[str, str, str], list[float]] = {}
    for trial_file in sorted(job_dir.glob("*/*/*/trial.json")):
        trial = json.loads(trial_file.read_text())
        reward_file = trial_file.with_name("reward.json")
        if trial["status"] != FINISHED or not reward_file.is_file():
            continue
        for metric, value in json.loads(reward_file.read_text()).items():
            values.setdefault((trial["case_id"], trial["variant_id"], metric), []).append(value)
    with (job_dir / "summary.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(SUMMARY_FIELDS)
        for (case_id, variant_id, metric), series in sorted(values.items()):
            sd = statistics.stdev(series) if len(series) > 1 else ""
            mean = statistics.fmean(series)
            writer.writerow([case_id, variant_id, metric, len(series), mean, sd, min(series), max(series)])
