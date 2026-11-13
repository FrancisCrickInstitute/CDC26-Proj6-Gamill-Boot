"""The `cost` grader type: tokens, turns and tool calls a run used, each given a level from 1 to 5.

Ported from the cost eval (`cost_evals/cost.py` on the `evals-cost` branch). Tokens are the main measure; turns
and tool calls are there to compare runs. Using too little is as much a warning sign as using too much: a run that
used far too little may have skipped the work or recalled the answer. Failed tool calls, and the tokens of the
turns spent dealing with them, are reported as raw numbers outside the score.

The spread over repeats of one task, which the cost eval reported as `across_runs`, is the job's `summary.csv`.
"""

from __future__ import annotations

import itertools
import math
from collections import Counter

from cdc_eval.evidence import TOKEN_TYPES
from cdc_eval.graders import Grader, GraderSpec, grader_type
from cdc_eval.model import Evidence, HarnessError, ScoreItem, Trial

METRICS = ("total_tokens", "turns", "tool_calls")
# Level 1 is anything outside the level_2 range.
LEVELS = ("level_5", "level_4", "level_3", "level_2")
ERROR_KINDS = ("command_failed", "permission_denied", "tool_rejected", "other")
ERROR_FIELDS = ("error_tool_calls", "error_rate", "error_turns", "error_turn_tokens", "error_turn_share")


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _ranges(spec: GraderSpec, metric: str, raw: object) -> dict[str, list[float]] | None:
    where = f"{spec.where}: levels.{metric}"
    if raw is None:
        return None
    if not isinstance(raw, dict) or set(raw) != set(LEVELS):
        raise HarnessError(f"{where} must be null or have exactly {', '.join(LEVELS)}")
    for name in LEVELS:
        r = raw[name]
        if not (isinstance(r, list) and len(r) == 2 and all(_is_number(x) for x in r) and r[0] <= r[1]):
            raise HarnessError(f"{where}.{name} must be [min, max] with min <= max")
    for higher, lower in itertools.pairwise(LEVELS):
        if raw[lower][0] > raw[higher][0] or raw[lower][1] < raw[higher][1]:
            raise HarnessError(f"{where}.{lower} must contain the whole {higher} range")
    return raw


def _per_metric(spec: GraderSpec, key: str) -> dict:
    raw = spec.fields.get(key, {})
    if not isinstance(raw, dict) or set(raw) - set(METRICS):
        raise HarnessError(f"{spec.where}: {key} must map some of {', '.join(METRICS)} to a value")
    return raw


def level(value: float, ranges: dict[str, list[float]]) -> int:
    """The highest level whose [min, max] range holds the value, end values included; 1 outside level_2."""
    for name in LEVELS:
        low, high = ranges[name]
        if low <= value <= high:
            return int(name[-1])
    return 1


def measure(evidence: Evidence) -> dict:
    """Raw numbers from the evidence: main session and subagents together."""
    tokens = {t: sum(counts.get(t, 0) for counts in evidence.tokens.values()) for t in TOKEN_TYPES}
    total = sum(tokens.values())
    calls = len(evidence.tool_calls)
    failed = [c for c in evidence.tool_calls if c.error]
    kinds = Counter({kind: 0 for kind in ERROR_KINDS}) + Counter(c.error_kind or "other" for c in failed)
    return {
        "total_tokens": total,
        **tokens,
        "turns": evidence.turns,
        "tool_calls": calls,
        "tool_calls_by_tool": dict(Counter(c.tool for c in evidence.tool_calls).most_common()),
        "error_tool_calls": len(failed),
        "error_rate": len(failed) / calls if calls else 0.0,
        "error_turns": evidence.error_turns,
        "error_turn_tokens": evidence.error_turn_tokens,
        "error_turn_share": evidence.error_turn_tokens / total if total else 0.0,
        "errors_by_kind": {kind: kinds[kind] for kind in ERROR_KINDS},
        "errors_by_tool": dict(Counter(c.tool for c in failed).most_common()),
    }


def _counts(counts: dict[str, int]) -> str:
    return ", ".join(f"{name} {n}" for name, n in counts.items())


@grader_type("cost")
def cost(spec: GraderSpec) -> Grader:
    """A `<metric>_level` item per metric with levels, a `<metric>_limit` item per limit, and the raw numbers."""
    spec.check_fields({"levels", "limits", "weight"})
    levels = {m: _ranges(spec, m, r) for m, r in _per_metric(spec, "levels").items()}
    limits = _per_metric(spec, "limits")
    for metric, limit in limits.items():
        if limit is not None and not _is_number(limit):
            raise HarnessError(f"{spec.where}: limits.{metric} must be a number or null")
    weight = spec.fields.get("weight", 1.0)
    if not _is_number(weight) or weight < 0:
        raise HarnessError(f"{spec.where}: weight must be a number >= 0")

    def grade(trial: Trial, evidence: Evidence) -> list[ScoreItem]:
        if evidence.source_type == "artifacts":
            raise ValueError("cost reads a session log; an artifacts source has none")
        raw = measure(evidence)
        items = []
        for metric in METRICS:
            value = raw[metric]
            ranges = levels.get(metric)
            if ranges:
                n = level(value, ranges)
                low, high = ranges["level_5"]
                items.append(
                    ScoreItem(
                        item=f"{metric}_level",
                        value=(n - 1) / 4,
                        weight=float(weight),
                        verdict=f"level {n}",
                        rationale=f"{value:,} {metric}; level 5 is {low:,g} to {high:,g}",
                    )
                )
            limit = limits.get(metric)
            if limit is not None:
                within = value <= limit
                items.append(
                    ScoreItem(
                        item=f"{metric}_limit",
                        value=float(within),
                        weight=float(weight),
                        verdict="pass" if within else "fail",
                        rationale=f"{value:,} {metric}; limit {limit:,g}",
                    )
                )
        notes = {
            "tool_calls": _counts(raw["tool_calls_by_tool"]),
            "error_tool_calls": _counts(raw["errors_by_tool"]),
            "error_turn_tokens": "estimate: the turns after a failure also re-read the conversation so far",
        }
        for name in (*METRICS, *TOKEN_TYPES, *ERROR_FIELDS):
            items.append(ScoreItem(item=name, value=float(raw[name]), rationale=notes.get(name, ""), scorable=False))
        for kind, n in raw["errors_by_kind"].items():
            items.append(ScoreItem(item=f"errors.{kind}", value=float(n), scorable=False))
        return items

    return grade
