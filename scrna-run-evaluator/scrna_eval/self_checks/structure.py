"""Structure checks (section ``structure``): is the analysis sound on its own terms?

Uses only general knowledge given in the config, never the paper.

- ``de_structure``: per contrast, DE is replicate-level (pseudobulk, donor as the unit) and not a
  per-cell test, judged from ``de_summary.csv`` columns and/or the manifest's ``de_summary`` entry.
- ``marker_plausibility``: the agent's top markers per cell type against a ``{type: [markers]}``
  dict of textbook canonical markers; precision@k / recall per type, and types whose top markers
  contain none of the canonical set are flagged. Groups can be mapped to a cell type first
  (``label_map``), so a table of markers per subtype is judged against its parent type.
- ``table_thresholds``: config rows ``{file, column, op, value, level, description}``; every row of
  the table must satisfy the comparison. The thresholds are a judgement call, hence warnings.
"""
from __future__ import annotations

import json
import math
import re

from ..registry import CheckResult, MissingInput, register
from .checks import DE_COLS, _num, _split_donors, de_summary_file

# --------------------------------------------------------------------------- de_structure

PER_CELL_METHODS = r"(?i)\b(wilcoxon|t-?test|logreg|mast|rank_genes_groups|findmarkers|mann[- ]whitney|per[- ]cell|per[- ]nucleus)\b"
PSEUDOBULK_METHODS = r"(?i)\b(pseudo-?bulk|deseq2?|pydeseq2|edger|limma|voom|dream|glmmseq|nebula|muscat)\b"
CELL_UNITS = ("cell", "cells", "nucleus", "nuclei", "barcode", "barcodes")


@register("structure", "de_structure")
def de_structure(bundle, cfg, ctx) -> CheckResult:
    """Options: ``file``, ``columns`` (as in ``de_summary_sanity``), ``min_donors_per_side``
    (default 2), ``method_col`` (default ``method``), ``unit_col`` (default ``unit``).

    A tested contrast is replicate-level when both donor sides are listed with at least
    ``min_donors_per_side`` donors each and neither the method nor the unit names a per-cell test.
    The manifest's ``de_summary`` entry may give ``method`` / ``unit`` for the whole table.
    """
    rel = de_summary_file(bundle, cfg)
    table = bundle.table(rel)
    rows, columns = table.rows, table.columns
    cols = {**DE_COLS, **(cfg.get("columns") or {})}
    min_side = int(cfg.get("min_donors_per_side", 2))
    method_col, unit_col = cfg.get("method_col", "method"), cfg.get("unit_col", "unit")
    man = (bundle.manifest or {}).get("de_summary")
    man = man if isinstance(man, dict) else {}
    per_cell, pseudobulk = re.compile(PER_CELL_METHODS), re.compile(PSEUDOBULK_METHODS)

    has_status = cols["status"] in columns
    tested = [r for r in rows if not has_status or (r.get(cols["status"]) or "").strip() == "tested"]
    has_donors = cols["donors_test"] in columns and cols["donors_ref"] in columns

    contrasts, n_ok, n_bad, n_unknown = [], 0, 0, 0
    for r in tested:
        method = (r.get(method_col) or man.get("method") or "").strip()
        unit = (r.get(unit_col) or man.get("unit") or "").strip()
        design = (r.get("design") or "").strip()
        entry = {"cell_type": r.get(cols["cell_type"]), "contrast": r.get(cols["contrast"]), "issues": []}
        if has_donors:
            nt, nr = len(_split_donors(r[cols["donors_test"]])), len(_split_donors(r[cols["donors_ref"]]))
            entry.update(n_donors_test=nt, n_donors_ref=nr)
            if min(nt, nr) < min_side:
                entry["issues"].append(f"fewer than {min_side} donors on a side ({nt} vs {nr})")
        if method and per_cell.search(method) and not pseudobulk.search(method):
            entry["issues"].append(f"per-cell method: {method}")
        if unit.lower() in CELL_UNITS:
            entry["issues"].append(f"unit of replication is {unit}")
        if re.search(r"(?i)\b(cell|nucleus|barcode)(_?id)?\b", design):
            entry["issues"].append(f"design has a per-cell term: {design}")
        evidence = has_donors or unit.lower() in ("donor", "sample", "individual", "subject") \
            or bool(pseudobulk.search(method))
        if entry["issues"]:
            entry["verdict"] = "per_cell_or_underpowered"
            n_bad += 1
        elif evidence:
            entry["verdict"] = "replicate_level"
            n_ok += 1
        else:
            entry["verdict"] = "unknown"
            n_unknown += 1
        contrasts.append(entry)

    metrics = {"file": rel, "n_tested": len(tested), "n_replicate_level": n_ok, "n_flagged": n_bad,
               "n_unknown": n_unknown, "donor_columns": has_donors, "min_donors_per_side": min_side,
               "manifest": {k: man[k] for k in ("method", "unit") if k in man},
               "flagged": [c for c in contrasts if c["verdict"] != "replicate_level"]}
    if not tested:
        return CheckResult.complete("", None, metrics, "no tested contrasts in the DE summary", level="warn")
    if n_bad:
        return CheckResult.complete("", False, metrics, f"{n_bad} of {len(tested)} contrasts are not "
                                    "replicate-level (see flagged)")
    if n_unknown:
        return CheckResult.complete("", False, metrics, f"{n_unknown} of {len(tested)} contrasts: unit of "
                                    "replication not stated (no donor columns, method or manifest unit)",
                                    level="warn")
    return CheckResult.complete("", True, metrics, f"all {len(tested)} tested contrasts list >= {min_side} "
                                "donors per side; no per-cell tests")


# --------------------------------------------------------------------------- marker_plausibility

_GENE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._\-]*$")
TYPE_COLS = ("cell_type", "celltype", "type", "group", "cluster", "label")
GENE_COLS = ("gene", "genes", "names", "gene_symbol", "symbol", "marker")


def _norm(name: str) -> str:
    s = re.sub(r"[^a-z0-9]", "", str(name).lower())
    return s[:-1] if s.endswith("s") and len(s) > 3 else s


def parse_markers(table, cfg) -> dict[str, list[str]]:
    """``{type: [genes in file order]}`` from ``Type: g1,g2,...`` lines (txt) or a long CSV."""
    out: dict[str, list[str]] = {}
    if table.kind == "txt":
        for line in table.lines:
            if ":" not in line:
                continue
            label, rest = line.split(":", 1)
            genes = [g.strip() for g in re.split(r"[,;\t]", rest) if g.strip()]
            if label.strip() and genes and all(_GENE.match(g) for g in genes):
                out.setdefault(label.strip(), []).extend(genes)
        return out
    columns = table.columns
    tcol = cfg.get("group_col") or cfg.get("type_col") or next((c for c in TYPE_COLS if c in columns), None)
    gcol = cfg.get("gene_col") or next((c for c in GENE_COLS if c in columns), None)
    if tcol is None or gcol is None:
        raise ValueError(f"cannot find type/gene columns in {table.relpath} (columns: {columns})")
    rank_col = cfg.get("rank_col") or ("rank" if "rank" in columns else None)
    rows = table.rows
    if rank_col:
        rows = sorted(rows, key=lambda r: (_num(r.get(rank_col)) is None, _num(r.get(rank_col)) or 0))
    for r in rows:
        if r.get(tcol) and r.get(gcol):
            out.setdefault(r[tcol].strip(), []).append(r[gcol].strip())
    return out


def _marker_file(bundle, cfg) -> str:
    if cfg.get("file"):
        return cfg["file"]
    entry = (bundle.manifest or {}).get("markers")
    if isinstance(entry, dict) and isinstance(entry.get("file"), str):
        return entry["file"]
    found = bundle.glob("outputs/top_markers.*")
    if not found:
        raise MissingInput("outputs/top_markers.*")
    return found[0]


def _label_map(bundle, cfg, markers) -> tuple[dict[str, str], dict | None]:
    """``({group: label}, metrics)`` from the ``label_map`` option; ``({}, None)`` when not set."""
    spec = cfg.get("label_map")
    if not spec:
        return {}, None
    if not isinstance(spec, dict) or not all(isinstance(spec.get(k), str) for k in ("file", "from", "to")):
        raise ValueError('"label_map" must be an object {"file", "from", "to"}')
    table = bundle.table(spec["file"])
    missing = [c for c in (spec["from"], spec["to"]) if c not in table.columns]
    if missing:
        raise ValueError(f"label_map column(s) not in {spec['file']}: {', '.join(missing)}")
    out = {}
    for r in table.rows:
        src, dst = (r.get(spec["from"]) or "").strip(), (r.get(spec["to"]) or "").strip()
        if src and dst:
            out[src] = dst
    info = {"file": spec["file"], "from": spec["from"], "to": spec["to"], "n_labels": len(out),
            "groups_not_in_map": [g for g in markers if g not in out]}
    return out, info


@register("structure", "marker_plausibility")
def marker_plausibility(bundle, cfg, ctx) -> CheckResult:
    """Options: ``canonical_markers`` ``{type: [genes]}`` (required), ``aliases`` ``{type: [names]}``,
    ``top_n`` (top markers per group considered; default all listed; ``k`` is the older name),
    ``file``, ``group_col`` (``type_col`` is the older name), ``gene_col``, ``rank_col``,
    ``label_map`` ``{"file", "from", "to"}``: a table that maps each group of the marker file
    (column ``from``, e.g. a subtype) to the label matched against the canonical types (column
    ``to``, e.g. the cell type). A group the map does not list is matched by its own name. Each
    group is still assessed on its own. ``level``: ``fail`` (default) or ``warn``, the level of
    the result when a group is flagged.

    Type names match case-insensitively after dropping punctuation and a plural ``s``. Genes match
    case-insensitively. Fails when a matched type's top-k contains none of its canonical markers.
    Canonical types the run does not report, and run types with no canonical entry, are listed.
    """
    canon = cfg.get("canonical_markers") or {}
    if not canon:
        return CheckResult.skipped("", "no canonical_markers configured")
    rel = _marker_file(bundle, cfg)
    markers = parse_markers(bundle.table(rel), cfg)
    if not markers:
        return CheckResult.complete("", False, {"file": rel}, f"no marker lists parsed from {rel}")
    k = cfg.get("top_n", cfg.get("k"))
    level = cfg.get("level", "fail")
    if level not in ("warn", "fail"):
        raise ValueError('"level" must be warn or fail')
    label_map, map_info = _label_map(bundle, cfg, markers)

    lookup = {}
    for ctype in canon:
        lookup[_norm(ctype)] = ctype
        for a in (cfg.get("aliases") or {}).get(ctype, []):
            lookup[_norm(a)] = ctype

    per_type, unmatched, flagged, used = [], [], [], set()
    for rtype, genes in markers.items():
        mapped = label_map.get(rtype)
        ctype = lookup.get(_norm(mapped if mapped is not None else rtype))
        if ctype is None:
            unmatched.append(rtype)
            continue
        used.add(ctype)
        top = genes[:int(k)] if k else genes
        ref = {g.upper() for g in canon[ctype]}
        hits = [g for g in top if g.upper() in ref]
        n_hits = len({h.upper() for h in hits})
        entry = {"type": rtype, **({"mapped_type": mapped} if mapped is not None else {}),
                 "canonical_type": ctype, "k": len(top), "hits": hits,
                 "precision_at_k": round(n_hits / len(top), 4) if top else 0.0,
                 "recall": round(n_hits / len(ref), 4) if ref else 0.0}
        if not hits:
            flagged.append(rtype)
        per_type.append(entry)

    not_reported = [c for c in canon if c not in used]
    metrics = {"file": rel, "n_types": len(markers), "n_matched": len(per_type),
               "mean_precision_at_k": round(sum(e["precision_at_k"] for e in per_type) / len(per_type), 4)
               if per_type else None,
               "mean_recall": round(sum(e["recall"] for e in per_type) / len(per_type), 4) if per_type else None,
               "per_type": per_type, "flagged_no_canonical_marker": flagged,
               "run_types_without_canonical": unmatched, "canonical_types_not_reported": not_reported}
    if map_info:
        metrics["label_map"] = map_info
    if not per_type:
        return CheckResult.complete("", None, metrics, "no run cell type matches a canonical type",
                                    level="warn")
    if flagged:
        return CheckResult.complete("", False, metrics, "top markers contain no canonical marker: "
                                    + ", ".join(flagged), level="warn" if level == "warn" else None)
    tail = f"; no canonical entry for {', '.join(unmatched)}" if unmatched else ""
    return CheckResult.complete("", True, metrics, f"all {len(per_type)} matched types have >= 1 canonical "
                                f"marker in their top markers{tail}")


# --------------------------------------------------------------------------- table_thresholds

NUMERIC_OPS = {
    "<=": lambda a, b: a <= b, ">=": lambda a, b: a >= b, "<": lambda a, b: a < b,
    ">": lambda a, b: a > b, "==": lambda a, b: a == b, "!=": lambda a, b: a != b,
}
SET_OPS = ("in", "not_in")
THRESHOLD_LEVELS = ("warn", "fail")
ROWS_SHOWN = 5         # failing rows kept per threshold in metrics


def _finite(v):
    n = _num(v)
    return n if isinstance(n, (int, float)) and not isinstance(n, bool) and math.isfinite(n) else None


def _threshold_spec(i: int, spec) -> dict:
    if not isinstance(spec, dict):
        raise ValueError(f"thresholds[{i}] must be an object")
    for key in ("file", "column", "op"):
        if not isinstance(spec.get(key), str) or not spec[key]:
            raise ValueError(f'thresholds[{i}]: "{key}" is required')
    op, value, level = spec["op"], spec.get("value"), spec.get("level", "warn")
    if op in NUMERIC_OPS:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f'thresholds[{i}]: op {op} needs a numeric "value"')
    elif op in SET_OPS:
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise ValueError(f'thresholds[{i}]: op {op} needs "value" as a list of strings')
    else:
        raise ValueError(f"thresholds[{i}]: unknown op {op!r} (use {', '.join([*NUMERIC_OPS, *SET_OPS])})")
    if level not in THRESHOLD_LEVELS:
        raise ValueError(f'thresholds[{i}]: "level" must be {" or ".join(THRESHOLD_LEVELS)}')
    return {"id": str(spec.get("id") or f"{spec['column']} {op} {json.dumps(value)}"),
            "file": spec["file"].replace("\\", "/"), "column": spec["column"], "op": op, "value": value,
            "level": level, "description": str(spec.get("description") or ""),
            "key": spec.get("key") if isinstance(spec.get("key"), str) else None}


def _assess_threshold(bundle, t: dict) -> dict:
    """One threshold row -> its metrics entry. ``status`` is ok, violation or not_assessed."""
    out = {k: t[k] for k in ("id", "file", "column", "op", "value", "level", "description")}
    try:
        table = bundle.table(t["file"])
        columns, rows = table.columns, table.rows
    except MissingInput:
        return {**out, "status": "not_assessed", "reason": f"missing input: {t['file']}"}
    except (TypeError, ValueError) as exc:
        return {**out, "status": "not_assessed", "reason": f"{type(exc).__name__}: {exc}"[:300]}
    if t["column"] not in columns:
        return {**out, "status": "not_assessed", "reason": f"no column {t['column']} in {t['file']}"}
    if not rows:
        return {**out, "status": "not_assessed", "reason": f"{t['file']} has no rows"}
    key = t["key"] if t["key"] in columns else next((c for c in columns if c != t["column"]), None)

    failing, numbers = [], []
    wanted = {v.strip().lower() for v in t["value"]} if t["op"] in SET_OPS else None
    for i, r in enumerate(rows):
        raw = (r.get(t["column"]) or "").strip()
        if wanted is not None:
            ok = (raw.lower() in wanted) == (t["op"] == "in")
        else:
            n = _finite(raw)
            if n is not None:
                numbers.append(n)
            ok = n is not None and NUMERIC_OPS[t["op"]](n, t["value"])
        if not ok:
            failing.append({"row": i + 1, **({key: r.get(key)} if key else {}), t["column"]: raw})
    out.update(n_rows=len(rows), n_failing=len(failing), failing_rows=failing[:ROWS_SHOWN],
               status="violation" if failing else "ok")
    if wanted is None:
        out.update(observed_min=min(numbers) if numbers else None,
                   observed_max=max(numbers) if numbers else None,
                   n_not_numeric=len(rows) - len(numbers))
    else:
        out["observed_values"] = sorted({(r.get(t["column"]) or "").strip() for r in rows})[:20]
    return out


@register("structure", "table_thresholds")
def table_thresholds(bundle, cfg, ctx) -> CheckResult:
    """Option ``thresholds``: a list of ``{file, column, op, value, level, description}``, plus the
    optional ``id`` (default ``"<column> <op> <value>"``) and ``key`` (the column that names a row
    in ``failing_rows``; default the first other column).

    Every row of ``file`` must satisfy ``column <op> value``. ``op`` is ``<=``, ``>=``, ``<``,
    ``>``, ``==``, ``!=`` (numeric ``value``; an empty or non-numeric cell fails) or ``in`` /
    ``not_in`` (``value`` a list of strings, compared case-insensitively after stripping; ``""``
    stands for an empty cell). ``level`` is ``warn`` (default) or ``fail``.

    A threshold whose file or column is absent, or whose table has no rows, is ``not_assessed``.
    ``passed`` is True when every threshold is ok; False when one is violated (``level="warn"``
    unless a violated threshold has level ``fail``); None with ``level="warn"`` when nothing is
    violated but a threshold could not be assessed. Skipped when none could be assessed.
    """
    specs = cfg.get("thresholds")
    if not isinstance(specs, list) or not specs:
        return CheckResult.skipped("", "no thresholds configured")
    rows = [_assess_threshold(bundle, _threshold_spec(i, s)) for i, s in enumerate(specs)]
    counts = {st: sum(r["status"] == st for r in rows) for st in ("ok", "violation", "not_assessed")}
    metrics = {"thresholds": rows, **{f"n_{k}": v for k, v in counts.items()}}

    def observed(r):
        if "observed_min" in r:
            return f"observed {r['observed_min']} to {r['observed_max']}"
        return "observed " + ", ".join(v or "(empty)" for v in r["observed_values"])

    reasoning = (f"{len(rows)} threshold{'' if len(rows) == 1 else 's'}: {counts['ok']} ok, "
                 f"{counts['violation']} violated, {counts['not_assessed']} not assessed.")
    violated = [r for r in rows if r["status"] == "violation"]
    if violated:
        reasoning += " Violated: " + "; ".join(
            f"{r['id']} in {r['file']} ({r['level']}; {r['n_failing']} of {r['n_rows']} rows; {observed(r)})"
            for r in violated) + "."
    unassessed = [r for r in rows if r["status"] == "not_assessed"]
    if unassessed:
        reasoning += " Not assessed: " + "; ".join(f"{r['id']} ({r['reason']})" for r in unassessed) + "."
    if counts["not_assessed"] == len(rows):
        return CheckResult.skipped("", reasoning, metrics)
    if violated:
        hard = any(r["level"] == "fail" for r in violated)
        return CheckResult.complete("", False, metrics, reasoning, level=None if hard else "warn")
    if unassessed:
        return CheckResult.complete("", None, metrics, reasoning, level="warn")
    return CheckResult.complete("", True, metrics, reasoning)
