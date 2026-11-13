"""Command line of the evaluation harness.

Exit status: 0 when every trial finished or was skipped, whatever it scored; 1 when a trial ended
in error (a grader raised, or an agent was not registered or left no session log); 2 on any other
harness error, such as a suite that cannot be loaded or a file that
could not be fetched.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from cdc_eval.fetch import fetch_suite
from cdc_eval.model import HarnessError
from cdc_eval.report import write_reports
from cdc_eval.runner import run_suite, score_trial


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cdc-eval", description="Run and grade evaluation suites of agent runs.")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run every case of a suite")
    run.add_argument("suite", type=Path)
    run.add_argument("--out", type=Path, help="results directory (default: <suite>/results)")
    run.add_argument("--job-id", help="name of the job directory (default: a timestamp)")
    run.add_argument(
        "--only",
        action="append",
        metavar="CASE[/VARIANT]",
        help="run only this case, or one variant of it; repeatable (default: every trial)",
    )
    score = commands.add_parser("score", help="re-grade a finished trial")
    score.add_argument("trial", type=Path)
    fetch = commands.add_parser(
        "fetch", help="copy the cluster files the suite's sources name; the only networked step"
    )
    fetch.add_argument("suite", type=Path)
    report = commands.add_parser("report", help="rebuild a job's HTML reports from its result files")
    report.add_argument("job", type=Path)
    args = parser.parse_args(argv)

    try:
        if args.command == "run":
            ok = run_suite(args.suite, args.out, args.job_id, args.only)
        elif args.command == "score":
            ok = score_trial(args.trial)
        elif args.command == "report":
            write_reports(args.job)
            ok = True
        else:
            ok = fetch_suite(args.suite)
    except HarnessError as error:
        print(f"cdc-eval: {error}", file=sys.stderr)
        return 2
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
