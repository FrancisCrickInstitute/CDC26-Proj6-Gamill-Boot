"""Run modules/cost_eval/cost.py on an evaluation run's session logs.

The cost eval is used as-is: its measure(), level() and estimate_cost() with the settings
in modules/cost_eval/cost_config.json (levels, limits, prices). Nothing is copied here, so
changing the config or the module changes what the app shows.
"""

import importlib.util
from functools import lru_cache
from pathlib import Path

from data.loader import MODULES_DIR

COST_DIR = MODULES_DIR / "cost_eval"


@lru_cache(maxsize=1)
def _cost_module():
    """Import modules/cost_eval/cost.py (it is a standalone script, not a package)."""
    path = COST_DIR / "cost.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("cost_eval_cost", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _config():
    cost = _cost_module()
    return cost.load_config(COST_DIR / "cost_config.json") if cost else None


@lru_cache(maxsize=64)
def _measure(path: str, _mtime: int) -> dict:
    return _cost_module().measure(path)


def _sum_raw(raws: list[dict]) -> dict:
    """Add up measure() results of a main log and its subagent logs."""
    out = {k: 0 for k in ("total_tokens", "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")}
    out.update(turns=0, tool_calls=0, unreadable_lines=0, tool_calls_by_tool={}, tokens_by_model={})
    for raw in raws:
        for k in ("total_tokens", "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
            out[k] += raw.get(k, 0)
        for k in ("turns", "tool_calls", "unreadable_lines"):
            out[k] += raw.get(k, 0)
        for tool, n in raw.get("tool_calls_by_tool", {}).items():
            out["tool_calls_by_tool"][tool] = out["tool_calls_by_tool"].get(tool, 0) + n
        for model, tokens in raw.get("tokens_by_model", {}).items():
            m = out["tokens_by_model"].setdefault(model, dict.fromkeys(tokens, 0))
            for k, n in tokens.items():
                m[k] = m.get(k, 0) + n
    out["tool_calls_by_tool"] = dict(sorted(out["tool_calls_by_tool"].items(), key=lambda kv: -kv[1]))
    return out


def evaluate_logs(logs: list[Path]) -> dict | None:
    """The cost eval for one run, from its main log and any subagent logs.

    Returns {"raw", "evals", "estimated_cost"} shaped like one run in cost_results.json,
    or None if there are no logs or the cost module is missing.
    """
    cost = _cost_module()
    logs = [p for p in logs if p and p.is_file()]
    if cost is None or not logs:
        return None
    cfg = _config()
    raw = _sum_raw([_measure(str(p), p.stat().st_mtime_ns) for p in logs])
    evals = {}
    for metric in cost.METRICS:
        value, limit = raw[metric], cfg["limits"][metric]
        ranges = cfg["levels"][metric]
        normal = ranges["level_5"] if ranges else None  # [min, max] a good run normally uses
        evals[metric] = {
            "level": cost.level(value, ranges),
            "limit": limit,
            "within_limit": None if limit is None else value <= limit,
            "normal": normal,
            # Levels drop on both sides of the normal range, so say which side the value is on.
            "direction": None if normal is None else ("below" if value < normal[0] else "above" if value > normal[1] else "within"),
        }
    return {"raw": raw, "evals": evals, "estimated_cost": cost.estimate_cost(raw, cfg)}
