"""Check registry and the single result shape used by every check.

A check is ``fn(bundle: RunBundle, cfg: dict, ctx: dict) -> CheckResult`` registered with
``@register(section, name)``. ``report.py`` runs whatever names the config lists; see
``docs/interfaces.md`` for the contract.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import importlib
from typing import Any, Callable

STATUSES = ("complete", "skipped", "error")
SECTIONS = ("consistency", "structure", "process", "llm_judge")

# Modules imported by load_check_modules() so their @register decorators run.
CHECK_MODULES = (
    "scrna_eval.self_checks.checks",
    "scrna_eval.self_checks.structure",
    "scrna_eval.self_checks.methods",
    "scrna_eval.self_checks.trace",
    "scrna_eval.self_checks.jobs",
    "scrna_eval.self_checks.judge",
)

NOT_IMPLEMENTED = "not implemented"


class MissingInput(Exception):
    """Raised by a check (or by RunBundle helpers) when an input file is absent.

    The runner turns it into ``status: skipped`` with reasoning ``missing input: <path>``.
    """

    def __init__(self, path: str, detail: str = ""):
        self.path = str(path)
        self.detail = detail
        super().__init__(f"missing input: {self.path}" + (f" ({detail})" if detail else ""))


@dataclass
class CheckResult:
    """``{name, status, passed, metrics, reasoning[, level]}``.

    - status ``complete``: the check ran; ``passed`` is True/False (or None if it only reports
      metrics). ``level="warn"`` marks a soft failure: ``passed`` is False but it is advisory.
    - status ``skipped``: an input was missing or the check was disabled; ``passed`` is None.
    - status ``error``: the check crashed or is not implemented; ``passed`` is None.
    """

    name: str
    status: str
    passed: bool | None = None
    metrics: dict = field(default_factory=dict)
    reasoning: str = ""
    level: str | None = None

    def __post_init__(self):
        if self.status not in STATUSES:
            raise ValueError(f"status must be one of {STATUSES}, got {self.status!r}")
        if self.level not in (None, "warn"):
            raise ValueError(f"level must be None or 'warn', got {self.level!r}")

    @classmethod
    def complete(cls, name: str, passed: bool | None, metrics: dict | None = None,
                 reasoning: str = "", level: str | None = None) -> "CheckResult":
        return cls(name, "complete", passed, metrics or {}, reasoning, level)

    @classmethod
    def skipped(cls, name: str, reason: str, metrics: dict | None = None) -> "CheckResult":
        return cls(name, "skipped", None, metrics or {}, reason)

    @classmethod
    def error(cls, name: str, reason: str, metrics: dict | None = None) -> "CheckResult":
        return cls(name, "error", None, metrics or {}, reason)

    def to_dict(self) -> dict:
        d = {"name": self.name, "status": self.status, "passed": self.passed,
             "metrics": self.metrics, "reasoning": self.reasoning}
        if self.level is not None:
            d["level"] = self.level
        return d


CheckFn = Callable[[Any, dict, dict], CheckResult]
_REGISTRY: dict[str, dict[str, CheckFn]] = {}


def register(section: str, name: str) -> Callable[[CheckFn], CheckFn]:
    """Decorator: ``@register("consistency", "env_pinned")``. Duplicate names raise."""

    def deco(fn: CheckFn) -> CheckFn:
        bucket = _REGISTRY.setdefault(section, {})
        if name in bucket and bucket[name] is not fn:
            raise ValueError(f"check {section}/{name} registered twice")
        bucket[name] = fn
        return fn

    return deco


def get_check(section: str, name: str) -> CheckFn | None:
    return _REGISTRY.get(section, {}).get(name)


def registered(section: str | None = None) -> dict:
    """Snapshot of the registry (for tests and debugging)."""
    if section is not None:
        return dict(_REGISTRY.get(section, {}))
    return {s: dict(v) for s, v in _REGISTRY.items()}


def load_check_modules() -> None:
    for mod in CHECK_MODULES:
        importlib.import_module(mod)


def normalise_spec(item) -> dict:
    """Config list entries may be ``"name"`` or ``{"type": "name", ...options}``."""
    if isinstance(item, str):
        return {"type": item}
    if isinstance(item, dict) and isinstance(item.get("type"), str):
        return dict(item)
    raise ValueError(f"check entry must be a name or a dict with 'type': {item!r}")


def run_check(section: str, spec, bundle, ctx: dict) -> CheckResult:
    """Run one configured check, never raising.

    Unknown name -> error "not implemented"; MissingInput -> skipped; other exception -> error.
    The returned result always carries the configured name.
    """
    try:
        spec = normalise_spec(spec)
    except ValueError as e:
        return CheckResult.error(str(spec), str(e))
    name = spec["type"]
    fn = get_check(section, name)
    if fn is None:
        return CheckResult.error(name, NOT_IMPLEMENTED)
    try:
        res = fn(bundle, spec, ctx)
    except MissingInput as e:
        return CheckResult.skipped(name, str(e))
    except Exception as e:  # noqa: BLE001 - a broken check must not break the report
        return CheckResult.error(name, f"{type(e).__name__}: {e}")
    if not isinstance(res, CheckResult):
        return CheckResult.error(name, f"check returned {type(res).__name__}, expected CheckResult")
    if not res.name:
        res.name = name
    return res
