"""Registry of grader functions, scoped by case so two cases can reuse a name."""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

from cdc_eval.model import Evidence, HarnessError, ScoreItem, Trial

Grader = Callable[[Trial, Evidence], list[ScoreItem]]

_registry: dict[tuple[str | None, str], Grader] = {}
_scope: str | None = None


def register(name: str) -> Callable[[Grader], Grader]:
    """Register a grader under `name`, for the case being loaded or for every case."""

    def decorator(grader: Grader) -> Grader:
        if _scope is not None and (_scope, name) in _registry:
            raise HarnessError(f"case {_scope}: grader {name!r} is registered twice")
        _registry[(_scope, name)] = grader
        return grader

    return decorator


def lookup(case_id: str, name: str) -> Grader:
    for key in ((case_id, name), (None, name)):
        if key in _registry:
            return _registry[key]
    raise HarnessError(f"case {case_id}: no grader registered as {name!r}")


@contextmanager
def _case_scope(case_id: str) -> Iterator[None]:
    global _scope
    previous, _scope = _scope, case_id
    try:
        yield
    finally:
        _scope = previous


def load_case_graders(case_id: str, graders_dir: Path) -> None:
    """Import each module in a case's `graders/` so its `register` calls take effect."""
    # A reload must not keep graders from an earlier suite that used the same case id.
    for key in [k for k in _registry if k[0] == case_id]:
        del _registry[key]
    if not graders_dir.is_dir():
        return
    with _case_scope(case_id):
        for path in sorted(graders_dir.glob("*.py")):
            _import_module(f"cdc_eval_case_{case_id}_{path.stem}", path)


def _import_module(name: str, path: Path) -> None:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise HarnessError(f"cannot import grader module {path}")
    module = importlib.util.module_from_spec(spec)
    # dataclasses resolves annotations through sys.modules, so the module must be listed while it runs.
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except HarnessError:
        sys.modules.pop(name, None)
        raise
    except Exception as error:
        sys.modules.pop(name, None)
        raise HarnessError(f"grader module {path} failed to import: {error}") from error
