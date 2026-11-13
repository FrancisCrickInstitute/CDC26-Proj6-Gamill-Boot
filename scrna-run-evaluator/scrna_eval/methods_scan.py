"""Static scan of a run's scripts, and classification of what they call against a tool catalogue.

Pure functions over ``{relpath: text}`` (the shape of ``RunBundle.scripts``): nothing here opens a
file from the run folder, and nothing is executed.

``scan_scripts`` lists imports and calls. Python is parsed with ``ast`` and every call name is
resolved through the file's import aliases (``sc.pp.scrublet`` -> ``scanpy.pp.scrublet``). R, shell
and Python files that do not parse are scanned with regular expressions and their records carry
``"approx": True``.

``classify`` maps the scan onto a catalogue (``scrna_eval/methods/scrna_default.json``): for every
analysis step, which catalogued tools the scripts show evidence of.

``evaluate_rules`` applies the catalogue's declarative rules (``order_rules``, ``arg_rules``,
``presence_rules``) to the scan. A rule is a ``violation`` only on evidence the scanner can
actually see: a regex-derived record, a non-literal argument or a ``**kwargs`` call gives
``undetermined``.

Limits, by design:

* Order is static. ``calls`` is sorted by (file, line); files sort lexically, so ``00_``, ``01_``
  prefixes give pipeline order, but within a file a function defined early and called late is
  ordered by where its body is written, not by when it runs. When the run has job logs,
  ``job_order`` / ``reorder_scan`` put the files in the order their jobs were submitted instead;
  order within a file stays line order.
* ``loop_depth`` is lexical and recorded for Python parsed with ``ast`` only: a call in a function
  that is itself called from a loop has depth 0, and R, shell and regex-scanned Python records
  carry no ``loop_depth`` at all (unknown, not 0).
* Only names bound by ``import`` are resolved. A method call on an object (``adata.obs.groupby``,
  ``dds.deseq2``) keeps ``name == raw`` and carries ``"resolved": False``; a call on an expression
  is written ``<expr>.method``. Such a call is matched only by catalogue patterns that begin with
  ``*`` (a suffix glob, ``*.deseq2``), so a variable that happens to be named like a package
  (``louvain = adata.obs["louvain"]``) is not taken for the package.
* In ``.Rmd`` / ``.qmd`` files only the fenced ``{r}`` chunks are scanned; prose and chunks in
  other languages are not.
* Aliases are per file and ignore scope and reassignment.
* All strings in the result come from agent-written scripts: treat them as untrusted, and pass
  them through the run's redactor before they reach a report (shell records hold paths).
"""
from __future__ import annotations

import ast
from fnmatch import fnmatchcase
import json
import keyword
import math
from pathlib import Path
import re
import shlex
import sys

from .extractors import _match          # rule filters use the extractor filter syntax

DEFAULT_CATALOGUE = Path(__file__).resolve().parent / "methods" / "scrna_default.json"

STATUSES = ("accepted", "discouraged", "neutral")
LEVELS = ("warn", "fail")
RULE_TYPES = ("order", "arg", "presence")
RULE_STATUSES = ("ok", "violation", "not_applicable", "undetermined")
RULE_KEYS = {"order": "order_rules", "arg": "arg_rules", "presence": "presence_rules"}
MISSING_MODES = ("violation", "ok")
AFTER_MATCH = ("first", "any")
FILTER_OPS = ("eq", "ne", "in", "startswith", "regex")
ORDER_BASIS = "static line order within lexically sorted scripts"
ORDER_BASIS_JOBS = "job order"
STR_CAP = 200          # longest string kept in a record
SEQ_CAP = 50           # most items kept from a literal list/tuple/dict keyword value
EVIDENCE_CAP = 10      # most evidence rows kept per tool by classify (n_evidence has the total)
EXPR = "<expr>"

_PY_EXT = (".py",)
_R_EXT = (".r", ".rmd", ".qmd")
_RMD_EXT = (".rmd", ".qmd")
_SH_EXT = (".sh", ".bash", ".slurm", ".sbatch")


def language_of(relpath: str) -> str:
    """``python``, ``r``, ``shell`` or ``other``, from the file extension."""
    low = relpath.lower()
    if low.endswith(_PY_EXT):
        return "python"
    if low.endswith(_R_EXT):
        return "r"
    if low.endswith(_SH_EXT):
        return "shell"
    return "other"


def _safe(s: str) -> str:
    """``s`` with anything UTF-8 cannot encode (a lone surrogate, ``"\\ud800"``) replaced by ``?``.

    A script can hold such a string in a literal; kept as it is, it would pass ``json.dumps`` and
    then abort the report's UTF-8 file write.
    """
    try:
        s.encode("utf-8")
        return s
    except UnicodeEncodeError:
        return s.encode("utf-8", "replace").decode("utf-8")


def _cap(s: str) -> str:
    """The one place a kept string is capped (``STR_CAP``) and made safe to encode (``_safe``)."""
    return _safe(s if len(s) <= STR_CAP else s[:STR_CAP])


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


# --- Python, ast ----------------------------------------------------------------------------------

def _jsonable(v):
    """A literal as a JSON-safe value, or EXPR if it has no faithful JSON form."""
    if v is None or isinstance(v, bool):
        return v
    if isinstance(v, int):
        return v if abs(v) < 2 ** 63 else EXPR
    if isinstance(v, float):
        return v if math.isfinite(v) else EXPR
    if isinstance(v, str):
        return _cap(v)
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v[:SEQ_CAP]]
    if isinstance(v, dict):
        return {_cap(str(k)): _jsonable(x) for k, x in list(v.items())[:SEQ_CAP]}
    return EXPR


def _literal(node: ast.AST):
    try:
        return _jsonable(ast.literal_eval(node))
    except Exception:  # noqa: BLE001 - not a literal (or too deep): only the fact matters
        return EXPR


def _dotted(node: ast.AST) -> tuple[str | None, bool]:
    """(name as written, rooted at a plain name). ``(None, False)`` if the callee has no name."""
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts)), True
    if not parts:
        return None, False
    parts.append(EXPR)
    return ".".join(reversed(parts)), False


def _resolve(raw: str, aliases: dict[str, str]) -> str:
    head, sep, rest = raw.partition(".")
    target = aliases.get(head)
    if target is None:
        return raw
    return target + sep + rest


def _opt_cap(s):
    return _cap(s) if isinstance(s, str) else s


def _import_record(relpath, line, module, name, alias, approx=False) -> dict:
    rec = {"file": relpath, "line": line, "kind": "import", "module": _opt_cap(module),
           "name": _opt_cap(name), "alias": _opt_cap(alias)}
    if approx:
        rec["approx"] = True
    return rec


_COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _loop_depths(tree: ast.AST) -> dict[int, int]:
    """``{id(call node): number of enclosing loops}`` for every ``ast.Call`` under ``tree``.

    A loop is a ``for`` / ``async for`` / ``while`` statement or a comprehension. Only what runs
    once per iteration counts: the body of a ``for`` (not its iterable or its ``else``), the test
    and body of a ``while``, and everything in a comprehension except the first iterable. The
    count is lexical: it does not reset at a ``def`` or ``lambda`` written inside a loop, and it
    knows nothing of a function that is called from a loop.
    """
    depths: dict[int, int] = {}
    stack: list[tuple[ast.AST, int]] = [(tree, 0)]
    while stack:
        node, depth = stack.pop()
        if isinstance(node, ast.Call):
            depths[id(node)] = depth
        once: list[ast.AST] = []
        inner = depth
        if isinstance(node, (ast.For, ast.AsyncFor)):
            once, inner = [node.target, node.iter, *node.orelse], depth + 1
        elif isinstance(node, ast.While):
            once, inner = list(node.orelse), depth + 1
        elif isinstance(node, _COMPREHENSIONS):
            first = node.generators[0]
            stack.append((first.iter, depth))
            stack.extend((n, depth + 1) for n in (first.target, *first.ifs))
            stack.extend((c, depth + 1) for c in ast.iter_child_nodes(node) if c is not first)
            continue
        once_ids = {id(n) for n in once}
        stack.extend((c, depth if id(c) in once_ids else inner) for c in ast.iter_child_nodes(node))
    return depths


def _scan_python_ast(relpath: str, text: str) -> tuple[list[dict], list[dict]]:
    tree = ast.parse(text)
    nodes = list(ast.walk(tree))
    depths = _loop_depths(tree)
    imports: list[dict] = []
    aliases: dict[str, str] = {}
    for node in nodes:
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.asname:
                    aliases[a.asname] = a.name
                    bound = a.asname
                else:
                    bound = a.name.split(".")[0]
                    aliases[bound] = bound
                imports.append(_import_record(relpath, node.lineno, a.name, None, bound))
        elif isinstance(node, ast.ImportFrom):
            module = "." * node.level + (node.module or "")
            for a in node.names:
                if a.name == "*":
                    imports.append(_import_record(relpath, node.lineno, module, "*", None))
                    continue
                bound = a.asname or a.name
                aliases[bound] = module + ("" if module.endswith(".") or not module else ".") + a.name
                imports.append(_import_record(relpath, node.lineno, module, a.name, bound))
    calls: list[tuple[int, int, dict]] = []
    for node in nodes:
        if not isinstance(node, ast.Call):
            continue
        raw, rooted = _dotted(node.func)
        if raw is None:
            continue
        kwargs = {}
        for kw in node.keywords:
            kwargs["**" if kw.arg is None else _cap(kw.arg)] = EXPR if kw.arg is None else _literal(kw.value)
        resolved = rooted and raw.partition(".")[0] in aliases
        calls.append((node.lineno, node.col_offset, {
            "file": relpath, "line": node.lineno,
            "name": _cap(_resolve(raw, aliases) if resolved else raw), "raw": _cap(raw),
            "kwargs": kwargs, "n_args": len(node.args), "resolved": resolved,
            "loop_depth": depths.get(id(node), 0),
        }))
    calls.sort(key=lambda t: t[:2])
    return imports, [c for _, _, c in calls]


# --- regex scans ----------------------------------------------------------------------------------

def _approx_call(relpath: str, line: int, name: str, raw: str, **extra) -> dict:
    return {"file": relpath, "line": line, "name": _cap(name), "raw": _cap(raw), "kwargs": {},
            "n_args": None, "approx": True, **extra}


def _strip_comment(line: str) -> str:
    """Drop a trailing ``# ...``. Naive: a ``#`` inside a string also cuts the line."""
    return line.split("#", 1)[0]


_PY_IMPORT = re.compile(r"^[ \t]*import[ \t]+([^\n#;]+)", re.M)
_PY_FROM = re.compile(r"^[ \t]*from[ \t]+(\.*[\w.]*)[ \t]+import[ \t]+(\([^)]*\)|[^\n#;]+)", re.M)
_PY_CALL = re.compile(r"(?<![\w.])([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\s*\(")
_PY_DEF = re.compile(r"^\s*(?:async\s+)?(?:def|class)\s")
_IDENT = re.compile(r"[A-Za-z_]\w*$")
_MODULE = re.compile(r"[A-Za-z_][\w.]*$")


def _scan_python_regex(relpath: str, text: str) -> tuple[list[dict], list[dict]]:
    imports: list[dict] = []
    aliases: dict[str, str] = {}
    for m in _PY_IMPORT.finditer(text):
        line = _line_of(text, m.start())
        for part in m.group(1).split(","):
            module, _, asname = (s.strip() for s in part.partition(" as "))
            if not _MODULE.match(module):
                continue
            bound = asname if _IDENT.match(asname or "") else module.split(".")[0]
            aliases[bound] = module if asname else bound
            imports.append(_import_record(relpath, line, module, None, bound, approx=True))
    for m in _PY_FROM.finditer(text):
        line = _line_of(text, m.start())
        module = m.group(1)
        for part in re.sub(r"#[^\n]*", "", m.group(2)).strip("()").split(","):
            name, _, asname = (s.strip() for s in part.strip().partition(" as "))
            if name == "*":
                imports.append(_import_record(relpath, line, module, "*", None, approx=True))
                continue
            if not _IDENT.match(name):
                continue
            bound = asname if _IDENT.match(asname or "") else name
            aliases[bound] = module + ("" if module.endswith(".") or not module else ".") + name
            imports.append(_import_record(relpath, line, module, name, bound, approx=True))
    calls: list[dict] = []
    for i, line in enumerate(text.splitlines(), 1):
        if _PY_DEF.match(line):
            continue
        for m in _PY_CALL.finditer(_strip_comment(line)):
            raw = m.group(1)
            if keyword.iskeyword(raw.split(".")[0]):
                continue
            calls.append(_approx_call(relpath, i, _resolve(raw, aliases), raw))
    return imports, calls


_R_LIBRARY = re.compile(r"\b(?:library|require|requireNamespace|loadNamespace)\s*\(\s*[\"']?([A-Za-z][\w.]*)[\"']?")
_R_NS_CALL = re.compile(r"(?<![\w.:])([A-Za-z][\w.]*):::?([A-Za-z.][\w.]*)\s*\(")
_R_BARE_CALL = re.compile(r"(?<![\w.:$@])([A-Za-z.][\w.]*)\s*\(")
_R_SKIP = frozenset({"library", "require", "requireNamespace", "loadNamespace", "function", "if", "for",
                     "while", "repeat", "return", "switch"})


_RMD_OPEN = re.compile(r"^\s*(`{3,})\s*\{\s*[rR]\b[^}]*\}\s*$")
_RMD_CLOSE = re.compile(r"^\s*(`{3,})\s*$")


def _rmd_code(text: str) -> str:
    """An R Markdown / Quarto document with every line outside a fenced ``{r}`` chunk blanked.

    Line numbers are kept. An unclosed chunk runs to the end of the file.
    """
    out: list[str] = []
    fence = 0                             # backticks of the open chunk's fence, 0 outside a chunk
    for line in text.splitlines():
        if fence:
            m = _RMD_CLOSE.match(line)
            if m and len(m.group(1)) >= fence:
                fence = 0
                out.append("")
            else:
                out.append(line)
            continue
        m = _RMD_OPEN.match(line)
        if m:
            fence = len(m.group(1))
        out.append("")
    return "\n".join(out)


def _scan_r(relpath: str, text: str) -> tuple[list[dict], list[dict]]:
    """``library(x)`` / ``require(x)`` as imports; ``pkg::fn(`` and bare ``fn(`` as calls.

    For ``.Rmd`` / ``.qmd`` only the fenced ``{r}`` chunks are read (``_rmd_code``).
    """
    if relpath.lower().endswith(_RMD_EXT):
        text = _rmd_code(text)
    imports: list[dict] = []
    calls: list[tuple[int, int, dict]] = []
    for i, full in enumerate(text.splitlines(), 1):
        line = _strip_comment(full)
        for m in _R_LIBRARY.finditer(line):
            imports.append({"file": relpath, "line": i, "kind": "library", "module": _cap(m.group(1)),
                            "name": None, "alias": None, "approx": True})
        for m in _R_NS_CALL.finditer(line):
            name = f"{m.group(1)}::{m.group(2)}"
            calls.append((i, m.start(), _approx_call(relpath, i, name, name)))
        for m in _R_BARE_CALL.finditer(line):
            if m.group(1) in _R_SKIP:
                continue
            calls.append((i, m.start(), _approx_call(relpath, i, m.group(1), m.group(1))))
    calls.sort(key=lambda t: t[:2])
    return imports, [c for _, _, c in calls]


_SH_COMMAND = re.compile(r"(?:python[\d.]*|Rscript|sbatch)$")
_SH_TARGET = re.compile(r"\.(?:py|R|r|Rmd|sh|sbatch|slurm)$")
_SH_ASSIGN = re.compile(r"([A-Za-z_]\w*)=(.+?);?$")
_SH_VAR = re.compile(r"\$(?:\{([A-Za-z_]\w*)\}|([A-Za-z_]\w*))$")


def _scan_shell(relpath: str, text: str) -> list[dict]:
    """``python`` / ``Rscript`` / ``sbatch`` invocations only; ``target`` is the script argument.

    A variable assigned one of those commands earlier in the file (``PY=env/.venv/bin/python``)
    counts as that command where it is used as a whole word (``$PY scripts/01.py``).
    """
    calls: list[dict] = []
    commands: dict[str, str] = {}             # shell variable -> base name of the command it holds
    for i, line in enumerate(text.splitlines(), 1):
        try:
            tokens = shlex.split(line, comments=True)
        except ValueError:
            tokens = _strip_comment(line).split()
        for j, tok in enumerate(tokens):
            base = tok.rsplit("/", 1)[-1]
            assign = _SH_ASSIGN.match(tok)
            if assign:
                value = assign.group(2).rsplit("/", 1)[-1]
                if _SH_COMMAND.match(value):
                    commands[assign.group(1)] = value
                else:
                    commands.pop(assign.group(1), None)
                continue
            var = _SH_VAR.match(tok)
            if var:
                base = commands.get(var.group(1) or var.group(2), "")
            if not _SH_COMMAND.match(base):
                continue
            target = next((t for t in tokens[j + 1:] if _SH_TARGET.search(t)), None)
            calls.append(_approx_call(relpath, i, "python" if base.startswith("python") else base, tok,
                                      target=_cap(target) if target else None))
    return calls


# --- scan -----------------------------------------------------------------------------------------

def scan_scripts(scripts: dict[str, str]) -> dict:
    """Scan ``{relpath: text}``. Never raises.

    Returns ``{"files": [...], "imports": [...], "calls": [...], "unparsed": {relpath: reason}}``.

    * ``files``: ``{"file", "language" (python/r/shell/other), "parser" (ast/regex/none)}``, sorted.
    * ``imports``: ``{"file", "line", "kind" ("import"/"library"), "module", "name", "alias"}``;
      ``name`` is the imported member for ``from module import name`` and ``alias`` the local name
      it is bound to. R ``library(x)`` records have ``kind="library"`` and ``"approx": True``.
    * ``calls``: ``{"file", "line", "name" (resolved), "raw" (as written), "kwargs", "n_args",
      "resolved", "loop_depth"}``. ``kwargs`` values are literals, or ``"<expr>"`` for anything
      that is not one (``**kw`` is stored under the key ``"**"``). ``resolved`` says whether the
      root name was bound by an ``import`` in that file (see ``call_matches``). ``loop_depth`` is
      the number of ``for`` / ``while`` loops and comprehensions the call is written inside
      (``_loop_depths``). Regex records have ``kwargs={}``, ``n_args=None``, ``"approx": True`` and
      neither ``resolved`` nor ``loop_depth``; shell records also have ``"target"``.
    * ``unparsed``: files that could not be read as their language, with the reason. A Python file
      with a syntax error is listed here and scanned by regex instead.

    ``imports`` and ``calls`` are sorted by (file, line). Every string kept is at most ``STR_CAP``
    characters and can be encoded as UTF-8 (``_cap``); file names are made encodable, not capped.
    """
    out = {"files": [], "imports": [], "calls": [], "unparsed": {}}
    for relpath in sorted(scripts or {}, key=str):
        text = scripts[relpath]
        relpath = _safe(str(relpath))
        lang = language_of(relpath)
        parser = "none"
        imports: list[dict] = []
        calls: list[dict] = []
        try:
            if not isinstance(text, str):
                raise TypeError(f"expected text, got {type(text).__name__}")
            if lang == "python":
                try:
                    imports, calls = _scan_python_ast(relpath, text)
                    parser = "ast"
                except (SyntaxError, ValueError, RecursionError, MemoryError) as exc:
                    where = f" at line {exc.lineno}" if getattr(exc, "lineno", None) else ""
                    msg = getattr(exc, "msg", None) or str(exc) or type(exc).__name__
                    out["unparsed"][relpath] = _cap(f"{type(exc).__name__}{where}: {msg}")
                    imports, calls = _scan_python_regex(relpath, text)
                    parser = "regex"
            elif lang == "r":
                imports, calls = _scan_r(relpath, text)
                parser = "regex"
            elif lang == "shell":
                calls = _scan_shell(relpath, text)
                parser = "regex"
            elif relpath.lower().endswith(".ipynb"):
                out["unparsed"][relpath] = "notebooks are not scanned"
        except Exception as exc:  # noqa: BLE001 - the scanner must never take a check down
            out["unparsed"][relpath] = _cap(f"{type(exc).__name__}: {exc}")
            imports, calls, parser = [], [], "none"
        out["files"].append({"file": relpath, "language": lang, "parser": parser})
        out["imports"].extend(sorted(imports, key=lambda rec: rec["line"]))
        out["calls"].extend(calls)
    return out


# --- job order ------------------------------------------------------------------------------------

def job_order(scan: dict, job_logs) -> dict | None:
    """Order the scanned files by the SLURM job that last ran them, or None to keep static order.

    ``job_logs`` is ``RunBundle.job_logs``: ``[{"path", "script", "job_id"}]`` parsed from the names
    ``logs/<script>_<jobid>.out``; the logs themselves are never read here. Job IDs are compared as
    integers, so a higher ID means a later submission.

    * A file whose stem equals a log's ``script`` is placed at its **last** (highest) job: the run
      that produced the outputs the write-up rests on. Earlier attempts are ignored.
    * A file with no log of its own that a shell script with a job log invokes (a ``python`` /
      ``Rscript`` / ``sbatch`` record whose ``target`` has the same base name) is placed at that
      wrapper's last job, ordered within it by the invoking line. A file with both takes whichever
      job is later.
    * Any other file (an imported helper module, a submit wrapper) is ``unplaced``: it keeps its
      place by name, straight after the last placed file that sorts before it (or first of all).

    Returns ``{"files": [relpath, ...] in job order, "scripts": [{"file", "job_id", "via"}, ...] in
    the same order, "unplaced": [relpath, ...]}``; ``via`` is ``"job log"``, ``"wrapper <relpath>"``
    or None (unplaced, ``job_id`` None). None when there are no job logs or no file can be placed.
    Whether a job succeeded is not considered.
    """
    last: dict[str, int] = {}
    for log in job_logs or []:
        try:
            script, job_id = str(log["script"]), int(log["job_id"])
        except (KeyError, TypeError, ValueError):
            continue
        last[script] = max(job_id, last.get(script, job_id))
    files = [f["file"] for f in scan.get("files", [])]
    placed: dict[str, tuple[int, int, str]] = {}      # file -> (job id, line in the wrapper, via)
    for f in files:
        job_id = last.get(Path(f).stem)
        if job_id is not None:
            placed[f] = (job_id, 0, "job log")
    by_name: dict[str, list[str]] = {}
    for f in files:
        by_name.setdefault(f.rsplit("/", 1)[-1], []).append(f)
    for call in scan.get("calls", []):
        target, wrapper = call.get("target"), call["file"]
        job_id = last.get(Path(wrapper).stem)
        if not target or job_id is None:
            continue
        for f in by_name.get(str(target).rsplit("/", 1)[-1], []):
            key = (job_id, call["line"])
            if f != wrapper and (f not in placed or key > placed[f][:2]):
                placed[f] = (*key, f"wrapper {wrapper}")
    if not placed:
        return None
    keys: dict[str, tuple] = {}
    anchor = (-1, 0, -1)
    for i, f in enumerate(files):
        if f in placed:
            anchor = (*placed[f][:2], i)
            keys[f] = (*anchor, 0, i)
        else:
            keys[f] = (*anchor, 1, i)
    ordered = sorted(files, key=keys.__getitem__)
    return {"files": ordered,
            "scripts": [{"file": f, "job_id": placed[f][0] if f in placed else None,
                         "via": placed[f][2] if f in placed else None} for f in ordered],
            "unplaced": [f for f in ordered if f not in placed]}


def reorder_scan(scan: dict, order: dict) -> dict:
    """A copy of ``scan`` whose ``calls`` follow ``order["files"]`` (from ``job_order``).

    Calls keep their line order within a file. A call from an unplaced file is copied with
    ``"unplaced": True``, which makes an out-of-order result resting on it ``undetermined``.
    ``scan`` itself is not changed.
    """
    rank = {f: i for i, f in enumerate(order["files"])}
    unplaced = set(order.get("unplaced", []))
    calls = [dict(c, unplaced=True) if c["file"] in unplaced else c for c in scan.get("calls", [])]
    calls.sort(key=lambda c: rank.get(c["file"], len(rank)))
    return dict(scan, calls=calls)


# --- catalogue ------------------------------------------------------------------------------------

def validate_catalogue(data, source: str = "catalogue") -> dict:
    """Check the catalogue shape; return it with the optional lists filled in. Raises ValueError."""
    def bad(msg: str):
        raise ValueError(f"{source}: {msg}")

    if not isinstance(data, dict):
        bad("top level must be an object")
    if not isinstance(data.get("catalogue"), str) or not data["catalogue"]:
        bad('"catalogue" must be a non-empty string (the catalogue name)')
    if not isinstance(data.get("version"), int) or isinstance(data.get("version"), bool):
        bad('"version" must be an integer')
    steps = data.get("steps")
    if not isinstance(steps, dict) or not steps:
        bad('"steps" must be a non-empty object')
    for step, spec in steps.items():
        if not isinstance(spec, dict):
            bad(f'step "{step}" must be an object')
        if not isinstance(spec.get("title"), str) or not spec["title"]:
            bad(f'step "{step}": "title" must be a non-empty string')
        tools = spec.get("tools")
        if not isinstance(tools, dict):
            bad(f'step "{step}": "tools" must be an object')
        for tool, t in tools.items():
            where = f'step "{step}", tool "{tool}"'
            if not isinstance(t, dict):
                bad(f"{where}: must be an object")
            match = t.get("match")
            if not isinstance(match, list) or not match \
                    or not all(isinstance(p, str) and p.strip() for p in match):
                bad(f'{where}: "match" must be a non-empty list of non-empty strings')
            if t.get("status") not in STATUSES:
                bad(f'{where}: "status" must be one of {", ".join(STATUSES)}')
            if "why" in t and not isinstance(t["why"], str):
                bad(f'{where}: "why" must be a string')
            if t["status"] == "discouraged" and not (t.get("why") or "").strip():
                bad(f'{where}: a discouraged tool needs a "why" sentence')
            if "level" in t and t["level"] not in LEVELS:
                bad(f'{where}: "level" must be one of {", ".join(LEVELS)}')
    out = dict(data)
    for key in ("order_rules", "arg_rules", "presence_rules", "ignore_packages"):
        value = out.get(key, [])
        if not isinstance(value, list):
            bad(f'"{key}" must be a list')
        out[key] = value
    if not all(isinstance(p, str) for p in out["ignore_packages"]):
        bad('"ignore_packages" must be a list of strings')
    _validate_rules(out, bad)
    return out


def _is_name(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_filter(flt, where: str, bad) -> None:
    """The extractor filter syntax: a scalar (equality), a list (membership) or one operator."""
    if isinstance(flt, dict):
        if len(flt) != 1 or next(iter(flt)) not in FILTER_OPS:
            bad(f"{where}: a filter object needs exactly one of {', '.join(FILTER_OPS)}")
        (op, arg), = flt.items()
        if op == "in" and not isinstance(arg, list):
            bad(f'{where}: "in" needs a list')
        if op == "regex":
            try:
                re.compile(str(arg))
            except re.error as exc:
                bad(f"{where}: bad regex ({exc})")
    elif flt is None:
        bad(f"{where}: a filter must not be null")


def _validate_rules(cat: dict, bad) -> None:
    seen: set[str] = set()
    for rtype, key in RULE_KEYS.items():
        for i, rule in enumerate(cat[key]):
            where = f'{key}[{i}]'
            if not isinstance(rule, dict):
                bad(f"{where}: must be an object")
            if not _is_name(rule.get("id")):
                bad(f'{where}: "id" must be a non-empty string')
            where = f'{key} "{rule["id"]}"'
            if rule["id"] in seen:
                bad(f"{where}: duplicate rule id")
            seen.add(rule["id"])
            if not _is_name(rule.get("description")):
                bad(f'{where}: "description" must be a non-empty string')
            if "level" in rule and rule["level"] not in LEVELS:
                bad(f'{where}: "level" must be one of {", ".join(LEVELS)}')
            if rtype == "order":
                for side in ("before", "after"):
                    if not _is_name(rule.get(side)):
                        bad(f'{where}: "{side}" must be a step name or a call glob')
                if "after_match" in rule and rule["after_match"] not in AFTER_MATCH:
                    bad(f'{where}: "after_match" must be one of {", ".join(AFTER_MATCH)}')
            elif rtype == "arg":
                for k in ("call", "kwarg"):
                    if not _is_name(rule.get(k)):
                        bad(f'{where}: "{k}" must be a non-empty string')
                if rule.get("missing") not in MISSING_MODES:
                    bad(f'{where}: "missing" must be one of {", ".join(MISSING_MODES)}')
                if "expect" in rule:
                    _validate_filter(rule["expect"], f'{where}, "expect"', bad)
                when = rule.get("when", {})
                if not isinstance(when, dict) or not all(_is_name(k) for k in when):
                    bad(f'{where}: "when" must be an object {{kwarg: filter}}')
                for k, flt in when.items():
                    _validate_filter(flt, f'{where}, "when" {k}', bad)
                if "when_step" in rule and rule["when_step"] not in cat["steps"]:
                    bad(f'{where}: "when_step" must be a step of this catalogue')
                if "positional_ok" in rule:
                    n_pos = rule["positional_ok"]
                    if not isinstance(n_pos, int) or isinstance(n_pos, bool) or n_pos < 0:
                        bad(f'{where}: "positional_ok" must be a non-negative integer')
                if "loop_ok" in rule and not isinstance(rule["loop_ok"], bool):
                    bad(f'{where}: "loop_ok" must be true or false')
            else:
                calls = rule.get("any_call", [])
                kwargs = rule.get("or_kwarg", [])
                kwargs = [kwargs] if isinstance(kwargs, str) else kwargs
                if not isinstance(calls, list) or not all(_is_name(c) for c in calls):
                    bad(f'{where}: "any_call" must be a list of call globs')
                if not isinstance(kwargs, list) or not all(_is_name(k) for k in kwargs):
                    bad(f'{where}: "or_kwarg" must be a keyword name or a list of them')
                if not calls and not kwargs:
                    bad(f'{where}: needs "any_call" or "or_kwarg"')


def load_catalogue(path=DEFAULT_CATALOGUE) -> dict:
    """Read and validate a catalogue file. Raises ValueError (also for a missing or bad file)."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ValueError(f"{path.name}: cannot read catalogue ({exc.strerror or exc})") from None
    except ValueError as exc:
        raise ValueError(f"{path.name}: not valid JSON ({exc})") from None
    return validate_catalogue(data, path.name)


# --- classification -------------------------------------------------------------------------------

_GLOB = re.compile(r"[*?\[]")


def _import_full(rec: dict) -> str:
    module, name = rec.get("module") or "", rec.get("name")
    if name and name != "*":
        return module + ("" if module.endswith(".") or not module else ".") + name
    return module


def call_matches(call: dict, pattern: str) -> bool:
    """True if a call record matches a call glob (``fnmatch`` against the resolved name).

    A call parsed with ``ast`` whose root name was not bound by an import (``"resolved": False``:
    a method on a variable, a local function) is matched only by a pattern that begins with ``*``.
    Otherwise ``louvain.value_counts()`` on a variable named ``louvain`` would match ``louvain.*``.
    Regex-derived (``approx``) records, and records with no ``resolved`` key, match any pattern.
    """
    if not call.get("approx") and call.get("resolved") is False and not pattern.startswith("*"):
        return False
    return fnmatchcase(call.get("name", ""), pattern)


def _under(value: str, pattern: str) -> bool:
    """True if ``value`` is ``pattern`` (a glob) or a submodule/member of it."""
    return fnmatchcase(value, pattern) or fnmatchcase(value, pattern + ".*")


def _pattern_package(pattern: str) -> str | None:
    """The top-level package a pattern names, or None (bare function names, leading globs)."""
    prefix, sep, rest = pattern.partition(":")
    if sep and prefix in ("import", "library") and not rest.startswith(":"):
        body, qualified = rest, True
    else:
        body, qualified = pattern, "::" in pattern or "." in pattern
    head = re.split(r"::|\.", body, maxsplit=1)[0]
    if not qualified or not head or _GLOB.search(head):
        return None
    return head


def _packages(scan: dict) -> dict[str, None]:
    """Top-level packages the scripts import (Python and R) or call through ``pkg::``, in order."""
    local = {Path(f["file"]).stem for f in scan.get("files", [])}
    found: dict[str, None] = {}
    for rec in scan.get("imports", []):
        module = rec.get("module") or ""
        if module.startswith("."):
            continue                      # relative import: the run's own code
        top = module.split(".")[0]
        if top and not (rec.get("kind") == "import" and top in local):
            found[top] = None
    for call in scan.get("calls", []):
        if call.get("approx") and "::" in call.get("name", ""):
            found[call["name"].split("::")[0]] = None
    return found


def classify(scan: dict, catalogue: dict) -> dict:
    """Map a scan onto a catalogue.

    Returns ``{"steps": {step: {"title", "found", "tools": [...]}}, "unclassified_packages": [...]}``
    with steps in catalogue order. Each tool that has evidence is
    ``{"tool", "status", "why"?, "level"?, "import_only", "n_evidence", "evidence": [...]}`` and
    each evidence row ``{"file", "line", "name", "kind" ("call"/"import"), "approx"?}``, sorted by
    (file, line) and capped at ``EVIDENCE_CAP`` rows. ``import_only`` is true when a tool was
    imported or loaded but no call to it was seen.

    A ``match`` pattern is an ``fnmatch`` glob against the resolved call name (``call_matches``:
    an unresolved call is matched only by a pattern beginning with ``*``), or
    ``import:<module>`` (a Python import of that module or anything under it) or
    ``library:<pkg>`` (an R ``library``/``require``).

    ``unclassified_packages``: imported top-level packages that no catalogue pattern names, minus
    the catalogue's ``ignore_packages``, the standard library and the run's own script modules.
    """
    calls = scan.get("calls", [])
    imports = scan.get("imports", [])
    steps: dict[str, dict] = {}
    known: set[str] = set()
    for step, spec in catalogue["steps"].items():
        tools = []
        for tool, t in spec["tools"].items():
            evidence: list[dict] = []
            for pattern in t["match"]:
                pkg = _pattern_package(pattern)
                if pkg:
                    known.add(pkg)
                if pattern.startswith("import:"):
                    want = pattern[len("import:"):]
                    for rec in imports:
                        if rec.get("kind") == "import" and _under(_import_full(rec), want):
                            evidence.append(_evidence(rec, "import:" + _import_full(rec), "import"))
                elif pattern.startswith("library:"):
                    want = pattern[len("library:"):]
                    for rec in imports:
                        if rec.get("kind") == "library" and fnmatchcase(rec.get("module") or "", want):
                            evidence.append(_evidence(rec, "library:" + rec["module"], "import"))
                else:
                    for call in calls:
                        if call_matches(call, pattern):
                            evidence.append(_evidence(call, call["name"], "call"))
            if not evidence:
                continue
            unique = {(e["file"], e["line"], e["name"], e["kind"]): e for e in evidence}
            rows = sorted(unique.values(), key=lambda e: (e["file"], e["line"], e["kind"], e["name"]))
            entry = {"tool": tool, "status": t["status"]}
            if t.get("why"):
                entry["why"] = t["why"]
            if t.get("level"):
                entry["level"] = t["level"]
            entry["import_only"] = all(e["kind"] == "import" for e in rows)
            entry["n_evidence"] = len(rows)
            entry["evidence"] = rows[:EVIDENCE_CAP]
            tools.append(entry)
        steps[step] = {"title": spec["title"], "found": bool(tools), "tools": tools}
    ignore = set(catalogue.get("ignore_packages", [])) | set(sys.stdlib_module_names)
    unclassified = sorted(p for p in _packages(scan) if p not in known and p not in ignore)
    return {"steps": steps, "unclassified_packages": unclassified}


def _evidence(rec: dict, name: str, kind: str) -> dict:
    row = {"file": rec["file"], "line": rec["line"], "name": _cap(name), "kind": kind}
    if rec.get("approx"):
        row["approx"] = True
    return row


# --- rules ----------------------------------------------------------------------------------------

def _match_value(value, flt) -> bool:
    """Extractor filter semantics on a literal; a literal list matches when any item does."""
    if isinstance(value, list):
        return any(_match(v, flt) for v in value)
    return _match(value, flt)


def _show(value) -> str:
    return _cap(json.dumps(value, ensure_ascii=False, default=str))


def _call_row(call: dict, **extra) -> dict:
    row = {"file": call["file"], "line": call["line"], "name": call.get("name", "")}
    if call.get("approx"):
        row["approx"] = True
    row.update(extra)
    return row


def _rule_result(rule: dict, rtype: str, status: str, detail: str, evidence: list[dict]) -> dict:
    return {"id": rule["id"], "type": rtype, "status": status, "level": rule.get("level") or "warn",
            "description": rule["description"], "detail": detail, "evidence": evidence}


def _first_call(scan: dict, patterns: list[str], start: int = 0):
    """(index in ``scan["calls"]``, record) of the first call from ``start`` matching any pattern, or None."""
    calls = scan.get("calls", [])
    for i in range(start, len(calls)):
        if any(call_matches(calls[i], p) for p in patterns):
            return i, calls[i]
    return None


def _order_patterns(spec: str, catalogue: dict) -> list[str]:
    """The call globs of one side of an order rule: a step's call patterns, or the glob itself."""
    if spec in catalogue["steps"]:
        return [p for t in catalogue["steps"][spec]["tools"].values() for p in t["match"]
                if not p.startswith(("import:", "library:"))]
    return [spec]


def _order_side(spec: str, scan: dict, classification: dict, catalogue: dict):
    """(label, present, first call or None). A step is located by its calls, never by an import."""
    first = _first_call(scan, _order_patterns(spec, catalogue))
    if spec in catalogue["steps"]:
        found = bool(classification.get("steps", {}).get(spec, {}).get("found"))
        return f"step {spec}", found or first is not None, first
    return f"call {spec}", first is not None, first


def _eval_order(rule: dict, scan: dict, classification: dict, catalogue: dict) -> dict:
    sides = {k: _order_side(rule[k], scan, classification, catalogue) for k in ("before", "after")}
    absent = [label for label, present, _ in sides.values() if not present]
    if absent:
        return _rule_result(rule, "order", "not_applicable", "not found: " + ", ".join(absent), [])
    evidence = [_call_row(first[1], role=k) for k, (_, _, first) in sides.items() if first]
    unplaced = [label for label, _, first in sides.values() if first is None]
    if unplaced:
        return _rule_result(rule, "order", "undetermined",
                            "found only as an import, so its position is unknown: " + ", ".join(unplaced),
                            evidence)
    (b_label, _, (b_i, b_call)), (a_label, _, (a_i, a_call)) = sides["before"], sides["after"]
    where = (f"{b_label} first at {b_call['file']}:{b_call['line']}, "
             f"{a_label} first at {a_call['file']}:{a_call['line']}")
    if b_i < a_i:
        return _rule_result(rule, "order", "ok", where, evidence)
    if rule.get("after_match") == "any":
        later = _first_call(scan, _order_patterns(rule["after"], catalogue), b_i + 1)
        if later:
            where += f", and again after it at {later[1]['file']}:{later[1]['line']}"
            return _rule_result(rule, "order", "ok", where,
                                [_call_row(b_call, role="before"), _call_row(later[1], role="after")])
    if b_i == a_i:
        return _rule_result(rule, "order", "undetermined", "both sides match the same call; " + where, evidence)
    if b_call.get("approx") or a_call.get("approx"):
        return _rule_result(rule, "order", "undetermined",
                            "out of order, but on regex-derived positions; " + where, evidence)
    if b_call.get("unplaced") or a_call.get("unplaced"):
        return _rule_result(rule, "order", "undetermined",
                            "out of order, but a script with no job log is placed by its file name; " + where,
                            evidence)
    return _rule_result(rule, "order", "violation", where, evidence)


def _kwarg_state(call: dict, kwarg: str):
    """("value", v) | ("expr", None): passed, not a literal | ("missing", None) | ("unknown", None).

    ``unknown`` means the arguments cannot be seen (a regex-derived record, or a ``**kwargs`` call
    that does not name the keyword). A literal ``None`` counts as not passed.
    """
    if call.get("approx"):
        return "unknown", None
    kwargs = call.get("kwargs") or {}
    if kwarg in kwargs:
        value = kwargs[kwarg]
        if value == EXPR:
            return "expr", None
        return ("missing", None) if value is None else ("value", value)
    return ("unknown", None) if "**" in kwargs else ("missing", None)


def _eval_arg_call(rule: dict, call: dict) -> tuple[str, str] | None:
    """(status, note) for one matching call, or None when the rule's ``when`` excludes it."""
    unknown = []
    for kwarg, flt in (rule.get("when") or {}).items():
        state, value = _kwarg_state(call, kwarg)
        if state == "missing" or (state == "value" and not _match_value(value, flt)):
            return None
        if state != "value":
            unknown.append(kwarg)
    if unknown:
        why = "regex-derived record" if call.get("approx") else "not visible as a literal"
        return "undetermined", f"cannot tell whether the rule applies ({', '.join(unknown)}: {why})"
    kwarg = rule["kwarg"]
    state, value = _kwarg_state(call, kwarg)
    if state == "unknown":
        why = "regex-derived record" if call.get("approx") else "passed through **kwargs"
        return "undetermined", f"{kwarg}: arguments not visible ({why})"
    if state == "missing":
        n_args = call.get("n_args")
        if "positional_ok" in rule and kwarg not in (call.get("kwargs") or {}) \
                and isinstance(n_args, int) and n_args > rule["positional_ok"]:
            return "undetermined", (f"{kwarg} not passed by keyword, but the call has {n_args} positional "
                                    "arguments and one of them may be it")
        depth = call.get("loop_depth") or 0
        if rule.get("loop_ok") and rule["missing"] == "violation" and depth > 0:
            return "undetermined", (f"{kwarg} not passed, but the call is inside a loop (depth {depth}), "
                                    "which may do the same job one group at a time")
        return ("violation" if rule["missing"] == "violation" else "ok"), f"{kwarg} not passed"
    if "expect" not in rule:
        return "ok", f"{kwarg} passed" if state == "expr" else f"{kwarg}={_show(value)}"
    if state == "expr":
        return "undetermined", f"{kwarg} is not a literal"
    ok = _match_value(value, rule["expect"])
    return ("ok" if ok else "violation"), f"{kwarg}={_show(value)}"


def _eval_arg(rule: dict, scan: dict, classification: dict) -> dict:
    step = rule.get("when_step")
    if step and not classification.get("steps", {}).get(step, {}).get("found"):
        return _rule_result(rule, "arg", "not_applicable", f"step {step} not found", [])
    rows: dict[str, list[dict]] = {"violation": [], "undetermined": [], "ok": []}
    matched = 0
    for call in scan.get("calls", []):
        if not call_matches(call, rule["call"]):
            continue
        matched += 1
        outcome = _eval_arg_call(rule, call)
        if outcome:
            rows[outcome[0]].append(_call_row(call, status=outcome[0], note=outcome[1]))
    for status in ("violation", "undetermined", "ok"):
        if rows[status]:
            n = len(rows[status])
            return _rule_result(rule, "arg", status, f"{n} call{'' if n == 1 else 's'} {status}", rows[status])
    detail = f"no call matches {rule['call']}" if not matched else \
        f"{matched} call{'' if matched == 1 else 's'} to {rule['call']}, none meeting the rule's condition"
    return _rule_result(rule, "arg", "not_applicable", detail, [])


def _eval_presence(rule: dict, scan: dict, classification: dict) -> dict:
    if not any(s.get("found") for s in classification.get("steps", {}).values()):
        return _rule_result(rule, "presence", "not_applicable", "no catalogued tool found in the scripts", [])
    globs = rule.get("any_call") or []
    kwargs = rule.get("or_kwarg") or []
    kwargs = [kwargs] if isinstance(kwargs, str) else kwargs
    shell = {f["file"] for f in scan.get("files", []) if f.get("language") == "shell"}
    found: list[dict] = []
    unknown: list[dict] = []
    for call in scan.get("calls", []):
        if any(call_matches(call, g) for g in globs):
            found.append(_call_row(call, note="call"))
            continue
        if call["file"] in shell:
            continue
        if call.get("approx"):
            if not unknown or unknown[-1]["file"] != call["file"]:
                unknown.append(_call_row(call, note="regex-derived records: keyword arguments not visible"))
            continue
        for kwarg in kwargs:
            state, value = _kwarg_state(call, kwarg)
            if state == "value":
                found.append(_call_row(call, note=f"{kwarg}={_show(value)}"))
            elif state == "expr":
                unknown.append(_call_row(call, note=f"{kwarg} is not a literal"))
            elif state == "unknown":
                unknown.append(_call_row(call, note="arguments passed through **kwargs"))
                break
    if found:
        return _rule_result(rule, "presence", "ok", f"{len(found)} occurrence{'' if len(found) == 1 else 's'}", found)
    if unknown:
        return _rule_result(rule, "presence", "undetermined", "no literal occurrence; some arguments are not visible", unknown)
    return _rule_result(rule, "presence", "violation", "no occurrence found", [])


def evaluate_rules(scan: dict, classification: dict, catalogue: dict) -> list[dict]:
    """Apply the catalogue's rules. Returns one row per rule, order rules first, then arg, then presence.

    Each row is ``{"id", "type" (order/arg/presence), "status" (ok/violation/not_applicable/
    undetermined), "level" (the rule's, default warn), "description", "detail", "evidence"}``.
    Evidence rows are ``{"file", "line", "name"[, "approx"]}`` plus ``role`` (before/after) for an
    order rule and ``status`` / ``note`` for an arg or presence rule. Evidence is not capped here.

    All call globs are matched with ``call_matches``.

    * order: holds when the first call of ``before`` precedes the first call of ``after`` in scan
      order (``ORDER_BASIS``); with ``"after_match": "any"`` it also holds when any call of
      ``after`` follows the first call of ``before``. A side is a catalogue step name (any call
      pattern of any of its tools) or else a call glob. Either side absent: ``not_applicable``. A step known only from an
      import, or an out-of-order result that rests on a regex-derived record or (under job order)
      on a script with no job log (``"unplaced"``, see ``reorder_scan``): ``undetermined``.
    * arg: for every call matching ``call`` whose ``when`` keywords all match, ``kwarg`` must be
      passed (and match ``expect`` if given); a missing keyword follows ``missing``. Keywords that
      cannot be seen give ``undetermined``. The rule is a ``violation`` if any call is, else
      ``undetermined`` if any call is, else ``ok``; with no applicable call (or ``when_step`` not
      found) it is ``not_applicable``. Positional arguments are not inspected: a keyword that is
      absent counts as not passed, unless the rule gives ``positional_ok`` (the number of
      positional arguments up to which ``kwarg`` cannot have been passed positionally) and the
      call has more positional arguments than that, which gives ``undetermined``. With
      ``"loop_ok": true`` a missing keyword on a call written inside a loop (``loop_depth`` > 0)
      is ``undetermined`` instead of a violation: the loop may do per group what the keyword does.
    * presence: ``ok`` when any call matches ``any_call`` or passes a literal, non-null ``or_kwarg``;
      ``not_applicable`` when the scripts use no catalogued tool at all.
    """
    out = [_eval_order(r, scan, classification, catalogue) for r in catalogue.get("order_rules", [])]
    out += [_eval_arg(r, scan, classification) for r in catalogue.get("arg_rules", [])]
    out += [_eval_presence(r, scan, classification) for r in catalogue.get("presence_rules", [])]
    return out
