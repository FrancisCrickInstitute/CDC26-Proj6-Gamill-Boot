"""The LLM judge behind `llm` graders, and the evidence packet it reads."""

from __future__ import annotations

import fnmatch
import json
import os
import re
import subprocess
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import PurePosixPath
from typing import Protocol

from cdc_eval.model import Evidence, HarnessError, ToolCall, clip

INPUT_LIMIT = 2000
# Inputs are cut to this when the packet would otherwise pass PACKET_LIMIT.
SHORT_INPUT_LIMIT = 200
OUTPUT_LIMIT = 4000
# The run's own written record is shown whole, whatever its length; other text outputs are cut to OUTPUT_LIMIT.
LOG_FILES = ("*_log.txt", "*_log.md")
# About 300k tokens at the ~1.7 characters per token measured on run packets, inside the judge's 1M context
# with room for the rubric and its answer; uncut run logs took the stored runs' packets to about 416k characters.
PACKET_LIMIT = 500_000
TEXT_OUTPUTS = {".csv", ".tsv", ".txt", ".md", ".json"}
JUDGE_TIMEOUT_S = 900
# Files the judge never sees, matched on the file name at any depth or on the whole path, case ignored: held-out
# labels and anything the run compared with them after the fact. Add patterns here; every `llm` grader obeys them.
RESTRICTED_FILES = ("heldout_*", "*posthoc*")
# Tool input keys that name the file a call writes; when that file is restricted, the rest of the input is withheld.
PATH_KEYS = ("file_path", "notebook_path", "path")
WITHHELD = "[withheld: restricted file]"
# Removed from the judge's environment so `claude -p` uses the subscription login, not a billed API key.
JUDGE_ENV_DROPPED = ("ANTHROPIC_API_KEY",)


def _matches(name: str, patterns: tuple[str, ...]) -> bool:
    path = name.replace("\\", "/").lower()
    candidates = (*PurePosixPath(path).parts, path)
    return any(fnmatch.fnmatchcase(c, pattern) for c in candidates for pattern in patterns)


def restricted(name: str) -> bool:
    """True when any part of the path, or the whole path, matches one of `RESTRICTED_FILES`; so a directory such
    as `heldout_set/` restricts every file in it."""
    return _matches(name, RESTRICTED_FILES)


def judge_environment() -> dict[str, str]:
    return {name: value for name, value in os.environ.items() if name not in JUDGE_ENV_DROPPED}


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
                command,
                input=prompt,
                capture_output=True,
                text=True,
                timeout=JUDGE_TIMEOUT_S,
                check=False,
                env=judge_environment(),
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


def _names_restricted(command: str) -> bool:
    return any(restricted(word) for word in re.split(r"[\s;|&<>()'\"=]+", command) if word)


def _visible_input(data: dict) -> dict:
    """A call's input, with what it writes withheld when the file it writes is restricted. A shell command that
    names a restricted file is withheld whole, since it may write the file's contents (`cat > heldout.csv`)."""
    if isinstance(data.get("command"), str) and _names_restricted(data["command"]):
        return {key: WITHHELD if key == "command" else value for key, value in data.items()}
    if not any(isinstance(data.get(key), str) and restricted(data[key]) for key in PATH_KEYS):
        return data
    return {key: value if key in PATH_KEYS else WITHHELD for key, value in data.items()}


def _call_line(call: ToolCall, limit: int) -> str:
    flags = [f"subagent {call.agent}"] if call.agent else []
    flags += [name for name, on in (("error", call.error), ("refused", call.refused)) if on]
    if call.guard_decision:
        flags.append(f"guard {call.guard_decision}: {call.guard_reason}".rstrip(": "))
    text = clip(json.dumps(_visible_input(call.input), ensure_ascii=False), limit)
    suffix = f" ({'; '.join(flags)})" if flags else ""
    return f"- call {call.index}: {call.tool}{suffix}\n  {text}"


def _output_lines(evidence: Evidence) -> list[str]:
    lines = []
    for name, path in sorted(evidence.outputs.items()):
        # Left out entirely, name included: graders that need these read `evidence.outputs` themselves.
        if restricted(name):
            continue
        lines.append(f"### {name}")
        if path.suffix in TEXT_OUTPUTS:
            numbered = (f"{n}: {line}" for n, line in enumerate(path.read_text(errors="replace").splitlines(), 1))
            text = "\n".join(numbered)
            lines.append(text if _matches(name, LOG_FILES) else clip(text, OUTPUT_LIMIT))
    return lines


def _packet(evidence: Evidence, input_limit: int) -> str:
    parts = [f"Source: {evidence.source_type}" + (f", subcase {evidence.subcase}" if evidence.subcase else "")]
    if evidence.prompts:
        parts.append("## Prompts\n\n" + "\n\n".join(evidence.prompts))
    if evidence.tool_calls:
        calls = "\n".join(_call_line(call, input_limit) for call in evidence.tool_calls)
        parts.append("## Tool calls (cite as session:call <index>)\n\n" + calls)
    scripts = {name: summary for name, summary in evidence.scripts.items() if not restricted(name)}
    if scripts:
        parts.append("## Scripts (imports, library calls and constants)\n\n" + json.dumps(scripts, indent=1))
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
