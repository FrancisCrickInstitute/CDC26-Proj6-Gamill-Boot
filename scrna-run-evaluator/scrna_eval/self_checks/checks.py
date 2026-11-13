"""Deterministic consistency checks (section ``consistency``).

No reference and no LLM: each check compares what the run says (the write-up, the layout's extra
documents such as the decision log and the actions log, the manifest ``headline``) with what the
run contains (tables, scripts, env files).

- ``claims_match_tables``: config-listed claims (regex over a document, or manifest ``headline``)
  against extractor values.
- ``claimed_artifacts_exist``: paths named in the documents / source markers / manifest ->
  present | remote_only | missing; lists the tables and figures that no document cites.
- ``code_matches_params``: a parameter regex in a script against the value stated in a document.
- ``env_pinned``: lockfile (or a freeze-style lock under ``env/``), pinned direct dependencies,
  frozen-requirements record, R package table, versions quoted in the documents against the lock.
- ``tables_agree``: config-declared relations between tables (sums, per-row sums, monotone
  columns, row counts).
- ``de_summary_sanity``: donor sides disjoint, up+down <= genes tested, skipped rows carry a
  reason, and (with ``meta/<task>/donors.csv``) donors per side belong to the stated groups.

Options live in each config entry; see ``configs/gse243292.json``.
"""
from __future__ import annotations

import csv
import fnmatch
import re
import tomllib

from ..extractors import ExtractError, apply_filter, extract_one, select_columns, to_number
from ..registry import CheckResult, MissingInput, register

# --------------------------------------------------------------------------- helpers


def _num(v):
    """Number from a string/number, or None."""
    if v is None or v == "":
        return None
    try:
        return to_number(v)
    except (ValueError, TypeError):
        return None


def _clean(v):
    """A regex capture without trailing sentence punctuation (``0.25.`` -> ``0.25``)."""
    return v.strip().rstrip(".,;:") if isinstance(v, str) else v


def _equal(a, b, tol: float = 0.0, rel_tol: float = 0.0) -> bool:
    a, b = _clean(a), _clean(b)
    na, nb = _num(a), _num(b)
    if na is None or nb is None:
        return str(a).strip() == str(b).strip()
    diff = abs(na - nb)
    return diff <= tol or (rel_tol > 0 and diff <= rel_tol * max(abs(na), abs(nb)))


def _jsonable(v):
    """Keep ints/floats/strings as they are; anything else becomes a string."""
    if v is None or isinstance(v, (bool, int, str)):
        return v
    if isinstance(v, float):
        return v if v == v and v not in (float("inf"), float("-inf")) else str(v)
    return str(v)


def _report_text(bundle) -> str:
    if bundle.report_md is None:
        raise MissingInput(bundle.report_md_name)
    return bundle.report_md


def _doc_text(bundle, key: str) -> str | None:
    """Text of ``report`` or of one of the layout's extra documents; None if absent."""
    return bundle.report_md if key == "report" else (bundle.documents or {}).get(key)


def _all_documents(bundle) -> dict[str, str]:
    """``{"report": text, "decision_log": text, ...}``, present documents only."""
    out = {}
    if bundle.report_md is not None:
        out["report"] = bundle.report_md
    out.update({k: v for k, v in (bundle.documents or {}).items() if v is not None})
    return out


def _manifest_file(bundle, key: str) -> str | None:
    entry = (bundle.manifest or {}).get(key)
    if isinstance(entry, dict) and isinstance(entry.get("file"), str):
        return entry["file"]
    return None


def _split_donors(s) -> list[str]:
    return [t for t in re.split(r"[,;\s]+", str(s or "").strip()) if t]


# --------------------------------------------------------------------------- claims_match_tables


@register("consistency", "claims_match_tables")
def claims_match_tables(bundle, cfg, ctx) -> CheckResult:
    """Each claim: ``{"claim": <extractor name>, "expected_from": "report"|"headline"|"any",
    "pattern": <regex, group 1 = value>, "document": "report", "tolerance": 0, "rel_tolerance": 0,
    "ignore_case": false}``.

    The table value is the extractor value (``ctx["answer"]`` with source ``extract``). Claimed
    values come from the manifest ``headline`` whenever it has the key (the agent's explicit
    claim, preferred by the plan) and from the pattern unless ``expected_from`` is ``headline``.
    ``document`` names where the pattern is searched: ``report`` (default) or a key of the
    layout's documents (``decision_log``, ``actions_log``). The same claim may be listed once per
    document, so a number is checked wherever it is stated. Every claimed value must match. A
    claim stated nowhere is ``not_found`` and a claim whose extra document is absent is
    ``document_missing`` (both warnings); an absent write-up skips the check.
    """
    claims = cfg.get("claims") or []
    if not claims:
        return CheckResult.skipped("", "no claims configured")
    answer, sources = ctx.get("answer", {}), ctx.get("answer_sources", {})
    errors, headline = ctx.get("extract_errors", {}), ctx.get("headline") or {}

    def uses_report(c):
        return (c.get("pattern") and c.get("expected_from", "any") != "headline"
                and c.get("document", "report") == "report")

    needs_report = any(uses_report(c) for c in claims)
    if needs_report:
        _report_text(bundle)

    rows = []
    n = {"match": 0, "mismatch": 0, "not_found": 0, "no_table_value": 0, "document_missing": 0}
    for c in claims:
        key = c.get("claim")
        src = c.get("expected_from", "any")
        doc = c.get("document", "report")
        tol, rel = float(c.get("tolerance", 0)), float(c.get("rel_tolerance", 0))
        row = {"claim": key, "document": doc, "table_value": None, "claimed": {}}
        if sources.get(key) != "extract":
            row["status"] = "no_table_value"
            row["detail"] = errors.get(key, "no extractor value")
            n["no_table_value"] += 1
            rows.append(row)
            continue
        table_value = answer[key]
        row["table_value"] = _jsonable(table_value)

        if key in headline:
            row["claimed"]["headline"] = _jsonable(headline[key])
        doc_absent = False
        if src != "headline" and c.get("pattern"):
            text = _doc_text(bundle, doc)
            doc_absent = text is None
            flags = re.IGNORECASE if c.get("ignore_case") else 0
            m = re.search(c["pattern"], text or "", flags)
            if m:
                row["claimed"][doc] = _clean(m.group(1))
                row["report_excerpt"] = text[max(0, m.start() - 40):m.end() + 20].replace("\n", " ")

        if not row["claimed"]:
            row["status"] = "document_missing" if doc_absent else "not_found"
            if doc_absent:
                row["detail"] = f"{bundle.document_name(doc) or doc} is not in the run"
        elif all(_equal(v, table_value, tol, rel) for v in row["claimed"].values()):
            row["status"] = "match"
        else:
            row["status"] = "mismatch"
        n[row["status"]] += 1
        rows.append(row)

    def label(r):
        return r["claim"] if r["document"] == "report" else f"{r['claim']} ({r['document']})"

    metrics = {"n_claims": len(claims), **{f"n_{k}": v for k, v in n.items()}, "claims": rows}
    checked = n["match"] + n["mismatch"]
    if checked == 0:
        return CheckResult.complete("", None, metrics,
                                    "no claim could be compared (no table value or no stated value)",
                                    level="warn")
    bad = [label(r) for r in rows if r["status"] == "mismatch"]
    if bad:
        return CheckResult.complete("", False, metrics, "claimed value differs from table: " + ", ".join(bad))
    soft = [label(r) for r in rows if r["status"] in ("not_found", "no_table_value", "document_missing")]
    if soft:
        return CheckResult.complete("", False, metrics,
                                    f"{checked} claims match; not compared: " + ", ".join(soft), level="warn")
    return CheckResult.complete("", True, metrics, f"all {checked} claims match the tables")


# --------------------------------------------------------------------------- claimed_artifacts_exist

ARTIFACT_EXTS = (".csv", ".tsv", ".csv.gz", ".tsv.gz", ".txt", ".txt.gz", ".h5ad", ".h5", ".h5mu",
                 ".loom", ".mtx", ".mtx.gz", ".rds", ".rda", ".parquet", ".feather", ".zarr", ".json",
                 ".xlsx", ".png", ".pdf", ".svg", ".jpg", ".jpeg", ".tif", ".tiff", ".html")
REMOTE_CUE = (r"(?i)\b(nemo|cluster|hpc|remote|server|scratch|on the (?:login|compute) node"
              r"|could not be (?:pulled|copied|downloaded|transferred)|not (?:pulled|copied|downloaded)"
              r"|stays? on)\b")
_BACKTICK = re.compile(r"`([^`\n]+)`")
_UNIT_START = re.compile(r"^\s*(?:[-*+]\s|\d+[.)]\s|\|)")


def _units(text: str) -> list[str]:
    """Split markdown into paragraphs, list items and table rows."""
    units, cur = [], []
    for line in text.splitlines():
        if not line.strip() or _UNIT_START.match(line):
            if cur:
                units.append("\n".join(cur))
            cur = [line] if line.strip() else []
        else:
            cur.append(line)
    if cur:
        units.append("\n".join(cur))
    return units


def _expand_braces(token: str) -> list[str]:
    m = re.search(r"\{([^{}]*,[^{}]*)\}", token)
    if not m:
        return [token]
    out = []
    for alt in m.group(1).split(","):
        out.extend(_expand_braces(token[:m.start()] + alt.strip() + token[m.end():]))
    return out


def _artifact_dirs(bundle) -> tuple[list[str], list[str]]:
    """(table dirs, every directory whose paths count as artifacts) for the run's layout.

    Under a layout with extra documents (``v2``) the listed directories (``figures``, ``objects``),
    ``scripts``, ``logs`` and the env directory count as well, and such paths are also picked up
    when written without backticks. Under ``v1`` only the table directory (``outputs``) counts.
    """
    lay = bundle.layout or {}
    table_dirs = list(lay.get("table_dirs") or ["outputs"])
    dirs = list(table_dirs)
    if lay.get("documents") or lay.get("listed_dirs"):
        dirs += list((lay.get("listed_dirs") or {}).values()) + ["scripts", "logs"]
        if lay.get("env_dir"):
            dirs.append(lay["env_dir"])
    return table_dirs, list(dict.fromkeys(d.strip("/") for d in dirs if d))


def _is_artifact(token: str, exts, dirs=("outputs",), allow_dirs: bool = False) -> bool:
    if any(ch.isspace() for ch in token) or token.startswith(("http://", "https://", "~")):
        return False
    base = token.rstrip("/").rsplit("/", 1)[-1]
    low = base.lower()
    if token.startswith(tuple(d + "/" for d in dirs)) and (allow_dirs or not token.endswith("/")):
        return True
    if allow_dirs and token.rstrip("/") in dirs and token.endswith("/"):
        return True
    for e in exts:
        if low.endswith(e) and len(low) > len(e):     # ".h5ad" alone is a format, not a file
            return True
    return False


def _local_candidates(token: str, table_dirs=("outputs",)) -> list[str]:
    t = token.lstrip("./") if not token.startswith(".") or token.startswith("./") else token
    if t.startswith("run/"):
        t = t[4:]
    cands = [t]
    for d in table_dirs:
        if not t.startswith(d + "/"):
            cands.append(d + "/" + t)
    return cands


def _resolve_all(token: str, files: list[str], table_dirs=("outputs",), bundle=None) -> list[str]:
    """Relative paths of the local files matching the token. ``<x>`` and ``*`` are wildcards. With
    ``bundle``, an existing directory also counts and is returned with a trailing ``/``."""
    if token.startswith("/") or token.startswith("<"):
        return []
    pattern_like = "<" in token or "*" in token or "?" in token
    for cand in _local_candidates(token, table_dirs):
        pat = re.sub(r"<[^<>]*>", "*", cand)
        hits = [f for f in files if (fnmatch.fnmatchcase(f, pat) if pattern_like else f == cand)]
        if hits:
            return hits
    if "/" not in token and not pattern_like:          # bare file name: any copy under the table dirs
        prefixes = tuple(d + "/" for d in table_dirs)
        hits = [f for f in files if f.startswith(prefixes) and f.rsplit("/", 1)[-1] == token]
        if hits:
            return hits
    if bundle is not None and not pattern_like:
        for cand in _local_candidates(token, table_dirs)[:1]:
            # Existence only (one stat, nothing is opened): a named directory such as ``env/.venv``
            # is on the loader's ignore list, so ``bundle.path`` cannot be used for it.
            try:
                root = bundle.root.resolve()
                target = (root / cand.rstrip("/")).resolve()
                if cand.strip("/") and root in target.parents and target.is_dir():
                    return [cand.rstrip("/") + "/"]
            except OSError:
                pass
    return []


def _resolve_local(token: str, files: list[str], table_dirs=("outputs",), bundle=None) -> str | None:
    """Relative path of a local file matching the token, or None."""
    hits = _resolve_all(token, files, table_dirs, bundle)
    return hits[0] if hits else None


def _bare_path_re(dirs) -> re.Pattern:
    """Paths under one of ``dirs`` written without backticks (``OUTPUT: tables/x.csv, logs/...``)."""
    alt = "|".join(re.escape(d) for d in dirs)
    return re.compile(r"(?<![\w/.<>{}*-])((?:%s)/(?:\{[^{}\s]*\}|<[^<>\s]*>|[^\s`'\"|()\[\]{}<>,;=])*)" % alt)


@register("consistency", "claimed_artifacts_exist")
def claimed_artifacts_exist(bundle, cfg, ctx) -> CheckResult:
    """Options: ``extensions`` (list, replaces the default artifact extensions), ``remote_cue``
    (regex marking a paragraph as describing a remote location), ``ignore`` (fnmatch patterns of
    named paths that are not checked, for example input data outside the run folder).

    Paths come from backticked tokens in the write-up, from the layout's extra documents (decision
    log, actions log), from the write-up's source markers (``bundle.report_sources``) and from the
    manifest. Under a layout with extra documents, a path under one of the layout's directories
    (tables, figures, objects, scripts, env, logs) is also read when written without backticks,
    and a named directory counts as present when it exists.

    A path is ``present`` if a local copy exists in the run (as written, without a ``run/``
    prefix, under a table directory, or a bare file name anywhere under a table directory),
    ``remote_only`` if absent locally but stated to be remote (absolute or ``<placeholder>/``
    path, a manifest entry with ``"remote": true``, or a paragraph matching the remote cue), else
    ``missing``. Fails only on ``missing``.

    ``uncited`` lists the tables and figures of the run that no document names (no verdict).
    """
    exts = tuple(e.lower() for e in cfg.get("extensions", ARTIFACT_EXTS))
    cue = re.compile(cfg.get("remote_cue", REMOTE_CUE))
    ignore = list(cfg.get("ignore") or [])
    files = bundle.glob("*")
    table_dirs, dirs = _artifact_dirs(bundle)
    extended = len(dirs) > len(table_dirs)
    docs = _all_documents(bundle)
    if not docs and not bundle.manifest:
        raise MissingInput(bundle.report_md_name)
    bare = _bare_path_re(dirs) if extended else None
    dir_bundle = bundle if extended else None

    seen: dict[tuple, dict] = {}
    cited: set[str] = set()

    def add(source: str, path: str, unit_remote: bool):
        if (source, path) in seen or any(fnmatch.fnmatchcase(path, pat) for pat in ignore):
            return
        hits = _resolve_all(path, files, table_dirs, dir_bundle)
        cited.update(hits)
        if hits:
            status = "present"
        elif path.startswith(("/", "<")) or unit_remote:
            status = "remote_only"
        else:
            status = "missing"
        seen[(source, path)] = {"path": path, "source": source, "status": status,
                                "local": hits[0] if hits else None}

    for source, text in docs.items():
        for unit in _units(text):
            unit_remote = bool(cue.search(unit))
            tokens = [t.strip().rstrip(".,;:") for t in _BACKTICK.findall(unit)]
            if bare is not None:
                tokens += [t.rstrip(".,;:") for t in bare.findall(unit)]
            for tok in tokens:
                for path in _expand_braces(tok):
                    if _is_artifact(path, exts, dirs if extended else table_dirs, extended):
                        add(source, path, unit_remote)
    for path in bundle.report_sources or []:
        add("report_sources", path, False)

    for key, entry in (bundle.manifest or {}).items():
        if not isinstance(entry, dict):
            continue
        ref = entry.get("file") or entry.get("glob")
        if not isinstance(ref, str):
            continue
        if "glob" in entry:
            hits = [f for f in files if fnmatch.fnmatchcase(f, ref)]
        else:
            hits = _resolve_all(ref, files, table_dirs)
        cited.update(hits)
        local = hits[0] if hits else None
        remote = entry.get("remote") is True or entry.get("location") == "remote"
        status = "present" if local else ("remote_only" if remote or ref.startswith("/") else "missing")
        seen[("manifest", ref)] = {"path": ref, "source": f"manifest.{key}", "status": status, "local": local}

    arts = list(seen.values())
    counts = {s: sum(a["status"] == s for a in arts) for s in ("present", "remote_only", "missing")}
    all_tables = sorted(set(bundle.tables) | set(bundle.large_tables or {}))
    all_figures = sorted(e["path"] for e in bundle.figures or [])
    uncited = {"tables": [t for t in all_tables if t not in cited],
               "figures": [f for f in all_figures if f not in cited]}
    metrics = {"n_artifacts": len(arts), **{f"n_{k}": v for k, v in counts.items()},
               "n_tables": len(all_tables), "n_figures": len(all_figures),
               "n_uncited_tables": len(uncited["tables"]), "n_uncited_figures": len(uncited["figures"]),
               "uncited": uncited, "artifacts": arts}
    if not arts:
        return CheckResult.complete("", None, metrics, "no artifact paths named in the report or manifest",
                                    level="warn")
    if counts["missing"]:
        miss = list(dict.fromkeys(a["path"] for a in arts if a["status"] == "missing"))
        return CheckResult.complete("", False, metrics, "named but absent and not stated as remote: "
                                    + ", ".join(miss))
    tail = ""
    if uncited["tables"] or uncited["figures"]:
        tail = f"; not cited in any document: {len(uncited['tables'])} tables, {len(uncited['figures'])} figures"
    return CheckResult.complete("", True, metrics,
                                f"{counts['present']} present, {counts['remote_only']} remote only, 0 missing"
                                + tail)


# --------------------------------------------------------------------------- code_matches_params


_NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def _numbers(v) -> list[str]:
    return _NUMBER.findall(str(v))


def _lists_equal(a, b, tol: float) -> bool:
    na, nb = _numbers(a), _numbers(b)
    return bool(na) and len(na) == len(nb) and all(_equal(x, y, tol) for x, y in zip(na, nb))


@register("consistency", "code_matches_params")
def code_matches_params(bundle, cfg, ctx) -> CheckResult:
    """Each param: ``{"file", "regex", "expect_from_report", "name"?, "tolerance"?, "document"?,
    "as_list"?}``. Group 1 of ``regex`` in the script is compared with group 1 of
    ``expect_from_report`` in the document (``report`` by default, or a key of the layout's
    documents such as ``decision_log``). Several distinct values in the script count as a
    mismatch. With ``as_list`` both captures are read as lists of numbers and compared in order
    (``(0.2, 0.5, 1.0)`` equals ``0.2/0.5/1.0``)."""
    params = cfg.get("params") or []
    if not params:
        return CheckResult.skipped("", "no params configured")
    if any(p.get("document", "report") == "report" for p in params):
        _report_text(bundle)
    rows, missing_files = [], []
    for p in params:
        name = p.get("name") or re.sub(r"\\s.*$", "", p.get("regex", ""))[:40] or p.get("file")
        doc = p.get("document", "report")
        row = {"name": name, "file": p.get("file"), "document": doc, "code_values": [], "report_value": None}
        if not bundle.exists(p.get("file", "")):
            row["status"] = "missing_file"
            missing_files.append(p.get("file"))
            rows.append(row)
            continue
        code = bundle.read_text(p["file"])
        code_vals = list(dict.fromkeys(_clean(m.group(1)) for m in re.finditer(p["regex"], code)))
        row["code_values"] = code_vals
        text = _doc_text(bundle, doc)
        m = re.search(p["expect_from_report"], text or "")
        row["report_value"] = _clean(m.group(1)) if m else None
        tol = float(p.get("tolerance", 0))
        same = _lists_equal if p.get("as_list") else _equal
        if not code_vals:
            row["status"] = "not_found_in_code"
        elif text is None:
            row["status"] = "document_missing"
        elif m is None:
            row["status"] = "not_found_in_report"
        elif len(code_vals) == 1 and same(code_vals[0], m.group(1), tol):
            row["status"] = "match"
        else:
            row["status"] = "mismatch"
        rows.append(row)

    if len(missing_files) == len(params):
        raise MissingInput(missing_files[0], "no configured script found")
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    metrics = {"n_params": len(params), "counts": counts, "params": rows}
    bad = [r["name"] for r in rows if r["status"] in ("mismatch", "not_found_in_code")]
    if bad:
        return CheckResult.complete("", False, metrics, "code and document disagree: " + ", ".join(bad))
    soft = [r["name"] for r in rows if r["status"] in ("not_found_in_report", "missing_file", "document_missing")]
    if soft:
        return CheckResult.complete("", False, metrics, "not verified: " + ", ".join(soft), level="warn")
    return CheckResult.complete("", True, metrics, f"all {len(rows)} parameters match the documents")


# --------------------------------------------------------------------------- env_pinned

LOCKFILES = ("uv.lock", "poetry.lock", "pdm.lock", "pixi.lock", "conda-lock.yml", "Pipfile.lock")
FROZEN_FILES = ("requirements.frozen.txt", "requirements-frozen.txt")
FROZEN_MENTION = r"(?i)requirements[._-]frozen|pip freeze|conda (?:env )?export|conda list --explicit"
_PIN = re.compile(r"===?\s*[0-9A-Za-z]")


def _dep_name(spec: str) -> str:
    return re.split(r"[\s\[<>=!~;@(]", spec.strip(), maxsplit=1)[0]


_FREEZE_LINE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*==\s*([^\s;#]+)")
_R_NAME_COLS, _R_VERSION_COLS = ("package", "name"), ("version",)
IMAGE_PATTERN = (r"(?:(?:docker|oras|shub|library)://)?(?:[\w-]+\.)+(?:io|com|org|net|uk)/[\w./-]+"
                 r"(?::[\w][\w.-]*|@sha256:[0-9a-f]{64})")
_VERSION = r"(\d+(?:[.-]\d+)+)"


def _norm_pkg(name: str) -> str:
    return re.sub(r"[-_.]+", "-", str(name).strip().lower())


def _env_dir_files(bundle) -> list[str]:
    """Top-level files of the layout's env directory that are present (``env/x.lock.txt``)."""
    env_dir = (bundle.layout or {}).get("env_dir")
    if not env_dir:
        return []
    return sorted(k for k, v in (bundle.env or {}).items()
                  if k.startswith(env_dir.rstrip("/") + "/") and isinstance(v, dict) and v.get("present"))


def _freeze_locks(bundle) -> list[dict]:
    """Freeze-style Python locks under the env directory (``*.lock.txt`` or ``*requirements*.txt``):
    ``[{"file", "pins": {name: version}, "specs": [line], "unpinned": [line]}]``."""
    out = []
    for rel in _env_dir_files(bundle):
        base = rel.rsplit("/", 1)[-1].lower()
        if not (base.endswith(".lock.txt") or (base.endswith(".txt") and "requirements" in base)):
            continue
        lines = [ln.split("#", 1)[0].strip() for ln in bundle.read_text(rel).splitlines()]
        specs = [ln for ln in lines if ln and not ln.startswith("-")]
        pins, unpinned = {}, []
        for ln in specs:
            m = _FREEZE_LINE.match(ln)
            if m:
                pins[m.group(1)] = m.group(2)
            else:
                unpinned.append(ln)
        out.append({"file": rel, "pins": pins, "specs": specs, "unpinned": unpinned})
    return out


def _r_locks(bundle) -> list[dict]:
    """R package tables under the env directory (a ``Package`` and a ``Version`` column):
    ``[{"file", "pins": {name: version}, "n_rows", "no_version": [name]}]``."""
    out = []
    for rel in _env_dir_files(bundle):
        if not rel.lower().endswith((".tsv", ".csv")):
            continue
        rows = list(csv.reader(bundle.read_text(rel).splitlines(),
                               delimiter="\t" if rel.lower().endswith(".tsv") else ","))
        if not rows:
            continue
        header = [h.strip().lower() for h in rows[0]]
        name_i = next((header.index(c) for c in _R_NAME_COLS if c in header), None)
        ver_i = next((header.index(c) for c in _R_VERSION_COLS if c in header), None)
        if name_i is None or ver_i is None:
            continue
        pins, no_version, n = {}, [], 0
        for r in rows[1:]:
            if not any(c.strip() for c in r):
                continue
            n += 1
            name = r[name_i].strip() if name_i < len(r) else ""
            ver = r[ver_i].strip() if ver_i < len(r) else ""
            if ver and ver.upper() != "NA":
                pins[name] = ver
            else:
                no_version.append(name or f"row {n}")
        out.append({"file": rel, "pins": pins, "n_rows": n, "no_version": no_version})
    return out


def _direct_deps(bundle) -> tuple[str | None, list[str] | None, str]:
    """(source file, dependency specs, note). specs None when nothing could be read.

    Order: ``pyproject.toml``, ``requirements.txt``, then a freeze-style lock under the layout's
    env directory (every installed package, so it also serves as the list of declared ones)."""
    if bundle.exists("pyproject.toml"):
        try:
            data = tomllib.loads(bundle.read_text("pyproject.toml"))
        except tomllib.TOMLDecodeError as e:
            return "pyproject.toml", None, f"pyproject.toml does not parse: {e}"
        deps = (data.get("project") or {}).get("dependencies")
        if isinstance(deps, list):
            return "pyproject.toml", [str(d) for d in deps], ""
        poetry = ((data.get("tool") or {}).get("poetry") or {}).get("dependencies")
        if isinstance(poetry, dict):
            specs = [f"{k}=={v}" if isinstance(v, str) and re.match(r"^\d", v) else f"{k} {v}"
                     for k, v in poetry.items() if k != "python"]
            return "pyproject.toml", specs, "tool.poetry.dependencies"
        return "pyproject.toml", None, "pyproject.toml lists no [project] dependencies"
    if bundle.exists("requirements.txt"):
        lines = [ln.split("#", 1)[0].strip() for ln in bundle.read_text("requirements.txt").splitlines()]
        return "requirements.txt", [ln for ln in lines if ln and not ln.startswith("-")], ""
    locks = _freeze_locks(bundle)
    if locks:
        return locks[0]["file"], list(locks[0]["specs"]), ""
    return None, None, "no pyproject.toml, requirements.txt or freeze-style lock"


_IMAGE_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://")


def _container_images(texts: dict[str, str], pattern: str) -> dict:
    """Container image references in scripts and documents, without their scheme
    (``docker://``), one row per image. Report-only (no ``ok``)."""
    rx = re.compile(pattern)
    found: dict[str, list[str]] = {}
    for name, text in texts.items():
        for m in rx.finditer(text):
            # One image whether or not it is written with a transport scheme (docker://x and x).
            ref = _IMAGE_SCHEME.sub("", m.group(0).rstrip(".,;:"))
            found.setdefault(ref, [])
            if name not in found[ref]:
                found[ref].append(name)

    def pinned(ref: str) -> bool:
        if "@sha256:" in ref:
            return True
        tag = ref.rsplit("/", 1)[-1].partition(":")[2]
        return bool(tag) and tag != "latest" and any(ch.isdigit() for ch in tag)

    images = [{"image": ref, "pinned": pinned(ref), "found_in": sorted(where)} for ref, where in sorted(found.items())]
    return {"n_pinned": sum(i["pinned"] for i in images), "n_unpinned": sum(not i["pinned"] for i in images),
            "images": images}


def _versions_match_lock(docs: dict[str, str], pins: dict[str, tuple[str, str]], packages) -> dict:
    """Versions quoted next to a package name in the documents against the lock files.

    ``pins``: normalised name -> (version, lock file). A quoted version matches when it equals the
    locked one or is a shorter prefix of it (``1.12`` for ``1.12.5``). One row per package and
    document: it matches when the document quotes the locked version at least once; versions
    quoted besides it (a rejected release, say) are listed as ``other_versions`` and do not fail."""
    wanted = [_norm_pkg(p) for p in packages] if packages else sorted(pins)
    rows, not_stated, not_in_lock = [], [], []
    for norm in wanted:
        if norm not in pins:
            not_in_lock.append(norm)
            continue
        locked, lock_file = pins[norm]
        name_rx = r"[-_.]".join(re.escape(part) for part in norm.split("-"))
        rx = re.compile(r"(?<![\w.-])" + name_rx + r"(?:\s*\|\s*|\s*==\s*|\s+(?:version\s+)?v?)" + _VERSION,
                        re.IGNORECASE)
        stated = False
        for doc, text in docs.items():
            quoted = list(dict.fromkeys(m.group(1) for m in rx.finditer(text)))
            if not quoted:
                continue
            stated = True
            good = [q for q in quoted if q == locked or locked.startswith((q + ".", q + "-"))]
            row = {"package": norm, "document": doc, "stated": (good or quoted)[0], "lock": locked,
                   "lock_file": lock_file, "match": bool(good)}
            others = [q for q in quoted if q not in good]
            if good and others:           # e.g. a rejected version named next to the installed one
                row["other_versions"] = others
            elif not good:
                row["stated_all"] = quoted
            rows.append(row)
        if not stated and packages:
            not_stated.append(norm)
    mismatch = [r for r in rows if not r["match"]]
    out = {"ok": not mismatch and not not_in_lock, "n_checked": len(rows), "n_match": len(rows) - len(mismatch),
           "mismatch": mismatch, "matched": [r for r in rows if r["match"]]}
    if packages:
        out["not_stated"], out["not_in_lock"] = not_stated, not_in_lock
    return out


@register("consistency", "env_pinned")
def env_pinned(bundle, cfg, ctx) -> CheckResult:
    """Lockfile present; every direct dependency pinned with ``==``; a frozen-requirements record
    present or mentioned (``env.def``, scripts or the documents). All three must hold.

    Under a layout with an env directory, a freeze-style lock (``env/python_requirements.lock.txt``,
    every line ``name==version``) counts as the lockfile, as the dependency list and as the frozen
    record. Two more parts then join the verdict when their input exists: ``r_packages`` (an R
    package table with a version in every row) and ``versions_match_lock`` (versions quoted next
    to a package name in the documents equal the lock files). ``container_image`` counts pinned
    image references found in scripts and documents and carries no verdict.

    Options: ``frozen_mention`` (regex), ``version_packages`` (names to check in
    ``versions_match_lock``; default: every package in the lock files; a listed package absent
    from the lock fails), ``image_pattern`` (regex for an image reference).
    """
    freeze, r_locks = _freeze_locks(bundle), _r_locks(bundle)
    clean_freeze = [f["file"] for f in freeze if f["pins"] and not f["unpinned"]]
    lock = [f for f in LOCKFILES if bundle.exists(f)] + clean_freeze
    src, deps, note = _direct_deps(bundle)
    unpinned = [d for d in (deps or []) if not _PIN.search(d)]

    frozen_present = [f for f in FROZEN_FILES if bundle.exists(f)] + clean_freeze
    mention_re = re.compile(cfg.get("frozen_mention", FROZEN_MENTION))
    docs = _all_documents(bundle)
    texts = {bundle.document_name(k) or k: t for k, t in docs.items()}
    texts.setdefault(bundle.report_md_name, bundle.report_md or "")
    if bundle.exists("env.def"):
        texts["env.def"] = bundle.read_text("env.def")
    texts.update(bundle.code_scripts)
    frozen_mentioned = sorted(k for k, t in texts.items() if mention_re.search(t))

    parts = {
        "lockfile": {"ok": bool(lock), "files": lock},
        "direct_deps_pinned": {"ok": deps is not None and not unpinned, "source": src,
                               "n_deps": len(deps or []), "unpinned": [_dep_name(d) for d in unpinned],
                               **({"note": note} if note else {})},
        "frozen_record": {"ok": bool(frozen_present or frozen_mentioned), "present": frozen_present,
                          "mentioned_in": frozen_mentioned},
    }
    if r_locks:
        no_version = [f"{t['file']}: {n}" for t in r_locks for n in t["no_version"]]
        parts["r_packages"] = {"ok": not no_version and all(t["n_rows"] for t in r_locks),
                               "files": [t["file"] for t in r_locks],
                               "n_packages": sum(t["n_rows"] for t in r_locks), "no_version": no_version}
    pins: dict[str, tuple[str, str]] = {}
    for t in freeze + r_locks:
        for name, ver in t["pins"].items():
            pins.setdefault(_norm_pkg(name), (ver, t["file"]))
    if pins:
        parts["versions_match_lock"] = _versions_match_lock(docs, pins, cfg.get("version_packages"))
    images = _container_images(texts, cfg.get("image_pattern", IMAGE_PATTERN))
    metrics = {**parts, "container_image": images}

    failed = [k for k, v in parts.items() if not v["ok"]]
    if failed:
        why = []
        if "lockfile" in failed:
            why.append("no lockfile")
        if "direct_deps_pinned" in failed:
            why.append(note or "unpinned: " + ", ".join(parts["direct_deps_pinned"]["unpinned"]))
        if "frozen_record" in failed:
            why.append("no frozen requirements present or mentioned")
        if "r_packages" in failed:
            why.append("R package table has rows without a version")
        if "versions_match_lock" in failed:
            v = parts["versions_match_lock"]
            bad = [f"{r['package']} {r['stated']} ({r['document']}) vs lock {r['lock']}" for r in v["mismatch"]]
            bad += [f"{p} not in the lock files" for p in v.get("not_in_lock", [])]
            why.append("quoted versions differ from the lock: " + ", ".join(bad))
        return CheckResult.complete("", False, metrics, "; ".join(why))
    tail = ""
    if "r_packages" in parts:
        tail += f", {parts['r_packages']['n_packages']} R packages with a version"
    if "versions_match_lock" in parts:
        tail += f", {parts['versions_match_lock']['n_match']} quoted versions match the lock"
    if images["n_pinned"]:
        tail += f", {images['n_pinned']} pinned container image"
    return CheckResult.complete("", True, metrics, f"lockfile {lock[0]}, {len(deps)} direct deps pinned, "
                                "frozen record " + (frozen_present[0] if frozen_present
                                                    else "mentioned in " + ", ".join(frozen_mentioned)) + tail)


# --------------------------------------------------------------------------- de_summary_sanity

DE_COLS = {"status": "status", "contrast": "contrast", "cell_type": "cell_type",
           "donors_test": "donors_test", "donors_ref": "donors_ref", "genes_tested": "genes_tested",
           "up": "up_padj05", "down": "down_padj05", "reason": "reason"}


def de_summary_file(bundle, cfg) -> str:
    return cfg.get("file") or _manifest_file(bundle, "de_summary") or "outputs/de_summary.csv"


def _read_donor_meta(path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _donor_groups(rows, cols, cfg, ctx) -> dict:
    """Sub-check: donors on each side belong to the contrast's stated groups (needs donors.csv)."""
    meta_dir = ctx.get("meta_dir")
    fname = cfg.get("donors_file", "donors.csv")
    if meta_dir is None:
        return {"status": "skipped", "reason": "no self_checks.meta directory configured"}
    path = meta_dir / fname
    if not path.is_file():
        return {"status": "skipped", "reason": f"missing input: {path.name} not in meta directory "
                f"{ctx['config'].get('self_checks', {}).get('meta', str(meta_dir))}"}
    contrasts = cfg.get("contrast_groups") or {}
    if not contrasts:
        return {"status": "skipped", "reason": "no contrast_groups configured"}
    meta = _read_donor_meta(path)
    donor_col = cfg.get("donor_col", "donor")
    if meta and donor_col not in meta[0]:
        raise ExtractError(f"donor column {donor_col!r} not in {fname}")
    out, n_bad, unmapped = [], 0, set()
    for r in rows:
        contrast = r.get(cols["contrast"], "")
        spec = contrasts.get(contrast)
        if spec is None:
            unmapped.add(contrast)
            continue
        entry = {"cell_type": r.get(cols["cell_type"]), "contrast": contrast}
        for side, key in (("test", "donors_test"), ("ref", "donors_ref")):
            allowed = {m[donor_col] for m in apply_filter(meta, spec.get(side))}
            stated = _split_donors(r.get(cols[key]))
            wrong = [d for d in stated if d not in allowed]
            entry[side] = {"n": len(stated), "outside_group": wrong,
                           "group_not_used": sorted(allowed - set(stated), key=lambda x: (len(x), x))}
            n_bad += bool(wrong)
        out.append(entry)
    return {"status": "complete", "passed": n_bad == 0, "n_rows_checked": len(out), "n_sides_wrong": n_bad,
            "unmapped_contrasts": sorted(unmapped), "rows": [e for e in out if e["test"]["outside_group"]
                                                             or e["ref"]["outside_group"]]}


@register("consistency", "de_summary_sanity")
def de_summary_sanity(bundle, cfg, ctx) -> CheckResult:
    """Options: ``file`` (default: manifest ``de_summary.file`` or ``outputs/de_summary.csv``),
    ``columns`` (overrides of :data:`DE_COLS`), ``tested_value`` (default ``tested``),
    ``skipped_prefix`` (default ``skipped``), ``donors_file`` (default ``donors.csv`` in the
    ``self_checks.meta`` dir), ``donor_col`` and ``contrast_groups``:
    ``{contrast: {"test": <filter>, "ref": <filter>}}`` using the extractor filter syntax over
    ``donors.csv`` rows."""
    rel = de_summary_file(bundle, cfg)
    table = bundle.table(rel)
    rows, columns = table.rows, table.columns
    cols = {**DE_COLS, **(cfg.get("columns") or {})}
    tested_value = cfg.get("tested_value", "tested")
    skipped_prefix = cfg.get("skipped_prefix", "skipped")
    has_status = cols["status"] in columns

    tested, skipped, other = [], [], []
    for r in rows:
        st = (r.get(cols["status"]) or "").strip() if has_status else tested_value
        if st == tested_value:
            tested.append(r)
        elif st.lower().startswith(skipped_prefix):
            skipped.append(r)
        else:
            other.append(r)

    def label(r):
        return f"{r.get(cols['cell_type'], '?')}/{r.get(cols['contrast'], '?')}"

    problems: dict[str, list[str]] = {"donor_overlap": [], "up_down_exceed_tested": [],
                                      "missing_counts": [], "skipped_without_reason": [],
                                      "unknown_status": [label(r) for r in other]}
    has_donors = cols["donors_test"] in columns and cols["donors_ref"] in columns
    for r in tested:
        if has_donors:
            t, ref = set(_split_donors(r[cols["donors_test"]])), set(_split_donors(r[cols["donors_ref"]]))
            if t & ref:
                problems["donor_overlap"].append(f"{label(r)}: " + ",".join(sorted(t & ref)))
        g, u, d = (_num(r.get(cols[k])) for k in ("genes_tested", "up", "down"))
        if g is None or u is None or d is None:
            problems["missing_counts"].append(label(r))
        elif u + d > g:
            problems["up_down_exceed_tested"].append(f"{label(r)}: {u}+{d} > {g}")
    for r in skipped:
        st = (r.get(cols["status"]) or "").strip()
        reason = st[len(skipped_prefix):].strip(" :-()") or (r.get(cols["reason"]) or "").strip()
        if not reason:
            problems["skipped_without_reason"].append(label(r))

    groups = _donor_groups(tested, cols, cfg, ctx)
    metrics = {"file": rel, "n_rows": len(rows), "n_tested": len(tested), "n_skipped": len(skipped),
               "n_other": len(other), "donor_columns": has_donors,
               "problems": {k: v for k, v in problems.items() if v}, "donor_groups": groups}
    hard = [k for k in ("donor_overlap", "up_down_exceed_tested", "skipped_without_reason")
            if problems[k]]
    if groups.get("status") == "complete" and not groups["passed"]:
        hard.append("donors_outside_group")
    if hard:
        return CheckResult.complete("", False, metrics, "problems: " + ", ".join(hard))
    soft = [k for k in ("missing_counts", "unknown_status") if problems[k]]
    if not has_donors:
        soft.append("no donor columns")
    tail = f"; donor groups {groups['status']}" + (f" ({groups['reason']})" if "reason" in groups else "")
    if soft:
        return CheckResult.complete("", False, metrics, "not verified: " + ", ".join(soft) + tail, level="warn")
    return CheckResult.complete("", True, metrics,
                                f"{len(tested)} tested + {len(skipped)} skipped rows consistent" + tail)


# --------------------------------------------------------------------------- tables_agree

RELATION_TYPES = ("sum_equal", "row_sum_equals_column", "rows_sum_to", "non_increasing",
                  "rowcount_equals_difference")
_MAX_VIOLATIONS = 10


def _term_value(bundle, spec: dict):
    """One number from an extractor-style spec (``agg`` defaults to ``sum``)."""
    if not isinstance(spec, dict):
        raise ExtractError("a term must be an object with 'file'")
    value = extract_one(bundle, {"agg": "sum", **spec})
    if _num(value) is None:
        raise ExtractError(f"{spec.get('file')}: value is not a number: {value!r}")
    return value


def _term_label(spec: dict) -> str:
    if spec.get("label"):
        return str(spec["label"])
    col = spec.get("column") or spec.get("columns") or spec.get("agg", "rows")
    return f"{spec.get('file')}:{col if isinstance(col, str) else '+'.join(col)}"


def _row_columns(table, rel: dict, key: str | None) -> list[str]:
    """Columns a row relation works on: ``column``/``columns`` (patterns, minus ``exclude``), or
    every column but the key."""
    if "column" in rel or "columns" in rel:
        cols = select_columns(table.columns, rel)
    else:
        excl = rel.get("exclude") or []
        excl = excl if isinstance(excl, list) else [excl]
        cols = [c for c in table.columns if not any(fnmatch.fnmatchcase(c, p) for p in excl)]
    cols = [c for c in cols if c != key]
    if not cols:
        raise ExtractError("no columns selected")
    return cols


def _cell(row: dict, col: str, where: str):
    v = _num(row.get(col))
    if v is None:
        raise ExtractError(f"non-numeric cell in column {col!r} ({where}): {row.get(col)!r}")
    return v


def _row_label(row: dict, key: str | None, i: int) -> str:
    return str(row.get(key)) if key and row.get(key) not in (None, "") else f"row {i + 1}"


def _rel_sum_equal(bundle, rel, tol):
    terms = rel.get("terms") or []
    if len(terms) < 2:
        raise ExtractError("'terms' needs at least two entries")
    values = {_term_label(t): _jsonable(_term_value(bundle, t)) for t in terms}
    nums = [_num(v) for v in values.values()]
    ok = max(nums) - min(nums) <= tol
    return ok, {"values": values}, [] if ok else [{"values": values}]


def _rel_row_sum_equals_column(bundle, rel, tol):
    key = rel.get("key")
    other = rel.get("other") or {}
    if not key or not other.get("file") or not other.get("column"):
        raise ExtractError("needs 'key' and 'other': {'file', 'column'}")
    table, ref = bundle.table(rel["file"]), bundle.table(other["file"])
    cols = _row_columns(table, rel, key)
    okey = other.get("key", key)
    for t, k, name in ((table, key, rel["file"]), (ref, okey, other["file"])):
        if k not in t.columns:
            raise ExtractError(f"key column {k!r} not in {name}")
    if other["column"] not in ref.columns:
        raise ExtractError(f"column {other['column']!r} not in {other['file']}")
    ref_rows = {}
    for r in ref.rows:
        if r.get(okey) in ref_rows:
            raise ExtractError(f"duplicate key {r.get(okey)!r} in {other['file']}")
        ref_rows[r.get(okey)] = r
    bad, seen = [], set()
    for i, r in enumerate(table.rows):
        k = r.get(key)
        seen.add(k)
        total = sum(_cell(r, c, _row_label(r, key, i)) for c in cols)
        if k not in ref_rows:
            bad.append({"key": k, "row_sum": total, "other": None, "detail": f"key not in {other['file']}"})
            continue
        expect = _cell(ref_rows[k], other["column"], str(k))
        if abs(total - expect) > tol:
            bad.append({"key": k, "row_sum": total, "other": expect})
    bad += [{"key": k, "row_sum": None, "other": _jsonable(ref_rows[k].get(other["column"])),
             "detail": f"key not in {rel['file']}"} for k in ref_rows if k not in seen]
    return not bad, {"n_rows": len(table.rows), "n_columns": len(cols)}, bad


def _rel_rows_sum_to(bundle, rel, tol):
    if _num(rel.get("value")) is None:
        raise ExtractError("needs a numeric 'value'")
    target, key = _num(rel["value"]), rel.get("key")
    table = bundle.table(rel["file"])
    cols = _row_columns(table, rel, key)
    sums = [(_row_label(r, key, i), sum(_cell(r, c, _row_label(r, key, i)) for c in cols))
            for i, r in enumerate(table.rows)]
    bad = [{"key": k, "row_sum": round(v, 10)} for k, v in sums if abs(v - target) > tol]
    info = {"n_rows": len(sums), "n_columns": len(cols)}
    if sums:
        info["observed_min"], info["observed_max"] = (round(min(v for _, v in sums), 10),
                                                      round(max(v for _, v in sums), 10))
    return not bad, info, bad


def _rel_non_increasing(bundle, rel, tol):
    cols, key = rel.get("columns"), rel.get("key")
    if not isinstance(cols, list) or len(cols) < 2:
        raise ExtractError("'columns' must list at least two column names, in order")
    table = bundle.table(rel["file"])
    for c in cols:
        if c not in table.columns:
            raise ExtractError(f"column {c!r} not in {rel['file']}")
    bad = []
    for i, r in enumerate(table.rows):
        vals = [_cell(r, c, _row_label(r, key, i)) for c in cols]
        for j in range(1, len(vals)):
            if vals[j] > vals[j - 1] + tol:
                bad.append({"key": _row_label(r, key, i), "columns": [cols[j - 1], cols[j]],
                            "values": [vals[j - 1], vals[j]]})
                break
    return not bad, {"n_rows": len(table.rows), "n_columns": len(cols)}, bad


def _rel_rowcount_equals_difference(bundle, rel, tol):
    if not isinstance(rel.get("minuend"), dict) or not isinstance(rel.get("subtrahend"), dict):
        raise ExtractError("needs 'minuend' and 'subtrahend' terms")
    n_rows = len(apply_filter(bundle.table(rel["file"]).rows, rel.get("filter")))
    a, b = _term_value(bundle, rel["minuend"]), _term_value(bundle, rel["subtrahend"])
    info = {"n_rows": n_rows, "minuend": _jsonable(a), "subtrahend": _jsonable(b), "difference": _jsonable(a - b)}
    ok = abs(n_rows - (a - b)) <= tol
    return ok, info, [] if ok else [{"rowcount": n_rows, "difference": _jsonable(a - b)}]


_RELATIONS = {"sum_equal": _rel_sum_equal, "row_sum_equals_column": _rel_row_sum_equals_column,
              "rows_sum_to": _rel_rows_sum_to, "non_increasing": _rel_non_increasing,
              "rowcount_equals_difference": _rel_rowcount_equals_difference}


@register("consistency", "tables_agree")
def tables_agree(bundle, cfg, ctx) -> CheckResult:
    """Relations between tables, declared in ``relations``. Every relation has ``type``, an
    optional ``name`` and ``tolerance`` (absolute, default 0):

    - ``sum_equal``: ``terms`` (two or more extractor specs, ``agg`` defaults to ``sum``) all give
      the same number.
    - ``row_sum_equals_column``: per row of ``file``, the sum of ``columns`` (default: every
      column but ``key``; ``exclude`` drops more) equals ``other.column`` of ``other.file``,
      joined on ``key`` (``other.key`` if named differently). A key present on one side only is
      a violation. One column on the left compares two columns.
    - ``rows_sum_to``: per row of ``file``, the sum of the columns equals ``value``.
    - ``non_increasing``: per row of ``file``, the listed ``columns`` never increase left to right.
    - ``rowcount_equals_difference``: the row count of ``file`` (after ``filter``) equals
      ``minuend`` minus ``subtrahend`` (extractor specs).

    Per relation the status is ``holds``, ``violated``, ``missing_input`` (a table is absent) or
    ``error`` (bad spec, missing column, non-numeric cell). Fails on any ``violated``; warns when
    a relation could not be evaluated; skipped when no table of any relation exists.
    """
    relations = cfg.get("relations") or []
    if not relations:
        return CheckResult.skipped("", "no relations configured")
    rows, first_missing = [], None
    for i, rel in enumerate(relations):
        rel = rel if isinstance(rel, dict) else {}
        kind = rel.get("type")
        row = {"name": rel.get("name") or f"{kind}#{i + 1}", "type": kind}
        try:
            if kind not in _RELATIONS:
                raise ExtractError(f"type must be one of {RELATION_TYPES}, got {kind!r}")
            if kind != "sum_equal" and not rel.get("file"):
                raise ExtractError("'file' required")
            ok, info, bad = _RELATIONS[kind](bundle, rel, float(rel.get("tolerance", 0)))
            row.update(info)
            row["status"] = "holds" if ok else "violated"
            if bad:
                row["n_violations"] = len(bad)
                row["violations"] = bad[:_MAX_VIOLATIONS]
        except MissingInput as e:
            row["status"], row["detail"] = "missing_input", str(e)
            first_missing = first_missing or e
        except (ExtractError, ValueError, TypeError, KeyError) as e:
            row["status"], row["detail"] = "error", f"{type(e).__name__}: {e}"[:300]
        rows.append(row)

    if first_missing is not None and all(r["status"] == "missing_input" for r in rows):
        raise first_missing
    counts = {s: sum(r["status"] == s for r in rows) for s in ("holds", "violated", "missing_input", "error")}
    metrics = {"n_relations": len(rows), **{f"n_{k}": v for k, v in counts.items()}, "relations": rows}
    bad = [r["name"] for r in rows if r["status"] == "violated"]
    if bad:
        return CheckResult.complete("", False, metrics, "tables disagree: " + ", ".join(bad))
    soft = [r["name"] for r in rows if r["status"] in ("missing_input", "error")]
    if soft:
        return CheckResult.complete("", False, metrics,
                                    f"{counts['holds']} relations hold; not evaluated: " + ", ".join(soft),
                                    level="warn")
    return CheckResult.complete("", True, metrics, f"all {len(rows)} relations between tables hold")
