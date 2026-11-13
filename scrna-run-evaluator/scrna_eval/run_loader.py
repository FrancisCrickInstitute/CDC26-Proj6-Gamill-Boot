"""Run folder -> RunBundle.

Two named layouts (``LAYOUTS``) describe what a run folder holds:

- ``v2`` (the documented format): ``report.html``, ``decision_log.md``,
  ``actions_reasons_log.txt``, ``tables/``, ``figures/``, ``objects/``, ``scripts/``,
  ``logs/<script>_<jobid>.out``, ``env/*.lock.*``.
- ``v1`` (older runs): ``analysis.md``, ``outputs/``, ``scripts/``, env files at the top level,
  ``logs/*.jsonl`` and an optional ``results_manifest.json``.

Any part may be missing; checks that need a missing file report ``skipped``. ``looks_like_run``
tells whether a folder has any of them at all. ``resolve_layout`` picks the layout from the
config's ``layout`` key, or by looking at the folder.

The folder is written by the agent under evaluation, so nothing in it is trusted:

- ``objects/`` and ``figures/`` are listed with sizes only and nothing below a subdirectory of
  ``env/`` is walked (``prune``); a path inside a pruned directory cannot be read at all;
- files matching the layout's ``restricted`` patterns (the held-out author labels and anything
  derived from them) cannot be read, wherever they are; in a table directory they are listed
  and sized;
- tables above ``max_table_bytes`` (for ``.gz``: by uncompressed size) are indexed with their
  header only; scripts above ``max_script_bytes`` are not read;
- a symbolic link is judged by its target as well: one that points into a pruned directory, at a
  restricted file, outside the run folder or nowhere is never read or hashed;
- embedded payloads (``data:`` URIs, long base64 runs) are removed from the write-up, the
  documents and the scripts as they are loaded (``html_text.strip_payloads``).

What the loader declined to read is recorded in ``RunBundle.skipped_files``; ``load_run`` does
not raise because of what the folder contains.

The loader never reads ``refs/``. Everything below ``.claude/``, ``.nemo/``, ``__MACOSX`` and any
``.DS_Store`` is ignored (``.nemo/guard-state.json`` is read only to record registered dirs).
"""
from __future__ import annotations

import copy
import csv
from dataclasses import dataclass, field
import fnmatch
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import posixpath
import re
import zlib

from .html_text import html_to_text, sources_in_text, strip_payloads
from .registry import MissingInput

IGNORED_NAMES = {".DS_Store", "__MACOSX", ".claude", ".nemo", "__pycache__", ".git", ".venv"}
TABLE_SUFFIXES = (".csv", ".tsv", ".csv.gz", ".tsv.gz", ".txt")
ENV_FILES = ("pyproject.toml", "uv.lock", "env.def",
             "requirements.frozen.txt", "requirements-frozen.txt", "requirements.txt")
MANIFEST_NAME = "results_manifest.json"
_SESSION_RE = re.compile(r"claude-session-([0-9a-fA-F-]{8,})\.jsonl$")
_JOB_LOG_RE = re.compile(r"^(?P<script>.+)_(?P<job_id>\d+)\.out$")
CODE_SUFFIXES = (".py", ".r", ".sh", ".rmd", ".qmd", ".ipynb", ".nf", ".smk", ".jl", ".pl")
HEADER_BYTES = 65536          # most that is read (and decompressed) to get a large table's header
# Held-out labels and tables derived from them. Matched without regard to case against the
# relative path and against the file name, so a copy in any directory is covered.
RESTRICTED_DEFAULT = ["heldout_*", "*posthoc*"]
REFUSED_RESTRICTED = "restricted file, listed but never read"
REFUSED_PRUNED = "pruned directory, never read"

# What a run folder of each named layout holds. Every key can be overridden from the config:
# "layout": {"base": "v2", "max_table_bytes": 500000}.
LAYOUTS = {
    "v1": {
        "report": "analysis.md",
        "report_format": "md",                 # "md": used as is; "html": converted to text
        "documents": {},                       # name -> file, extra claim sources
        "table_dirs": ["outputs"],
        "max_table_bytes": None,               # larger tables are indexed, not loaded
        "max_script_bytes": 2_000_000,         # larger files under scripts/ are not read
        "restricted": list(RESTRICTED_DEFAULT),  # fnmatch patterns (path or file name): never read
        "listed_dirs": {},                     # bundle field -> dir listed with sizes only
        "prune": ["objects", "env/*"],         # fnmatch patterns of dirs: never walked or read
        "env_dir": None,                       # top-level files of this dir join bundle.env
        "env_expected": ["pyproject.toml", "uv.lock"],
        "expects_manifest": True,
    },
    "v2": {
        "report": "report.html",
        "report_format": "html",
        "documents": {"decision_log": "decision_log.md", "actions_log": "actions_reasons_log.txt"},
        "table_dirs": ["tables"],
        "max_table_bytes": 2_000_000,
        "max_script_bytes": 2_000_000,
        "restricted": list(RESTRICTED_DEFAULT),
        "listed_dirs": {"figures": "figures", "objects": "objects"},
        "prune": ["objects", "figures", "env/*"],
        "env_dir": "env",
        "env_expected": ["env/python_requirements.lock.txt", "env/R_packages.lock.tsv"],
        "expects_manifest": False,
    },
}


def resolve_layout(cfg: dict | str | None, root: Path | str, report_md: str | None = None) -> dict:
    """The layout dict (a copy, with ``name``) for a run folder.

    ``cfg`` is the evaluation config, or its ``layout`` value directly: a layout name, or a dict
    of overrides with an optional ``base`` name. With no ``layout`` the folder decides
    (``detect_layout``). ``report_md`` (the config's ``report_md`` key) overrides the write-up
    file name. Raises ``ValueError`` on an unknown name or key."""
    spec = cfg.get("layout") if isinstance(cfg, dict) and ("layout" in cfg or "schema_version" in cfg
                                                           or "self_checks" in cfg) else cfg
    root = Path(root)
    overrides = {}
    if isinstance(spec, dict):
        overrides = {k: v for k, v in spec.items() if k not in ("base", "name")}
        spec = spec.get("base") or spec.get("name")
    if spec is None:
        spec = detect_layout(root)
    if spec not in LAYOUTS:
        raise ValueError(f"unknown layout {spec!r} (known: {', '.join(sorted(LAYOUTS))})")
    layout = copy.deepcopy(LAYOUTS[spec])
    unknown = sorted(set(overrides) - set(layout))
    if unknown:
        raise ValueError(f"unknown layout key(s): {', '.join(unknown)}")
    layout.update(copy.deepcopy(overrides))
    layout["name"] = spec
    if report_md:
        layout["report"] = report_md
        layout["report_format"] = "html" if report_md.lower().endswith((".html", ".htm")) else "md"
    return layout


def detect_layout(root: Path | str) -> str:
    """``"v1"`` or ``"v2"`` from what the folder holds. A folder with ``analysis.md`` or an
    ``outputs/`` directory is ``v1`` unless it has ``report.html`` together with
    ``decision_log.md`` or ``actions_reasons_log.txt``. Otherwise any of those three files, or a
    ``tables/`` directory holding at least one file, means ``v2``; else ``v1``."""
    root = Path(root)
    report = (root / "report.html").is_file()
    logs = (root / "decision_log.md").is_file() or (root / "actions_reasons_log.txt").is_file()
    if (root / "analysis.md").is_file() or (root / "outputs").is_dir():
        return "v2" if report and logs else "v1"
    if report or logs:
        return "v2"
    return "v2" if (root / "tables").is_dir() and _walk_files(root, "tables") else "v1"


def layout_overrides(layout: dict) -> dict:
    """The keys of a resolved layout whose value differs from the named base layout, with the
    value in use (``{}`` for an unchanged layout). A config may loosen a layout, for example
    ``{"base": "v2", "restricted": [], "prune": []}``; this is what makes that visible."""
    base = LAYOUTS.get(layout.get("name"), {})
    return {k: copy.deepcopy(layout.get(k)) for k in base if layout.get(k) != base[k]}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _ignored(rel: Path) -> bool:
    return any(part in IGNORED_NAMES for part in rel.parts)


def _is_table(name: str) -> bool:
    return name.lower().endswith(TABLE_SUFFIXES)


def _norm(rel) -> str:
    """A relative path as written, with ``/`` separators and ``.``/``..``/``//`` folded."""
    rel = posixpath.normpath(str(rel).replace("\\", "/"))
    return "" if rel == "." else rel


def _matches(rel: str, patterns) -> bool:
    """Case-insensitive ``fnmatch`` of a relative path against any of the patterns."""
    rel = rel.lower()
    return any(fnmatch.fnmatchcase(rel, str(pat).lower()) for pat in patterns or ())


def _restricted(rel: str, patterns) -> bool:
    """Whether the path or its file name matches a ``restricted`` pattern, ignoring case."""
    return _matches(rel, patterns) or _matches(rel.rsplit("/", 1)[-1], patterns)


def _in_pruned(rel: str, prune) -> bool:
    """Whether a file path lies inside a directory matching a ``prune`` pattern, ignoring case."""
    parts = rel.split("/")
    return any(_matches("/".join(parts[:i]), prune) for i in range(1, len(parts)))


def _size(path: Path) -> int | None:
    """Size from ``stat`` (a link's target); None when it cannot be had (a dangling link)."""
    try:
        return path.stat().st_size
    except OSError:
        return None


def _walk_files(root: Path, start: str = "", prune=()) -> list[str]:
    """Relative posix paths of the files below ``root/start``, sorted. Ignored names are left
    out; a directory whose relative path matches a ``prune`` pattern is not entered."""
    top = root / start if start else root
    out = []
    for dirpath, dirnames, filenames in os.walk(top):
        rel_dir = Path(dirpath).relative_to(root).as_posix()
        rel_dir = "" if rel_dir == "." else rel_dir
        keep = []
        for d in dirnames:
            rel = f"{rel_dir}/{d}" if rel_dir else d
            if d not in IGNORED_NAMES and not _matches(rel, prune):
                keep.append(d)
        dirnames[:] = keep
        for f in filenames:
            if f not in IGNORED_NAMES:
                out.append(Path(f"{rel_dir}/{f}" if rel_dir else f))
    return [p.as_posix() for p in sorted(out) if not _ignored(p)]


def _list_sizes(root: Path, start: str) -> list[dict]:
    """``[{"path", "bytes"}]`` for every file below ``root/start``; nothing is opened."""
    if not (root / start).is_dir():
        return []
    return [{"path": rel, "bytes": _size(root / rel)} for rel in _walk_files(root, start)]


def _gzip_size(path: Path) -> int:
    """Uncompressed size a gzip file states in its trailer (last 4 bytes, little-endian, modulo
    2**32); 0 when it cannot be read. Only those 4 bytes are read."""
    try:
        with open(path, "rb") as f:
            f.seek(-4, os.SEEK_END)
            return int.from_bytes(f.read(4), "little")
    except OSError:
        return 0


def _gunzip(raw: bytes, limit: int | None, rel: str) -> bytes:
    """Decompress, stopping at ``limit`` bytes: the trailer of a gzip file is the agent's word,
    so a table taken for small is still not expanded beyond ``max_table_bytes``."""
    try:
        if limit is None:
            return gzip.decompress(raw)
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as f:
            data = f.read(limit + 1)
    except (OSError, EOFError, zlib.error) as e:
        raise ValueError(f"{rel}: not a readable gzip file ({type(e).__name__}: {e})") from e
    if len(data) > limit:
        raise ValueError(f"{rel}: expands to more than max_table_bytes ({limit}); not loaded")
    return data


def _header(path: Path, kind: str) -> list[str] | None:
    """Column names from the first line of a delimited file (gzip handled); None for ``.txt``
    and for a file that cannot be read. At most ``HEADER_BYTES`` are read, and at most that many
    are decompressed."""
    if kind == "txt":
        return None
    try:
        with open(path, "rb") as f:
            raw = f.read(HEADER_BYTES)
        if path.name.lower().endswith(".gz"):
            raw = zlib.decompressobj(wbits=31).decompress(raw, HEADER_BYTES)
    except (OSError, zlib.error):
        return None
    line = raw.decode("utf-8", errors="replace").splitlines()[0] if raw else ""
    return next(csv.reader([line], delimiter="\t" if kind == "tsv" else ","), [])


def _kind(name: str) -> str:
    name = name.lower()
    return "tsv" if name.endswith((".tsv", ".tsv.gz")) else "txt" if name.endswith(".txt") else "csv"


class Table:
    """A table file (``tables/`` or ``outputs/``), read on first access.

    ``text`` is the decoded content (gzip handled). ``rows``/``columns`` parse CSV/TSV
    (``.txt`` raises TypeError). ``lines`` works for every kind.
    """

    def __init__(self, bundle: "RunBundle", relpath: str, max_bytes: int | None = None):
        self._bundle = bundle
        self.relpath = relpath
        self.kind = _kind(relpath)
        self._max_bytes = max_bytes     # a gzip table is not expanded beyond this (None: no limit)
        self._text: str | None = None
        self._rows: list[dict] | None = None
        self._columns: list[str] | None = None

    @property
    def text(self) -> str:
        if self._text is None:
            raw = self._bundle.read_bytes(self.relpath)
            if self.relpath.lower().endswith(".gz"):
                raw = _gunzip(raw, self._max_bytes, self.relpath)
            self._text = raw.decode("utf-8", errors="replace")
        return self._text

    @property
    def lines(self) -> list[str]:
        return self.text.splitlines()

    def _parse(self):
        if self.kind == "txt":
            raise TypeError(f"{self.relpath} is not a delimited table")
        reader = csv.DictReader(io.StringIO(self.text), delimiter="\t" if self.kind == "tsv" else ",")
        self._rows = list(reader)
        self._columns = list(reader.fieldnames or [])

    @property
    def rows(self) -> list[dict]:
        if self._rows is None:
            self._parse()
        return self._rows

    @property
    def columns(self) -> list[str]:
        if self._columns is None:
            self._parse()
        return self._columns

    def __repr__(self):
        return f"Table({self.relpath!r}, kind={self.kind!r})"


@dataclass
class RunBundle:
    root: Path
    report_md_name: str = "analysis.md"           # file name of the write-up
    report_md: str | None = None                  # write-up as text (HTML converted), None if absent
    tables: dict[str, Table] = field(default_factory=dict)   # "tables/x.csv" -> Table (lazy)
    scripts: dict[str, str] = field(default_factory=dict)    # "scripts/a.py" -> text
    env: dict[str, dict] = field(default_factory=dict)       # "uv.lock" -> {present, sha256}
    transcript_path: Path | None = None           # first logs/*.jsonl (sorted), absolute
    transcripts: list[Path] = field(default_factory=list)
    manifest: dict | None = None                  # results_manifest.json
    manifest_error: str | None = None
    guard_state: dict | None = None               # {"analysis_dirs": [...]} from .nemo, if any
    file_hashes: dict[str, str] = field(default_factory=dict)  # relpath -> sha256 of files read
    layout: dict = field(default_factory=lambda: resolve_layout("v1", "."))
    report_sources: list[str] = field(default_factory=list)   # [tables/..], [figures/..] markers
    documents: dict[str, str] = field(default_factory=dict)   # "decision_log" -> text
    figures: list[dict] = field(default_factory=list)         # [{"path", "bytes"}], never read
    objects: list[dict] = field(default_factory=list)         # [{"path", "bytes"}], never read
    job_logs: list[dict] = field(default_factory=list)        # [{"path", "script", "job_id"}]
    # "tables/big.csv" -> {"bytes", "header", "restricted"[, "uncompressed_bytes"][, "read"]}:
    # indexed, not in ``tables``
    large_tables: dict[str, dict] = field(default_factory=dict)
    # [{"path", "bytes" | None, "reason"}]: what the loader found and declined to read
    skipped_files: list[dict] = field(default_factory=list)
    # large tables a check asked for by name: read once, kept out of ``tables``
    _named_tables: dict[str, Table] = field(default_factory=dict, repr=False)
    run_label: str | None = None                  # --run-label
    load_hash: str = ""                           # short hash of the files read by load_run

    # ---- write-up ----
    @property
    def report_text(self) -> str | None:
        """The write-up as plain text. Same value as ``report_md`` (the older name)."""
        return self.report_md

    @report_text.setter
    def report_text(self, value: str | None):
        self.report_md = value

    @property
    def code_scripts(self) -> dict[str, str]:
        """``scripts`` without data files (a gene list CSV next to the code is an input)."""
        return {k: v for k, v in self.scripts.items() if k.lower().endswith(CODE_SUFFIXES)}

    def document_name(self, key: str) -> str | None:
        """File name of a document: ``report`` or a key of the layout's ``documents``."""
        return self.report_md_name if key == "report" else (self.layout.get("documents") or {}).get(key)

    def document(self, key: str) -> str:
        """Text of ``report`` or of an extra document; raises ``MissingInput`` if absent."""
        text = self.report_md if key == "report" else self.documents.get(key)
        if text is None:
            raise MissingInput(self.document_name(key) or key)
        return text

    def _resolved_rel(self, rel: str) -> str | None:
        """Relative path of what ``rel`` resolves to (links followed); None if that is outside
        the run folder or cannot be resolved."""
        try:
            return (self.root / rel).resolve().relative_to(self.root.resolve()).as_posix()
        except (ValueError, OSError, RuntimeError):
            return None

    def is_restricted(self, rel: str) -> bool:
        """Whether the path as written, or the file it resolves to, matches a ``restricted``
        pattern of the layout (by relative path or by file name, ignoring case)."""
        pats = self.layout.get("restricted")
        if not pats:
            return False
        rel = _norm(rel)
        if _restricted(rel, pats):
            return True
        target = self._resolved_rel(rel)
        return target is not None and target != rel and _restricted(target, pats)

    def unreadable_reason(self, rel: str) -> str | None:
        """Why the file at ``rel`` is never opened, or None if it may be read. Looks at the path
        as written and at what it resolves to: restricted, inside a pruned directory, outside
        the run folder, or a link with no target. Nothing is opened."""
        lay = self.layout
        rel = _norm(rel)
        if _restricted(rel, lay.get("restricted")):
            return REFUSED_RESTRICTED
        if _in_pruned(rel, lay.get("prune")):
            return REFUSED_PRUNED
        full = self.root / rel
        target = self._resolved_rel(rel)
        if target is None:
            return "outside the run folder"
        if target != rel:
            if _restricted(target, lay.get("restricted")):
                return "link to a " + REFUSED_RESTRICTED
            if _in_pruned(target, lay.get("prune")):
                return "link into a " + REFUSED_PRUNED
            if _ignored(Path(target)):
                return "link into an ignored directory"
        if full.is_symlink() and not full.exists():
            return "link with no target"
        return None

    # ---- file access (records hashes; raises MissingInput) ----
    def path(self, rel: str) -> Path:
        p = (self.root / rel).resolve()
        if self.root.resolve() not in p.parents and p != self.root.resolve():
            raise ValueError(f"path escapes run folder: {rel}")
        if _ignored(Path(rel)):
            raise ValueError(f"path is in the ignore list: {rel}")
        return p

    def exists(self, rel: str) -> bool:
        try:
            return self.path(rel).is_file()
        except (ValueError, OSError, RuntimeError):
            return False

    def read_bytes(self, rel: str) -> bytes:
        """Content of a file of the run; its sha256 goes to ``file_hashes``. Raises
        ``MissingInput`` if it is absent and ``ValueError`` if it is never read
        (``unreadable_reason``)."""
        p = self.path(rel)
        if not p.is_file():
            raise MissingInput(rel)
        relpath = _rel(self.root, p)
        why = self.unreadable_reason(rel)
        if why:
            raise ValueError(f"{why}: {relpath}")
        data = p.read_bytes()
        self.file_hashes[relpath] = hashlib.sha256(data).hexdigest()
        return data

    def read_text(self, rel: str) -> str:
        return self.read_bytes(rel).decode("utf-8", errors="replace")

    def table(self, rel: str) -> Table:
        """The table at ``rel`` (any file under the root). A table above ``max_table_bytes``
        can be read this way by name: it is read once, kept out of ``tables`` (so it is never
        sent to the judge) and marked ``"read": True`` in ``large_tables``."""
        rel = _norm(rel)
        if rel in self.tables:
            return self.tables[rel]
        if rel in self._named_tables:
            return self._named_tables[rel]
        if not self.exists(rel):
            raise MissingInput(rel)
        why = self.unreadable_reason(rel)
        if why:
            raise ValueError(f"{why}: {rel}")
        limit = self.layout.get("max_table_bytes")
        key = rel if rel in self.large_tables else self._resolved_rel(rel)
        large = key in self.large_tables
        if not large and limit is not None:
            large = _table_size(self.root / rel)[1] > limit
        if large:
            t = self._named_tables[rel] = Table(self, rel)
            if key in self.large_tables:
                self.large_tables[key]["read"] = True
        else:
            t = self.tables[rel] = Table(self, rel, limit)
        return t

    def glob(self, pattern: str) -> list[str]:
        """Relative paths of non-ignored files matching a glob (e.g. ``tables/06_*.csv``).
        Pruned directories are not walked; ``figures/`` and ``objects/`` are answered from the
        listing made at load."""
        found = set(_walk_files(self.root, prune=self.layout.get("prune")))
        found.update(e["path"] for e in self.figures + self.objects)
        return sorted(rel for rel in found if fnmatch.fnmatch(rel, pattern))

    @property
    def run_id(self) -> str:
        """``<label>-<hash>`` when a run label was given; else the transcript session ID; else
        ``<folder name>-<hash>``. The hash covers the files read by ``load_run``."""
        if self.run_label:
            return f"{self.run_label}-{self._hash()}"
        if self.transcript_path is not None:
            m = _SESSION_RE.search(self.transcript_path.name)
            if m:
                return m.group(1)
        return f"{self.root.name}-{self._hash()}"

    def _hash(self) -> str:
        return self.load_hash or _hash_of(self.file_hashes)


def _hash_of(file_hashes: dict) -> str:
    return hashlib.sha256(json.dumps(sorted(file_hashes.items())).encode()).hexdigest()[:8]


def _table_size(path: Path) -> tuple[int, int]:
    """(bytes on disk, bytes once loaded). For ``.gz`` the second is the larger of the file size
    and the uncompressed size stated in the gzip trailer."""
    size = _size(path) or 0
    if path.name.lower().endswith(".gz"):
        return size, max(size, _gzip_size(path))
    return size, size


def _may_read(b: RunBundle, rel: str, max_bytes: int | None = None, limit_key: str = "") -> bool:
    """Whether the loader reads (or hashes) the file at ``rel``. A file that is there but is not
    read goes to ``b.skipped_files`` with the reason: see ``RunBundle.unreadable_reason``, plus
    not a regular file and larger than ``max_bytes``. Only ``stat`` is used."""
    full = b.root / rel
    if not os.path.lexists(full) or (full.is_dir() and not full.is_symlink()):
        return False
    why = b.unreadable_reason(rel)
    size = _size(full)
    if why is None and not full.is_file():
        why = "not a regular file"
    if why is None and max_bytes is not None and (size or 0) > max_bytes:
        why = f"larger than {limit_key} ({max_bytes})"
    if why is None:
        return True
    b.skipped_files.append({"path": rel, "bytes": size, "reason": why})
    return False


def _rel(root: Path, p: Path) -> str:
    return p.resolve().relative_to(root.resolve()).as_posix()


def looks_like_run(path: Path | str, report_md: str = "analysis.md") -> bool:
    """True if the folder has a table, script or log directory, a write-up, a decision log or
    the manifest, under either layout."""
    root = Path(path)
    return any((root / d).is_dir() for d in ("tables", "outputs", "scripts", "logs")) \
        or any((root / f).is_file() for f in (MANIFEST_NAME, report_md, "report.html", "analysis.md",
                                              "decision_log.md"))


def load_run(path: Path | str, report_md: str | None = None, layout: dict | str | None = None,
             run_label: str | None = None) -> RunBundle:
    """Read a run folder. ``layout`` is a name, a dict of overrides or None (auto-detect), see
    ``resolve_layout``; ``report_md`` overrides the layout's write-up file name."""
    root = Path(path).resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"run folder not found: {root}")
    lay = resolve_layout(layout, root, report_md)
    report_name = lay["report"]
    prune = lay.get("prune") or []
    b = RunBundle(root=root, report_md_name=report_name, layout=lay, run_label=run_label or None)

    if _may_read(b, report_name):
        if lay.get("report_format") == "html":
            # bytes in, text out: the embedded images are dropped before decoding
            b.report_md = html_to_text(b.read_bytes(report_name))
            b.report_sources = sources_in_text(b.report_md)
        else:
            b.report_md = strip_payloads(b.read_text(report_name))

    for key, name in (lay.get("documents") or {}).items():
        if _may_read(b, name):
            b.documents[key] = strip_payloads(b.read_text(name))

    if _may_read(b, MANIFEST_NAME):
        try:
            m = json.loads(b.read_text(MANIFEST_NAME))
            if isinstance(m, dict):
                b.manifest = m
            else:
                b.manifest_error = f"{MANIFEST_NAME} is not a JSON object"
        except (json.JSONDecodeError, RecursionError) as e:
            b.manifest_error = f"{MANIFEST_NAME} is not valid JSON: {e}"

    limit = lay.get("max_table_bytes")
    for d in lay.get("table_dirs") or []:
        if not (root / d).is_dir():
            continue
        for rel in _walk_files(root, d, prune):
            if not _is_table(rel):
                continue
            if _restricted(rel, lay.get("restricted")):      # by name: listed and sized only
                b.large_tables[rel] = {"bytes": _size(root / rel), "restricted": True, "header": None}
                continue
            if not _may_read(b, rel):                        # an unsafe link, not a regular file
                continue
            size, loaded = _table_size(root / rel)
            if limit is not None and loaded > limit:
                b.large_tables[rel] = {"bytes": size, "restricted": False,
                                       "header": _header(root / rel, _kind(rel))}
                if rel.lower().endswith(".gz"):
                    b.large_tables[rel]["uncompressed_bytes"] = loaded
            else:
                b.tables[rel] = Table(b, rel, limit)

    if (root / "scripts").is_dir():
        for rel in _walk_files(root, "scripts", prune):
            if _may_read(b, rel, lay.get("max_script_bytes"), "max_script_bytes"):
                b.scripts[rel] = strip_payloads(b.read_text(rel))

    env_names = list(ENV_FILES) + [n for n in lay.get("env_expected") or [] if n not in ENV_FILES]
    env_dir = lay.get("env_dir")
    if env_dir and (root / env_dir).is_dir():      # top-level files only: installed envs live below
        for entry in sorted(os.scandir(root / env_dir), key=lambda e: e.name):
            name = f"{env_dir}/{entry.name}"
            # a link that leads nowhere is kept, so that it is recorded as skipped below
            if entry.name not in IGNORED_NAMES and name not in env_names \
                    and (entry.is_file() or (entry.is_symlink() and not entry.is_dir())):
                env_names.append(name)
    for name in env_names:
        present = _may_read(b, name)
        b.env[name] = {"present": present, "sha256": sha256_file(root / name) if present else None}
        if present:
            b.file_hashes[name] = b.env[name]["sha256"]

    for fld, d in (lay.get("listed_dirs") or {}).items():
        setattr(b, fld, _list_sizes(root, d))

    logs = root / "logs"
    if logs.is_dir():
        b.transcripts = sorted(p for p in logs.glob("*.jsonl")
                               if not _ignored(p.relative_to(root)) and _may_read(b, f"logs/{p.name}"))
        if b.transcripts:
            b.transcript_path = b.transcripts[0]
            b.file_hashes[_rel(root, b.transcript_path)] = sha256_file(b.transcript_path)
        for p in sorted(logs.glob("*.out")):
            m = _JOB_LOG_RE.match(p.name)
            if m and _may_read(b, f"logs/{p.name}"):
                b.job_logs.append({"path": f"logs/{p.name}", "script": m.group("script"),
                                   "job_id": m.group("job_id")})

    guard = root / ".nemo" / "guard-state.json"
    if guard.is_file() and not guard.is_symlink() and (_size(guard) or 0) <= 1_000_000:
        try:
            g = json.loads(guard.read_text(encoding="utf-8"))
            if isinstance(g, dict):
                b.guard_state = {"analysis_dirs": list(g.get("analysis_dirs") or [])}
        except (ValueError, OSError, TypeError, RecursionError):
            pass
    b.load_hash = _hash_of(b.file_hashes)
    return b
