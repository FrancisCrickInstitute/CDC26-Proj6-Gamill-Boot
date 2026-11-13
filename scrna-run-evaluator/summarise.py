#!/usr/bin/env python3
"""Tabulate many evaluator reports, one row per report, as CSV or markdown on stdout.

    python summarise.py results/                  # every *_report.json under results/
    python summarise.py a_report.json b_report.json --format csv > runs.csv

Each row has per-section verdict counts for Part 1, the judge status and mean score, and the
Part 2 reference status. Section cells read like ``4 pass, 1 warn``. Verdicts: ``pass`` / ``fail`` / ``warn`` (complete
checks), ``reported`` (complete, no verdict), ``skipped`` and ``error``. ``failed_checks`` lists
every fail, warn and error as ``section/name``. ``methods_findings`` is the number of catalogue
findings of ``structure/methods_inventory`` and ``order_violations`` the number of violated rules of
``structure/pipeline_order``. ``tables_agree_failures`` is the number of violated relations of
``consistency/tables_agree``; ``jobs_failed`` the number of failed SLURM jobs
(``process/job_log_summary``, else ``process/failures_documented``); ``rules_not_assessed`` the
number of task rules that could not be judged without a transcript (``process/task_rules``). Each of
these is empty when the check is absent, did not complete or lacks the count (older reports).
Unreadable files become a row with ``error`` set.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
from pathlib import Path
import sys

COLUMNS = ["report", "evaluation_id", "run_id", "submission", "evaluated_at_utc",
           "consistency", "structure", "process", "failed_checks",
           "tables_agree_failures", "methods_findings", "order_violations",
           "jobs_failed", "rules_not_assessed",
           "llm_judge", "judge_mean_score", "reference", "manifest_missing", "redaction", "error"]
SECTIONS = ("consistency", "structure", "process")
VERDICT_ORDER = ("pass", "fail", "warn", "reported", "skipped", "error")


def verdict(r: dict) -> str:
    status = r.get("status")
    if status != "complete":
        return status if status in ("skipped", "error") else "error"
    if r.get("passed") is True:
        return "pass"
    if r.get("passed") is False:
        return "warn" if r.get("level") == "warn" else "fail"
    return "reported"


def counts_cell(results: list[dict]) -> str:
    counts = {v: 0 for v in VERDICT_ORDER}
    for r in results:
        counts[verdict(r)] += 1
    return ", ".join(f"{n} {v}" for v, n in counts.items() if n) or "none"


def mean_score(review: dict | None) -> float | str:
    if not isinstance(review, dict):
        return ""
    if isinstance(review.get("mean_score"), (int, float)):
        return review["mean_score"]
    scores = [c.get("score") for c in review.get("criteria") or [] if isinstance(c, dict)
              and isinstance(c.get("score"), int)]
    return round(sum(scores) / len(scores), 3) if scores else ""


def check_metrics(results: list[dict], name: str) -> dict:
    """Metrics of the complete check ``name`` in one section's results; ``{}`` otherwise."""
    for r in results:
        if r.get("name") == name and r.get("status") == "complete" and isinstance(r.get("metrics"), dict):
            return r["metrics"]
    return {}


def count_or_empty(v) -> int | str:
    return v if isinstance(v, int) and not isinstance(v, bool) else ""


def methods_counts(structure: list[dict]) -> tuple[int | str, int | str]:
    """(``methods_findings``, ``order_violations``) from the structure results; ``""`` for a check
    that is absent, not complete, or whose metrics lack the count."""
    findings = check_metrics(structure, "methods_inventory").get("findings")
    return (len(findings) if isinstance(findings, list) else "",
            count_or_empty(check_metrics(structure, "pipeline_order").get("n_violation")))


def process_counts(process: list[dict]) -> tuple[int | str, int | str]:
    """(``jobs_failed``, ``rules_not_assessed``) from the process results. ``jobs_failed`` is
    ``job_log_summary`` ``n_failed``, else ``failures_documented`` ``n_failed_jobs``;
    ``rules_not_assessed`` is ``task_rules`` ``n_not_assessed``. ``""`` when absent."""
    failed = count_or_empty(check_metrics(process, "job_log_summary").get("n_failed"))
    if failed == "":
        failed = count_or_empty(check_metrics(process, "failures_documented").get("n_failed_jobs"))
    return failed, count_or_empty(check_metrics(process, "task_rules").get("n_not_assessed"))


def row_for(path: Path) -> dict:
    row = {c: "" for c in COLUMNS}
    row["report"] = str(path)
    try:
        rep = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(rep, dict):
            raise ValueError("report is not a JSON object")
    except (OSError, ValueError) as e:
        row["error"] = f"{type(e).__name__}: {e}"
        return row
    row["evaluation_id"] = rep.get("evaluation_id", "")
    row["submission"] = Path(rep.get("submission") or "").name
    row["evaluated_at_utc"] = rep.get("evaluated_at_utc", "")
    if rep.get("schema_version") != 2:
        row["error"] = f"not a run report (schema_version {rep.get('schema_version')!r})"
        return row
    row["run_id"] = rep.get("run_id", "")
    sc = rep.get("self_checks") or {}
    failed = []
    for section in SECTIONS:
        res = [r for r in sc.get(section) or [] if isinstance(r, dict)]
        row[section] = counts_cell(res)
        failed += [f"{section}/{r.get('name')}" for r in res if verdict(r) in ("fail", "warn", "error")]
        if section == "consistency":
            row["tables_agree_failures"] = count_or_empty(check_metrics(res, "tables_agree").get("n_violated"))
        elif section == "structure":
            row["methods_findings"], row["order_violations"] = methods_counts(res)
        else:
            row["jobs_failed"], row["rules_not_assessed"] = process_counts(res)
    j = sc.get("llm_judge") or {}
    row["llm_judge"] = j.get("status", "")
    if verdict(j) == "error" and j:
        failed.append(f"llm_judge/{j.get('name')}")
    row["judge_mean_score"] = mean_score(j.get("metrics")) if j.get("status") == "complete" else ""
    row["failed_checks"] = "; ".join(failed)
    ref = rep.get("reference") or {}
    row["reference"] = ref.get("status", "") + (f": {ref['reason']}" if ref.get("reason") else "")
    inp = rep.get("inputs") or {}
    row["manifest_missing"] = len(inp.get("manifest_missing") or [])
    red = inp.get("redaction")
    row["redaction"] = red.get("status", "") if isinstance(red, dict) else ""
    return row


def collect(paths: list[Path]) -> list[Path]:
    out = []
    for p in paths:
        if p.is_dir():
            out += sorted(p.rglob("*_report.json"))
        else:
            out.append(p)
    return out


def to_csv(rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def to_markdown(rows: list[dict]) -> str:
    def cell(v) -> str:
        return str(v).replace("|", "\\|").replace("\n", " ")
    lines = ["| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    lines += ["| " + " | ".join(cell(r[c]) for c in COLUMNS) + " |" for r in rows]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tabulate evaluator reports (one row per report)")
    ap.add_argument("paths", nargs="*", type=Path, default=[Path("results")],
                    help="report files or directories to scan for *_report.json (default: results/)")
    ap.add_argument("--format", choices=("markdown", "csv"), default="markdown")
    args = ap.parse_args(argv)
    files = collect(args.paths)
    if not files:
        print("no *_report.json files found", file=sys.stderr)
        return 1
    rows = [row_for(p) for p in files]
    sys.stdout.write(to_csv(rows) if args.format == "csv" else to_markdown(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
