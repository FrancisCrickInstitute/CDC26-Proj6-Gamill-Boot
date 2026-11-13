#!/usr/bin/env python3
"""Evaluate a full Claude Code agent run folder. No agent execution and no Anthropic API key.

The run folder is in the ``v2`` layout (``report.html``, ``decision_log.md``,
``actions_reasons_log.txt``, ``tables/``, ``scripts/``, ``logs/``, ``env/``) or the older ``v1``
layout (``analysis.md``, ``outputs/``). ``--no-trace`` skips only the process checks that would
read a transcript (``scrna_eval.report.skipped_by_no_trace``).

Exit codes: 0 ok; 2 if ``--judge`` was given and the judge errored; 3 if a file named in
``results_manifest.json`` is missing from the run (see ``scrna_eval.report.manifest_missing``;
3 wins over 2). Usage and configuration errors exit 2 (argparse). The report is always written
before a 2 or 3 is returned.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from scrna_eval.judge_common import CODE_ACCESS_MODES  # noqa: E402
from scrna_eval.report import check_config, run  # noqa: E402
from scrna_eval.run_loader import looks_like_run, resolve_layout  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description="Evaluate an scRNA-seq agent's run folder")
    ap.add_argument("--config", type=Path, required=True, help="evaluation configuration JSON (schema_version 2)")
    ap.add_argument("--submission", type=Path, required=True,
                    help="run folder (report.html, decision_log.md, actions_reasons_log.txt, tables/, "
                         "scripts/, logs/, env/; the older analysis.md + outputs/ layout is still read)")
    ap.add_argument("--run-label", default=None, metavar="LABEL",
                    help="name for this run; the run ID becomes LABEL-<hash> (default: the transcript "
                         "session ID, else the folder name plus a hash)")
    ap.add_argument("--output", type=Path, default=Path("results"))
    ap.add_argument("--judge", action="store_true", help="run the Claude Code LLM judge")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--no-trace", action="store_true",
                    help="do not read the transcript: trace_summary is skipped, and so are task_rules and "
                         "failures_documented when the run has a transcript; the other process checks "
                         "still run; the judge gets no timeline and takes the task text from "
                         "task_prompt.md in the run folder, else the config's fallback")
    ap.add_argument("--judge-code-access", choices=CODE_ACCESS_MODES, default=None,
                    help="override the config's judge code_access: excerpts (scripts inlined, no tools; "
                         "default) or read_only (Read/Grep/Glob over a temp copy of the run)")
    ap.add_argument("--refs", type=Path, default=None, metavar="DIR",
                    help="Part 2 reference root; refs/<task>/ is looked up here "
                         "(default: refs/ in the evaluator directory, i.e. the config's reference.dir)")
    ap.add_argument("--no-reference", action="store_true", help="skip Part 2 (reference) entirely")
    ap.add_argument("--no-html", action="store_true",
                    help="do not write the _report.html dashboard next to the JSON report")
    args = ap.parse_args()

    try:
        cfg = json.loads(args.config.read_text(encoding="utf-8"))
        check_config(cfg)
    except (OSError, json.JSONDecodeError, ValueError) as e:
        ap.error(f"invalid config {args.config}: {e}")
    folder = args.submission.resolve()
    if not folder.is_dir():
        ap.error(f"Submission directory not found: {folder}")
    report_md = cfg.get("report_md")
    if not looks_like_run(folder, report_md or "analysis.md"):
        ap.error(f"{folder} does not look like a run folder: none of report.html, decision_log.md, "
                 f"{report_md or 'analysis.md'}, tables/, outputs/, scripts/, logs/ or results_manifest.json")
    try:
        resolve_layout(cfg, folder, report_md)
    except ValueError as e:
        ap.error(f"invalid config {args.config}: {e}")
    options = {"judge": args.judge, "model": args.model, "timeout": args.timeout,
               "no_trace": args.no_trace, "judge_code_access": args.judge_code_access,
               "no_reference": args.no_reference, "html": not args.no_html,
               "run_label": args.run_label}
    refs_root = args.refs.resolve() if args.refs is not None else None
    try:
        code, _ = run(cfg, folder, args.output, options, ROOT, config_path=args.config.resolve(),
                      refs_root=refs_root)
    except ValueError as e:  # e.g. a bad redaction pattern in the config
        ap.error(f"invalid config: {e}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
