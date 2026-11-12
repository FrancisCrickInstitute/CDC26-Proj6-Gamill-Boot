"""Build evaluations.csv from the run folders in evaluations/.

Each subfolder of evaluations/ is one run and should contain meta.json,
verdict.json, log_check.json and transcript.json (JSON Lines).

Run from anywhere:  python docs/build_evaluations.py
"""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVAL_DIR = HERE / "evaluations"
OUT = HERE / "evaluations.csv"

COLUMNS = [
    "Analysis model",
    "Skills",
    "Time of judgement",
    "Analysis began",
    "Analysis finished",
    "Verdict",
    "Warnings",
]


def parse_ts(value):
    """Parse an ISO 8601 timestamp such as 2026-11-12T14:49:36.470Z."""
    if not isinstance(value, str):
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def human(dt):
    return dt.astimezone(timezone.utc).strftime("%d %b %Y, %H:%M:%S UTC") if dt else ""


def collect_timestamps(obj, out):
    """Gather every "timestamp" value at any depth of a JSON record."""
    if isinstance(obj, dict):
        for key, val in obj.items():
            if key == "timestamp":
                dt = parse_ts(val)
                if dt:
                    out.append(dt)
            else:
                collect_timestamps(val, out)
    elif isinstance(obj, list):
        for item in obj:
            collect_timestamps(item, out)


def transcript_span(path):
    stamps = []
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    collect_timestamps(json.loads(line), stamps)
                except json.JSONDecodeError:
                    continue
    return (min(stamps), max(stamps)) if stamps else (None, None)


def load_json(path):
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def skills_text(skills):
    """meta.json "skills" list as text; an empty or missing list reads "None"."""
    if isinstance(skills, str):
        skills = [skills]
    names = [str(s).strip() for s in (skills or []) if str(s).strip()]
    return ", ".join(names) or "None"


def build_row(run):
    meta = load_json(run / "meta.json")
    verdict = load_json(run / "verdict.json")
    log_check = load_json(run / "log_check.json")
    began, finished = transcript_span(run / "transcript.json")
    return {
        "Analysis model": meta.get("model", run.name),
        "Skills": skills_text(meta.get("skills")),
        "Time of judgement": human(parse_ts(meta.get("judged"))),
        "Analysis began": human(began),
        "Analysis finished": human(finished),
        "Verdict": verdict.get("verdict", ""),
        "Warnings": len(log_check.get("warnings", [])),
    }


def main():
    runs = sorted(p for p in EVAL_DIR.iterdir() if p.is_dir())
    rows = [build_row(run) for run in runs]
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} row(s) to {OUT}")


if __name__ == "__main__":
    main()
