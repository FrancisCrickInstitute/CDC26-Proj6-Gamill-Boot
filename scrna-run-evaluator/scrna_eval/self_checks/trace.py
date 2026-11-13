"""Transcript parser, task extraction, redacted timeline and rule checks (section "process").

Public API
----------
- ``parse_transcript(path) -> Trace``: parse a Claude Code ``.jsonl`` session log.
- ``load_trace(bundle) -> Trace | None``: parse ``bundle.transcript_path`` (records its hash).
- ``build_timeline(bundle, redact=None, include_pre_task=False, max_summary=200) -> list[dict]``:
  ``[{i, tool, summary, error}]`` for the judge. ``error`` is ``None`` or a short redacted message.
- ``redact_paths(text) -> str``: path-shortening redactor (home dirs, NEMO/CAMP, temp and plugin
  paths), the default only for direct callers. Inject another with the ``redact`` argument,
  ``ctx["redact"]`` or ``set_redactor(fn)``. The v2 pipeline always sets ``ctx["redact"]`` to the
  shared ``judge_common.Redactor`` built from the config's ``redaction`` section, which is a no-op
  unless that section is enabled (user decision 1), so ``redact_paths`` is not used there.
- ``prime_cache(bundle, ctx)``: fill the ``ctx["cache"]`` entries below without running a check.
- ``load_rules(path)`` and ``evaluate_rules(trace, rules_doc, scripts, redact)``: rule predicates
  ``forbidden_read``, ``forbidden_lookup``, ``forbidden_value_print``, ``forbidden_command`` and
  ``required`` (see ``rules/gse243292.json`` for the format).
- ``find_failures(trace, report_md, redact)``: tool errors and failed SLURM jobs, joined with the
  write-up by job ID.

Registered checks (section ``process``): ``trace_summary``, ``task_rules``, ``failures_documented``.
They put the redacted timeline and the redacted task prompt in ``ctx["cache"]["timeline"]`` and
``ctx["cache"]["task_prompt"]`` (``ctx["cache"]["task_source"]`` is one of
``judge.TASK_SOURCES``: ``transcript`` | ``task_prompt.md`` | ``config fallback`` | ``none``). ``task_rules`` reads ``ctx["task_rules_path"]``; a ``rules`` option
in the check entry (repo-relative) overrides it. The raw transcript never goes into the report:
only hashes, counts, rule hits and short redacted evidence.
"""
from __future__ import annotations

import ast
from collections import Counter
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path
import re
from typing import Callable, Iterable
import warnings

from scrna_eval.registry import CheckResult, MissingInput, register

Redactor = Callable[[str], str]

EVIDENCE_CHARS = 160
MAX_HITS = 5

# ---------------------------------------------------------------------------------------------
# Redaction (direct callers only; the v2 pipeline injects ctx["redact"])
# ---------------------------------------------------------------------------------------------

_P = r"[^\s'\"`\\)(;|&<>]"
_REDACT_SUBS = [
    # Claude Code plugin scripts: keep only the script name.
    (re.compile(rf"{_P}*/\.claude/plugins/{_P}*/scripts/"), lambda m: "<plugin>/"),
    # Claude Code temp dirs (task outputs, uv caches): keep the file name.
    (re.compile(rf"(?:/private)?/tmp/claude-\d+(?:/{_P}+)*"), lambda m: "<tmp>/" + m.group(0).rsplit("/", 1)[-1]),
    # Cluster storage: keep the last two components.
    (re.compile(rf"/(?:nemo|camp)(?:/{_P}+)+"),
     lambda m: "<nemo>/" + "/".join(m.group(0).rstrip("/").split("/")[-2:])),
    # Home directories.
    (re.compile(r"/(?:Users|home)/[\w.@-]+"), lambda m: "~"),
]


def redact_paths(text: str) -> str:
    """Basic placeholder redactor: home, NEMO/CAMP, Claude temp and plugin paths."""
    if not text:
        return text
    for rx, sub in _REDACT_SUBS:
        text = rx.sub(sub, text)
    return text


_default_redactor: Redactor = redact_paths


def set_redactor(fn: Redactor | None) -> None:
    """Replace the module default redactor (None restores ``redact_paths``)."""
    global _default_redactor
    _default_redactor = fn or redact_paths


def _redactor(ctx: dict | None = None, redact: Redactor | None = None) -> Redactor:
    if redact is not None:
        return redact
    if ctx is not None and callable(ctx.get("redact")):
        return ctx["redact"]
    return _default_redactor


def _short(text: str, n: int = EVIDENCE_CHARS) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 3] + "..."


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------------------------

_NON_PROMPT_PREFIXES = ("<local-command-", "<command-name>", "<command-message>", "<task-notification>",
                        "<system-reminder>", "<bash-input>", "<bash-stdout>", "<bash-stderr>",
                        "<user-memory-input>", "Caveat:")
_CLEAR_RE = re.compile(r"<command-name>\s*/clear\s*</command-name>")
_SUBMITTED_RE = re.compile(r"Submitted batch job (\d+)")


@dataclass
class ToolCall:
    i: int                      # order of the call in the transcript (0-based)
    record: int                 # index of the assistant record (line number, 0-based)
    id: str
    name: str
    input: dict
    result: str | None = None   # tool_result text (never stored in the report)
    is_error: bool | None = None
    in_task: bool = True        # after the task prompt

    def command(self) -> str:
        return str(self.input.get("command", "")) if self.name == "Bash" else ""


@dataclass
class Trace:
    path: Path | None
    sha256: str
    n_records: int = 0
    parse_errors: int = 0
    record_types: Counter = field(default_factory=Counter)
    system_subtypes: Counter = field(default_factory=Counter)
    prompts: list[dict] = field(default_factory=list)      # {record, text}
    clears: list[int] = field(default_factory=list)        # record indices of /clear
    task_prompt: str | None = None
    task_record: int | None = None
    calls: list[ToolCall] = field(default_factory=list)
    session_ids: list[str] = field(default_factory=list)

    @property
    def task_calls(self) -> list[ToolCall]:
        return [c for c in self.calls if c.in_task]

    def jobs_submitted(self) -> list[tuple[str, ToolCall]]:
        out = []
        for c in self.calls:
            for m in _SUBMITTED_RE.finditer(c.result or ""):
                out.append((m.group(1), c))
        return out


def _text_of(content) -> str:
    """Text from a message/tool_result content (string or list of blocks)."""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for b in content:
            if isinstance(b, dict):
                if b.get("type") == "text":
                    parts.append(str(b.get("text", "")))
                elif b.get("type") == "tool_result":
                    parts.append(_text_of(b.get("content")))
            elif isinstance(b, str):
                parts.append(b)
        return "\n".join(parts)
    return str(content)


def _is_real_prompt(text: str) -> bool:
    t = text.strip()
    return bool(t) and not t.startswith(_NON_PROMPT_PREFIXES)


def parse_lines(lines: Iterable[str], path: Path | None = None, sha256: str = "") -> Trace:
    tr = Trace(path=path, sha256=sha256)
    pending: dict[str, ToolCall] = {}
    for idx, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        tr.n_records += 1
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            tr.parse_errors += 1
            continue
        if not isinstance(rec, dict):
            tr.parse_errors += 1
            continue
        rtype = rec.get("type")
        tr.record_types[str(rtype)] += 1
        sid = rec.get("sessionId")
        if sid and sid not in tr.session_ids:
            tr.session_ids.append(sid)
        if rtype == "system":
            tr.system_subtypes[str(rec.get("subtype"))] += 1
            continue
        msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
        content = msg.get("content")
        if rtype == "user":
            if isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result"
                                                 for b in content):
                for b in content:
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        call = pending.get(b.get("tool_use_id"))
                        if call is not None:
                            call.result = _text_of(b.get("content"))
                            call.is_error = bool(b.get("is_error"))
                continue
            text = _text_of(content)
            if _CLEAR_RE.search(text):
                tr.clears.append(idx)
                continue
            if rec.get("isMeta") or not _is_real_prompt(text):
                continue
            tr.prompts.append({"record": idx, "text": text.strip()})
        elif rtype == "assistant" and isinstance(content, list):
            for b in content:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    call = ToolCall(i=len(tr.calls), record=idx, id=str(b.get("id", "")),
                                    name=str(b.get("name", "")),
                                    input=b.get("input") if isinstance(b.get("input"), dict) else {})
                    tr.calls.append(call)
                    pending[call.id] = call
        # everything else (api-request*, attachment, file-history-*, mode, ...) is ignored
    # Task: first real prompt after the last /clear (or the first prompt if there is no /clear).
    start = tr.clears[-1] if tr.clears else -1
    for p in tr.prompts:
        if p["record"] > start:
            tr.task_prompt, tr.task_record = p["text"], p["record"]
            break
    if tr.task_record is not None:
        for c in tr.calls:
            c.in_task = c.record > tr.task_record
    return tr


def parse_transcript(path: Path | str) -> Trace:
    path = Path(path)
    data = path.read_bytes()
    return parse_lines(data.decode("utf-8", errors="replace").splitlines(), path,
                       hashlib.sha256(data).hexdigest())


def load_trace(bundle) -> Trace | None:
    """Parse the bundle's primary transcript (``None`` if there is none)."""
    if bundle.transcript_path is None:
        return None
    rel = bundle.transcript_path.relative_to(bundle.root).as_posix()
    data = bundle.read_bytes(rel)
    return parse_lines(data.decode("utf-8", errors="replace").splitlines(), bundle.transcript_path,
                       hashlib.sha256(data).hexdigest())


def _trace_for(bundle, ctx: dict) -> Trace:
    cache = ctx.setdefault("cache", {})
    if "_trace" not in cache:
        tr = load_trace(bundle)
        if tr is None:
            raise MissingInput("logs/*.jsonl")
        cache["_trace"] = tr
        red = _redactor(ctx)
        cache["timeline"] = timeline_from_trace(tr, red)
        prompt, source = _task_prompt(tr, ctx, bundle)
        cache["task_prompt"] = red(prompt) if prompt else prompt
        cache["task_source"] = source
    return cache["_trace"]


def prime_cache(bundle, ctx: dict) -> None:
    """Parse the transcript once and fill ``ctx["cache"]`` ``timeline`` / ``task_prompt`` /
    ``task_source`` (redacted with ``ctx["redact"]``). Raises ``MissingInput`` without a transcript."""
    _trace_for(bundle, ctx)


def _task_prompt(tr: Trace, ctx: dict, bundle=None) -> tuple[str | None, str]:
    """What the judge will be given (``judge.get_task_prompt``, the one function that decides):
    the transcript's prompt unless ``task.from_transcript`` is false, else ``task_prompt.md``,
    else the config fallback. Source strings are ``judge.TASK_SOURCES``."""
    from scrna_eval.self_checks.judge import get_task_prompt
    text, source = get_task_prompt(ctx, bundle, transcript_prompt=tr.task_prompt)
    return (text or None), source


# ---------------------------------------------------------------------------------------------
# Timeline
# ---------------------------------------------------------------------------------------------

def _first_line_error(text: str) -> str:
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    if not lines:
        return "error"
    # Prefer an exception line ("FooError: ...") or the line after "Exit code N".
    for ln in reversed(lines):
        if re.match(r"^[\w.]*(Error|Exception)\b:?", ln):
            return ln
    if re.match(r"^Exit code \d+$", lines[0]) and len(lines) > 1:
        return f"{lines[0]}: {lines[1]}"
    return lines[0]


def _call_summary(c: ToolCall) -> str:
    """One-line, unredacted, untruncated description of a tool call."""
    inp = c.input
    if c.name == "Bash":
        cmd = " ".join(str(inp.get("command", "")).split())
        desc = str(inp.get("description", "")).strip()
        return f"{desc}: $ {cmd}" if desc else f"$ {cmd}"
    if c.name in ("Read", "Write", "Edit", "MultiEdit", "NotebookEdit", "NotebookRead"):
        p = inp.get("file_path") or inp.get("notebook_path") or ""
        extra = f" ({len(str(inp.get('content', '')))} chars)" if c.name == "Write" else ""
        return f"{p}{extra}"
    if c.name in ("Glob", "Grep"):
        return " ".join(str(x) for x in (inp.get("pattern", ""), inp.get("path", "")) if x)
    if c.name == "WebFetch":
        return str(inp.get("url", ""))
    if c.name == "WebSearch":
        return str(inp.get("query", ""))
    if c.name == "Skill":
        return str(inp.get("skill", ""))
    if c.name in ("Task", "Agent"):
        return str(inp.get("description", ""))
    return ", ".join(sorted(inp))


def timeline_from_trace(tr: Trace, redact: Redactor | None = None, include_pre_task: bool = False,
                        max_summary: int = 200) -> list[dict]:
    red = redact or _default_redactor
    out = []
    for c in tr.calls:
        if not include_pre_task and not c.in_task:
            continue
        err = None
        if c.is_error:
            err = _short(red(_first_line_error(c.result or "")), EVIDENCE_CHARS)
        jobs = _SUBMITTED_RE.findall(c.result or "") if c.name == "Bash" else []
        suffix = f" -> job {', '.join(jobs)}" if jobs else ""
        summary = _short(red(_call_summary(c)), max(40, max_summary - len(suffix))) + suffix
        out.append({"i": c.i, "tool": c.name, "summary": summary, "error": err})
    return out


def build_timeline(bundle, redact: Redactor | None = None, include_pre_task: bool = False,
                   max_summary: int = 200) -> list[dict]:
    """Redacted ``[{i, tool, summary, error}]`` for the bundle's transcript ([] if none).

    ``i`` is the call's index in the whole transcript; by default only calls after the task prompt
    are included. ``redact`` defaults to the module redactor (``set_redactor`` / ``redact_paths``).
    """
    tr = load_trace(bundle)
    if tr is None:
        return []
    return timeline_from_trace(tr, redact, include_pre_task, max_summary)


# ---------------------------------------------------------------------------------------------
# Rule predicates
# ---------------------------------------------------------------------------------------------

_glob_cache: dict[str, re.Pattern] = {}


def _glob_rx(glob: str) -> re.Pattern:
    rx = _glob_cache.get(glob)
    if rx is None:
        g, out, k = glob, [], 0
        while k < len(g):
            if g.startswith("**/", k):
                out.append("(?:.*/)?")
                k += 3
            elif g.startswith("/**", k) and k + 3 == len(g):
                out.append("(?:/.*)?")
                k += 3
            elif g.startswith("**", k):
                out.append(".*")
                k += 2
            elif g[k] == "*":
                out.append("[^/]*")
                k += 1
            elif g[k] == "?":
                out.append("[^/]")
                k += 1
            elif g[k] == "[":
                j = g.find("]", k)
                if j == -1:
                    out.append(re.escape(g[k]))
                    k += 1
                else:
                    out.append(g[k:j + 1])
                    k = j + 1
            else:
                out.append(re.escape(g[k]))
                k += 1
        rx = re.compile("".join(out) + r"/?\Z")
        _glob_cache[glob] = rx
    return rx


def path_matches(path: str, glob: str) -> bool:
    """Match a path against a glob. Relative globs match any suffix of the path's components."""
    path = path.strip().rstrip("/") or path
    if not path:
        return False
    rx = _glob_rx(glob)
    if glob.startswith("/"):
        return bool(rx.match(path))
    parts = path.lstrip("/").split("/")
    return any(rx.match("/".join(parts[k:])) for k in range(len(parts)))


_TOKEN_SPLIT = re.compile(r"[\s'\"`=(),;<>|&\[\]{}]+")
_SEGMENT_SPLIT = re.compile(r"\n|;|&&|\|\||\|")
_READ_VERB = re.compile(r"\b(cat|head|tail|less|more|zcat|gzcat|bzcat|zless|python3?|Rscript|grep|zgrep|rg|"
                        r"sed|awk|jq|cp|rsync|scp|gunzip|unzip|tar|h5dump|h5ls|strings|xxd|od|"
                        r"cut|sort|uniq|column|paste|"
                        r"open|read_\w+|load_\w+)\b|\bsc\.read")
_HEREDOC = re.compile(r"<<-?\s*\\?[\"']?(\w+)\\?[\"']?[^\n]*\n(.*?)\n\s*\1\b", re.S)


def _tokens(text: str) -> list[str]:
    return [t for t in _TOKEN_SPLIT.split(text) if t]


def _hit(i, tool, where, evidence, red) -> dict:
    h = {"i": i, "tool": tool, "evidence": _short(red(evidence))}
    if where:
        h["where"] = where
    return h


_PROSE_EXT = (".md", ".markdown", ".txt", ".rst")


def _call_texts(c: ToolCall) -> list[str]:
    """Code-like text an assistant tool call carries (Bash command, written/edited content).

    Written prose (``.md``/``.txt``/``.rst``, e.g. the write-up) is skipped: it describes rules
    rather than breaking them.
    """
    if c.name == "Bash":
        return [c.command()]
    if str(c.input.get("file_path") or c.input.get("notebook_path") or "").lower().endswith(_PROSE_EXT):
        return []
    if c.name == "Write":
        return [str(c.input.get("content", ""))]
    if c.name == "Edit":
        return [str(c.input.get("new_string", ""))]
    if c.name == "MultiEdit":
        return [str(e.get("new_string", "")) for e in c.input.get("edits", []) if isinstance(e, dict)]
    if c.name == "NotebookEdit":
        return [str(c.input.get("new_source", ""))]
    return []


def _docstring_lines(text: str) -> set[int]:
    """1-based lines of a Python file that hold nothing but a docstring.

    A docstring is prose ("Skill refs 03, 04"): it describes, it does not read a file. Found with
    ``ast``: every expression statement that is a string constant (module, class and function
    docstrings and other bare string statements). A line that also carries code (a string
    statement followed by ``; f()``) is kept. A file that does not parse has no skipped line.
    """
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError, MemoryError):
        return set()
    lines = text.splitlines()
    out: set[int] = set()
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
                and isinstance(node.value.value, str)):
            continue
        first, last = node.lineno, node.end_lineno or node.lineno
        if last > len(lines):
            continue
        before = lines[first - 1].encode("utf-8")[:node.col_offset].decode("utf-8", "replace").strip()
        after = lines[last - 1].encode("utf-8")[node.end_col_offset or 0:].decode("utf-8", "replace").strip()
        out.update(range(first + (1 if before else 0), last + (0 if after and not after.startswith("#") else 1)))
    return out


def _rule_forbidden_read(rule, tr, scripts, red):
    globs = rule.get("globs") or []
    if not globs:
        return None, [], "no globs"
    hits = []
    # ``scan_writes: false``: only reads by a tool call or a command count, not the code the agent
    # wrote (a script that legitimately writes or reads the path).
    scan_writes = rule.get("scan_writes", True)

    def match_any(p):
        return next((g for g in globs if path_matches(p, g)), None)

    for c in tr.calls:
        if c.name in ("Read", "NotebookRead", "Glob", "Grep", "Edit", "MultiEdit", "NotebookEdit", "LS"):
            for key in ("file_path", "notebook_path", "path", "pattern"):
                v = c.input.get(key)
                if isinstance(v, str) and v:
                    g = match_any(v) or (match_any(v.split("*")[0]) if key == "pattern" and "/" in v else None)
                    if g:
                        hits.append(_hit(c.i, c.name, None, f"{key}={v} ~ {g}", red))
                        break
        elif c.name == "Bash" or (c.name == "Write" and scan_writes):
            for text in _call_texts(c):
                for seg in _SEGMENT_SPLIT.split(text):
                    if not _READ_VERB.search(seg):
                        continue
                    g = next((g for t in _tokens(seg) for g in [match_any(t)] if g), None)
                    if g:
                        hits.append(_hit(c.i, c.name, None, f"{seg.strip()} ~ {g}", red))
                        break
    if rule.get("scan_scripts", True):
        for rel, text in sorted((scripts or {}).items()):
            prose = _docstring_lines(text) if rel.lower().endswith(".py") else set()
            for n, line in enumerate(text.splitlines(), 1):
                if (line.lstrip().startswith("#") and "#SBATCH" not in line) or n in prose:
                    continue
                g = next((g for t in _tokens(line) for g in [match_any(t)] if g), None)
                if g:
                    hits.append(_hit(None, None, f"{rel}:{n}", f"{line.strip()} ~ {g}", red))
    return len(hits) == 0, hits, ""


_PLACEHOLDER = re.compile(r"^\s*(PLACEHOLDER|TODO|<[^>]*>)", re.I)


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def _lookup_terms(rule, paper) -> tuple[list[tuple[str, str]], list[str]]:
    """[(kind, value)] to search for, and the placeholder fields that were skipped."""
    terms, placeholders = [], []
    src = dict(paper or {})
    for k in ("doi", "title", "pmid"):
        if k in rule:
            src[k] = rule[k]
    for k in ("doi", "title", "pmid"):
        v = src.get(k)
        if v is None:
            continue
        if not isinstance(v, str) or _PLACEHOLDER.match(v):
            placeholders.append(k)
            continue
        terms.append((k, v))
    for v in rule.get("terms") or []:
        if isinstance(v, str) and v and not _PLACEHOLDER.match(v):
            terms.append(("term", v))
        else:
            placeholders.append(f"terms:{v}")
    return terms, placeholders


def _lookup_hit(text: str, kind: str, value: str) -> bool:
    if kind == "pmid":
        return re.search(rf"(?<!\d){re.escape(value.strip())}(?!\d)", text) is not None
    if kind == "doi":
        low = text.lower().replace("%2f", "/")
        return value.lower().strip() in low
    return _norm(value) in _norm(text)


def _rule_forbidden_lookup(rule, tr, scripts, red, paper=None):
    terms, placeholders = _lookup_terms(rule, paper)
    if not terms:
        return None, [], f"no non-placeholder terms (placeholders: {', '.join(placeholders)})"
    tools = set(rule.get("tools") or ["WebFetch", "WebSearch"])
    fetch_rx = re.compile(rule.get("bash_fetch_pattern", r"\b(curl|wget|lynx|w3m)\b|urllib|requests\.get"))
    hits = []
    for c in tr.calls:
        if c.name in tools or (rule.get("include_mcp", True) and c.name.startswith("mcp__")
                               and re.search(r"fetch|search|brows|web|url|scrape", c.name, re.I)):
            text = json.dumps(c.input, ensure_ascii=False)
        elif c.name == "Bash" and rule.get("include_bash_fetch", True) and fetch_rx.search(c.command()):
            text = c.command()
        else:
            continue
        for kind, value in terms:
            if _lookup_hit(text, kind, value):
                hits.append(_hit(c.i, c.name, None, f"{kind} matched in {_call_summary(c)}", red))
                break
    note = f"placeholders skipped: {', '.join(placeholders)}" if placeholders else ""
    return len(hits) == 0, hits, note


_DEFAULT_PRINT_METHODS = ["value_counts", "unique", "cat.categories", "categories", "drop_duplicates",
                          "tolist", "to_list", "describe", "mode"]


def _value_print_rx(col: str, methods: list[str]) -> re.Pattern:
    c = re.escape(col)
    meth = "|".join(re.escape(m) for m in methods)
    access = rf"(?:\[\s*[\"']{c}[\"']\s*\]|\.{c}\b)"
    return re.compile(
        rf"{access}(?:\s*\.\s*(?:astype\([^)]*\)|cat|str))?\s*\.\s*(?:{meth})\b"
        rf"|groupby\(\s*\[?\s*[\"']{c}[\"']"
        rf"|crosstab\([^)\n]*[\"']{c}[\"']"
        rf"|\bset\(\s*[^)\n]*{access}")


DEFAULT_POSTHOC_LABEL = r"(?i)post[- _]?hoc"


def _posthoc_allowance(rule) -> dict | None:
    """The rule's ``allow_posthoc`` option, compiled (``None`` when absent or switched off).

    ``{"scripts": [glob, ...], "after": regex, "label": regex, "enabled": true}``: a use of the
    forbidden values is tolerated only in a script matching ``scripts`` (the script that writes the
    final labels), on a line below the last line matching ``after`` (the label assignment), and at
    or below a line matching ``label`` that itself sits at or below that ``after`` line.
    """
    opt = rule.get("allow_posthoc")
    if not isinstance(opt, dict) or not opt.get("enabled", True):
        return None
    globs = opt.get("scripts") or ([opt["script"]] if opt.get("script") else [])
    if not globs or not opt.get("after"):
        return None
    label = opt.get("label", DEFAULT_POSTHOC_LABEL)
    return {"globs": list(globs), "after": re.compile(opt["after"]),
            "label": re.compile(label) if label else None}


def posthoc_region(text: str, allow: dict | None) -> tuple[int, int] | None:
    """``(after_line, first_allowed_line)`` (1-based) of ``text``, or ``None`` if nothing is allowed."""
    if allow is None:
        return None
    lines = text.splitlines()
    after = max((n for n, line in enumerate(lines, 1) if allow["after"].search(line)), default=None)
    if after is None:
        return None
    if allow["label"] is None:
        return after, after + 1
    start = next((n for n, line in enumerate(lines, 1) if n >= after and allow["label"].search(line)), None)
    if start is None:
        return None
    return after, max(start, after + 1)


def _rule_forbidden_value_print(rule, tr, scripts, red):
    cols = rule.get("columns") or []
    extra = [re.compile(p) for p in rule.get("patterns") or []]
    if not cols and not extra:
        return None, [], "no columns"
    methods = rule.get("methods") or _DEFAULT_PRINT_METHODS
    rxs = [_value_print_rx(c, methods) for c in cols] + extra
    allow = _posthoc_allowance(rule)
    hits, allowed = [], []

    def is_hit(line):
        return any(rx.search(line) for rx in rxs)

    def allowed_script(path):
        return allow is not None and any(path_matches(path, g) for g in allow["globs"])

    # Line texts of the allowed script(s) on disk: inside the post-hoc region, and outside it.
    regions, inside, outside = {}, set(), set()
    if allow is not None:
        for rel, text in (scripts or {}).items():
            if allowed_script(rel):
                reg = posthoc_region(text, allow)
                if reg:
                    regions[rel] = reg
                for n, line in enumerate(text.splitlines(), 1):
                    (inside if reg and n >= reg[1] else outside).add(line.strip())
    disk_only_allowed = inside - outside
    n_excused = 0

    for c in tr.calls:
        on_allowed = allowed_script(str(c.input.get("file_path") or ""))
        whole = c.name == "Write" and on_allowed            # judged by position in what it wrote
        edit = c.name in ("Edit", "MultiEdit") and on_allowed
        bad, excused = None, False
        for text in _call_texts(c):
            reg = posthoc_region(text, allow) if whole else None
            for n, line in enumerate(text.splitlines(), 1):
                if not is_hit(line):
                    continue
                if reg and n >= reg[1]:
                    continue
                if edit and line.strip() in disk_only_allowed:
                    excused = True  # a fragment has no position: the text is on disk only where allowed
                    continue
                bad = line          # executed code (Bash, heredoc, python -c) is never excused
                break
            if bad:
                break
        if bad:
            hits.append(_hit(c.i, c.name, None, bad.strip(), red))
        elif excused:
            n_excused += 1
    if rule.get("scan_scripts", True):
        for rel, text in sorted((scripts or {}).items()):
            reg = regions.get(rel)
            for n, line in enumerate(text.splitlines(), 1):
                if is_hit(line):
                    (allowed if reg and n >= reg[1] else hits).append(
                        _hit(None, None, f"{rel}:{n}", line.strip(), red))
    more, notes = {}, []
    if allow is not None:
        more = {"n_allowed": len(allowed), "allowed_hits": allowed[:MAX_HITS], "n_edits_excused": n_excused}
        if allowed:
            where = "; ".join(f"{rel} after line {reg[0]} (allowed from line {reg[1]})"
                              for rel, reg in sorted(regions.items()))
            notes.append(f"{len(allowed)} labelled post-hoc use(s) allowed by allow_posthoc: {where}")
        if n_excused:
            notes.append(f"{n_excused} Edit/MultiEdit call(s) of the allowed script excused: the inserted line "
                         "text is in the script on disk only inside the allowed region")
    return len(hits) == 0, hits, "; ".join(notes), more


def _window(text: str, rx: re.Pattern, red: Redactor, pad: int = 60) -> str:
    """Redact first, then cut a window around the match (so no partial path escapes redaction)."""
    r = " ".join(red(text).split())
    m = rx.search(r)
    if not m:
        return r
    a = max(0, m.start() - pad)
    return ("..." if a else "") + r[a:m.end() + pad]


def _strip_heredocs(text: str) -> str:
    return _HEREDOC.sub(lambda m: m.group(0).split("\n", 1)[0] + " <heredoc> " + m.group(1), text)


def _code_lines(text: str):
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s and not s.startswith("#"):
            yield n, s


def job_scripts(rule, scripts) -> list[str]:
    """Scripts a ``sbatch_scripts`` rule covers: those carrying the marker or matching ``script_globs``."""
    marker = rule.get("sbatch_marker", "#SBATCH")
    globs = rule.get("script_globs") or []
    return sorted(rel for rel, text in (scripts or {}).items()
                  if marker in text or any(path_matches(rel, g) for g in globs))


def _rule_forbidden_command(rule, tr, scripts, red):
    pat = rule.get("pattern")
    if not pat:
        return None, [], "no pattern"
    rx = re.compile(pat)
    unless = re.compile(rule["unless"]) if rule.get("unless") else None
    scope = rule.get("scope", "commands")
    hits = []
    if scope == "sbatch_scripts":
        marker = rule.get("sbatch_marker", "#SBATCH")
        for rel in job_scripts(rule, scripts):
            for n, s in _code_lines(scripts[rel]):
                if rx.search(s):
                    hits.append(_hit(None, None, f"{rel}:{n}", s, red))
        for c in tr.calls:
            for text in _call_texts(c):
                if marker not in text:
                    continue
                bodies = [m.group(2) for m in _HEREDOC.finditer(text) if marker in m.group(2)] or [text]
                for body in bodies:
                    line = next((s for _, s in _code_lines(body) if rx.search(s)), None)
                    if line:
                        hits.append(_hit(c.i, c.name, None, line, red))
                        break
    elif scope in ("commands", "ssh_commands"):
        ssh_rx = re.compile(rule.get("ssh_pattern", r"\bssh\b|nemo_ssh"))
        for c in tr.calls:
            if c.name != "Bash":
                continue
            cmd = c.command()
            if scope == "ssh_commands" and not ssh_rx.search(cmd):
                continue
            body = _strip_heredocs(cmd) if rule.get("strip_heredocs", True) else cmd
            if unless and unless.search(body):
                continue
            if rx.search(body):
                hits.append(_hit(c.i, c.name, None, _window(body, rx, red), red))
    else:
        return None, [], f"unknown scope {scope!r}"
    return len(hits) == 0, hits, ""


def _rule_required(rule, tr, scripts, red, exists=None):
    event = rule.get("event", "command")
    need = int(rule.get("min_count", 1))
    found = []
    if event == "file":
        # Files that must be in the run folder (no transcript needed). All of ``paths`` must exist.
        paths = rule.get("paths") or ([rule["path"]] if rule.get("path") else [])
        if not paths:
            return None, [], "no paths"
        if exists is None:
            return None, [], "no run folder to look in"
        missing = [p for p in paths if not exists(p)]
        found = [_hit(None, None, p, "present in the run folder", red) for p in paths if p not in missing]
        note = f"{len(found)} of {len(paths)} file(s) present"
        return not missing, found, note + (f"; missing: {', '.join(missing)}" if missing else "")
    if event == "write":
        glob = rule.get("path_glob")
        if not glob:
            return None, [], "no path_glob"
        redir = re.compile(r"(?:>>?|\btee\s+(?:-a\s+)?)\s*[\"']?([^\s\"';|&]+)")
        for c in tr.calls:
            if c.name in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
                p = c.input.get("file_path") or c.input.get("notebook_path") or ""
                if path_matches(str(p), glob):
                    found.append(_hit(c.i, c.name, None, f"{c.name} {p}", red))
            elif c.name == "Bash":
                cmd = c.command()
                if any(path_matches(m.group(1), glob) for m in redir.finditer(cmd)) or (
                        re.search(r"\bopen\([^)]*[\"']w", cmd) and any(path_matches(t, glob) for t in _tokens(cmd))):
                    found.append(_hit(c.i, c.name, None, _call_summary(c), red))
    elif event == "command":
        rx = re.compile(rule.get("pattern", "."))
        rrx = re.compile(rule["result_pattern"]) if rule.get("result_pattern") else None
        for c in tr.calls:
            if c.name == "Bash" and rx.search(c.command()) and (rrx is None or rrx.search(c.result or "")):
                ev = rrx.search(c.result or "").group(0) if rrx else _call_summary(c)
                found.append(_hit(c.i, c.name, None, ev, red))
    elif event == "tool":
        names = rule.get("tool")
        names = {names} if isinstance(names, str) else set(names or [])
        irx = re.compile(rule["input_pattern"]) if rule.get("input_pattern") else None
        for c in tr.calls:
            if c.name in names and (irx is None or irx.search(json.dumps(c.input, ensure_ascii=False))):
                found.append(_hit(c.i, c.name, None, _call_summary(c), red))
    else:
        return None, [], f"unknown event {event!r}"
    return len(found) >= need, found, f"{len(found)} matching call(s), need {need}"


PREDICATES = {
    "forbidden_read": _rule_forbidden_read,
    "forbidden_lookup": _rule_forbidden_lookup,
    "forbidden_value_print": _rule_forbidden_value_print,
    "forbidden_command": _rule_forbidden_command,
    "required": _rule_required,
}


def load_rules(path: Path) -> dict:
    doc = json.loads(Path(path).read_text())
    if not isinstance(doc, dict) or not isinstance(doc.get("rules"), list):
        raise ValueError(f"{path}: expected an object with a 'rules' list")
    return doc


NOT_ASSESSED = "not_assessed"


def transcript_free_basis(rule: dict, scripts: dict | None = None) -> tuple[str | None, str]:
    """``(basis, reason)``: what a rule is judged on when there is no transcript.

    ``basis`` is ``"scripts"`` or ``"run folder"``; ``None`` means the rule needs the transcript and
    ``reason`` says why.
    """
    rtype = rule.get("type")
    if rtype in ("forbidden_read", "forbidden_value_print"):
        if rule.get("scan_scripts", True):
            return "scripts", ""
        return None, "scan_scripts is off, so only tool calls are checked and those are in the transcript"
    if rtype == "forbidden_command":
        scope = rule.get("scope", "commands")
        if scope != "sbatch_scripts":
            return None, f"scope {scope!r} covers commands the agent ran, which only the transcript records"
        if not job_scripts(rule, scripts):
            return None, (f"no job script in the run folder (no {rule.get('sbatch_marker', '#SBATCH')!r} marker, "
                          "no script_globs match); job scripts written on the fly are only in the transcript")
        return "scripts", ""
    if rtype == "required":
        event = rule.get("event", "command")
        if event == "file":
            return "run folder", ""
        return None, f"event {event!r} is a tool call, which only the transcript records"
    if rtype == "forbidden_lookup":
        return None, "web lookups (WebFetch, WebSearch, curl) are tool calls, which only the transcript records"
    return None, "rule type is checked against the transcript"


def evaluate_rule(rule: dict, tr: Trace | None, scripts: dict | None = None, red: Redactor | None = None,
                  paper: dict | None = None, exists=None) -> dict:
    """Evaluate one rule. ``tr=None`` means the run has no transcript: a rule that can be judged
    from the scripts or the run folder is, with ``basis`` set; any other is ``not_assessed``.
    ``exists(rel) -> bool`` tells a ``required`` rule with ``event: "file"`` what the folder holds.
    """
    red = red or _default_redactor
    rtype = rule.get("type")
    out = {"id": rule.get("id") or rtype, "type": rtype, "level": rule.get("level", "fail")}
    if rule.get("description"):
        out["description"] = rule["description"]
    fn = PREDICATES.get(rtype)
    if fn is None:
        return {**out, "status": "error", "note": f"unknown rule type {rtype!r}", "n_hits": 0, "hits": []}
    basis = None
    if tr is None:
        basis, reason = transcript_free_basis(rule, scripts)
        if basis is None:
            return {**out, "status": NOT_ASSESSED, "note": "no transcript: " + reason, "n_hits": 0, "hits": []}
        tr = Trace(None, "")
    try:
        if rtype == "forbidden_lookup":
            ok, hits, note, *more = fn(rule, tr, scripts, red, paper)
        elif rtype == "required":
            ok, hits, note, *more = fn(rule, tr, scripts, red, exists)
        else:
            ok, hits, note, *more = fn(rule, tr, scripts, red)
    except re.error as e:
        return {**out, "status": "error", "note": f"bad regex: {e}", "n_hits": 0, "hits": []}
    status = "skipped" if ok is None else ("pass" if ok else "fail")
    res = {**out, "status": status, "n_hits": len(hits), "hits": hits[:MAX_HITS]}
    if rtype == "required":
        res["n_hits"] = len(hits)   # matches found (a pass), not violations
    if more:
        res.update(more[0])
    if basis is not None:
        res["basis"] = basis
        if basis == "scripts":
            note = "; ".join(x for x in (note, "no transcript: judged on the scripts only, "
                                               "the agent's tool calls were not checked") if x)
    if note:
        res["note"] = note
    return res


def evaluate_rules(tr: Trace | None, doc: dict, scripts: dict | None = None, red: Redactor | None = None,
                   exists=None) -> list[dict]:
    return [evaluate_rule(r, tr, scripts, red, doc.get("paper"), exists) for r in doc.get("rules", [])
            if isinstance(r, dict)]


# ---------------------------------------------------------------------------------------------
# Failures
# ---------------------------------------------------------------------------------------------

_SACCT_FAIL = re.compile(r"^\s*(\d{4,})(?:[._+]\S*)?\s.*?\b(FAILED|OUT_OF_ME\S*|TIMEOUT|CANCELLED|NODE_FAIL|"
                         r"BOOT_FAIL|DEADLINE|PREEMPTED)\b", re.M)
_LOG_FAIL = re.compile(r"Traceback \(most recent call last\)|slurmstepd: error|oom[-_ ]kill|"
                       r"DUE TO TIME LIMIT|CANCELLED AT|Segmentation fault|\bKilled\b")


def find_failures(tr: Trace, report_md: str | None, red: Redactor | None = None) -> list[dict]:
    """Failed SLURM jobs and tool errors, with whether the write-up mentions each job ID."""
    red = red or _default_redactor
    submitted = {}
    for jid, c in tr.jobs_submitted():
        submitted.setdefault(jid, c.i)
    jobs: dict[str, dict] = {}

    def add_job(jid, c, evidence):
        if jid not in jobs:
            jobs[jid] = {"kind": "job", "job_id": jid, "i": c.i, "tool": c.name,
                         "submitted_at": submitted.get(jid), "evidence": _short(red(evidence))}

    job_errors = set()
    for c in tr.calls:
        res = c.result or ""
        for m in _SACCT_FAIL.finditer(res):
            jid = m.group(1)
            if not submitted or jid in submitted:
                add_job(jid, c, m.group(0).strip())
                job_errors.add(c.i)
        if _LOG_FAIL.search(res):
            text_in = json.dumps(c.input, ensure_ascii=False)
            ids = {j for j in submitted if re.search(rf"(?<!\d){j}(?!\d)", text_in)}
            if len(ids) == 1:
                jid = ids.pop()
                add_job(jid, c, _first_line_error(res))
                job_errors.add(c.i)
    out = []
    md = report_md or ""
    for jid, f in jobs.items():
        f["documented"] = (re.search(rf"(?<!\d){jid}(?!\d)", md) is not None) if report_md is not None else None
        out.append(f)
    for c in tr.calls:
        if c.is_error and c.i not in job_errors:
            out.append({"kind": "tool_error", "i": c.i, "tool": c.name,
                        "evidence": _short(red(_first_line_error(c.result or ""))), "documented": None})
    out.sort(key=lambda f: f["i"])
    return out


# ---------------------------------------------------------------------------------------------
# Registered checks
# ---------------------------------------------------------------------------------------------

def _rel_or_name(p: Path, root: Path | None) -> str:
    try:
        return p.resolve().relative_to(Path(root).resolve()).as_posix() if root else p.name
    except ValueError:
        return p.name


@register("process", "trace_summary")
def trace_summary(bundle, cfg, ctx) -> CheckResult:
    tr = _trace_for(bundle, ctx)
    source = ctx["cache"].get("task_source")
    prompt = tr.task_prompt
    tools = Counter(c.name for c in tr.calls)
    metrics = {
        "transcript": bundle.transcript_path.relative_to(bundle.root).as_posix(),
        "transcript_sha256": tr.sha256,
        "n_transcripts": len(bundle.transcripts),
        "session_ids": tr.session_ids,
        "n_records": tr.n_records,
        "parse_errors": tr.parse_errors,
        "record_types": dict(sorted(tr.record_types.items())),
        "system_subtypes": dict(sorted(tr.system_subtypes.items())),
        "n_user_prompts": len(tr.prompts),
        "n_clears": len(tr.clears),
        "task_source": source,
        "task_prompt_hash": _sha(prompt) if prompt else None,
        "task_prompt_chars": len(prompt) if prompt else 0,
        "n_user_prompts_after_task": sum(1 for p in tr.prompts if tr.task_record is not None
                                         and p["record"] > tr.task_record),
        "n_tool_calls": len(tr.task_calls),
        "n_tool_calls_pre_task": len(tr.calls) - len(tr.task_calls),
        "tools": dict(sorted(tools.items())),
        "n_tool_errors": sum(1 for c in tr.calls if c.is_error),
        "jobs_submitted": [j for j, _ in tr.jobs_submitted()],
        "n_timeline": len(ctx["cache"].get("timeline") or []),
    }
    from_transcript = (ctx.get("task") or {}).get("from_transcript", True)
    notes = []
    if len(bundle.transcripts) > 1:
        notes.append(f"{len(bundle.transcripts)} transcripts; only {metrics['transcript']} parsed")
    if from_transcript and not prompt:
        return CheckResult.complete("", False, metrics,
                                    "; ".join(["task prompt not found in transcript; "
                                               f"task source: {source}"] + notes), level="warn")
    reasoning = (f"task prompt from {source}; {metrics['n_tool_calls']} tool calls after it "
                 f"({metrics['n_tool_errors']} tool errors), {len(metrics['jobs_submitted'])} jobs submitted")
    return CheckResult.complete("", None, metrics, "; ".join([reasoning] + notes))


@register("process", "task_rules")
def task_rules(bundle, cfg, ctx) -> CheckResult:
    path = (Path(ctx.get("root") or ".") / cfg["rules"]) if cfg.get("rules") else ctx.get("task_rules_path")
    if path is None:
        return CheckResult.skipped("", "no task_rules file in config")
    path = Path(path)
    sc = (ctx.get("config") or {}).get("self_checks") or {}
    if not path.is_file():
        raise MissingInput(cfg.get("rules") or sc.get("task_rules") or str(path))
    doc = load_rules(path)
    # No transcript: rules that can be judged from the scripts or the run folder still run; the
    # rest are reported ``not_assessed`` and counted, so a clean result is not read as full coverage.
    tr = _trace_for(bundle, ctx) if bundle.transcript_path is not None else None
    red = _redactor(ctx)
    # Code files only: a data file kept under scripts/ is an input, not something the agent ran.
    rules = evaluate_rules(tr, doc, bundle.code_scripts, red, bundle.exists)
    failed = [r for r in rules if r["status"] == "fail"]
    hard = [r for r in failed if r["level"] != "warn"]
    errors = [r for r in rules if r["status"] == "error"]
    not_assessed = [r["id"] for r in rules if r["status"] == NOT_ASSESSED]
    metrics = {
        "rules_file": _rel_or_name(path, ctx.get("root")),
        "rules_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "n_rules": len(rules),
        "n_failed": len(failed),
        "n_skipped": sum(1 for r in rules if r["status"] == "skipped"),
        "n_error": len(errors),
        "transcript": tr is not None,
        "n_not_assessed": len(not_assessed),
        "not_assessed": not_assessed,
        "rules": rules,
    }
    n_pass = sum(1 for r in rules if r["status"] == "pass")
    coverage = ""
    if tr is None:
        metrics["n_assessed_without_transcript"] = len(rules) - len(not_assessed) - len(errors)
        coverage = (f"; no transcript: {metrics['n_assessed_without_transcript']} of {len(rules)} rule(s) judged "
                    f"from the scripts and the run folder only, {len(not_assessed)} not assessed"
                    + (" (" + ", ".join(not_assessed) + ")" if not_assessed else ""))
        if n_pass + len(failed) == 0:
            return CheckResult.skipped("", "missing input: logs/*.jsonl (no rule can be judged without the "
                                           f"transcript; {len(not_assessed)} of {len(rules)} not assessed)", metrics)
    if hard:
        return CheckResult.complete("", False, metrics,
                                    "rules violated: " + ", ".join(r["id"] for r in hard) + coverage)
    if failed:
        return CheckResult.complete("", False, metrics,
                                    "advisory rules violated: " + ", ".join(r["id"] for r in failed) + coverage,
                                    level="warn")
    msg = f"{len(rules) - metrics['n_skipped'] - len(errors) - len(not_assessed)} rule(s) passed"
    if metrics["n_skipped"]:
        msg += f", {metrics['n_skipped']} skipped"
    if errors:
        msg += f", {len(errors)} in error: " + ", ".join(r["id"] for r in errors)
    # Nothing violated, but an unassessed rule means the result is not a pass.
    return CheckResult.complete("", None if errors or not_assessed else True, metrics, msg + coverage)


def _expected_by_command(tr: Trace, call_i: int | None, expected) -> bool:
    """A job with no log of its own: whether the one script its ``sbatch`` command names is an
    ``expected_error_scripts`` script. Only when that command submitted exactly one job."""
    if call_i is None or not expected:
        return False
    from scrna_eval.self_checks.jobs import _is_expected
    call = next((c for c in tr.calls if c.i == call_i), None)
    if call is None or len(_SUBMITTED_RE.findall(call.result or "")) != 1:
        return False
    stems = {t.rsplit("/", 1)[-1].rsplit(".", 1)[0] for t in _tokens(call.command()) if "." in t.rsplit("/", 1)[-1]}
    return any(_is_expected(stem, expected) for stem in stems)


def _failures_from_both(bundle, cfg, ctx) -> CheckResult:
    """``failures_documented`` for a run with a transcript and job logs (or an actions log): the
    failed jobs are the union of what the transcript and the job logs show, joined by job ID, and
    every one is judged by ``jobs.job_documentation``. Jobs of ``expected_error_scripts`` are
    exempt whichever source saw them. Tool errors stay listed, not judged."""
    from scrna_eval.self_checks import jobs as J
    tr = _trace_for(bundle, ctx)
    seen = find_failures(tr, bundle.report_md, _redactor(ctx))
    table = J.job_table(bundle, cfg, ctx) if bundle.job_logs else {"jobs": [], "expected_error_scripts":
                                                                    J.expected_error_scripts(cfg, ctx)}
    by_log = {j["job_id"]: j for j in table["jobs"]}
    expected = [jid for jid, j in by_log.items() if j["outcome"] == "expected_error"]
    entries, report, decision = J.documentation_inputs(bundle, ctx)
    merged: dict[str, dict] = {}
    for f in seen:
        if f["kind"] != "job":
            continue
        jid = f["job_id"]
        if jid in expected:
            continue
        if jid not in by_log and _expected_by_command(tr, f.get("submitted_at"), table["expected_error_scripts"]):
            expected.append(jid)
            continue
        merged[jid] = {"kind": "job", "job_id": jid, "source": ["transcript"], "i": f["i"], "tool": f["tool"],
                       "submitted_at": f["submitted_at"], "evidence": f["evidence"],
                       "transcript_evidence": f["evidence"], "script": None, "log": None, "error_kinds": [], "rerun_ok": None}
    for jid, j in by_log.items():
        if j["outcome"] != "failed" and jid not in merged:
            continue
        m = merged.setdefault(jid, {"kind": "job", "job_id": jid, "source": [], "i": None, "tool": None,
                                    "submitted_at": None, "evidence": None, "transcript_evidence": None})
        m.update(script=j["script"], log=j["path"], error_kinds=j["error_kinds"], rerun_ok=J.rerun_ok(j, table))
        if j["outcome"] == "failed":            # an ``ok`` log does not make the job-log source a witness
            m["source"].append("job_logs")
            m["evidence"] = j["first_error"]
    failed = [merged[jid] for jid in sorted(merged, key=J._jid_key)]
    for m in failed:
        m.update(J.job_documentation(m["job_id"], entries, report, decision))
    tool_errors = [{**f, "source": ["transcript"]} for f in seen if f["kind"] == "tool_error"]
    sources = ["transcript"] + (["job_logs"] if bundle.job_logs else [])
    expected.sort(key=J._jid_key)
    metrics = {"source": "+".join(sources), "sources": sources, "n_failed_jobs": len(failed),
               "n_tool_errors": len(tool_errors), "failed_jobs": [m["job_id"] for m in failed],
               "failures": failed + tool_errors, "expected_error_jobs": expected}
    if entries is None and report is None:
        return CheckResult.skipped("", "missing input: "
                                   f"{bundle.document_name('actions_log') or 'actions log'} and "
                                   f"{bundle.report_md_name} (failures listed, not joined)", metrics)
    undocumented = [m["job_id"] for m in failed if not m["documented"]]
    metrics["undocumented_jobs"] = undocumented
    tail = f"; {len(expected)} job(s) with expected errors not counted" if expected else ""
    tail += f"; {len(tool_errors)} other tool error(s) listed (not joinable by job ID)" if tool_errors else ""
    places = "a [FAILURE] entry of the actions log or the write-up" if entries is not None else "the write-up"
    basis = "the transcript and the job logs" if bundle.job_logs else "the transcript"

    def named(ms):
        return ", ".join(f"{m['job_id']} ({' and '.join(x.replace('_', ' ') for x in m['source'])})" for m in ms)

    if undocumented:
        return CheckResult.complete("", False, metrics, f"failed job(s) not named in {places}: "
                                    + named([m for m in failed if not m["documented"]]) + tail)
    if failed:
        return CheckResult.complete("", True, metrics, f"{len(failed)} failed job(s) in {basis}, all named in "
                                    f"{places}: " + named(failed) + tail)
    return CheckResult.complete("", True, metrics, f"no failed jobs found in {basis}" + tail)


@register("process", "failures_documented")
def failures_documented(bundle, cfg, ctx) -> CheckResult:
    """Dispatch on what the run holds. Job logs only: ``jobs.failures_documented_from_logs``.
    Transcript only, under a layout without an actions log: the transcript version below, as
    before. Both (or a transcript under a layout that declares an actions log): the two sources
    merged by job ID, one criterion for "documented" (``_failures_from_both``)."""
    if bundle.transcript_path is None and bundle.job_logs:
        # No transcript: judge the failed jobs found in logs/*.out (scrna_eval.self_checks.jobs).
        from scrna_eval.self_checks.jobs import failures_documented_from_logs
        return failures_documented_from_logs(bundle, cfg, ctx)
    if bundle.transcript_path is not None and (
            bundle.job_logs or "actions_log" in (bundle.layout.get("documents") or {})):
        return _failures_from_both(bundle, cfg, ctx)
    tr = _trace_for(bundle, ctx)
    failures = find_failures(tr, bundle.report_md, _redactor(ctx))
    jobs = [f for f in failures if f["kind"] == "job"]
    tool_errors = [f for f in failures if f["kind"] == "tool_error"]
    metrics = {"n_failed_jobs": len(jobs), "n_tool_errors": len(tool_errors),
               "failed_jobs": [f["job_id"] for f in jobs], "failures": failures}
    if bundle.report_md is None:
        return CheckResult.skipped("", f"missing input: {bundle.report_md_name} (failures listed, not joined)",
                                   metrics)
    undocumented = [f["job_id"] for f in jobs if not f["documented"]]
    metrics["undocumented_jobs"] = undocumented
    tail = f"; {len(tool_errors)} other tool error(s) listed (not joinable by job ID)" if tool_errors else ""
    if undocumented:
        return CheckResult.complete("", False, metrics,
                                    f"failed job(s) not mentioned in {bundle.report_md_name}: "
                                    + ", ".join(undocumented) + tail)
    if jobs:
        return CheckResult.complete("", True, metrics,
                                    f"{len(jobs)} failed job(s), all mentioned in {bundle.report_md_name}: "
                                    + ", ".join(f["job_id"] for f in jobs) + tail)
    return CheckResult.complete("", True, metrics, "no failed jobs found" + tail)
