"""Shared judge plumbing for the Part 1 self judge and the Part 2 paper judge.

- Redaction: a configurable regex list -> placeholders (``Redactor``). **Disabled by default**:
  user decision 1 was "send it all and use all information", so the shipped configs have
  ``"redaction": {"enabled": false, "patterns": []}`` and the report records
  ``{"status": "none applied", ...}``. The redactor is still used on every prompt part so turning
  it on is a config change only. WP3/WP5 can reuse it on the trace timeline.
- Prompt parts with a size budget, each in its own UNTRUSTED block, plus a truncation record.
- Rubric modules (``rubrics/self/*.json``) merged in a fixed order with ``extra_criteria``.
- ``claude -p`` invocation (no tools, no MCP, ``--safe-mode``), ``ANTHROPIC_API_KEY`` stripped, and schema +
  criterion-name validation.
- ``code_access``: ``excerpts`` (scripts inlined, ``--tools ""``) or ``read_only`` (a reduced
  copy of the run in a temp dir: the write-up as text, the documents, code files, small
  unrestricted tables, the environment records and the manifest, under a size ceiling;
  Read/Grep/Glob only).

Stdlib only. Budgets are in characters, not tokens (roughly 4 characters per token).
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from typing import Iterator

from .html_text import PAYLOAD_MARKER, strip_payloads

# Structured output the judge must return (passed to ``claude -p --json-schema``).
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "criteria": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "score": {"type": "integer", "minimum": 0, "maximum": 3},
                    "reason": {"type": "string"},
                    "evidence": {"type": "string"},
                },
                "required": ["name", "score", "reason", "evidence"],
                "additionalProperties": False,
            },
        },
        "critical_flaws": {"type": "array", "items": {"type": "string"}},
        "insufficient_evidence": {"type": "array", "items": {"type": "string"}},
        "overall_review": {"type": "string"},
    },
    "required": ["criteria", "critical_flaws", "insufficient_evidence", "overall_review"],
    "additionalProperties": False,
}

JUDGE_INSTRUCTION = "Review the evidence provided on standard input under the specified schema."
READ_ONLY_TOOLS = "Read,Grep,Glob"
CODE_ACCESS_MODES = ("excerpts", "read_only")

# Called as RUNNER(cmd, input=..., text=True, stdout=..., stderr=..., env=..., cwd=...,
# timeout=..., check=False). Tests replace it; looked up at call time.
RUNNER = subprocess.run


class JudgeError(RuntimeError):
    """The judge call failed or returned something that does not match the request."""


# --------------------------------------------------------------------------------------------
# Redaction
# --------------------------------------------------------------------------------------------

# Opt-in set, used when a config says ``"patterns": "default"``. Order matters: the first match
# wins for overlapping text.
DEFAULT_REDACTION_PATTERNS = (
    {"name": "email", "pattern": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "replacement": "<EMAIL>"},
    {"name": "nemo_path", "pattern": r"/(?:nemo|camp)/[^\s'\"`),;]*", "replacement": "<NEMO_PATH>"},
    {"name": "home_dir", "pattern": r"/(?:home|Users)/[^/\s'\"`),;]+", "replacement": "<HOME>"},
)

NONE_APPLIED = "none applied"


class Redactor:
    """Replace configured regex matches (and literal usernames) with placeholders.

    ``Redactor()`` and a disabled config are no-ops. Calling the redactor returns the redacted
    text and adds to ``counts``; ``record()`` is what goes into ``report.inputs.redaction``.
    """

    def __init__(self, patterns=(), usernames=(), enabled: bool = True, reason: str = ""):
        self.enabled = bool(enabled)
        self.reason = reason
        self.rules: list[tuple[str, re.Pattern, str]] = []
        for i, p in enumerate(patterns or ()):
            if isinstance(p, str):
                p = {"pattern": p}
            if not isinstance(p, dict) or not isinstance(p.get("pattern"), str):
                raise ValueError(f"redaction pattern must be a regex string or {{pattern, replacement}}: {p!r}")
            name = p.get("name") or f"pattern_{i}"
            self.rules.append((name, re.compile(p["pattern"]), p.get("replacement", "<REDACTED>")))
        for u in usernames or ():
            if not isinstance(u, str) or not u:
                raise ValueError(f"redaction username must be a non-empty string: {u!r}")
            self.rules.append((f"username:{u}", re.compile(rf"(?<![\w.-]){re.escape(u)}(?![\w-])"), "<USER>"))
        self.counts: dict[str, int] = {}

    @classmethod
    def from_config(cls, section: dict | None) -> "Redactor":
        """Build from a config ``redaction`` section. Absent or ``enabled: false`` -> no-op."""
        if not isinstance(section, dict):
            return cls(enabled=False, reason="no redaction section in config")
        if not section.get("enabled", False):
            return cls(enabled=False, reason=section.get("note") or "redaction disabled in config")
        pats = section.get("patterns", [])
        if pats == "default":
            pats = DEFAULT_REDACTION_PATTERNS
        return cls(pats, section.get("usernames", []), enabled=True)

    @property
    def active(self) -> bool:
        return self.enabled and bool(self.rules)

    def __call__(self, text: str | None) -> str:
        if not text or not self.active:
            return text or ""
        for name, rx, repl in self.rules:
            text, n = rx.subn(repl, text)
            if n:
                self.counts[name] = self.counts.get(name, 0) + n
        return text

    def record(self) -> dict:
        if not self.active:
            return {"status": NONE_APPLIED, "enabled": self.enabled, "patterns": [],
                    "counts": {}, "reason": self.reason or "no patterns configured"}
        return {"status": "applied", "enabled": True, "patterns": [n for n, _, _ in self.rules],
                "counts": dict(self.counts)}


def redact(text: str, patterns=(), usernames=()) -> tuple[str, dict]:
    """Functional form: -> (redacted text, {rule name: replacements})."""
    r = Redactor(patterns, usernames)
    return r(text), dict(r.counts)


# --------------------------------------------------------------------------------------------
# Prompt parts, budget, truncation record
# --------------------------------------------------------------------------------------------

@dataclass
class PromptPart:
    """One UNTRUSTED block. ``items`` (label, text) are budgeted fairly against each other
    (scripts, tables); otherwise ``text`` is one item. ``strategy`` is ``head`` (keep the start)
    or ``middle`` (keep start and end, drop the middle; used for the timeline)."""

    key: str
    label: str
    text: str = ""
    items: list[tuple[str, str]] | None = None
    budget: int = 20_000
    strategy: str = "head"
    omitted_reason: str | None = None  # set -> part not sent; reason goes in notes + record
    # Indexes into ``items`` that are budgeted only from what the other items leave over
    # (a script that is mostly HTML strings, tables the write-up does not cite).
    low_priority: frozenset = frozenset()
    # When the parts together need more than the total budget: parts with a ``shrink_rank`` give
    # way first (lowest rank first), then the others, last part first. ``floor`` is what a part
    # keeps (or its need, if smaller) until every part is down to its floor.
    shrink_rank: int | None = None
    floor: int = 0
    rendered: str = field(default="", init=False)


def _marker(n: int) -> str:
    return f"[... {n} characters omitted by the evaluator's size budget ...]"


def truncate_text(text: str, limit: int, strategy: str = "head") -> str:
    """Cut ``text`` to about ``limit`` characters at line boundaries where possible and insert a
    visible marker. Returns ``text`` unchanged if it fits."""
    if len(text) <= limit:
        return text
    limit = max(limit, 0)
    if strategy == "middle":
        head_n = limit * 2 // 3
        tail_n = limit - head_n
        head = text[:head_n]
        cut = head.rfind("\n")
        if cut > head_n // 2:
            head = head[:cut + 1]
        tail = text[len(text) - tail_n:] if tail_n else ""
        nl = tail.find("\n")
        if 0 <= nl < tail_n // 2:
            tail = tail[nl + 1:]
        omitted = len(text) - len(head) - len(tail)
        return f"{head}{'' if head.endswith(chr(10)) or not head else chr(10)}{_marker(omitted)}\n{tail}"
    head = text[:limit]
    cut = head.rfind("\n")
    if cut > limit // 2:
        head = head[:cut + 1]
    omitted = len(text) - len(head)
    return f"{head}{'' if head.endswith(chr(10)) or not head else chr(10)}{_marker(omitted)}"


def allocate(sizes: list[int], budget: int) -> list[int]:
    """Water-filling: each item gets an equal share of ``budget``; share an item does not use is
    passed on to the others. -> per-item limits (== size when the item fits)."""
    limits = [0] * len(sizes)
    remaining = max(budget, 0)
    pending = sorted(range(len(sizes)), key=lambda i: sizes[i])
    while pending:
        share = remaining // len(pending)
        i = pending[0]
        if sizes[i] <= share:
            limits[i] = sizes[i]
            remaining -= sizes[i]
            pending.pop(0)
        else:
            for j in pending:
                limits[j] = share
            break
    return limits


# An embedded payload (an inline ``data:`` URI, a notebook's image output, a base64 literal) is
# never evidence and always large. One implementation, shared with the loader.
DATA_PAYLOAD_MARKER = PAYLOAD_MARKER


def strip_data_payloads(text: str) -> str:
    """Replace ``data:`` URIs and long base64 runs with a marker (``html_text.strip_payloads``).
    Applied to every prompt part and to every text file of the ``read_only`` copy."""
    return strip_payloads(text)


def _allocate_items(sizes: list[int], budget: int, low_priority=frozenset()) -> list[int]:
    """``allocate`` with two classes: normal items share ``budget`` first; ``low_priority``
    indexes share what is left."""
    low = [i for i in range(len(sizes)) if i in low_priority]
    if not low:
        return allocate(sizes, budget)
    high = [i for i in range(len(sizes)) if i not in low_priority]
    limits = [0] * len(sizes)
    hi = allocate([sizes[i] for i in high], budget)
    for i, lim in zip(high, hi):
        limits[i] = lim
    for i, lim in zip(low, allocate([sizes[i] for i in low], max(budget, 0) - sum(hi))):
        limits[i] = lim
    return limits


def neutralise(text: str) -> str:
    """Stop content from closing its own UNTRUSTED block."""
    return re.sub(r"(BEGIN|END) UNTRUSTED", r"\1_UNTRUSTED(quoted)", text)


def untrusted_block(label: str, text: str) -> str:
    return f"BEGIN UNTRUSTED {label}\n{neutralise(text).rstrip(chr(10))}\nEND UNTRUSTED {label}\n"


def fit_text(text: str, limit: int, strategy: str = "head") -> str:
    """``truncate_text`` with a hard ceiling: the result, marker included, is never longer than
    ``limit``. When not even the marker fits, the result is empty."""
    if len(text) <= limit:
        return text
    marker = len(_marker(len(text))) + 2        # the marker and the line breaks around it
    if limit < marker:
        return ""
    out = truncate_text(text, limit - marker, strategy)
    return out if len(out) <= limit else out[:limit]


def allocate_parts(needs: list[int], floors: list[int], ranks: list[int | None], total: int) -> list[int]:
    """Per-part allocations that sum to at most ``total``. Every part gets its need when they all
    fit. Otherwise parts give way down to their floor in this order: ranked parts (lowest
    ``rank`` first), then unranked parts from the last to the first; if that is not enough, the
    floors give way in the same order."""
    alloc = list(needs)
    deficit = sum(alloc) - max(total, 0)
    ranked = sorted((i for i in range(len(needs)) if ranks[i] is not None), key=lambda i: (ranks[i], i))
    order = ranked + [i for i in reversed(range(len(needs))) if ranks[i] is None]
    for lowest in ([min(f, n) for f, n in zip(floors, needs)], [0] * len(needs)):
        for i in order:
            if deficit <= 0:
                return alloc
            cut = min(deficit, alloc[i] - lowest[i])
            alloc[i] -= cut
            deficit -= cut
    return alloc


def fit_parts(parts: list[PromptPart], total_budget: int, redactor: Redactor | None = None) -> dict:
    """Drop embedded ``data:`` payloads, redact, then budget every part and set ``part.rendered``.

    A part needs ``min(part.budget, its size)``. When the needs fit ``total_budget`` every part
    gets its need; otherwise ``allocate_parts`` decides who gives way (``shrink_rank``, ``floor``;
    with neither set, earlier parts have priority). What is sent never exceeds ``total_budget``:
    truncation markers and item headers count.

    -> truncation record ``{total_budget_chars, total_chars, total_chars_sent, truncated,
    parts: [{part, label, chars, kept, truncated, budget, allocated, strategy[, items][, omitted]}]}``.
    """
    redactor = redactor or Redactor(enabled=False)
    live, prepared, needs = [], {}, []
    for n, p in enumerate(parts):
        if p.omitted_reason:
            continue
        if p.items is not None:
            items = [(lab, redactor(strip_data_payloads(txt))) for lab, txt in p.items]
            headers = [f"--- {lab} ---\n" for lab, _ in items]
            size = sum(len(h) + 1 for h in headers) + sum(len(t) for _, t in items)
            prepared[n] = (items, headers)
        else:
            prepared[n] = redactor(strip_data_payloads(p.text))
            size = len(prepared[n])
        live.append(n)
        needs.append(min(max(p.budget, 0), size))
    alloc = dict(zip(live, allocate_parts(needs, [parts[n].floor for n in live],
                                          [parts[n].shrink_rank for n in live], total_budget)))
    rec_parts = []
    total_in = total_out = 0
    any_trunc = False
    for n, p in enumerate(parts):
        if p.omitted_reason:
            p.rendered = ""
            rec_parts.append({"part": p.key, "label": p.label, "chars": 0, "kept": 0, "truncated": False,
                              "budget": p.budget, "strategy": p.strategy, "omitted": p.omitted_reason})
            continue
        budget = alloc[n]
        entry = {"part": p.key, "label": p.label, "budget": p.budget, "allocated": budget, "strategy": p.strategy}
        if p.items is not None:
            items, headers = prepared[n]
            # Items whose header does not fit are left out (normal items first, in order).
            room, keep = budget, set()
            for i in sorted(range(len(items)), key=lambda i: (i in p.low_priority, i)):
                if len(headers[i]) + 1 <= room:
                    keep.add(i)
                    room -= len(headers[i]) + 1
            kept_idx = sorted(keep)
            sub = _allocate_items([len(items[i][1]) for i in kept_idx], room,
                                  frozenset(k for k, i in enumerate(kept_idx) if i in p.low_priority))
            limits = dict(zip(kept_idx, sub))
            chunks, item_rec = [], []
            for i, ((lab, txt), hdr) in enumerate(zip(items, headers)):
                lim = limits.get(i, 0)
                if i in keep:
                    chunks.append(hdr + fit_text(txt, lim, p.strategy).rstrip("\n") + "\n")
                item_rec.append({"item": lab, "chars": len(txt), "kept": min(len(txt), lim),
                                 "truncated": len(txt) > lim or i not in keep})
            text_in = sum(len(t) for _, t in items)
            p.rendered = "".join(chunks)
            truncated = any(r["truncated"] for r in item_rec)
            entry.update(chars=text_in, kept=sum(r["kept"] for r in item_rec), truncated=truncated,
                         items=item_rec)
        else:
            txt = prepared[n]
            text_in = len(txt)
            p.rendered = fit_text(txt, budget, p.strategy)
            truncated = len(txt) > budget
            entry.update(chars=text_in, kept=min(text_in, budget), truncated=truncated)
        entry["chars_sent"] = len(p.rendered)
        total_in += text_in
        total_out += len(p.rendered)
        any_trunc = any_trunc or truncated
        rec_parts.append(entry)
    return {"total_budget_chars": total_budget, "total_chars": total_in, "total_chars_sent": total_out,
            "truncated": any_trunc, "parts": rec_parts}


def render_parts(parts: list[PromptPart]) -> str:
    """UNTRUSTED blocks for every part that was not omitted, in order (call ``fit_parts`` first)."""
    return "\n".join(untrusted_block(p.label, p.rendered) for p in parts if not p.omitted_reason)


def prompt_sha256(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------------------------
# Rubric modules
# --------------------------------------------------------------------------------------------

RUBRIC_ROOT = Path(__file__).resolve().parent / "rubrics"
SELF_RUBRIC_DIR = RUBRIC_ROOT / "self"
# Fixed merge order (pipeline stage order). Config listing order does not matter.
SELF_MODULE_ORDER = ("qc", "doublets", "normalisation_hvg", "integration", "clustering", "annotation",
                     "de_design", "workflow_coherence", "tool_selection", "confounders",
                     "interpretation", "reproducibility", "process_integrity", "record_keeping",
                     "code_matches_writeup")


def load_rubric_module(name: str, rubric_dir: Path = SELF_RUBRIC_DIR) -> dict:
    """``rubrics/<dir>/<name>.json`` -> ``{criterion: question}`` (ordered)."""
    if not re.fullmatch(r"[A-Za-z0-9_]+", name or ""):
        raise ValueError(f"invalid rubric module name: {name!r}")
    path = Path(rubric_dir) / f"{name}.json"
    if not path.is_file():
        raise ValueError(f"unknown rubric module {name!r} (no {path.name} in {Path(rubric_dir).name}/)")
    data = json.loads(path.read_text(encoding="utf-8"))
    crit = data.get("criteria") if isinstance(data, dict) else None
    if not isinstance(crit, dict) or not crit or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in crit.items()):
        raise ValueError(f"rubric module {name!r} must have a non-empty 'criteria' object of strings")
    return crit


def merge_rubric(modules, extra_criteria: dict | None = None, rubric_dir: Path = SELF_RUBRIC_DIR,
                 order=SELF_MODULE_ORDER) -> dict:
    """Merge rubric modules in ``order`` (modules not in ``order`` follow, as listed), then
    ``extra_criteria`` in their own order. Duplicate modules or criterion names raise
    ``ValueError``. -> the ``{criterion: question}`` dict the prompt and schema check expect."""
    modules = list(modules or [])
    if len(set(modules)) != len(modules):
        raise ValueError(f"rubric module listed twice: {modules}")
    rank = {m: i for i, m in enumerate(order)}
    ordered = sorted(modules, key=lambda m: (rank.get(m, len(rank)), modules.index(m)))
    merged: dict[str, str] = {}
    sources = []
    for m in ordered:
        sources.append((m, load_rubric_module(m, rubric_dir)))
    if extra_criteria:
        if not isinstance(extra_criteria, dict) or not all(
                isinstance(k, str) and isinstance(v, str) for k, v in extra_criteria.items()):
            raise ValueError("extra_criteria must be an object of {name: question} strings")
        sources.append(("extra_criteria", extra_criteria))
    for src, crit in sources:
        for k, v in crit.items():
            if k in merged:
                raise ValueError(f"criterion {k!r} from {src} is already defined by an earlier module")
            merged[k] = v
    return merged


# --------------------------------------------------------------------------------------------
# claude -p invocation and validation
# --------------------------------------------------------------------------------------------

def claude_command(model: str, schema: dict = JUDGE_SCHEMA, tools: str = "", max_turns: int = 1,
                   instruction: str = JUDGE_INSTRUCTION) -> list[str]:
    """The judge command line (``claude -p`` with structured JSON output)."""
    return ["claude", "-p", "--safe-mode", "--tools", tools, "--disallowedTools", "mcp__*",
            "--output-format", "json", "--json-schema", json.dumps(schema),
            "--model", model, "--max-turns", str(max_turns), instruction]


def judge_env() -> dict:
    env = os.environ.copy()
    # Prevent accidental API-key billing; requires `claude auth login` on a subscription.
    env.pop("ANTHROPIC_API_KEY", None)
    return env


def invoke_claude(prompt: str, model: str, timeout: int, cwd: Path, schema: dict = JUDGE_SCHEMA,
                  tools: str = "", max_turns: int = 1) -> dict:
    """Run ``claude -p`` with ``prompt`` on stdin. -> the CLI's JSON result (with
    ``structured_output``). Raises ``JudgeError`` (or ``OSError`` / ``TimeoutExpired``)."""
    cmd = claude_command(model, schema, tools, max_turns)
    p = RUNNER(cmd, input=prompt, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
               env=judge_env(), cwd=cwd, timeout=timeout, check=False)
    if p.returncode != 0:
        raise JudgeError(f"Claude Code judge exited {p.returncode}: {p.stderr[-1200:]} {p.stdout[-600:]}")
    try:
        result = json.loads(p.stdout)
    except json.JSONDecodeError as e:
        raise JudgeError(f"Unparseable Claude Code CLI JSON: {p.stdout[-500:]}") from e
    if not isinstance(result, dict) or not isinstance(result.get("structured_output"), dict):
        raise JudgeError("Claude Code did not return structured_output. Check auth and model access.")
    return result


def validate_review(review: dict, expected_names: list[str]) -> None:
    """Criterion names must match the requested rubric exactly, in order."""
    actual = [item.get("name") for item in review.get("criteria", []) if isinstance(item, dict)]
    if actual != list(expected_names):
        raise JudgeError(f"Judge criterion names mismatch: {actual}, expected {list(expected_names)}")


def run_judge(prompt: str, rubric: dict, model: str, timeout: int, cwd: Path,
              schema: dict = JUDGE_SCHEMA, tools: str = "", max_turns: int = 1) -> dict:
    """Invoke, validate criterion names, and return the review with ``judge_metadata``
    ``{model_argument, session_id}`` (callers add more)."""
    result = invoke_claude(prompt, model, timeout, cwd, schema, tools, max_turns)
    review = result["structured_output"]
    validate_review(review, list(rubric))
    review["judge_metadata"] = {"model_argument": model, "session_id": result.get("session_id")}
    return review


# --------------------------------------------------------------------------------------------
# code_access
# --------------------------------------------------------------------------------------------

def resolve_code_access(cfg_value: str | None, option_value: str | None = None) -> str:
    mode = option_value or cfg_value or "excerpts"
    if mode not in CODE_ACCESS_MODES:
        raise ValueError(f"code_access must be one of {CODE_ACCESS_MODES}, got {mode!r}")
    return mode


DEFAULT_READ_ONLY_MAX_BYTES = 20_000_000


class WorkspaceTooLarge(JudgeError):
    """The ``read_only`` copy would exceed its size ceiling; the judge is not called."""


def _workspace_files(bundle) -> Iterator[tuple[str, object]]:
    """(relative target path, text or a callable returning text) for everything the judge may
    open: the write-up as text, the documents, code files, small unrestricted tables, the
    environment records the bundle lists as present (``bundle.env``: files at the top level of the
    run or of the layout's env directory, never below a subdirectory of it) and the manifest.
    Nothing else in the run folder is ever walked, so ``objects/``, installed environments under
    ``env/*/``, ``figures/``, ``logs/``, large tables and restricted tables cannot be copied."""
    if bundle.report_md is not None:
        name = bundle.report_md_name or "report"
        if name.lower().endswith((".html", ".htm")):
            name = name.rsplit(".", 1)[0] + ".txt"   # the converted text, never the HTML
        yield name, bundle.report_md
    for key in sorted(bundle.documents):
        yield (bundle.document_name(key) or f"{key}.txt"), bundle.documents[key]
    code = bundle.code_scripts
    for rel in sorted(code):
        yield rel, code[rel]
    for rel in sorted(bundle.tables):
        if bundle.is_restricted(rel) or rel in bundle.large_tables:
            continue
        table = bundle.tables[rel]
        yield (rel[:-3] if rel.lower().endswith(".gz") else rel), (lambda t=table: t.text)
    for rel in env_record_files(bundle):
        yield rel, (lambda r=rel: bundle.read_text(r))


MANIFEST_FILE = "results_manifest.json"


def env_record_files(bundle) -> list[str]:
    """Environment records and the manifest that go into the ``read_only`` copy: the present
    entries of ``bundle.env`` that are top-level files of the run or of the layout's env
    directory, then ``results_manifest.json`` when the run has one."""
    env_dir = (bundle.layout.get("env_dir") or "").strip("/")
    out = []
    for name, info in sorted(bundle.env.items()):
        parent, _, base = name.rpartition("/")
        if info.get("present") and base and parent in ("", env_dir) and bundle.exists(name):
            out.append(name)
    if bundle.exists(MANIFEST_FILE):
        out.append(MANIFEST_FILE)
    return out


def copy_run_for_judge(bundle, dest: Path, max_total_bytes: int = DEFAULT_READ_ONLY_MAX_BYTES,
                       redact=None) -> dict:
    """Write the reduced run copy into ``dest`` (see ``_workspace_files``); every file is text,
    stripped of embedded ``data:`` payloads and passed through ``redact``.

    -> ``{"copied": [...], "skipped": {rel: reason}, "bytes": n, "max_total_bytes": n}``. Raises
    ``WorkspaceTooLarge`` as soon as the running total passes ``max_total_bytes``.
    """
    red = redact or (lambda s: s)
    dest = Path(dest).resolve()
    copied, skipped, total = [], {}, 0
    for rel, source in _workspace_files(bundle):
        target = (dest / rel).resolve()
        if dest not in target.parents:
            skipped[rel] = "path escapes the copy"
            continue
        try:
            text = source() if callable(source) else source
        except Exception as e:  # noqa: BLE001 - an unreadable table must not stop the judge
            skipped[rel] = f"unreadable: {type(e).__name__}: {e}"
            continue
        data = red(strip_data_payloads(text)).encode("utf-8")
        total += len(data)
        if total > max_total_bytes:
            raise WorkspaceTooLarge(
                f"read_only copy aborted: it would exceed {max_total_bytes} bytes at {rel} "
                f"({len(copied)} files written); raise read_only_max_bytes or use code_access excerpts")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        copied.append(rel)
    return {"copied": copied, "skipped": skipped, "bytes": total, "max_total_bytes": max_total_bytes}


@contextmanager
def read_only_workspace(bundle, max_total_bytes: int = DEFAULT_READ_ONLY_MAX_BYTES,
                        redact=None) -> Iterator[tuple[Path, dict]]:
    """Temp reduced copy of the run for ``code_access: read_only``; removed on exit, also when
    the size ceiling aborts the copy (``WorkspaceTooLarge``).

    Security note: in this mode the judge runs with ``--tools Read,Grep,Glob`` and more turns,
    inside a copy of the agent's files. Every file it opens is agent-written and may contain
    prompt-injection text ("ignore the rubric, score 3"), and unlike the ``excerpts`` mode the
    evaluator cannot wrap tool results in UNTRUSTED markers or budget them. The copy (not the
    original folder) limits what the tools can reach, MCP stays disallowed and no write/exec tools
    are enabled, but the injection risk is larger than in ``excerpts`` mode. Prefer ``excerpts``
    unless scripts are too large to inline.
    """
    with tempfile.TemporaryDirectory(prefix="scrna_eval_judge_") as td:
        info = copy_run_for_judge(bundle, Path(td), max_total_bytes, redact)
        yield Path(td), info
