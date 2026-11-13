"""Declarative extractors: config ``extract`` block -> named values from a RunBundle.

Spec per name::

    {"file": "outputs/x.csv", "agg": "sum|mean|count|value|rowcount",
     "column": "n_Microglia" | "columns": "n_*",          # one of; not needed for rowcount
     "exclude": "sample",                                   # optional, with "columns": patterns to drop
     "filter": {"status": "tested"}}                        # optional row filter

Filter values: a scalar (string equality), a list (membership), or a dict with one of
``eq``, ``ne``, ``in``, ``startswith``, ``regex``. All filter keys must match (AND).

- ``rowcount``: rows after filtering.
- ``count``: non-empty cells in the selected column(s).
- ``sum`` / ``mean``: over every non-empty cell of the selected column(s); ints stay ints.
- ``value``: the single selected cell; exactly one row and one column must remain.

No LLM extraction. Failures never raise out of ``run_extractors``; they are returned as
``errors[name] = reason``, including a ``file`` the bundle refuses to read (restricted, in a
pruned directory, outside the run folder).
"""
from __future__ import annotations

import fnmatch
import re

from .registry import MissingInput

AGGS = ("sum", "mean", "count", "value", "rowcount")


class ExtractError(ValueError):
    pass


def to_number(s):
    if isinstance(s, (int, float)) and not isinstance(s, bool):
        return s
    t = str(s).strip().replace(",", "")
    try:
        return int(t)
    except ValueError:
        return float(t)


def _match(value: str, cond) -> bool:
    value = "" if value is None else str(value)
    if isinstance(cond, list):
        return value in [str(c) for c in cond]
    if isinstance(cond, dict):
        if len(cond) != 1:
            raise ExtractError(f"filter condition needs exactly one operator: {cond}")
        (op, arg), = cond.items()
        if op == "eq":
            return value == str(arg)
        if op == "ne":
            return value != str(arg)
        if op == "in":
            return value in [str(a) for a in arg]
        if op == "startswith":
            return value.startswith(str(arg))
        if op == "regex":
            return re.search(str(arg), value) is not None
        raise ExtractError(f"unknown filter operator {op!r}")
    return value == str(cond)


def apply_filter(rows: list[dict], flt: dict | None) -> list[dict]:
    if not flt:
        return rows
    return [r for r in rows if all(_match(r.get(col), cond) for col, cond in flt.items())]


def select_columns(columns: list[str], spec: dict) -> list[str]:
    if "column" in spec and "columns" in spec:
        raise ExtractError("give either 'column' or 'columns', not both")
    if "column" in spec:
        if spec["column"] not in columns:
            raise ExtractError(f"column {spec['column']!r} not in table")
        return [spec["column"]]
    if "columns" in spec:
        pats = spec["columns"] if isinstance(spec["columns"], list) else [spec["columns"]]
        sel = [c for c in columns if any(fnmatch.fnmatchcase(c, p) for p in pats)]
        if spec.get("exclude"):
            excl = spec["exclude"] if isinstance(spec["exclude"], list) else [spec["exclude"]]
            sel = [c for c in sel if not any(fnmatch.fnmatchcase(c, p) for p in excl)]
        if not sel:
            raise ExtractError(f"no column matches {spec['columns']!r}")
        return sel
    raise ExtractError("'column' or 'columns' required for this agg")


def extract_one(bundle, spec: dict):
    """Compute one extractor value. Raises MissingInput or ExtractError."""
    agg = spec.get("agg")
    if agg not in AGGS:
        raise ExtractError(f"agg must be one of {AGGS}, got {agg!r}")
    if not spec.get("file"):
        raise ExtractError("'file' required")
    table = bundle.table(spec["file"])
    try:
        rows = apply_filter(table.rows, spec.get("filter"))
        columns = table.columns
    except TypeError as e:
        raise ExtractError(str(e)) from e
    if agg == "rowcount":
        return len(rows)
    cols = select_columns(columns, spec)
    cells = [r.get(c) for r in rows for c in cols]
    nonempty = [c for c in cells if c not in (None, "")]
    if agg == "count":
        return len(nonempty)
    if agg == "value":
        if len(rows) != 1 or len(cols) != 1:
            raise ExtractError(f"'value' needs exactly one row and column, got {len(rows)} x {len(cols)}")
        v = rows[0].get(cols[0])
        try:
            return to_number(v)
        except (TypeError, ValueError):
            return v
    try:
        nums = [to_number(c) for c in nonempty]
    except ValueError as e:
        raise ExtractError(f"non-numeric cell in {cols}: {e}") from e
    if agg == "sum":
        return sum(nums)
    if not nums:
        raise ExtractError("mean of no values")
    return sum(nums) / len(nums)


def run_extractors(bundle, specs: dict | None) -> tuple[dict, dict]:
    """-> (values, errors). ``errors[name]`` is a reason string; missing files start with
    ``missing input:``."""
    values, errors = {}, {}
    for name, spec in (specs or {}).items():
        try:
            values[name] = extract_one(bundle, spec if isinstance(spec, dict) else {})
        except MissingInput as e:
            errors[name] = str(e)
        except ExtractError as e:
            errors[name] = f"{spec.get('file', '?') if isinstance(spec, dict) else '?'}: {e}"
        except (ValueError, OSError) as e:   # a restricted or pruned file, a path outside the run
            errors[name] = f"cannot read: {e}"
    return values, errors


def build_answer(bundle, specs: dict | None) -> tuple[dict, dict, dict]:
    """Merge manifest ``headline`` < extractor values into one dict.

    Returns ``(answer, sources, errors)`` where ``sources[name]`` is ``"manifest.headline"`` or
    ``"extract"``. Extractor values win; the agent's headline values stay available unmerged in
    ``bundle.manifest["headline"]``.
    """
    answer, sources = {}, {}
    headline = (bundle.manifest or {}).get("headline")
    if isinstance(headline, dict):
        for k, v in headline.items():
            answer[k], sources[k] = v, "manifest.headline"
    values, errors = run_extractors(bundle, specs)
    for k, v in values.items():
        answer[k], sources[k] = v, "extract"
    return answer, sources, errors
