"""Report assembly: ``inputs``, ``self_checks`` (Part 1), ``reference`` (Part 2)."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

from .extractors import build_answer
from .html_text import strip_payloads
from .judge_common import Redactor
from .reference.refs_loader import reference_status
from .registry import CheckResult, load_check_modules, normalise_spec, run_check
from .run_loader import MANIFEST_NAME, RunBundle, layout_overrides, load_run

SCHEMA_VERSION = 2

# Exit codes of the CLI.
EXIT_OK = 0
EXIT_JUDGE_ERROR = 2
EXIT_MANIFEST_MISSING = 3

# Where the shared redactor (ctx["redact"]) is applied; recorded in report.inputs.redaction.
REDACTION_SCOPE = ["process timeline", "task prompt", "process rule evidence and failure messages",
                   "judge prompt parts"]

# config key under self_checks -> (report section / registry section)
LIST_SECTIONS = (("checks", "consistency"), ("structure", "structure"), ("process", "process"))

# Process checks that read the transcript when the run has one. ``--no-trace`` skips these and
# nothing else: ``trace_summary`` always, the other two only when a transcript exists (without
# one they already work from the scripts, the run folder and the job logs).
TRANSCRIPT_CHECKS = ("trace_summary", "task_rules", "failures_documented")
NO_TRACE_REASON = "disabled by --no-trace"

# ctx["cache"] keys handed to the HTML dashboard through ``extras``; never stored in the JSON.
EXTRAS_KEYS = ("timeline", "task_prompt", "task_source", "job_table", "actions_entries")

LIMITATIONS = [
    "Part 1 (self_checks) tests the run against its own artifacts and general knowledge; it does not establish biological correctness.",
    "Only the small tables, scripts, write-up and transcript left in the run folder are checked; full results that stay remote are not recomputed.",
    "An LLM's judgment is an advisory review, not a verified biological ground truth.",
    "The methods checks read the scripts statically: step order is the line order of the scripts (or the order of the SLURM job logs when the run has them), and arguments that are not literals cannot be judged.",
    "Without a transcript the process checks rest on the agent's own actions log and the SLURM job logs: what the agent did outside a logged job, or did not write down, is not seen, and task rules that need the transcript are reported as not assessed.",
    "Agreement with a reference (Part 2) measures agreement with one published analysis, not correctness.",
]


def check_config(cfg: dict) -> None:
    """Raise ``ValueError`` unless ``cfg`` is a JSON object with ``"schema_version": 2``."""
    if not isinstance(cfg, dict):
        raise ValueError("config must be a JSON object")
    v = cfg.get("schema_version")
    if v != SCHEMA_VERSION:
        raise ValueError(f"unsupported schema_version {v!r} (expected {SCHEMA_VERSION}); "
                         "scBench-style answer.json configs are not supported")


def _resolve(root: Path, p: str | None) -> Path | None:
    if not p:
        return None
    q = Path(p)
    return q if q.is_absolute() else Path(root) / q


def build_context(cfg: dict, bundle: RunBundle, root: Path, options: dict | None = None,
                  config_path: Path | None = None) -> dict:
    sc = cfg.get("self_checks") or {}
    # One redactor for the whole run (raises ValueError on a bad pattern). Disabled by default.
    redactor = Redactor.from_config(cfg.get("redaction"))
    answer, sources, errors = build_answer(bundle, cfg.get("extract"))
    headline = (bundle.manifest or {}).get("headline")
    return {
        "config": cfg,
        "config_path": Path(config_path) if config_path else None,
        "root": Path(root),
        "options": dict(options or {}),
        "answer": answer,
        "answer_sources": sources,
        "extract_errors": errors,
        "headline": headline if isinstance(headline, dict) else {},
        "task": cfg.get("task"),
        "meta_dir": _resolve(root, sc.get("meta")),
        "task_rules_path": _resolve(root, sc.get("task_rules")),
        "results": {"consistency": [], "structure": [], "process": [], "llm_judge": None},
        "cache": {},
        "redact": redactor,
    }


def prime_trace_cache(bundle: RunBundle, ctx: dict) -> None:
    """Fill ``ctx["cache"]`` ``task_prompt`` / ``task_source`` / ``timeline`` from the transcript,
    even when no process check is configured, so the judge does not fall back to the config's
    task text. No-op with ``--no-trace``, without a transcript, or when a check already did it.
    A parse failure is recorded in ``ctx["cache"]["trace_error"]``; it never stops the run."""
    if ctx["options"].get("no_trace") or bundle.transcript_path is None or "timeline" in ctx["cache"]:
        return
    from .self_checks.trace import prime_cache
    try:
        prime_cache(bundle, ctx)
    except Exception as e:  # noqa: BLE001 - the judge still runs on the config's task text
        ctx["cache"]["trace_error"] = f"{type(e).__name__}: {e}"


def skipped_by_no_trace(name: str, bundle: RunBundle, options: dict) -> bool:
    """True when ``--no-trace`` disables process check ``name``: it would read the transcript.
    Checks that never read it (job logs, actions log, scripts) still run, and so do
    ``task_rules`` and ``failures_documented`` on a run that has no transcript to read."""
    if not options.get("no_trace") or name not in TRANSCRIPT_CHECKS:
        return False
    return name == "trace_summary" or bundle.transcript_path is not None


def run_self_checks(cfg: dict, bundle: RunBundle, ctx: dict) -> dict:
    load_check_modules()
    sc = cfg.get("self_checks") or {}
    opts = ctx["options"]
    out = {}
    for key, section in LIST_SECTIONS:
        results = []
        for item in sc.get(key) or []:
            name = None
            if section == "process" and opts.get("no_trace"):
                try:
                    name = normalise_spec(item)["type"]
                except ValueError:
                    name = None  # run_check reports the bad spec
            if name is not None and skipped_by_no_trace(name, bundle, opts):
                res = CheckResult.skipped(name, NO_TRACE_REASON)
            else:
                res = run_check(section, item, bundle, ctx)
            results.append(res)
            ctx["results"][section].append(res)
        out[section] = [r.to_dict() for r in results]

    prime_trace_cache(bundle, ctx)
    jcfg = sc.get("judge")
    jname = jcfg.get("type", "self_judge") if isinstance(jcfg, dict) else "self_judge"
    if not isinstance(jcfg, dict):
        res = CheckResult.skipped(jname, "no judge block in config")
    elif not opts.get("judge"):
        res = CheckResult.skipped(jname, "judge not requested (--judge not given)")
    else:
        res = run_check("llm_judge", {**jcfg, "type": jname}, bundle, ctx)
    ctx["results"]["llm_judge"] = res
    out["llm_judge"] = res.to_dict()
    return out


def missing_inputs(bundle: RunBundle, ctx: dict) -> list[str]:
    """Inputs the run's layout expects that are absent. Informational; checks decide their own
    status. A ``v2`` run is not told it lacks ``analysis.md`` or ``pyproject.toml``."""
    lay = bundle.layout
    miss = []
    if bundle.report_md is None:
        miss.append(bundle.report_md_name)
    for key, name in (lay.get("documents") or {}).items():
        if key not in bundle.documents:
            miss.append(name)
    if not bundle.tables and not bundle.large_tables:
        miss.append("/, ".join(lay.get("table_dirs") or ["outputs"]) + "/")
    if not bundle.scripts:
        miss.append("scripts/")
    if bundle.transcript_path is None:
        miss.append("logs/*.jsonl")
    if bundle.manifest_error or (bundle.manifest is None and lay.get("expects_manifest")):
        miss.append(MANIFEST_NAME + (f" ({bundle.manifest_error})" if bundle.manifest_error else ""))
    for name in lay.get("env_expected") or []:
        if not bundle.env.get(name, {}).get("present"):
            miss.append(name)
    sc = ctx["config"].get("self_checks") or {}
    if ctx["meta_dir"] is not None and not ctx["meta_dir"].is_dir():
        miss.append(sc["meta"].rstrip("/") + "/")
    if ctx["task_rules_path"] is not None and not ctx["task_rules_path"].is_file():
        miss.append(sc["task_rules"])
    return miss


def large_tables_record(bundle: RunBundle) -> dict:
    """``inputs.large_tables``: ``{path: {"bytes", "restricted"}}`` for the tables that were listed
    and not loaded, plus ``"uncompressed_bytes"`` for a ``.gz`` and ``"read": true`` when a check
    or extractor read the table by name. Headers are not copied into the report."""
    out = {}
    for rel, t in sorted(bundle.large_tables.items()):
        out[rel] = {"bytes": t.get("bytes"), "restricted": bool(t.get("restricted"))}
        if t.get("uncompressed_bytes") is not None:
            out[rel]["uncompressed_bytes"] = t["uncompressed_bytes"]
        if t.get("read"):
            out[rel]["read"] = True
    return out


def manifest_missing(bundle: RunBundle) -> list[str]:
    """Files that ``results_manifest.json`` names but the run folder lacks (-> exit code 3).

    Every top-level manifest entry that is an object with a ``file`` or ``glob`` string is
    checked against the run folder (paths relative to the run root). An entry is exempt when it
    is marked remote (``"remote": true`` or ``"location": "remote"``) or its path is absolute.
    A ``file`` counts as missing if it is not a regular file inside the run; a ``glob`` if it
    matches no file. No manifest, or an unparseable one, gives ``[]`` (the latter is listed under
    ``inputs.missing`` instead)."""
    out = []
    for key, entry in (bundle.manifest or {}).items():
        if not isinstance(entry, dict):
            continue
        if entry.get("remote") is True or entry.get("location") == "remote":
            continue
        ref = entry.get("file") if isinstance(entry.get("file"), str) else None
        pattern = entry.get("glob") if ref is None and isinstance(entry.get("glob"), str) else None
        target = ref or pattern
        if not target or target.startswith("/"):
            continue
        if ref is not None and not bundle.exists(ref):
            out.append(f"{key}: {ref}")
        elif pattern is not None and not bundle.glob(pattern):
            out.append(f"{key}: {pattern} (no matching files)")
    return out


def redaction_record(ctx: dict) -> dict:
    """What the shared redactor actually did over the whole run (``report.inputs.redaction``)."""
    red = ctx.get("redact")
    if isinstance(red, Redactor):
        rec = red.record()
    else:
        rec = dict(ctx["cache"].get("redaction") or {"status": "unknown", "reason": "custom redactor in ctx"})
    rec["scope"] = list(REDACTION_SCOPE) if rec.get("status") != "none applied" else []
    return rec


def fallback_task_prompt(bundle: RunBundle, ctx: dict) -> tuple[str, str] | None:
    """-> (redacted text, source) for the dashboard when the trace cache holds no task prompt
    (no transcript, a transcript without one, or ``--no-trace``), else ``None``. The text and the
    source are those of ``judge.get_task_prompt``, the one function that decides the task prompt,
    so the page shows what the judge is given: under ``--no-trace`` on a run that has a
    transcript that is ``task_prompt.md`` in the run folder, else the config's ``task.fallback``,
    labelled with that source. The transcript is not read here. HTML only, never in the JSON."""
    if ctx["cache"].get("task_prompt"):
        return None
    from .self_checks.judge import get_task_prompt
    try:
        text, source = get_task_prompt(ctx, bundle)
    except Exception:  # noqa: BLE001 - an unreadable task_prompt.md must not stop the report
        return None
    if not isinstance(text, str) or not text.strip():
        return None
    return ctx["redact"](strip_payloads(text)), source


def build_report(cfg: dict, bundle: RunBundle, root: Path, options: dict | None = None,
                 config_path: Path | None = None, refs_root: Path | None = None,
                 extras: dict | None = None) -> dict:
    """Build the report dict. If ``extras`` is a dict it is filled with data that is not stored
    in the JSON report but is shown in the HTML dashboard (``EXTRAS_KEYS``): ``timeline`` (from
    the transcript; absent with ``--no-trace``), ``task_prompt`` and ``task_source`` (what the
    judge is given, see ``judge.get_task_prompt`` and ``fallback_task_prompt``), and ``job_table`` and
    ``actions_entries`` (set by the job-log checks). All are already redacted with the run's
    redactor."""
    options = dict(options or {})
    ctx = build_context(cfg, bundle, root, options, config_path)
    report = {
        "schema_version": SCHEMA_VERSION,
        "evaluation_id": cfg.get("id", "unknown"),
        "run_id": bundle.run_id,
        "submission": str(bundle.root),
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        "inputs": {
            "layout": bundle.layout.get("name"),
            "report_md": bundle.report_md_name if bundle.report_md is not None else None,
            "documents": {k: bundle.document_name(k) for k in sorted(bundle.documents)},
            "tables": sorted(bundle.tables),
            "layout_overrides": layout_overrides(bundle.layout),
            "large_tables": large_tables_record(bundle),
            "skipped_files": [dict(s) for s in bundle.skipped_files],
            "scripts": sorted(bundle.scripts),
            "job_logs": [dict(j) for j in bundle.job_logs],
            "figures": len(bundle.figures),
            "objects": [{"path": o["path"], "bytes": o["bytes"]} for o in bundle.objects],
            "transcript": (bundle.transcript_path.relative_to(bundle.root).as_posix()
                           if bundle.transcript_path else None),
            "manifest": bundle.manifest is not None,
            "env": bundle.env,
            "guard_state": bundle.guard_state,
            "missing": missing_inputs(bundle, ctx),
            "manifest_missing": manifest_missing(bundle),
            "extracted": ctx["answer"],
            "extract_sources": ctx["answer_sources"],
            "extract_errors": ctx["extract_errors"],
            "redaction": None,
            "judge_truncation": None,
            "file_hashes": {},
        },
    }
    report["self_checks"] = run_self_checks(cfg, bundle, ctx)
    report["reference"] = reference_status(cfg, root, refs_root, disabled=bool(options.get("no_reference")))
    report["limitations"] = list(LIMITATIONS)
    # Before the hashes and the redaction record: this may read task_prompt.md and redact it.
    task_prompt = fallback_task_prompt(bundle, ctx) if extras is not None else None
    # Filled last so lazily read tables are included (and large tables read by name are marked).
    report["inputs"]["file_hashes"] = dict(sorted(bundle.file_hashes.items()))
    report["inputs"]["large_tables"] = large_tables_record(bundle)
    # The judge (WP4) records its truncation in ctx["cache"]. Redaction is recorded from the one
    # shared redactor, so it covers the timeline, task prompt and rule evidence, not just the judge.
    if "judge_truncation" in ctx["cache"]:
        report["inputs"]["judge_truncation"] = ctx["cache"]["judge_truncation"]
    report["inputs"]["redaction"] = redaction_record(ctx)
    if ctx["cache"].get("trace_error"):
        report["inputs"]["trace_error"] = ctx["cache"]["trace_error"]
    if extras is not None:
        for key in EXTRAS_KEYS:
            if ctx["cache"].get(key) is not None:
                extras[key] = ctx["cache"][key]
        if task_prompt is not None:
            extras["task_prompt"], extras["task_source"] = task_prompt
    return report


def _verdict(r: dict) -> str:
    if r["status"] != "complete":
        return r["status"]
    if r["passed"] is True:
        return "PASS"
    if r["passed"] is False:
        return "WARN" if r.get("level") == "warn" else "FAIL"
    return "reported"


def summary_lines(report: dict) -> list[str]:
    inp = report["inputs"]
    lines = [f"Run: {report['submission']} (run_id {report['run_id']})",
             f"Extracted: {len(inp['extracted'])} values, {len(inp['extract_errors'])} errors"]
    for k, why in inp["extract_errors"].items():
        lines.append(f"  extract {k}: {why}")
    lines.append("Missing inputs: " + (", ".join(inp["missing"]) or "none"))
    if inp.get("manifest_missing"):
        lines.append("Files named in results_manifest.json but absent: " + ", ".join(inp["manifest_missing"]))
    lines.append("Part 1 self_checks:")
    sc = report["self_checks"]
    missing_skips = []
    for section in ("consistency", "structure", "process"):
        res = sc.get(section, [])
        counts = {s: sum(r["status"] == s for r in res) for s in ("complete", "skipped", "error")}
        lines.append(f"  {section}: " + ", ".join(f"{n} {s}" for s, n in counts.items()))
        for r in res:
            lines.append(f"    {r['name']}: {_verdict(r)}" + (f" ({r['reasoning']})" if r["status"] != "complete" else ""))
            if r["status"] == "skipped" and r["reasoning"].startswith("missing input"):
                missing_skips.append(f"{section}/{r['name']}")
    j = sc["llm_judge"]
    lines.append(f"  llm_judge: {j['status']}" + (f" ({j['reasoning']})" if j["status"] != "complete" else ""))
    lines.append("  skipped for lack of a file: " + (", ".join(missing_skips) or "none"))
    ref = report["reference"]
    lines.append(f"Part 2 reference: {ref['status']}" + (f": {ref['reason']}" if ref.get("reason") else ""))
    return lines


_UNSAFE = re.compile(r"[^A-Za-z0-9._-]+")


def report_filename(config_id: str, run_id: str) -> str:
    """``{config_id}__{run_id}_report.json``; characters outside ``[A-Za-z0-9._-]`` become ``_``."""
    def safe(s):
        return _UNSAFE.sub("_", str(s)).strip("._") or "unknown"
    return f"{safe(config_id)}__{safe(run_id)}_report.json"


def exit_code(report: dict, options: dict) -> int:
    """3 if a file named in the run manifest is missing; else 2 if ``--judge`` was given and the
    judge errored; else 0. (3 wins over 2: a broken submission is not fixed by re-running.)"""
    if report["inputs"].get("manifest_missing"):
        return EXIT_MANIFEST_MISSING
    if options.get("judge") and report["self_checks"]["llm_judge"]["status"] == "error":
        return EXIT_JUDGE_ERROR
    return EXIT_OK


def run(cfg: dict, submission: Path, output: Path, options: dict, root: Path,
           config_path: Path | None = None, refs_root: Path | None = None) -> tuple[int, Path]:
    """Load, check, write ``{config_id}__{run_id}_report.json`` (and, unless ``options["html"]``
    is false, the ``_report.html`` dashboard beside it) and print a summary.
    -> (exit code, report path); see ``exit_code``."""
    bundle = load_run(submission, cfg.get("report_md"), layout=cfg.get("layout"),
                      run_label=options.get("run_label"))
    extras: dict = {}
    report = build_report(cfg, bundle, root, options, config_path, refs_root, extras=extras)
    output.mkdir(parents=True, exist_ok=True)
    target = output / report_filename(cfg.get("id", "unknown"), report["run_id"])
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                      encoding="utf-8")
    dashboard = None
    if options.get("html", True):
        from .html_report import html_path_for, write_html
        try:
            dashboard = write_html(report, html_path_for(target), extras)
        except (OSError, ValueError) as e:  # the JSON report is already written; do not fail the run
            print(f"warning: could not write the HTML dashboard: {type(e).__name__}: {e}", file=sys.stderr)
    for line in summary_lines(report):
        print(line)
    print("Report:", target)
    if dashboard is not None:
        print("Dashboard:", dashboard)
    return exit_code(report, options), target
