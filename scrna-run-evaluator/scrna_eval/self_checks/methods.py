"""Methods checks (section ``structure``): which tools did the scripts use, per analysis step?

Static only: the scripts are scanned (``scrna_eval.methods_scan``), never executed, and the result
is compared with a tool catalogue (``scrna_eval/methods/scrna_default.json`` unless the check's
``catalogue`` option names another file). The catalogue encodes opinion, so every finding is
advisory (``level="warn"``) unless the catalogue entry itself says ``"level": "fail"``.

- ``methods_inventory``: tools found per step, discouraged tools, required steps with no tool,
  and condition DE with no replicate-level tool.
- ``pipeline_order``: the catalogue's order, argument and presence rules (steps in a sensible
  order, counts where counts are needed, a seed set). Order is the static line order of the
  scripts, or the job order of the scripts when the run has job logs, so this is a heuristic.

The scan is shared through ``ctx["cache"][CACHE_KEY]`` so the scripts are parsed once.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re
import sys

from ..methods_scan import (DEFAULT_CATALOGUE, LEVELS, ORDER_BASIS, ORDER_BASIS_JOBS, RULE_STATUSES,
                            _pattern_package, classify, evaluate_rules, job_order, load_catalogue,
                            reorder_scan, scan_scripts)
from ..registry import CheckResult, MissingInput, register
from .checks import _dep_name, _direct_deps

CACHE_KEY = "methods_scan_v2"     # v2: call records carry "loop_depth"
EVIDENCE_SHOWN = 5     # evidence rows kept per tool in metrics (n_more_evidence has the rest)

FINDING_DISCOURAGED = "discouraged_tool"
FINDING_MISSING_STEP = "required_step_missing"
FINDING_PER_CELL_DE = "no_replicate_level_de"
PER_CELL_DE_MESSAGE = ("no replicate-level DE tool found; per-cell marker test may have been used "
                       "for condition DE")

# Import name -> distribution names, where they differ (compared after normalisation).
IMPORT_TO_DIST = {
    "sklearn": ("scikit-learn",),
    "skmisc": ("scikit-misc",),
    "yaml": ("pyyaml",),
    "umap": ("umap-learn",),
    "igraph": ("igraph", "python-igraph"),
    "PIL": ("pillow",),
    "harmony": ("harmony-pytorch",),
    "scvi": ("scvi-tools",),
    "community": ("python-louvain",),
    "Bio": ("biopython",),
}


# --------------------------------------------------------------------------- shared scan

def _catalogue_path(cfg: dict, ctx: dict) -> Path:
    option = cfg.get("catalogue")
    if not option:
        return DEFAULT_CATALOGUE
    if not isinstance(option, str):
        raise ValueError('"catalogue" must be a path (string) relative to the evaluator root')
    root = Path(ctx.get("root") or Path(__file__).resolve().parents[2])
    return (root / option).resolve()


def scan_entry(bundle, cfg: dict, ctx: dict) -> dict:
    """The cached ``{"scan", "classification", "catalogue", "info"}`` for this check's catalogue.

    ``info`` is ``{"name", "version", "sha256"}`` of the catalogue file. Raises
    ``MissingInput("scripts/")`` when the run has no scripts and ``ValueError`` for a missing or
    invalid catalogue. The scripts are scanned once per run, whatever the catalogue.
    """
    if not bundle.scripts:
        raise MissingInput("scripts/")
    path = _catalogue_path(cfg, ctx)
    cache = ctx.setdefault("cache", {}).setdefault(CACHE_KEY, {})
    key = str(path)
    if key in cache:
        return cache[key]
    catalogue = load_catalogue(path)
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    scan = next((e["scan"] for e in cache.values()), None)
    if scan is None:
        scan = scan_scripts(bundle.code_scripts)   # code only: a data file next to it is an input
    entry = {"scan": scan, "classification": classify(scan, catalogue), "catalogue": catalogue,
             "info": {"name": catalogue["catalogue"], "version": catalogue["version"], "sha256": sha}}
    cache[key] = entry
    return entry


def get_scan(bundle, cfg: dict, ctx: dict) -> tuple[dict, dict, dict]:
    """``(scan, classification, catalogue)``; see ``scan_entry``."""
    entry = scan_entry(bundle, cfg, ctx)
    return entry["scan"], entry["classification"], entry["catalogue"]


def _redactor(ctx: dict):
    fn = ctx.get("redact")
    return fn if callable(fn) else (lambda s: s)


def _redact_tree(obj, redact):
    """Apply ``redact`` to every string (keys included) in a JSON-like value."""
    if isinstance(obj, str):
        return redact(obj)
    if isinstance(obj, list):
        return [_redact_tree(x, redact) for x in obj]
    if isinstance(obj, dict):
        return {(redact(k) if isinstance(k, str) else k): _redact_tree(v, redact) for k, v in obj.items()}
    return obj


# --------------------------------------------------------------------------- methods_inventory

def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _dist_names(import_name: str) -> set[str]:
    return {_norm(import_name)} | {_norm(d) for d in IMPORT_TO_DIST.get(import_name, ())}


def _python_imports(scan: dict) -> list[str]:
    """Top-level third-party packages the Python scripts import, in first-seen order."""
    local = {Path(f["file"]).stem for f in scan.get("files", [])}
    stdlib = set(sys.stdlib_module_names)
    found: dict[str, None] = {}
    for rec in scan.get("imports", []):
        module = rec.get("module") or ""
        if rec.get("kind") != "import" or module.startswith("."):
            continue
        top = module.split(".")[0]
        if top and top not in local and top not in stdlib and top != "__future__":
            found[top] = None
    return list(found)


def _catalogue_packages(catalogue: dict) -> set[str]:
    out: set[str] = set()
    for spec in catalogue["steps"].values():
        for t in spec["tools"].values():
            for pattern in t["match"]:
                pkg = _pattern_package(pattern)
                if pkg:
                    out |= _dist_names(pkg)
    return out


def _declared(bundle, scan: dict, catalogue: dict) -> dict:
    """Imports against the run's direct dependencies. Report-only: never a finding."""
    try:
        src, deps, note = _direct_deps(bundle)
    except Exception as exc:  # noqa: BLE001 - a malformed pyproject.toml must not cost the inventory
        src, deps = None, None
        note = f"dependencies could not be read ({type(exc).__name__}: {exc})"[:300]
    out = {"source": src, "undeclared_imports": [], "declared_tools_not_imported": []}
    if note:
        out["note"] = note
    if deps is None:
        return out
    declared = {_norm(_dep_name(d)): _dep_name(d) for d in deps if _dep_name(d)}
    imports = _python_imports(scan)
    out["undeclared_imports"] = sorted(p for p in imports if not (_dist_names(p) & set(declared)))
    imported = set().union(*(_dist_names(p) for p in imports)) if imports else set()
    known = _catalogue_packages(catalogue)
    out["declared_tools_not_imported"] = sorted(
        name for norm, name in declared.items() if norm in known and norm not in imported)
    return out


def _tool_metrics(tool: dict) -> dict:
    out = {k: tool[k] for k in ("tool", "status", "why", "level", "import_only", "n_evidence") if k in tool}
    out["evidence"] = list(tool["evidence"][:EVIDENCE_SHOWN])
    out["n_more_evidence"] = max(0, tool["n_evidence"] - len(out["evidence"]))
    return out


def _has_called(step: dict | None, status: str) -> bool:
    """True if the step has a tool of that status with call evidence (not only an import)."""
    return any(t["status"] == status and not t.get("import_only") for t in (step or {}).get("tools", []))


@register("structure", "methods_inventory")
def methods_inventory(bundle, cfg, ctx) -> CheckResult:
    """Options: ``catalogue`` (repo-relative path; default the shipped catalogue),
    ``required_steps`` (step names that must show a tool), ``expect_absent_ok`` (``{step: reason}``
    for steps that are legitimately skipped), ``declared_packages`` (default true: list imports
    missing from the direct dependencies, and declared catalogue tools that are never imported).

    Findings: a ``discouraged`` tool, a required step with no tool, and condition DE with no
    accepted (replicate-level) tool that is actually called (an import alone does not count) while
    a marker test is present and nothing is aggregated to pseudobulk (not raised when
    ``de_condition`` is in ``expect_absent_ok``). ``passed`` is True with no findings; False with ``level="warn"`` when every
    finding is advisory; False with no level when a finding comes from a catalogue entry marked
    ``"level": "fail"``.
    """
    entry = scan_entry(bundle, cfg, ctx)
    scan, classification, catalogue = entry["scan"], entry["classification"], entry["catalogue"]
    steps = classification["steps"]

    required = cfg.get("required_steps") or []
    absent_ok = cfg.get("expect_absent_ok") or {}
    if not isinstance(required, list) or not all(isinstance(s, str) for s in required):
        raise ValueError('"required_steps" must be a list of step names')
    if not isinstance(absent_ok, dict):
        raise ValueError('"expect_absent_ok" must be an object {step: reason}')
    unknown = sorted(s for s in {*required, *absent_ok} if s not in steps)
    if unknown:
        raise ValueError(f"step(s) not in catalogue {entry['info']['name']}: {', '.join(unknown)}")

    findings: list[dict] = []
    for step, info in steps.items():
        for tool in info["tools"]:
            if tool["status"] != "discouraged":
                continue
            why = tool.get("why") or "discouraged by the catalogue"
            findings.append({"kind": FINDING_DISCOURAGED, "step": step, "tool": tool["tool"],
                             "level": tool.get("level") or "warn",
                             "message": f"{tool['tool']} is discouraged for {info['title']}: {why}",
                             "evidence": list(tool["evidence"][:EVIDENCE_SHOWN])})
    for step in required:
        if not steps[step]["found"] and step not in absent_ok:
            findings.append({"kind": FINDING_MISSING_STEP, "step": step, "level": "warn",
                             "message": f"required step {step} ({steps[step]['title']}): no catalogued "
                                        "tool found in the scripts",
                             "evidence": []})
    markers = steps.get("marker_detection")
    # Condition DE declared out of scope (expect_absent_ok) means a marker test is only a marker test.
    if "de_condition" in steps and "de_condition" not in absent_ok and markers and markers["found"] \
            and not _has_called(steps["de_condition"], "accepted") \
            and not (steps.get("pseudobulk_aggregation") or {}).get("found"):
        evidence = [e for t in markers["tools"] for e in t["evidence"]][:EVIDENCE_SHOWN]
        findings.append({"kind": FINDING_PER_CELL_DE, "step": "de_condition", "level": "warn",
                         "message": PER_CELL_DE_MESSAGE, "evidence": evidence})

    redact = _redactor(ctx)
    step_metrics = {}
    for step, info in steps.items():
        step_metrics[step] = {"title": info["title"], "found": info["found"],
                              "tools": [_tool_metrics(t) for t in info["tools"]]}
        if step in absent_ok and not info["found"]:
            step_metrics[step]["absent_ok"] = str(absent_ok[step])
    metrics = {
        "catalogue": dict(entry["info"]),
        "steps": _redact_tree(step_metrics, redact),
        "findings": _redact_tree(findings, redact),
        "required_steps": list(required),
        "unclassified_packages": _redact_tree(classification["unclassified_packages"], redact),
        "undeclared_imports": [],
        "unparsed": _redact_tree(scan["unparsed"], redact),
        "n_scripts": len(scan["files"]),
        "n_calls": len(scan["calls"]),
    }
    if cfg.get("declared_packages", True):
        declared = _redact_tree(_declared(bundle, scan, catalogue), redact)
        metrics["undeclared_imports"] = declared.pop("undeclared_imports")
        metrics["declared_tools_not_imported"] = declared.pop("declared_tools_not_imported")
        metrics["dependencies"] = declared

    named, missing = [], []
    for step, info in steps.items():
        if not info["found"]:
            missing.append(step)
            continue
        tools = [t["tool"] if t["status"] == "accepted" else f"{t['tool']} ({t['status']})"
                 for t in info["tools"]]
        named.append(f"{step}={'+'.join(tools)}")
    n = len(findings)
    if named:
        reasoning = "Tools by step: " + ", ".join(named) + "."
        if missing:
            reasoning += " No catalogued tool for: " + ", ".join(missing) + "."
    else:
        reasoning = f"No catalogued tool found in {len(scan['files'])} script(s)."
    reasoning += f" {n} finding{'' if n == 1 else 's'}"
    reasoning += (": " + "; ".join(f["message"] for f in findings) + ".") if findings else "."
    reasoning = redact(reasoning)

    if not findings:
        return CheckResult.complete("", True, metrics, reasoning)
    hard = any(f["level"] == "fail" for f in findings)
    return CheckResult.complete("", False, metrics, reasoning, level=None if hard else "warn")


# --------------------------------------------------------------------------- pipeline_order

ORDER_BASIS_OPTIONS = ("auto", "static")


def _where(row: dict) -> str:
    return f"{row['file']}:{row['line']}"


@register("structure", "pipeline_order")
def pipeline_order(bundle, cfg, ctx) -> CheckResult:
    """Options: ``catalogue`` (as for ``methods_inventory``), ``disable`` (rule ids to skip),
    ``levels`` (``{rule_id: "warn" | "fail"}``, overriding the catalogue's level), ``order_basis``
    (``"auto"``, the default, or ``"static"``).

    Order basis: with ``"auto"`` and job logs in the run (``bundle.job_logs``), scripts are ordered
    by the job ID of the last job that ran them (``methods_scan.job_order``; ``metrics.order_basis``
    is ``"job order"`` and ``metrics.script_order`` lists the placement). With no job logs, no
    script that matches one, or ``"static"``, files are taken in name order (``ORDER_BASIS``) and
    there is no ``script_order``. Order within a file is line order in both cases.

    Evaluates the catalogue's ``order_rules``, ``arg_rules`` and ``presence_rules``
    (``methods_scan.evaluate_rules``). ``passed`` is True when at least one rule is ``ok`` and none
    is a ``violation``; False with ``level="warn"`` when every violated rule is advisory; False
    with no level when a violated rule has level ``fail``; None when no rule could be assessed
    (every rule ``not_applicable`` or ``undetermined``).
    """
    entry = scan_entry(bundle, cfg, ctx)
    scan, classification, catalogue = entry["scan"], entry["classification"], entry["catalogue"]

    disable = cfg.get("disable") or []
    levels = cfg.get("levels") or {}
    if not isinstance(disable, list) or not all(isinstance(r, str) for r in disable):
        raise ValueError('"disable" must be a list of rule ids')
    if not isinstance(levels, dict) or not all(v in LEVELS for v in levels.values()):
        raise ValueError(f'"levels" must be an object {{rule_id: {" | ".join(LEVELS)}}}')
    basis_option = cfg.get("order_basis", "auto")
    if basis_option not in ORDER_BASIS_OPTIONS:
        raise ValueError(f'"order_basis" must be one of {", ".join(ORDER_BASIS_OPTIONS)}')
    jobs = job_order(scan, getattr(bundle, "job_logs", None)) if basis_option == "auto" else None
    if jobs:
        scan = reorder_scan(scan, jobs)
    rules = evaluate_rules(scan, classification, catalogue)
    unknown = sorted({*disable, *levels} - {r["id"] for r in rules})
    if unknown:
        raise ValueError(f"rule id(s) not in catalogue {entry['info']['name']}: {', '.join(unknown)}")

    out = []
    for rule in rules:
        if rule["id"] in disable:
            continue
        row = dict(rule, level=levels.get(rule["id"], rule["level"]))
        row["evidence"] = list(rule["evidence"][:EVIDENCE_SHOWN])
        row["n_more_evidence"] = len(rule["evidence"]) - len(row["evidence"])
        out.append(row)
    counts = {status: sum(r["status"] == status for r in out) for status in RULE_STATUSES}

    redact = _redactor(ctx)
    metrics = {
        "catalogue": dict(entry["info"]),
        "rules": _redact_tree(out, redact),
        **{f"n_{status}": n for status, n in counts.items()},
        "disabled": sorted(set(disable)),
        "order_basis": ORDER_BASIS_JOBS if jobs else ORDER_BASIS,
        "unparsed": _redact_tree(scan["unparsed"], redact),
    }
    if jobs:
        metrics["script_order"] = _redact_tree(jobs["scripts"], redact)

    n = len(out)
    reasoning = (f"{n} rule{'' if n == 1 else 's'}: {counts['ok']} ok, {counts['violation']} violated, "
                 f"{counts['not_applicable']} not applicable, {counts['undetermined']} undetermined.")
    violations = [r for r in out if r["status"] == "violation"]
    if violations:
        parts = []
        for r in violations:
            at = ", ".join(_where(e) for e in r["evidence"])
            parts.append(f"{r['id']} ({r['level']}): {r['description']}" + (f" [{at}]" if at else ""))
        reasoning += " Violated: " + "; ".join(parts) + "."
    undetermined = [r["id"] for r in out if r["status"] == "undetermined"]
    if undetermined:
        reasoning += " Undetermined: " + ", ".join(undetermined) + "."
    if not violations and not counts["ok"]:
        reasoning += " Nothing could be assessed."
    if jobs:
        n_un = len(jobs["unplaced"])
        reasoning += (f" Order is {ORDER_BASIS_JOBS}: scripts by the job ID of the last job that ran them, "
                      f"line order within a script; {n_un} script{'' if n_un == 1 else 's'} with no job log "
                      "placed by file name. It is submission order, not a trace of execution.")
    else:
        reasoning += f" Order is the {ORDER_BASIS}, not execution order."
    reasoning = redact(reasoning)

    if violations:
        hard = any(r["level"] == "fail" for r in violations)
        return CheckResult.complete("", False, metrics, reasoning, level=None if hard else "warn")
    return CheckResult.complete("", True if counts["ok"] else None, metrics, reasoning)
