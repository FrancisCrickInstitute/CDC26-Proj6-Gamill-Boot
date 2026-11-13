"""The LLM judge behind `llm` graders, and the evidence packet it reads."""

from __future__ import annotations

import json
import subprocess
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Protocol

from cdc_eval.model import Evidence, HarnessError, ToolCall

INPUT_LIMIT = 2000
# Inputs are cut to this when the packet would otherwise pass PACKET_LIMIT.
SHORT_INPUT_LIMIT = 200
OUTPUT_LIMIT = 4000
# About 100k tokens, leaving the judge room for the rubric and its answer.
PACKET_LIMIT = 400_000
TEXT_OUTPUTS = {".csv", ".tsv", ".txt", ".md", ".json"}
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
    """Grade with `judge` instead of `claude -p` until the block ends."""
    global _judge
    previous, _judge = _judge, judge
    try:
        yield
    finally:
        _judge = previous


def _clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit] + f" ... [{len(text) - limit} characters cut]"


def _call_line(call: ToolCall, limit: int) -> str:
    flags = [f"subagent {call.agent}"] if call.agent else []
    flags += [name for name, on in (("error", call.error), ("refused", call.refused)) if on]
    if call.guard_decision:
        flags.append(f"guard {call.guard_decision}: {call.guard_reason}".rstrip(": "))
    text = _clip(json.dumps(call.input, ensure_ascii=False), limit)
    suffix = f" ({'; '.join(flags)})" if flags else ""
    return f"- call {call.index}: {call.tool}{suffix}\n  {text}"


def _output_lines(evidence: Evidence) -> list[str]:
    lines = []
    for name, path in sorted(evidence.outputs.items()):
        lines.append(f"### {name}")
        if path.suffix in TEXT_OUTPUTS:
            numbered = (f"{n}: {line}" for n, line in enumerate(path.read_text(errors="replace").splitlines(), 1))
            lines.append(_clip("\n".join(numbered), OUTPUT_LIMIT))
    return lines


def _packet(evidence: Evidence, input_limit: int) -> str:
    parts = [f"Source: {evidence.source_type}" + (f", subcase {evidence.subcase}" if evidence.subcase else "")]
    if evidence.prompts:
        parts.append("## Prompts\n\n" + "\n\n".join(evidence.prompts))
    if evidence.tool_calls:
        calls = "\n".join(_call_line(call, input_limit) for call in evidence.tool_calls)
        parts.append("## Tool calls (cite as session:call <index>)\n\n" + calls)
    if evidence.scripts:
        parts.append("## Scripts (imports, library calls and constants)\n\n" + json.dumps(evidence.scripts, indent=1))
    if evidence.outputs:
        parts.append("## Output files (cite as <file>:<line>)\n\n" + "\n\n".join(_output_lines(evidence)))
    if evidence.dependencies:
        parts.append("## Dependencies\n\n" + ", ".join(evidence.dependencies))
    return "\n\n".join(parts)


def evidence_packet(evidence: Evidence) -> str:
    """The run as text: prompts, every tool call by index, scripts, outputs and dependencies.

    Tool inputs are cut shorter on a long run; a run too long even then is an error, not a silent cut.
    """
    for limit in (INPUT_LIMIT, SHORT_INPUT_LIMIT):
        packet = _packet(evidence, limit)
        if len(packet) <= PACKET_LIMIT:
            return packet
    raise ValueError(f"the evidence packet is {len(packet)} characters, over the judge's limit of {PACKET_LIMIT}")
