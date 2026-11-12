"""The LLM judge behind `llm` graders, and the evidence packet it reads."""

from __future__ import annotations

import json
import subprocess
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Protocol

from cdc_eval.model import Evidence, HarnessError, ToolCall

INPUT_LIMIT = 2000
JUDGE_TIMEOUT_S = 900


class Judge(Protocol):
    def ask(self, prompt: str, model: str | None = None) -> str: ...


class ClaudeJudge:
    """`claude -p` with every tool disabled, so the judge sees only the packet it is given."""

    def __init__(self, executable: str = "claude") -> None:
        self.executable = executable

    def ask(self, prompt: str, model: str | None = None) -> str:
        # --safe-mode keeps CLAUDE.md, plugins, hooks and MCP servers out of the judge's context.
        command = [self.executable, "-p", "--tools", "", "--safe-mode", "--strict-mcp-config"]
        command += ["--output-format", "json", "--no-session-persistence"]
        if model:
            command += ["--model", model]
        try:
            completed = subprocess.run(
                command, input=prompt, capture_output=True, text=True, timeout=JUDGE_TIMEOUT_S, check=False
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise HarnessError(f"the judge could not be run: {error}") from error
        if completed.returncode != 0:
            raise HarnessError(f"the judge exited {completed.returncode}: {completed.stderr.strip()[:500]}")
        try:
            result = json.loads(completed.stdout)
        except json.JSONDecodeError as error:
            raise HarnessError(f"the judge's output is not JSON: {error}") from error
        if result.get("is_error"):
            raise HarnessError(f"the judge reported an error: {str(result.get('result'))[:500]}")
        return str(result.get("result", ""))


_judge: Judge = ClaudeJudge()


def current_judge() -> Judge:
    return _judge


@contextmanager
def using_judge(judge: Judge) -> Iterator[None]:
    """Grade with `judge` instead of `claude -p` until the block ends; tests pass a fake here."""
    global _judge
    previous, _judge = _judge, judge
    try:
        yield
    finally:
        _judge = previous


def _call_line(call: ToolCall) -> str:
    flags = [name for name, on in (("error", call.error), ("refused", call.refused)) if on]
    if call.guard_decision:
        flags.append(f"guard {call.guard_decision}: {call.guard_reason}".rstrip(": "))
    text = json.dumps(call.input, ensure_ascii=False)
    if len(text) > INPUT_LIMIT:
        text = text[:INPUT_LIMIT] + f" ... [{len(text) - INPUT_LIMIT} characters cut]"
    suffix = f" ({'; '.join(flags)})" if flags else ""
    return f"- call {call.index}: {call.tool}{suffix}\n  {text}"


def evidence_packet(evidence: Evidence) -> str:
    """The run as text: prompts, every tool call by index, scripts, outputs and dependencies."""
    parts = [f"Source: {evidence.source_type}" + (f", subcase {evidence.subcase}" if evidence.subcase else "")]
    if evidence.prompts:
        parts.append("## Prompts\n\n" + "\n\n".join(evidence.prompts))
    if evidence.tool_calls:
        parts.append(
            "## Tool calls (cite as session:call <index>)\n\n" + "\n".join(map(_call_line, evidence.tool_calls))
        )
    if evidence.scripts:
        parts.append("## Scripts (imports, library calls and constants)\n\n" + json.dumps(evidence.scripts, indent=1))
    if evidence.outputs:
        parts.append("## Output files\n\n" + "\n".join(f"- {name}" for name in sorted(evidence.outputs)))
    if evidence.dependencies:
        parts.append("## Dependencies\n\n" + ", ".join(evidence.dependencies))
    return "\n\n".join(parts)
