"""Command line of the evaluation harness.

Exit status: 0 when every trial finished or was skipped, whatever it scored; 1 when a grader
raised; 2 on any other harness error, such as a suite that cannot be loaded.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from cdc_eval.model import HarnessError
from cdc_eval.runner import run_suite, score_trial


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cdc-eval", description="Run and grade evaluation suites of agent runs.")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run every case of a suite")
    run.add_argument("suite", type=Path)
    run.add_argument("--out", type=Path, help="results directory (default: <suite>/results)")
    run.add_argument("--job-id", help="name of the job directory (default: a timestamp)")
    score = commands.add_parser("score", help="re-grade a finished trial")
    score.add_argument("trial", type=Path)
    args = parser.parse_args(argv)

    try:
        ok = run_suite(args.suite, args.out, args.job_id) if args.command == "run" else score_trial(args.trial)
    except HarnessError as error:
        print(f"cdc-eval: {error}", file=sys.stderr)
        return 2
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
