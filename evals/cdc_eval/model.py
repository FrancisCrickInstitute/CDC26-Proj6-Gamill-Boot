"""Records shared by the loader, the runner and graders."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SOURCE_TYPES = ("agent_run", "session_log", "artifacts")
FINISHED, ERROR = "finished", "error"


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit] + f" ... [{len(text) - limit} characters cut]"


class HarnessError(Exception):
    """A fault in the suite or the harness, as opposed to a low score."""


# Files every suite may use, such as rubrics, named `shared:<path below this directory>`.
SHARED_DIR = Path(__file__).resolve().parents[1] / "shared"
SHARED_PREFIX = "shared:"


def inside_suite(raw: Any, case_dir: Path, suite_dir: Path, name: str) -> Path:
    """A file named relative to the case, inside the suite; or, as `shared:<path>`, inside `shared/`."""
    if not isinstance(raw, str):
        raise HarnessError(f"{case_dir.name}: {name} must be a path string, not {raw!r}")
    if raw.startswith(SHARED_PREFIX):
        root, resolved = SHARED_DIR, (SHARED_DIR / raw.removeprefix(SHARED_PREFIX)).resolve()
    else:
        root, resolved = suite_dir, (case_dir / raw).resolve()
    if not resolved.is_relative_to(root):
        raise HarnessError(f"{case_dir.name}: {name} path {raw} resolves outside {root} ({resolved})")
    if not resolved.is_file():
        raise HarnessError(f"{case_dir.name}: {name} file {resolved} does not exist")
    return resolved


@dataclass(frozen=True)
class FetchItem:
    remote: str
    to: str


@dataclass(frozen=True)
class Source:
    type: str
    path: Path | None = None
    fetch: tuple[FetchItem, ...] = ()
    # The column, in an output table or the `obs` of an `.h5ad`, that names the dataset each row or cell is from.
    split_by: str = "dataset"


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
    max_turns: int | None = None
    # Seconds the agent may run before it is stopped.
    timeout: float | None = None
    # Seconds the agent's session log may go without growing before the agent is stopped.
    idle_timeout: float | None = None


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
    nemo_allowed_paths: tuple[str, ...]
    cases: tuple[Case, ...]
    nemo_helper: Path | None = None
    nemo_host: str = "nemo"
    # Directories an agent may neither read nor write; the suite directory is always one.
    hidden_paths: tuple[Path, ...] = ()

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
    rubric: Path | None = None


@dataclass(frozen=True)
class ToolCall:
    index: int
    time: str | None
    tool: str
    input: dict
    error: bool | None = None
    guard_decision: str | None = None
    guard_reason: str = ""
    refused: bool = False
    # The subagent that made the call; empty for the main session.
    agent: str = ""
    # For a failed call: command_failed, permission_denied, tool_rejected or other; empty otherwise.
    error_kind: str = ""


@dataclass(frozen=True)
class Evidence:
    """What a run left behind, in one shape whether it came from a log or from files alone."""

    source_type: str
    path: Path | None
    prompts: tuple[str, ...] = ()
    tool_calls: tuple[ToolCall, ...] = ()
    scripts: dict[str, dict] = field(default_factory=dict)
    dependencies: tuple[str, ...] = ()
    # Keyed by path below the run directory. In a subcase a table with a `dataset` column points at a copy cut
    # down to that dataset; an `.h5ad` is too large to copy, so a grader subsets it by `subcase` itself.
    outputs: dict[str, Path] = field(default_factory=dict)
    # Column names of each output table, and of `obs` for an `.h5ad`: the factors that file could be split by.
    columns: dict[str, list[str]] = field(default_factory=dict)
    tokens: dict[str, dict[str, int]] = field(default_factory=dict)
    # Model responses, counted once each however many log entries repeat them, main session and subagents together.
    turns: int = 0
    # The responses that came straight after a failed tool call, spent dealing with it, and their tokens.
    error_turns: int = 0
    error_turn_tokens: int = 0
    cost_usd: float | None = None
    # First to last log entry of each session, so it includes time the agent spent waiting.
    wall_time_s: float | None = None
    subcase: str = ""
    # The column the run was split on, set with `subcase`: the `obs` column a grader filters an `.h5ad` by.
    split_by: str = ""
    reference: Path | None = None


@dataclass
class ScoreItem:
    item: str
    value: float | None
    weight: float = 1.0
    verdict: str = ""
    evidence: str = ""
    rationale: str = ""
    scorable: bool = True
    subcase: str = ""
