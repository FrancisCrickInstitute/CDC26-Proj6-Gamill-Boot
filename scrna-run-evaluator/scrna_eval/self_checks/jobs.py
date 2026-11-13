"""Process evidence without a transcript: SLURM job logs and the agent's actions log.

Two parsers and four ``process`` checks:

- ``parse_job_log(text)`` / ``build_job_table(bundle, expected)``: one row per
  ``logs/<script>_<jobid>.out`` with an outcome (``ok`` / ``failed`` / ``expected_error``).
- ``parse_actions_log(text)``: entries of ``actions_reasons_log.txt`` with tags and job IDs.
- ``job_log_summary`` (no verdict), ``failures_documented`` (job-log variant, reached through the
  dispatch in ``trace.failures_documented`` when the run has no transcript; with a transcript and
  job logs that check merges both sources and uses ``job_documentation`` from here),
  ``scripts_executed`` and ``deviations_reported`` (no verdict).

Job logs are read through ``bundle.read_text`` so their hashes are recorded. Free text that
reaches a result or ``ctx["cache"]`` goes through ``ctx["redact"]``.
"""
from __future__ import annotations

import fnmatch
import re

from scrna_eval.registry import CheckResult, MissingInput, register

ERROR_CHARS = 200
EXCERPT_CHARS = 300
MAX_TERMS = 8

OUTCOMES = ("ok", "failed", "expected_error")

# ---------------------------------------------------------------------------------------------
# Job log parser
# ---------------------------------------------------------------------------------------------

_ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b[@-Z\\-_]")
_PY_TB = re.compile(r"^\s*Traceback \(most recent call last\)")
_R_ERROR = re.compile(r"^Error(?: in |:|$)")
_R_HALT = re.compile(r"^\s*Execution halted\s*$")
_SLURM = re.compile(r"slurmstepd: error|\bCANCELLED\b")
# An exception line at column 0 with no traceback (a probe that prints "ModuleNotFoundError: ...").
_EXC_LINE = re.compile(r"^[A-Za-z_][\w.]*(?:Error|Exception): \S")
_PY_SKIP = re.compile(r"^(?:Traceback \(most recent call last\)|During handling of the above exception|"
                      r"The above exception was the direct cause)")


def strip_ansi(text: str) -> str:
    """Remove ANSI escape sequences and carriage returns (progress bars)."""
    return _ANSI.sub("", text or "").replace("\r", "\n")


def _clip(text: str, n: int = ERROR_CHARS) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 3] + "..."


def parse_job_log(text: str) -> dict:
    """``{"error_kinds": [...], "first_error": str | None, "n_lines": int}`` for one job log.

    Error kinds, in order of first appearance: ``python_traceback``; ``r_error`` (an ``Error``
    line at column 0 followed, anywhere later, by ``Execution halted``); ``slurm``
    (``slurmstepd: error`` or ``CANCELLED``); ``error_line`` (an exception line such as
    ``ModuleNotFoundError: ...`` at column 0, reported only when none of the other three kinds
    is present). ``first_error`` is one line, at most 200
    characters: the exception line of the first traceback, the R error line (joined with the
    next line when the message wraps) or the SLURM line.
    """
    lines = strip_ansi(text).split("\n")
    halted = any(_R_HALT.match(ln) for ln in lines)
    found: list[tuple[int, str, str]] = []      # (line index, kind, message)
    seen = set()
    bare: dict[str, tuple[int, str, str]] = {}
    for i, ln in enumerate(lines):
        if "python_traceback" not in seen and _PY_TB.match(ln):
            msg = ln.strip()
            for nxt in lines[i + 1:]:
                if nxt.strip() and not nxt[:1].isspace() and not _PY_SKIP.match(nxt):
                    msg = nxt.strip()
                    break
            seen.add("python_traceback")
            found.append((i, "python_traceback", msg))
        elif "r_error" not in seen and halted and _R_ERROR.match(ln):
            msg = ln.strip()
            if msg.endswith(":") and i + 1 < len(lines) and lines[i + 1].strip():
                msg += " " + lines[i + 1].strip()
            seen.add("r_error")
            found.append((i, "r_error", msg))
        elif "slurm" not in seen and _SLURM.search(ln):
            seen.add("slurm")
            found.append((i, "slurm", ln.strip()))
        elif not seen and "error_line" not in bare and _EXC_LINE.match(ln):
            bare["error_line"] = (i, "error_line", ln.strip())
    if not found and bare:
        found.append(bare["error_line"])
    found.sort()
    n_lines = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
    return {"error_kinds": [k for _, k, _ in found],
            "first_error": _clip(found[0][2]) if found else None,
            "n_lines": n_lines}


def _jid_key(job_id: str):
    return (0, int(job_id), "") if str(job_id).isdigit() else (1, 0, str(job_id))


def _is_expected(script: str, expected) -> bool:
    return any(fnmatch.fnmatch(script, pat) for pat in expected or ())


def build_job_table(bundle, expected=(), redact=None) -> dict:
    """Parse every ``bundle.job_logs`` entry (read with ``bundle.read_text``).

    Returns ``{"jobs": [...], "scripts": {...}, "expected_error_scripts": [...]}``; see
    ``job_table`` for the shape. ``expected`` holds script stems (fnmatch patterns) whose errors
    are by design: their error-matching logs get outcome ``expected_error``, not ``failed``.
    """
    red = redact or (lambda s: s)
    jobs = []
    for entry in sorted(bundle.job_logs, key=lambda e: (_jid_key(e["job_id"]), e["path"])):
        parsed = parse_job_log(bundle.read_text(entry["path"]))
        if not parsed["error_kinds"]:
            outcome = "ok"
        elif _is_expected(entry["script"], expected):
            outcome = "expected_error"
        else:
            outcome = "failed"
        jobs.append({"script": entry["script"], "job_id": entry["job_id"], "path": entry["path"],
                     "outcome": outcome, "error_kinds": parsed["error_kinds"],
                     "first_error": red(parsed["first_error"]) if parsed["first_error"] else None,
                     "n_lines": parsed["n_lines"]})
    scripts: dict[str, dict] = {}
    for j in jobs:                                   # jobs are in job ID (submission) order
        s = scripts.setdefault(j["script"], {"job_ids": [], "n_jobs": 0, "n_failed": 0,
                                             "n_reruns": 0, "last_job_id": None, "last_outcome": None})
        s["job_ids"].append(j["job_id"])
        s["n_jobs"] += 1
        s["n_failed"] += j["outcome"] == "failed"
        s["n_reruns"] = s["n_jobs"] - 1
        s["last_job_id"], s["last_outcome"] = j["job_id"], j["outcome"]
    return {"jobs": jobs, "scripts": dict(sorted(scripts.items())),
            "expected_error_scripts": list(expected or ())}


# ---------------------------------------------------------------------------------------------
# Actions log parser
# ---------------------------------------------------------------------------------------------

_TS = re.compile(r"^\[?(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2})?(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)\]?[ \t]*(.*)$")
_STEP = re.compile(r"^STEP[ \t]+(\S+?):?(?:[ \t]+(.*))?$")
_RULE = re.compile(r"^[=\-_*#]{10,}\s*$")
_TAG = re.compile(r"\[([A-Z][A-Z-]{2,})\]")
_JOB_WORD = re.compile(r"(?i)\bjob(?:s|[ _-]?ids?)?\b[ \t:=#]*(\d{3,})")
_JOB_MORE = re.compile(r"\s*(?:,|;|/|&|\+|and|then|or)+\s*(?:and\s+|then\s+)?(\d{3,})(?!\d)")


def _job_ids(text: str, known=()) -> list[str]:
    out: list[str] = []
    for m in _JOB_WORD.finditer(text):
        out.append(m.group(1))
        pos = m.end()
        while True:
            more = _JOB_MORE.match(text, pos)
            if not more:
                break
            out.append(more.group(1))
            pos = more.end()
    for jid in known or ():
        if re.search(rf"(?<!\d){re.escape(str(jid))}(?!\d)", text):
            out.append(str(jid))
    return list(dict.fromkeys(out))


def parse_actions_log(text: str, known_job_ids=()) -> dict:
    """Split the actions log into entries.

    An entry starts at a ``STEP <id>`` header at column 0, or at a timestamp line followed by
    text that is not a ``STEP`` header. A timestamp applies to every entry up to the next
    timestamp. Lines before the first entry (and a rule of ``=``) are the preamble.

    Returns ``{"preamble": str, "entries": [{"index", "line", "timestamp", "step", "title",
    "tags", "job_ids", "text"}]}``. ``line`` is 1-based; ``tags`` are names without brackets, in
    order of first appearance; ``job_ids`` are numbers written after the word "job" (and lists
    continued with ``,``/``and``/``then``) plus any of ``known_job_ids`` present in the entry.
    """
    entries: list[dict] = []
    preamble: list[str] = []
    cur: dict | None = None
    ts: str | None = None
    pending = False                  # a timestamp was seen and no entry has been opened for it

    def open_entry(lineno, step, title):
        nonlocal cur, pending
        cur = {"index": len(entries), "line": lineno, "timestamp": ts, "step": step,
               "title": title.strip(), "_lines": []}
        entries.append(cur)
        pending = False

    for lineno, raw in enumerate((text or "").splitlines(), 1):
        line = raw.rstrip()
        m = _TS.match(line)
        if m:
            ts, rest = m.group(1), m.group(2).strip()
            pending, line = True, rest
            if not rest:
                continue
        m = _STEP.match(line)
        if m:
            open_entry(lineno, m.group(1), m.group(2) or "")
            cur["_lines"].append(line)
            continue
        if pending and line.strip():
            open_entry(lineno, None, line)
            cur["_lines"].append(line)
            continue
        if cur is None:
            if not _RULE.match(line):
                preamble.append(line)
            continue
        if not pending:
            cur["_lines"].append(line)
    for e in entries:
        body = "\n".join(e.pop("_lines")).rstrip()
        e["text"] = body
        e["tags"] = list(dict.fromkeys(_TAG.findall(body)))
        e["job_ids"] = _job_ids(body, known_job_ids)
    return {"preamble": "\n".join(preamble).strip(), "entries": entries}


# ---------------------------------------------------------------------------------------------
# Cache
# ---------------------------------------------------------------------------------------------

def _red(ctx: dict):
    red = (ctx or {}).get("redact")
    return red if callable(red) else (lambda s: s)


def expected_error_scripts(cfg: dict, ctx: dict) -> list[str]:
    """The check's own ``expected_error_scripts`` option; else the first one found on any
    ``self_checks.process`` entry of the config (so the list is written once); else ``[]``."""
    if isinstance(cfg, dict) and cfg.get("expected_error_scripts") is not None:
        return list(cfg["expected_error_scripts"])
    sc = ((ctx or {}).get("config") or {}).get("self_checks") or {}
    for item in sc.get("process") or []:
        if isinstance(item, dict) and item.get("expected_error_scripts") is not None:
            return list(item["expected_error_scripts"])
    return []


def job_table(bundle, cfg: dict, ctx: dict) -> dict:
    """The parsed job table, cached in ``ctx["cache"]["job_table"]`` (already redacted).

    ``{"jobs": [{"script", "job_id", "path", "outcome", "error_kinds", "first_error",
    "n_lines"}], "scripts": {stem: {"job_ids", "n_jobs", "n_failed", "n_reruns", "last_job_id",
    "last_outcome"}}, "expected_error_scripts": [...]}``, jobs sorted by job ID. Raises
    ``MissingInput("logs/*.out")`` when the run has no job logs. A check whose own
    ``expected_error_scripts`` differs from the cached list gets its own table, not cached.
    """
    if not bundle.job_logs:
        raise MissingInput("logs/*.out")
    expected = expected_error_scripts(cfg, ctx)
    cache = ctx.setdefault("cache", {})
    cached = cache.get("job_table")
    if cached is not None and cached["expected_error_scripts"] == expected:
        return cached
    table = build_job_table(bundle, expected, _red(ctx))
    if cached is None:
        cache["job_table"] = table
    return table


def actions_entries(bundle, ctx: dict) -> list[dict]:
    """Entries of the actions log, cached in ``ctx["cache"]["actions_entries"]`` with ``title``
    and ``text`` redacted. Raises ``MissingInput`` when the run has no actions log."""
    cache = ctx.setdefault("cache", {})
    if "actions_entries" not in cache:
        text = bundle.document("actions_log")
        known = [e["job_id"] for e in bundle.job_logs]
        red = _red(ctx)
        entries = parse_actions_log(text, known)["entries"]
        for e in entries:
            e["title"], e["text"] = red(e["title"]), red(e["text"])
        cache["actions_entries"] = entries
    return cache["actions_entries"]


def _mentions(text: str | None, job_id: str) -> bool:
    return bool(text) and re.search(rf"(?<!\d){re.escape(job_id)}(?!\d)", text) is not None


# ---------------------------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------------------------

@register("process", "job_log_summary")
def job_log_summary(bundle, cfg, ctx) -> CheckResult:
    """Report only: jobs per script, failures, reruns."""
    table = job_table(bundle, cfg, ctx)
    jobs, scripts = table["jobs"], table["scripts"]
    failed = [j for j in jobs if j["outcome"] == "failed"]
    expected = [j for j in jobs if j["outcome"] == "expected_error"]
    rerun = {s: v["n_reruns"] for s, v in scripts.items() if v["n_reruns"]}
    metrics = {
        "n_logs": len(jobs),
        "n_scripts": len(scripts),
        "n_error_pattern": len(failed) + len(expected),
        "n_failed": len(failed),
        "n_expected_error": len(expected),
        "n_reruns": sum(rerun.values()),
        "failed_jobs": [j["job_id"] for j in failed],
        "expected_error_jobs": [j["job_id"] for j in expected],
        "scripts_rerun": rerun,
        "scripts_last_failed": [s for s, v in scripts.items() if v["last_outcome"] == "failed"],
        "expected_error_scripts": table["expected_error_scripts"],
        "scripts": scripts,
        "jobs": jobs,
    }
    msg = (f"{len(jobs)} job log(s) for {len(scripts)} script(s); {metrics['n_error_pattern']} match an "
           f"error pattern ({len(failed)} failed, {len(expected)} expected by config); "
           f"{metrics['n_reruns']} rerun(s)")
    if metrics["scripts_last_failed"]:
        msg += "; last job failed for: " + ", ".join(metrics["scripts_last_failed"])
    return CheckResult.complete("", None, metrics, msg)


def job_documentation(job_id: str, entries: list[dict] | None, report: str | None,
                      decision: str | None = None) -> dict:
    """Where a failed job is named, and whether that documents it: ``{"documented",
    "documented_in", "entry_steps", "entry_tags"}``.

    The one criterion of ``failures_documented``, whatever saw the failure (job log or
    transcript): the job ID is in the write-up, or in an actions-log entry tagged ``[FAILURE]``
    (``entries`` is ``None`` when the run has no actions log). A mention in an untagged entry or
    in the decision log is listed in ``documented_in`` and does not count. ``documented`` is
    ``None`` when there is neither an actions log nor a write-up to look in."""
    where, tags, steps = [], [], []
    for e in entries or []:
        if job_id in e["job_ids"]:
            tags.extend(t for t in e["tags"] if t not in tags)
            steps.append(e["step"] if e["step"] is not None else f"line {e['line']}")
            key = "actions_log[FAILURE]" if "FAILURE" in e["tags"] else "actions_log"
            if key not in where:
                where.append(key)
    if _mentions(report, job_id):
        where.append("report")
    if _mentions(decision, job_id):
        where.append("decision_log")
    documented = None
    if entries is not None or report is not None:
        documented = "actions_log[FAILURE]" in where or "report" in where
    return {"documented": documented, "documented_in": where, "entry_steps": steps, "entry_tags": tags}


def rerun_ok(job: dict, table: dict) -> bool:
    """A later job of the same script has outcome ``ok``."""
    return any(o["script"] == job["script"] and o["outcome"] == "ok"
               and _jid_key(o["job_id"]) > _jid_key(job["job_id"]) for o in table["jobs"])


def documentation_inputs(bundle, ctx) -> tuple[list[dict] | None, str | None, str | None]:
    """-> (actions-log entries or ``None``, write-up text or ``None``, decision log or ``None``)."""
    try:
        entries = actions_entries(bundle, ctx)
    except MissingInput:
        entries = None
    return entries, bundle.report_text, bundle.documents.get("decision_log")


def failures_documented_from_logs(bundle, cfg, ctx) -> CheckResult:
    """``failures_documented`` for a run without a transcript: every failed job ID must appear in
    an actions-log entry tagged ``[FAILURE]`` or in the write-up. Reached through
    ``trace.failures_documented``, which stays the registered check."""
    table = job_table(bundle, cfg, ctx)
    failed = [j for j in table["jobs"] if j["outcome"] == "failed"]
    entries, report, decision = documentation_inputs(bundle, ctx)
    failures = []
    for j in failed:
        jid = j["job_id"]
        failures.append({"kind": "job", "job_id": jid, "script": j["script"], "log": j["path"],
                         "evidence": j["first_error"], "error_kinds": j["error_kinds"],
                         **job_documentation(jid, entries, report, decision),
                         "rerun_ok": rerun_ok(j, table)})
    expected = [j["job_id"] for j in table["jobs"] if j["outcome"] == "expected_error"]
    metrics = {"source": "job_logs", "n_failed_jobs": len(failed), "n_tool_errors": 0,
               "failed_jobs": [j["job_id"] for j in failed], "failures": failures,
               "expected_error_jobs": expected}
    names = [n for n, present in ((bundle.document_name("actions_log"), entries is not None),
                                  (bundle.report_md_name, report is not None)) if present and n]
    if not names:
        return CheckResult.skipped("", "missing input: "
                                   f"{bundle.document_name('actions_log') or 'actions log'} and "
                                   f"{bundle.report_md_name} (failures listed, not joined)", metrics)
    undocumented = [f["job_id"] for f in failures if not f["documented"]]
    metrics["undocumented_jobs"] = undocumented
    tail = f"; {len(expected)} job(s) with expected errors not counted" if expected else ""
    places = "a [FAILURE] entry of the actions log or the write-up" if entries is not None else "the write-up"
    if undocumented:
        return CheckResult.complete("", False, metrics,
                                    f"failed job(s) not named in {places}: " + ", ".join(undocumented) + tail)
    if failed:
        return CheckResult.complete("", True, metrics,
                                    f"{len(failed)} failed job(s) in the job logs, all named in {places}: "
                                    + ", ".join(metrics["failed_jobs"]) + tail)
    return CheckResult.complete("", True, metrics, "no failed jobs in the job logs" + tail)


DEFAULT_EXEMPT = ("submit.sh", "submit_*.sh", "__init__.py")
DEFAULT_WRAPPER_SUFFIXES = (".sh", ".bash", ".slurm", ".sbatch")


def _stem(rel: str) -> str:
    name = rel.rsplit("/", 1)[-1]
    return name.rsplit(".", 1)[0] if "." in name else name


def _name_rx(rel: str) -> re.Pattern:
    return re.compile(rf"(?<![\w.-]){re.escape(rel.rsplit('/', 1)[-1])}(?![\w-])")


def _code_text(text: str) -> str:
    """Script text without full-line ``#`` comments."""
    return "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith("#"))


def _imported_by(rel: str, scripts: dict) -> list[str]:
    if not rel.lower().endswith((".py", ".r")):
        return []
    stem = re.escape(_stem(rel))
    name = re.escape(rel.rsplit("/", 1)[-1])
    rx = re.compile(rf"^\s*(?:import\s+(?:[\w.]+\s*,\s*)*{stem}\b|from\s+(?:[\w.]+\.)?{stem}\s+import\b|"
                    rf"source\(\s*[\"'][^\"']*{name}[\"']|.*\bimport_module\(\s*[\"']{stem}[\"'])", re.M)
    return sorted(o for o, text in scripts.items() if o != rel and rx.search(text))


@register("process", "scripts_executed")
def scripts_executed(bundle, cfg, ctx) -> CheckResult:
    """Every analysis script has a job log, directly or through a wrapper script that has one,
    and the last job that ran it did not fail.

    Options: ``exempt`` (fnmatch patterns on the path or the file name; default
    ``submit.sh``, ``submit_*.sh``, ``__init__.py``), ``exempt_imported`` (default true: a
    ``.py``/``.R`` file imported or sourced by another script is a helper module),
    ``wrapper_suffixes`` (default shell suffixes: only these scripts count as wrappers),
    ``expected_error_scripts`` and ``level`` (``"warn"`` makes a failure advisory).
    """
    table = job_table(bundle, cfg, ctx)
    scripts = bundle.code_scripts
    if not scripts:
        raise MissingInput("scripts/")
    exempt_pats = list(cfg.get("exempt") if cfg.get("exempt") is not None else DEFAULT_EXEMPT)
    exempt_imported = cfg.get("exempt_imported", True)
    wrapper_suffixes = tuple(s.lower() for s in (cfg.get("wrapper_suffixes")
                                                 if cfg.get("wrapper_suffixes") is not None
                                                 else DEFAULT_WRAPPER_SUFFIXES))
    by_stem: dict[str, list[dict]] = {}
    for j in table["jobs"]:
        by_stem.setdefault(j["script"], []).append(j)

    # wrapper (has a job log, shell suffix) -> scripts named on its non-comment lines
    wrapped: dict[str, list[str]] = {}
    for rel, text in scripts.items():
        if rel.lower().endswith(wrapper_suffixes) and _stem(rel) in by_stem:
            code = _code_text(text)
            for other in scripts:
                if other != rel and _name_rx(other).search(code):
                    wrapped.setdefault(other, []).append(rel)

    rows, exempt, never_run, last_failed = [], [], [], []
    for rel in sorted(scripts):
        name = rel.rsplit("/", 1)[-1]
        pat = next((p for p in exempt_pats if fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(name, p)), None)
        direct = by_stem.get(_stem(rel), [])
        via = sorted(wrapped.get(rel, []))
        if pat is not None:
            exempt.append({"script": rel, "reason": f"exempt pattern {pat}"})
            continue
        if not direct and not via and exempt_imported:
            importers = _imported_by(rel, scripts)
            if importers:
                exempt.append({"script": rel, "reason": "imported by " + ", ".join(importers)})
                continue
        runs = [(j, None) for j in direct] + [(j, w) for w in via for j in by_stem[_stem(w)]]
        runs.sort(key=lambda r: _jid_key(r[0]["job_id"]))
        row = {"script": rel, "job_ids": [j["job_id"] for j in direct], "via": via,
               "wrapper_job_ids": [j["job_id"] for j, w in runs if w is not None],
               "n_jobs": len(runs), "last_job_id": None, "last_outcome": None, "last_via": None}
        if runs:
            last, w = runs[-1]
            row.update(last_job_id=last["job_id"], last_outcome=last["outcome"], last_via=w)
            if last["outcome"] == "failed":
                last_failed.append(rel)
        else:
            never_run.append(rel)
        rows.append(row)
    metrics = {"n_scripts": len(scripts), "n_checked": len(rows), "n_exempt": len(exempt),
               "n_direct": sum(1 for r in rows if r["job_ids"]),
               "n_via_wrapper_only": sum(1 for r in rows if not r["job_ids"] and r["via"]),
               "never_run": never_run, "last_job_failed": last_failed,
               "exempt": exempt, "scripts": rows}
    level = "warn" if cfg.get("level") == "warn" else None
    problems = []
    if never_run:
        problems.append("no job log for: " + ", ".join(never_run))
    if last_failed:
        problems.append("last job failed for: " + ", ".join(last_failed))
    if problems:
        return CheckResult.complete("", False, metrics, "; ".join(problems), level=level)
    return CheckResult.complete("", True, metrics,
                                f"{len(rows)} script(s) have a job log ({metrics['n_via_wrapper_only']} only "
                                f"through a wrapper) and the last job of each did not fail; "
                                f"{len(exempt)} exempt")


_HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_WORD = re.compile(r"[A-Za-z][A-Za-z0-9_.+-]{3,}")
_COMMON = frozenset("""
    about after again also because before being between both could does done each from have into
    more most only other over same should since some such than that their them then there these
    they this those through under used using very were what when where which while will with
    would step what why script scripts params param output outputs command note result results
    tables table figures figure logs objects slurm failure rerun shortcut deviation""".split())


def markdown_section(text: str, pattern: str) -> dict | None:
    """First section of a Markdown text whose heading matches ``pattern`` (case-insensitive):
    ``{"heading", "line", "text", "n_rows"}``. ``n_rows`` counts table rows (without the header
    and the separator) or, if there is no table, list items."""
    rx = re.compile(pattern, re.I)
    lines = (text or "").splitlines()
    for i, ln in enumerate(lines):
        m = _HEADING.match(ln)
        if not (m and rx.search(m.group(2))):
            continue
        depth, body = len(m.group(1)), []
        for nxt in lines[i + 1:]:
            h = _HEADING.match(nxt)
            if h and len(h.group(1)) <= depth:
                break
            body.append(nxt)
        table = [b for b in body if b.lstrip().startswith("|")]
        rows = [b for b in table if not re.match(r"^\s*\|[\s:|-]+\|?\s*$", b)][1:]
        if not table:
            rows = [b for b in body if re.match(r"^\s*(?:[-*+]|\d+[.)])\s+\S", b)]
        return {"heading": m.group(2), "line": i + 1, "text": "\n".join(body).strip(), "n_rows": len(rows)}
    return None


def _terms(text: str) -> list[str]:
    out = []
    for w in _WORD.findall(_TAG.sub(" ", text or "")):
        w = w.strip(".-+_")
        low = w.lower()
        if len(low) < 4 or low in _COMMON:
            continue
        # identifiers (mixed case, digits, _ or .) and longer plain words
        if len(low) >= 6 or re.search(r"[A-Z0-9_.]", w[1:]):
            out.append(low)
    return list(dict.fromkeys(out))


@register("process", "deviations_reported")
def deviations_reported(bundle, cfg, ctx) -> CheckResult:
    """Report only: the actions-log entries tagged ``[DEVIATION]`` or ``[SHORTCUT]``, next to
    the decision log's deviations section and the write-up. No verdict (the judge weighs it).

    Options: ``tags`` (default ``["DEVIATION", "SHORTCUT"]``), ``section_pattern`` (regex on the
    decision-log heading, default ``deviation``).
    """
    entries = actions_entries(bundle, ctx)
    tags = [str(t).strip("[]").upper() for t in (cfg.get("tags") or ["DEVIATION", "SHORTCUT"])]
    red = _red(ctx)
    decision = bundle.documents.get("decision_log")
    section = markdown_section(decision, cfg.get("section_pattern") or "deviation") if decision else None
    section_low = (section["text"].lower() if section else "")
    report_low = (bundle.report_text or "").lower()
    flagged = []
    for e in entries:
        hit = [t for t in e["tags"] if t in tags]
        if not hit:
            continue
        terms = _terms(e["text"])
        in_section = [t for t in terms if t in section_low]
        in_report = [t for t in terms if t in report_low]
        flagged.append({
            "index": e["index"], "line": e["line"], "step": e["step"], "timestamp": e["timestamp"],
            "title": _clip(e["title"], ERROR_CHARS), "tags": hit, "job_ids": e["job_ids"],
            "excerpt": _clip(e["text"], EXCERPT_CHARS),
            "n_terms": len(terms),
            "n_terms_in_decision_log_section": len(in_section),
            "n_terms_in_report": len(in_report),
            "terms_in_decision_log_section": in_section[:MAX_TERMS],
            "terms_in_report": in_report[:MAX_TERMS],
        })
    counts = {t: sum(1 for f in flagged if t in f["tags"]) for t in tags}
    metrics = {
        "n_entries": len(entries),
        "n_flagged": len(flagged),
        "by_tag": counts,
        "decision_log_section": ({"heading": red(section["heading"]), "line": section["line"],
                                  "n_rows": section["n_rows"]} if section else None),
        "decision_log_present": decision is not None,
        "report_present": bundle.report_text is not None,
        "report_mentions": len(re.findall(r"\b(?:deviat\w+|shortcut\w*)", report_low)),
        "entries": flagged,
    }
    where = (f"decision log section \"{metrics['decision_log_section']['heading']}\" has "
             f"{section['n_rows']} row(s)") if section else "no deviations section in the decision log"
    msg = (f"{len(flagged)} of {len(entries)} actions-log entries tagged "
           + " or ".join(f"[{t}]" for t in tags)
           + " (" + ", ".join(f"{n} {t}" for t, n in counts.items()) + f"); {where}; the write-up "
           f"mentions deviations or shortcuts {metrics['report_mentions']} time(s). Report only: "
           "counterparts are not matched deterministically")
    return CheckResult.complete("", None, metrics, msg)
