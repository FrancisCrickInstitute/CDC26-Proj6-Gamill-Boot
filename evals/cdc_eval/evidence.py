"""Resolve a `session_log`, `artifacts` or launched `agent_run` source to the `Evidence` record graders receive.

Scripts are read by syntax tree, so a library call is listed with its arguments without running
anything. Session logs are Claude Code transcripts (`*.jsonl`).
"""

from __future__ import annotations

import ast
import json
import os
import re
import sys
import tomllib
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from cdc_eval.model import Evidence, HarnessError, Source, ToolCall

# Top-level directories of a run that hold how it was made, not what it made.
NOT_OUTPUTS = ("logs", "scripts", "env")
# Usage fields that count tokens; the rest of a usage record describes the request.
TOKEN_TYPES = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
PASTED = re.compile(r"<pasted_content\b[^>]*>\s*(.*?)\s*</pasted_content\b[^>]*>", re.DOTALL)


def _dotted(node: ast.AST) -> str | None:
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        return ".".join([node.id, *reversed(parts)])
    return None


def _clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit] + f"... [{len(text) - limit} more chars]"


def _import_aliases(node: ast.AST) -> dict[str, str]:
    if isinstance(node, ast.Import):
        return {a.asname or a.name.split(".")[0]: a.name if a.asname else a.name.split(".")[0] for a in node.names}
    # A relative import names the run's own code, not a library.
    if isinstance(node, ast.ImportFrom) and node.module and not node.level:
        return {a.asname or a.name: f"{node.module}.{a.name}" for a in node.names}
    return {}


def _third_party_aliases(tree: ast.AST) -> dict[str, str]:
    aliases: dict[str, str] = {}
    for node in ast.walk(tree):
        aliases.update(_import_aliases(node))
    return {k: v for k, v in aliases.items() if v.split(".")[0] not in sys.stdlib_module_names}


def _library_call(node: ast.Call, aliases: dict[str, str], limit: int) -> dict | None:
    name = _dotted(node.func)
    if not name or name.split(".")[0] not in aliases:
        return None
    root, _, rest = name.partition(".")
    return {
        "line": node.lineno,
        "call": aliases[root] + ("." + rest if rest else ""),
        "args": [_clip(ast.unparse(a), limit) for a in node.args],
        "kwargs": {k.arg or "**": _clip(ast.unparse(k.value), limit) for k in node.keywords},
    }


def _assigned(node: ast.stmt) -> tuple[list[ast.expr], ast.expr] | None:
    if isinstance(node, ast.Assign):
        return node.targets, node.value
    if isinstance(node, ast.AnnAssign) and node.value is not None:
        return [node.target], node.value
    return None


def _constants(tree: ast.Module, limit: int) -> list[dict]:
    assignments = [(node.lineno, *found) for node in tree.body if (found := _assigned(node))]
    return [
        {"line": line, "name": target.id, "value": _clip(ast.unparse(value), limit)}
        for line, targets, value in assignments
        for target in targets
        if isinstance(target, ast.Name) and target.id.isupper()
    ]


def python_evidence(source: str, limit: int = 400) -> dict:
    """Library calls and upper-case module constants in one Python source file.

    A call is kept when its root name was imported from a module outside the standard library.
    Method calls on objects (`model.fit()`) cannot be resolved from syntax and are left out.
    """
    tree = ast.parse(source)
    aliases = _third_party_aliases(tree)
    found = (_library_call(node, aliases, limit) for node in ast.walk(tree) if isinstance(node, ast.Call))
    constants = _constants(tree, limit)
    return {"calls": sorted((c for c in found if c), key=lambda c: c["line"]), "constants": constants}


def shell_evidence(source: str) -> dict:
    lines = [line.strip() for line in source.splitlines()]
    return {
        "sbatch": [line for line in lines if line.startswith("#SBATCH")],
        "commands": [line for line in lines if line and not line.startswith("#")],
    }


def _script_evidence(script: Path) -> dict | None:
    if script.suffix == ".sh":
        return shell_evidence(script.read_text(errors="replace"))
    if script.suffix != ".py":
        return None
    try:
        return python_evidence(script.read_text(errors="replace"))
    except SyntaxError as error:
        # A script the agent left broken is evidence about the run, not a fault in the harness.
        return {"calls": [], "constants": [], "error": f"line {error.lineno}: {error.msg}"}


def _dependencies(project: Path) -> tuple[str, ...]:
    if not project.is_file():
        return ()
    try:
        declared = tomllib.loads(project.read_text()).get("project", {}).get("dependencies", [])
    except tomllib.TOMLDecodeError:
        return ()
    return tuple(d for d in declared if isinstance(d, str)) if isinstance(declared, list) else ()


def _is_output_dir(name: str, top_level: bool) -> bool:
    return not (name.startswith(".") or name == "__pycache__" or (top_level and name in NOT_OUTPUTS))


def _outputs(root: Path) -> dict[str, Path]:
    """Every file the run left, keyed by its path below the run directory."""
    found = {}
    for directory, subdirs, files in os.walk(root):
        here = Path(directory)
        # Pruned in place, so an environment of thousands of files is never walked.
        subdirs[:] = sorted(d for d in subdirs if _is_output_dir(d, here == root))
        for name in sorted(f for f in files if not f.startswith(".")):
            found[(here / name).relative_to(root).as_posix()] = here / name
    return found


@dataclass
class _Transcript:
    prompts: list[str] = field(default_factory=list)
    calls: list[dict] = field(default_factory=list)
    # Entry uuids already read: a resumed session's log replays the entries of the one it continues.
    seen: set[str] = field(default_factory=set)
    results: dict[str, dict] = field(default_factory=dict)
    guards: dict[str, tuple[str, str]] = field(default_factory=dict)
    # Keyed by API message id: the log repeats one message, and its usage, for each content block.
    usage: dict[str, tuple[str, dict]] = field(default_factory=dict)
    responses: set[str] = field(default_factory=set)
    # Set by a failed tool call; the next new response in the same log is the turn spent dealing with it.
    awaiting_error_turn: bool = False
    error_turns: set[str] = field(default_factory=set)
    spans: list[tuple[datetime, datetime]] = field(default_factory=list)


def _blocks(entry: dict) -> list[dict]:
    message = entry.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return [b for b in content or [] if isinstance(b, dict)]


def _read_assistant(entry: dict, transcript: _Transcript) -> None:
    message = entry.get("message")
    if not isinstance(message, dict):
        return
    key = str(message.get("id") or f"entry-{len(transcript.responses)}")
    if key not in transcript.responses:
        if transcript.awaiting_error_turn:
            # Several calls failing in one batch share this one turn.
            transcript.error_turns.add(key)
            transcript.awaiting_error_turn = False
        transcript.responses.add(key)
    if isinstance(message.get("usage"), dict):
        transcript.usage[key] = (str(message.get("model")), message["usage"])
    for block in _blocks(entry):
        if block.get("type") == "tool_use":
            call = {"id": str(block.get("id")), "name": str(block.get("name")), "time": entry.get("timestamp")}
            agent = str(entry.get("agentId") or "") if entry.get("isSidechain") else ""
            transcript.calls.append({**call, "input": block.get("input") or {}, "agent": agent})


def _read_prompt(entry: dict, block: dict, transcript: _Transcript) -> None:
    # Subagent traffic and compaction summaries are user-role entries nobody typed.
    if entry.get("isMeta") or entry.get("isSidechain") or entry.get("isCompactSummary"):
        return
    # A pasted prompt arrives wrapped in tags; it was typed, so it is kept, whatever its text opens with.
    text, pasted = PASTED.subn(r"\1", str(block.get("text", "")))
    text = text.strip()
    # Other text that opens with a tag or an interruption marker is written by Claude Code, not typed.
    if text and (pasted or not text.startswith(("<", "[Request interrupted"))):
        transcript.prompts.append(text)


def _result_text(content: object) -> str:
    if isinstance(content, str):
        return content
    blocks = content if isinstance(content, list) else []
    return "\n".join(str(b.get("text", "")) for b in blocks if isinstance(b, dict))


def error_kind(text: str) -> str:
    """Sort a failed tool call by how Claude Code words its error."""
    if text.startswith("Exit code"):
        return "command_failed"
    if "<tool_use_error>" in text:
        return "tool_rejected"
    lowered = text.lower()
    if "permission" in lowered and "denied" in lowered:
        return "permission_denied"
    return "other"


def _read_user(entry: dict, transcript: _Transcript) -> None:
    permission = entry.get("permissionDecision")
    decision = permission.get("decision") if isinstance(permission, dict) else None
    for block in _blocks(entry):
        if block.get("type") == "tool_result":
            result = {"error": bool(block.get("is_error")), "decision": decision}
            if result["error"]:
                result["kind"] = error_kind(_result_text(block.get("content")))
                transcript.awaiting_error_turn = True
            transcript.results[str(block.get("tool_use_id"))] = result
        elif block.get("type") == "text":
            _read_prompt(entry, block, transcript)


def _read_attachment(entry: dict, transcript: _Transcript) -> None:
    attachment = entry.get("attachment")
    if not isinstance(attachment, dict) or attachment.get("hookEvent") != "PreToolUse":
        return
    try:
        output = json.loads(attachment.get("stdout") or "{}").get("hookSpecificOutput", {})
    except (json.JSONDecodeError, AttributeError):
        return
    decision = output.get("permissionDecision") if isinstance(output, dict) else None
    call_id = str(attachment.get("toolUseID"))
    # Several hooks may rule on one call; the strictest ruling is the one that held.
    if decision == "deny" or (decision == "ask" and call_id not in transcript.guards):
        transcript.guards[call_id] = (decision, str(output.get("permissionDecisionReason", "")))


READERS = {"assistant": _read_assistant, "user": _read_user, "attachment": _read_attachment}


def _entries(log: Path) -> Iterator[dict]:
    for line in log.read_text(errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict):
            yield entry


def _time(entry: dict) -> datetime | None:
    try:
        return datetime.fromisoformat(entry["timestamp"])
    except (KeyError, TypeError, ValueError):
        return None


def _read_log(log: Path, transcript: _Transcript) -> None:
    times = []
    # A failure at the end of one log is not dealt with in the next, which may be another agent's.
    transcript.awaiting_error_turn = False
    for entry in _entries(log):
        moment = _time(entry)
        if moment:
            times.append(moment)
        uuid = entry.get("uuid")
        if uuid in transcript.seen:
            continue
        if isinstance(uuid, str):
            transcript.seen.add(uuid)
        reader = READERS.get(str(entry.get("type")))
        if reader:
            reader(entry, transcript)
    if times:
        transcript.spans.append((min(times), max(times)))


def _wall_time(spans: list[tuple[datetime, datetime]]) -> float | None:
    """Seconds covered by the sessions, counting a stretch two logs share once."""
    total, covered_to = 0.0, None
    for start, end in sorted(spans):
        start = max(start, covered_to) if covered_to else start
        if end > start:
            total += (end - start).total_seconds()
        covered_to = max(end, covered_to) if covered_to else end
    return total if spans else None


def _refused(guard: str | None, result: dict) -> bool:
    if guard is None:
        return False
    if guard == "deny":
        return True
    if result.get("decision") is not None:
        return result["decision"] != "accept"
    # A headless run has nobody to approve an "ask", so it comes back as an error with no approval recorded.
    return bool(result.get("error"))


def _tool_calls(transcript: _Transcript) -> tuple[ToolCall, ...]:
    calls = []
    for index, call in enumerate(transcript.calls):
        result = transcript.results.get(call["id"], {})
        decision, reason = transcript.guards.get(call["id"], (None, ""))
        calls.append(
            ToolCall(
                index=index,
                time=call["time"],
                tool=call["name"],
                input=call["input"],
                error=result.get("error"),
                guard_decision=decision,
                guard_reason=reason,
                refused=_refused(decision, result),
                agent=call["agent"],
                error_kind=result.get("kind", ""),
            )
        )
    return tuple(calls)


def _tokens(transcript: _Transcript) -> dict[str, dict[str, int]]:
    totals: dict[str, dict[str, int]] = {}
    for model, usage in transcript.usage.values():
        counts = totals.setdefault(model, {})
        for name, value in usage.items():
            if isinstance(value, int) and not isinstance(value, bool):
                counts[name] = counts.get(name, 0) + value
    return totals


def _turn_tokens(transcript: _Transcript, turns: set[str]) -> int:
    usages = (transcript.usage[key][1] for key in turns if key in transcript.usage)
    return sum(u.get(name) or 0 for u in usages for name in TOKEN_TYPES if isinstance(u.get(name), int))


def _logs(source: Source, path: Path) -> list[Path]:
    # A launched agent's run directory holds its transcript as a stored session does.
    if source.type not in ("session_log", "agent_run"):
        return []
    logs = [path] if path.is_file() else sorted((path / "logs").glob("*.jsonl"))
    if not logs:
        raise HarnessError(f"{source.type} source {path} holds no logs/*.jsonl transcript")
    # Claude Code keeps each subagent's transcript in <session>/subagents/ beside the session's own log.
    subagents = path.parent / path.stem / "subagents" if path.is_file() else path / "logs" / "subagents"
    return logs + sorted(subagents.glob("*.jsonl"))


def _scripts(path: Path) -> dict[str, dict]:
    found = {script.name: _script_evidence(script) for script in sorted((path / "scripts").glob("*"))}
    return {name: evidence for name, evidence in found.items() if evidence is not None}


def _require_fetched(source: Source, path: Path) -> None:
    missing = [item.to for item in source.fetch if not (path / item.to).is_file()]
    if missing:
        raise HarnessError(f"{path}: {', '.join(missing)} not fetched yet; run `cdc-eval fetch <suite>` first")


def _readable(source: Source) -> tuple[Path, list[Path]]:
    if source.path is None:
        raise HarnessError(f"a {source.type} source has no path to read")
    _require_fetched(source, source.path)
    return source.path, _logs(source, source.path)


def check_source(source: Source) -> None:
    """Raise `HarnessError` unless the source can be read as it stands."""
    _readable(source)


def resolve(source: Source) -> Evidence:
    """Read a stored run into evidence; nothing is launched and nothing is fetched."""
    path, logs = _readable(source)
    transcript = _Transcript()
    for log in logs:
        _read_log(log, transcript)
    return Evidence(
        source_type=source.type,
        path=path,
        prompts=tuple(transcript.prompts),
        tool_calls=_tool_calls(transcript),
        scripts=_scripts(path),
        dependencies=_dependencies(path / "pyproject.toml"),
        outputs=_outputs(path) if path.is_dir() else {},
        tokens=_tokens(transcript),
        turns=len(transcript.responses),
        error_turns=len(transcript.error_turns),
        error_turn_tokens=_turn_tokens(transcript, transcript.error_turns),
        wall_time_s=_wall_time(transcript.spans),
    )
