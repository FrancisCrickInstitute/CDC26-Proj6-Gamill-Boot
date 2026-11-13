"""Registries of graders, grader types and numeric methods, scoped by case so two cases can reuse a name."""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Generic, TypeVar

import yaml

from cdc_eval.model import Evidence, HarnessError, ScoreItem, Trial, inside_suite

Grader = Callable[[Trial, Evidence], list[ScoreItem]]
T = TypeVar("T")

_scope: str | None = None


class _Registry(Generic[T]):
    def __init__(self, kind: str) -> None:
        self.kind = kind
        self.entries: dict[tuple[str | None, str], T] = {}

    def add(self, name: str) -> Callable[[T], T]:
        def decorator(entry: T) -> T:
            if _scope is not None and (_scope, name) in self.entries:
                raise HarnessError(f"case {_scope}: {self.kind} {name!r} is registered twice")
            self.entries[(_scope, name)] = entry
            return entry

        return decorator

    def get(self, case_id: str, name: str) -> T:
        for key in ((case_id, name), (None, name)):
            if key in self.entries:
                return self.entries[key]
        raise HarnessError(f"case {case_id}: no {self.kind} registered as {name!r}")

    def forget(self, case_id: str) -> None:
        for key in [k for k in self.entries if k[0] == case_id]:
            del self.entries[key]


@dataclass(frozen=True)
class GraderSpec:
    """A grader file in a case's `graders/`: front-matter fields and the text below them."""

    name: str
    case_id: str
    case_dir: Path
    suite_dir: Path
    fields: dict[str, Any]
    body: str

    def check_fields(self, allowed: set[str]) -> None:
        unknown = sorted(set(self.fields) - allowed - {"type"})
        if unknown:
            raise HarnessError(f"{self.where}: unknown fields {', '.join(unknown)}")

    def path(self, raw: Any) -> Path:
        return inside_suite(raw, self.case_dir, self.suite_dir, f"grader {self.name}")

    @property
    def where(self) -> str:
        return f"{self.case_id}/graders/{self.name}.md"


GraderType = Callable[[GraderSpec], Grader]
# A numeric method compares observed values with reference values and returns named metrics.
Method = Callable[..., dict[str, float]]

_graders: _Registry[Grader] = _Registry("grader")
_types: _Registry[GraderType] = _Registry("grader type")
_methods: _Registry[Method] = _Registry("numeric method")

register = _graders.add
lookup = _graders.get
grader_type = _types.add
method = _methods.add
lookup_method = _methods.get


@contextmanager
def _case_scope(case_id: str) -> Iterator[None]:
    global _scope
    previous, _scope = _scope, case_id
    try:
        yield
    finally:
        _scope = previous


def load_case_graders(case_id: str, case_dir: Path, suite_dir: Path) -> None:
    """Import a case's `graders/*.py`, then build each `graders/*.md` under its file stem."""
    # A reload must not keep entries from an earlier suite that used the same case id.
    for registry in (_graders, _types, _methods):
        registry.forget(case_id)
    graders_dir = case_dir / "graders"
    if not graders_dir.is_dir():
        return
    with _case_scope(case_id):
        for path in sorted(graders_dir.glob("*.py")):
            _import_module(f"cdc_eval_case_{case_id}_{path.stem}", path)
        for path in sorted(graders_dir.glob("*.md")):
            # Notes beside the graders are allowed; a variant naming a file that is not a grader still fails lookup.
            if not path.read_text().startswith("---\n"):
                continue
            spec = _read_spec(path, case_id, case_dir, suite_dir)
            build = _types.get(case_id, spec.fields["type"])
            register(spec.name)(build(spec))


def _read_spec(path: Path, case_id: str, case_dir: Path, suite_dir: Path) -> GraderSpec:
    text = path.read_text()
    where = f"{case_id}/graders/{path.name}"
    head, sep, body = (text.removeprefix("---\n") + "\n").partition("\n---\n")
    if not sep:
        raise HarnessError(f"{where}: front-matter has no closing '---' line")
    try:
        fields = yaml.safe_load(head)
    except yaml.YAMLError as error:
        raise HarnessError(f"{where}: front-matter is not valid YAML: {error}") from error
    if not isinstance(fields, dict) or not isinstance(fields.get("type"), str):
        raise HarnessError(f"{where}: front-matter needs a type")
    return GraderSpec(path.stem, case_id, case_dir, suite_dir, fields, body)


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
