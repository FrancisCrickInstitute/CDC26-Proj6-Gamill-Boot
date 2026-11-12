"""Records shared by the loader, the runner and graders."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

SOURCE_TYPES = ("agent_run", "session_log", "artifacts")
FINISHED, SKIPPED, ERROR = "finished", "skipped", "error"


class HarnessError(Exception):
    """A fault in the suite or the harness, as opposed to a low score."""


@dataclass(frozen=True)
class Source:
    type: str
    path: Path | None = None


@dataclass(frozen=True)
class Variant:
    id: str
    source: Source
    graders: tuple[str, ...] = ()
    repeats: int = 1
    extra_prompt: str | None = None
    model: str | None = None
    effort: str | None = None
    settings: Path | None = None
    rubric: Path | None = None
    analysis_dir: str | None = None


@dataclass(frozen=True)
class Case:
    id: str
    dir: Path
    task: str
    variants: tuple[Variant, ...]

    def variant(self, variant_id: str) -> Variant:
        for variant in self.variants:
            if variant.id == variant_id:
                return variant
        raise HarnessError(f"case {self.id} has no variant {variant_id!r}")

    def prompt(self, variant: Variant) -> str:
        if not variant.extra_prompt:
            return self.task
        return f"{self.task.rstrip()}\n\n{variant.extra_prompt}"


@dataclass(frozen=True)
class Suite:
    name: str
    dir: Path
    nemo_allowed_roots: tuple[str, ...]
    cases: tuple[Case, ...]

    def case(self, case_id: str) -> Case:
        for case in self.cases:
            if case.id == case_id:
                return case
        raise HarnessError(f"suite {self.name} has no case {case_id!r}")


@dataclass(frozen=True)
class Trial:
    case_id: str
    variant_id: str
    repeat: int
    model: str | None
    effort: str | None
    prompt: str
    settings: Path | None
    dir: Path


@dataclass(frozen=True)
class Evidence:
    source_type: str
    path: Path | None


@dataclass
class ScoreItem:
    item: str
    value: float | None
    weight: float = 1.0
    verdict: str = ""
    evidence: str = ""
    rationale: str = ""
    scorable: bool = True
