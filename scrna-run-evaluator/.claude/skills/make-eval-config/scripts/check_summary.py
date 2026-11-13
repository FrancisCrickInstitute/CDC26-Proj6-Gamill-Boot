#!/usr/bin/env python3
"""Summarise an evaluation report for config authoring: what ran, and which rows need a look.

    python check_summary.py results/<config_id>__<run_id>_report.json

Prints one line per check, then every row that did not come out clean (a claim that was not
found, a parameter missing from the code, a relation with a missing table, a threshold that was
not assessed, a rule in error). Each such row is either a mistake in the config (wrong file,
column or pattern) or a real finding about the run; the summary cannot tell which.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

CLEAN = {"match", "holds", "ok", "pass", "present", "remote_only", "not_applicable"}
ROW_LISTS = ("claims", "params", "relations", "thresholds", "rules", "artifacts")
DROP = {"hits", "allowed_hits", "violations", "failing_rows", "report_excerpt", "description"}


def verdict(r: dict) -> str:
    if r.get("status") != "complete":
        return str(r.get("status", "?")).upper()
    passed = r.get("passed")
    if passed is True:
        return "pass"
    if passed is False:
        return "WARN" if r.get("level") == "warn" else "FAIL"
    return "n/a"


def checks(section):
    if isinstance(section, list):
        return [c for c in section if isinstance(c, dict)]
    if isinstance(section, dict):
        return [section] if "status" in section else [dict(v, name=v.get("name", k))
                                                      for k, v in section.items() if isinstance(v, dict)]
    return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report", help="a *_report.json written by evaluate.py")
    ap.add_argument("--width", type=int, default=260, help="characters shown per row")
    args = ap.parse_args()
    report = json.loads(Path(args.report).read_text(encoding="utf-8"))

    inputs = report.get("inputs") or {}
    print(f"config: {report.get('evaluation_id')}   run: {report.get('run_id')}   layout: {inputs.get('layout')}")
    errors = inputs.get("extract_errors") or {}
    print(f"extracted values: {len(inputs.get('extracted') or {})}   extractor errors: {len(errors)}")
    for name, why in errors.items():
        print(f"    {name}: {why}")
    if inputs.get("missing"):
        print(f"missing inputs: {', '.join(map(str, inputs['missing']))}")

    attention = []
    for section, body in (report.get("self_checks") or {}).items():
        print(f"\n== {section} ==")
        for c in checks(body):
            name = c.get("name") or c.get("type") or section
            print(f"{verdict(c):8} {name}: {str(c.get('reasoning') or '')[:200]}")
            metrics = c.get("metrics") or {}
            for key in ROW_LISTS:
                for row in metrics.get(key) or []:
                    if isinstance(row, dict) and row.get("status") not in CLEAN:
                        attention.append((name, row))

    if attention:
        print("\n== rows to look at (config mistake or real finding) ==")
        for name, row in attention:
            slim = {k: v for k, v in row.items() if k not in DROP and v not in (None, [], {})}
            print(f"{name}: {json.dumps(slim, default=str)[:args.width]}")
    else:
        print("\nno row needs attention")


if __name__ == "__main__":
    main()
