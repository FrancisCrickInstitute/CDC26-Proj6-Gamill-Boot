#!/usr/bin/env python3
"""celltype-concordance: compare two cell-type labellings of the same cells, cell by cell.

Takes the labels a study's authors published and the labels another annotation
gave the same cells, puts both on Cell Ontology (CL) terms, accounts for every
author cell, and measures the overlap with the Jaccard index and a donor-level
confidence interval.

Usage:
    python celltype_concordance.py --input author_labels.tsv --ours our_labels.tsv \
        --author-columns major,subtype --our-columns class,subclass --donor-column donor \
        --ontology cl-basic.obo --tissue "cerebral cortex" --species human --output out/
    python celltype_concordance.py --demo --output /tmp/celltype_concordance_demo
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import re
import shlex
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

_SKILL_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SKILL_DIR.parent.parent
for _p in (str(_PROJECT_ROOT), str(_SKILL_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from clawbio.common.download_script import SlurmOptions, _slurm_header  # noqa: E402
from clawbio.common.report import (  # noqa: E402
    generate_report_footer,
    generate_report_header,
    skill_version,
    write_result_json,
)
from clawbio.common.reproducibility import (  # noqa: E402
    write_checksums,
    write_commands_sh,
    write_environment_yml,
)

SKILL_NAME = "celltype-concordance"
EXAMPLES = _SKILL_DIR / "examples"
MAPPER_DIR = _SKILL_DIR.parent / "celltype-ontology-mapper"
DEFAULT_ANCHORS = _SKILL_DIR / "references" / "broad_classes_cns.tsv"
SCRIPT_REL = "skills/celltype-concordance/celltype_concordance.py"

STATUSES = ("compared", "no_author_label", "author_label_not_a_cell_type", "not_in_our_input",
            "removed_by_our_qc", "our_label_missing", "our_doublet_or_low_quality", "no_cl_term_author",
            "no_cl_term_ours")
# Author-labelled cells for which we made no usable call: counted against us on the second denominator.
NO_CALL = ("not_in_our_input", "removed_by_our_qc", "our_label_missing", "our_doublet_or_low_quality",
           "no_cl_term_ours")
DENOMINATORS = ("both_labelled", "all_author_labelled")
LEVELS = ("broad", "fine")
RELATIONS = ("same_term", "author_finer", "ours_finer", "different_same_broad_class", "different_broad_class",
             "not_comparable")
MISSING = frozenset({"", "nan", "NaN", "NA", "<NA>"})
NO_TERM_TOKENS = frozenset({"", "unmapped", "na", "nan", "none", "sssom:notermfound"})
REVIEWED = frozenset({"supplied", "reused", "auto", "curated"})
NO_CALL_LABEL = "(no call)"

# Default threshold for "concordant": Hennig's guideline that a cluster with mean bootstrap Jaccard of 0.75 or
# more is valid and stable (fpc::clusterboot documentation; Hennig 2007). It was written for the stability of
# one clustering under resampling, not for agreement between two annotations, so it is a borrowed convention.
DEFAULT_THRESHOLD = 0.75
THRESHOLD_SOURCE = ("Hennig's guideline for bootstrap cluster stability (fpc::clusterboot documentation; "
                    "Hennig 2007, Comput Stat Data Anal 52:258, doi:10.1016/j.csda.2006.11.025): a mean Jaccard "
                    "of 0.75 or more marks a valid, stable cluster")

# Each resample of a summary measure recomputes the adjusted mutual information, whose cost grows with
# cells x labels. Above this size the bootstrap and naive resamples (cross-checks only) are reduced in
# proportion, never below 50, and the number used is written beside every interval.
RESAMPLE_BUDGET = 5_000_000

_stats = None


def load_stats():
    """The statistics module, loaded by path as ClawBio skills have no package structure."""
    global _stats
    if _stats is None:
        name = "celltype_concordance_stats"
        if name in sys.modules:
            _stats = sys.modules[name]
        else:
            spec = importlib.util.spec_from_file_location(name, _SKILL_DIR / f"{name}.py")
            _stats = importlib.util.module_from_spec(spec)
            sys.modules[name] = _stats
            spec.loader.exec_module(_stats)
    return _stats


def load_mapper():
    """celltype-ontology-mapper, the only code here that parses OBO or maps a label to CL."""
    name = "celltype_ontology_mapper"
    if name in sys.modules:
        return sys.modules[name]
    path = MAPPER_DIR / f"{name}.py"
    if not path.exists():
        raise SystemExit(f"ERROR: {SKILL_NAME} needs the sibling skill celltype-ontology-mapper at {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# --------------------------------------------------------------------------- reading tables


def _comment_lines(path: Path, opener) -> int:
    n = 0
    with opener(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("#"):
                break
            n += 1
    return n


def read_cell_table(path: Path | str, id_column: str | None = None) -> pd.DataFrame:
    """One row per cell, every value a string, indexed by cell ID.

    Text tables (.tsv/.csv/.txt, optionally .gz) use id_column or their first
    column as the cell ID. An .h5ad contributes only its obs: the expression
    matrix is never opened.
    """
    path = Path(path)
    name = path.name.lower()
    if name.endswith((".h5ad.gz", ".h5ad.bz2", ".h5ad.zst")):
        raise SystemExit(f"ERROR: {path.name} is a compressed .h5ad, which cannot be read in place. "
                         "decompress it to scratch first (gunzip -c file.h5ad.gz > $SCRATCH/file.h5ad) and "
                         "pass the decompressed file.")
    if name.endswith((".rds", ".rds.gz", ".rdata")):
        raise SystemExit(f"ERROR: {path.name} is an R object. Write its meta.data to a table first, in R: "
                         "obj <- readRDS(f); write.csv(obj@meta.data, 'meta.csv'). For a double-gzipped file "
                         "use obj <- readRDS(gzcon(gzfile(f, 'rb'))).")
    if name.endswith(".h5ad"):
        import h5py
        from anndata.io import read_elem
        with h5py.File(path, "r") as fh:
            obs = read_elem(fh["obs"])
        df = pd.DataFrame({c: obs[c].astype(str).to_numpy() for c in obs.columns},
                          index=pd.Index(obs.index.astype(str), name="cell_id"))
        df = df.replace({"nan": "", "None": "", "<NA>": ""})
        if id_column:
            df = df.set_index(id_column, drop=True)
        return df
    import gzip
    opener = gzip.open if name.endswith(".gz") else open
    stem = name[:-3] if name.endswith(".gz") else name
    sep = "," if stem.endswith(".csv") else "\t"
    df = pd.read_csv(path, sep=sep, dtype=str, keep_default_na=False, skiprows=_comment_lines(path, opener))
    col = id_column or df.columns[0]
    if col not in df.columns:
        raise SystemExit(f"ERROR: no column {col!r} in {path.name}; columns are {', '.join(df.columns)}")
    df = df.set_index(col, drop=True)
    df.index = df.index.astype(str)
    df.index.name = "cell_id"
    return df.astype(object).where(df.notna(), "")


def read_ids(path: Path | str) -> set[str]:
    path = Path(path)
    if path.suffix.lower() in (".txt", ".ids", ".list"):
        return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}
    return set(read_cell_table(path).index)


def _fmt(value) -> str:
    if value is None:
        return ""
    if isinstance(value, (bool, np.bool_)):
        return "1" if value else "0"
    if isinstance(value, (float, np.floating)):
        return "" if math.isnan(value) else format(float(value), ".10g")
    if isinstance(value, (int, np.integer)):
        return str(int(value))
    return str(value)


def write_tsv(path: Path, header: list[str], rows: list[dict | list]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow([_fmt(r.get(h)) for h in header] if isinstance(r, dict) else [_fmt(v) for v in r])
    return path


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-") or "label"


def _alnum(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


# --------------------------------------------------------------------------- hierarchy


def load_broad_classes(path: Path | str, onto) -> list[tuple[str, str]]:
    """Anchor terms for the broad level, each checked against the loaded ontology release."""
    rows = load_mapper().read_tsv(Path(path))
    out, problems = [], []
    for r in rows:
        cid, name = (r.get("cl_id") or "").strip(), (r.get("cl_name") or "").strip()
        term = onto.terms.get(cid)
        if term is None:
            problems.append(f"{cid} ({name}) is not in {onto.version}")
        elif term.obsolete:
            repl = ", ".join(term.replaced_by) or "none listed"
            problems.append(f"{cid} ({name}) is obsolete in {onto.version}; replaced_by: {repl}")
        elif name and term.name.lower() != name.lower():
            problems.append(f"{cid} has name {term.name!r} in {onto.version}, not {name!r}")
        else:
            out.append((cid, term.name))
    if problems or not out:
        raise ValueError("broad-class anchors failed validation: " + "; ".join(problems or ["no anchors"]))
    return out


def broad_class(term: str, onto, anchors: list[tuple[str, str]]) -> tuple[str, str]:
    """(class, role) of a term at the broad level.

    role is "anchor" when the term sits at or below an anchor, "above_anchor"
    when it is too coarse to pick one, and "unanchored" when no anchor is related.
    """
    below = [a for a, _ in anchors if onto.is_descendant_or_self(term, a)]
    if below:
        return max(below, key=lambda a: len(onto.ancestors(a))), "anchor"
    if any(onto.is_descendant_or_self(a, term) for a, _ in anchors):
        return term, "above_anchor"
    return term, "unanchored"


def related(a: str, b: str, onto) -> bool:
    return bool(a) and bool(b) and (onto.is_descendant_or_self(a, b) or onto.is_descendant_or_self(b, a))


def relation(a: str, b: str, onto, anchors: list[tuple[str, str]]) -> str:
    """How the authors' CL term a stands to ours, b."""
    if not a or not b:
        return "not_comparable"
    if a == b:
        return "same_term"
    if onto.is_descendant_or_self(a, b):
        return "author_finer"
    if onto.is_descendant_or_self(b, a):
        return "ours_finer"
    same = broad_class(a, onto, anchors)[0] == broad_class(b, onto, anchors)[0]
    return "different_same_broad_class" if same else "different_broad_class"


def membership(term: str, cls: str, onto) -> str:
    """Is a cell labelled `term` in class `cls`: "in", "out", or "unresolved" (too coarse to say)."""
    if not term:
        return "out"
    if onto.is_descendant_or_self(term, cls):
        return "in"
    if onto.is_descendant_or_self(cls, term):
        return "unresolved"
    return "out"


def fine_classes(a_terms: set[str], b_terms: set[str], onto) -> dict:
    """The finest classes both sides resolve.

    A used term is a class unless the other side only reaches it from above (it
    uses an ancestor but nothing at or below the term). Such a term is finer than
    the other side resolves, so its cells are judged at that ancestor instead.
    """
    a_terms, b_terms = {t for t in a_terms if t}, {t for t in b_terms if t}
    classes, coarser = [], {}
    for term in sorted(a_terms | b_terms):
        blocked = None
        for other in (a_terms, b_terms):
            if any(onto.is_descendant_or_self(o, term) for o in other):
                continue
            above = [o for o in other if onto.is_descendant_or_self(term, o)]
            if above:
                blocked = max(above, key=lambda o: (len(onto.ancestors(o)), o))
        if blocked is None:
            classes.append(term)
        else:
            coarser[term] = blocked
    return {"classes": classes, "coarser_on_other_side": coarser}


def broad_classes_in_use(a_terms: set[str], b_terms: set[str], onto, anchors) -> list[tuple[str, str]]:
    """Anchors, then the most general unanchored terms either side uses, as (id, role)."""
    out = [(a, "anchor") for a, _ in anchors]
    loose = sorted(t for t in (a_terms | b_terms) if t and broad_class(t, onto, anchors)[1] == "unanchored")
    for t in loose:
        if not any(o != t and onto.is_descendant_or_self(t, o) for o in loose):
            out.append((t, "unanchored"))
    return out


# --------------------------------------------------------------------------- label mappings


@dataclass
class LabelMap:
    side: str
    column: str
    label: str
    n_cells: int = 0
    cl_id: str = ""
    cl_label: str = ""
    predicate: str = ""
    confidence: str = ""
    status: str = ""
    source: str = ""
    note: str = ""
    subject_id: str = ""
    candidates: str = ""
    unmapped_by_supplier: bool = False

    @property
    def reviewed(self) -> bool:
        """Settled: reviewed, supplied, or ruled not a cell type. Only needs-review is open."""
        return self.status in REVIEWED or self.status == "not-a-cell-type"

    @property
    def is_cell_type(self) -> bool:
        return self.status != "not-a-cell-type"


@dataclass
class Mappings:
    table: dict[tuple[str, str, str], LabelMap] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    unused_curations: list[str] = field(default_factory=list)
    sources: dict[str, str] = field(default_factory=dict)

    def get(self, side: str, column: str, label: str) -> LabelMap:
        return self.table[(side, column, label)]


def _check_cl_id(cid: str, onto) -> str:
    """Empty when the ID is usable, otherwise why it is not."""
    term = onto.terms.get(cid)
    if term is None:
        return f"{cid} is not in {onto.version}"
    if term.obsolete:
        return f"{cid} is obsolete in {onto.version}; replaced_by: {', '.join(term.replaced_by) or 'none listed'}"
    return ""


def read_supplied_mapping(path: Path, columns: list[str]) -> dict[tuple[str, str], str]:
    """{(column, label): cl_id} from a label -> CL table. A table with no 'column' column applies to every column."""
    out: dict[tuple[str, str], str] = {}
    for r in load_mapper().read_tsv(path):
        label = (r.get("label") or r.get("subject_label") or "").strip()
        cid = (r.get("cl_id") or r.get("object_id") or "").strip()
        for col in ([r["column"].strip()] if (r.get("column") or "").strip() else columns):
            if out.get((col, label), cid) != cid:
                raise SystemExit(f"ERROR: {path.name} gives label {label!r} two CL IDs "
                                 f"({out[(col, label)]} and {cid})")
            out[(col, label)] = cid
    return out


def supplied_from_cells(df: pd.DataFrame, pairs: dict[str, str], name: str) -> dict[tuple[str, str], str]:
    """{(column, label): cl_id} from per-cell CL ID columns, e.g. an annotator's own crosswalk."""
    out: dict[tuple[str, str], str] = {}
    for col, cl_col in pairs.items():
        for c in (col, cl_col):
            if c not in df.columns:
                raise SystemExit(f"ERROR: no column {c!r} in the {name} table")
        seen = df[[col, cl_col]].drop_duplicates()
        seen = seen[~seen[col].isin(MISSING)]
        dup = seen[col][seen[col].duplicated()].unique()
        if len(dup):
            raise SystemExit(f"ERROR: column {cl_col!r} gives one label more than one CL ID: "
                             + ", ".join(repr(d) for d in dup[:5]))
        out.update({(col, lab): cid.strip() for lab, cid in zip(seen[col], seen[cl_col])})
    return out


def read_prior(paths: list[Path], dataset: str, assume_reviewed: bool) -> list[dict]:
    """Earlier mapping decisions that may be reused: mapper tables/mappings.tsv or an SSSOM set."""
    out = []
    for path in paths:
        for r in load_mapper().read_tsv(path):
            sid = (r.get("subject_id") or "").strip()
            if dataset and ":" in sid and sid.split(":", 1)[0] != dataset:
                continue
            status = (r.get("status") or "").strip()
            if not status:
                manual = (r.get("mapping_justification") or "").strip() == "semapv:ManualMappingCuration"
                status = "curated" if manual else ("auto" if assume_reviewed else "needs-review")
            out.append({"subject_id": sid, "label": (r.get("subject_label") or "").strip(),
                        "object_id": (r.get("object_id") or "").strip(),
                        "predicate": (r.get("predicate_id") or "").strip(),
                        "confidence": (r.get("confidence") or "").strip(), "status": status, "file": path.name})
    return out


def _find_prior(label: str, prior: list[dict], crosswalk: dict[str, str], mapper) -> tuple[list[dict], str]:
    """Prior rows for a deposit label and the named normalisation that found them."""
    if label in crosswalk:
        target = crosswalk[label]
        return [p for p in prior if target in (p["subject_id"], p["label"])], "crosswalk"
    for name, key in (("exact", lambda s: s), ("alnum_casefold", _alnum),
                      ("mapper_normalise_label", mapper.normalise_label)):
        want = key(label)
        hits = [p for p in prior if want and key(p["label"]) == want]
        if hits:
            return hits, name
    return [], ""


def build_mappings(frames: dict[str, pd.DataFrame], columns: dict[str, list[str]], onto, args,
                   supplied: dict[str, dict[tuple[str, str], str]]) -> Mappings:
    """A CL term, a review status and a source for every label string on both sides."""
    mapper = load_mapper()
    out = Mappings()
    dataset = args.dataset or "LABEL"
    prior = read_prior([Path(p) for p in args.prior_mappings], args.dataset, args.prior_reviewed)
    crosswalk: dict[tuple[str, str], str] = {}
    if args.crosswalk:
        for r in mapper.read_tsv(Path(args.crosswalk)):
            side = (r.get("side") or "author").strip()
            crosswalk[(side, (r.get("label") or "").strip())] = (
                r.get("prior_subject_id") or r.get("prior_label") or "").strip()
    curations = mapper.read_tsv(Path(args.curations)) if args.curations else []
    used_curations: set[int] = set()
    mapper_version = skill_version(MAPPER_DIR / "celltype_ontology_mapper.py")
    mapper_tag = f"celltype-ontology-mapper {mapper_version}"

    for side, df in frames.items():
        routes = set()
        for i, col in enumerate(columns[side]):
            counts = Counter(v for v in df[col] if v not in MISSING and v not in args.no_label[side])
            pending = []
            for label, n in sorted(counts.items()):
                lm = LabelMap(side, col, label, n, subject_id=f"{dataset}:{side}-{_slug(col)}-{_slug(label)}")
                out.table[(side, col, label)] = lm
                reason = mapper.non_cell_type_reason(label, "")
                if reason:
                    lm.status, lm.source, lm.note = "not-a-cell-type", f"{mapper_tag} rule", reason
                elif (col, label) in supplied.get(side, {}) and (
                        supplied[side][(col, label)].lower() not in NO_TERM_TOKENS):
                    cid = supplied[side][(col, label)]
                    lm.status, lm.source = "supplied", f"supplied:{args.supplied_names[side]}"
                    routes.add("supplied")
                    problem = _check_cl_id(cid, onto)
                    if problem:
                        lm.note = f"supplied CL ID rejected: {problem}"
                        out.errors.append(f"{side} label {label!r} ({col}): supplied {problem}")
                    else:
                        lm.cl_id, lm.cl_label = cid, onto.terms[cid].name
                else:
                    # No supplied term (or the supplier marked it unmapped): the mapper proposes one.
                    lm.unmapped_by_supplier = (col, label) in supplied.get(side, {})
                    pending.append(lm)
            if not pending:
                continue
            routes.add("mapper")
            rows = []
            for lm in pending:
                parent = ""
                if i > 0:
                    above = df.loc[df[col] == lm.label, columns[side][i - 1]]
                    above = above[~above.isin(MISSING | args.no_label[side])]
                    if len(above):
                        parent = above.value_counts().index[0]
                rows.append({"subject_id": lm.subject_id, "label": lm.label,
                             "parent_class": "" if parent == lm.label else parent,
                             "tissue": args.tissue, "species": args.species})
            results = mapper.map_rows(rows, onto, default_tissue=args.tissue, default_species=args.species)
            ids = {r.subject_id for r in results}
            labels = Counter(r.subject_label for r in results)
            mine = []
            for n, cur in enumerate(curations):
                sid, lab = (cur.get("subject_id") or "").strip(), (cur.get("subject_label") or "").strip()
                if sid in ids or (not sid and labels.get(lab) == 1):
                    mine.append(cur)
                    used_curations.add(n)
            if mine:
                results, errs = mapper.apply_curations(results, mine, onto)
                out.errors.extend(f"curation: {e}" for e in errs)
            for lm, res in zip(pending, results):
                lm.status, lm.predicate, lm.confidence = res.status, res.predicate_id, f"{res.confidence:.2f}"
                lm.note, lm.source = res.comment, mapper_tag + (" + curation" if res.status == "curated" else "")
                if lm.unmapped_by_supplier:
                    lm.source = f"supplied mapping has no CL term; {lm.source}"
                if res.object_id != mapper.NO_TERM:
                    lm.cl_id, lm.cl_label = res.object_id, res.object_label
                lm.candidates = "; ".join(f"{c.object_id} {c.object_label} ({c.score})" for c in res.candidates[:3])
                if res.status == "curated":
                    continue
                hits, how = _find_prior(lm.label, prior, {k[1]: v for k, v in crosswalk.items() if k[0] == side},
                                        mapper)
                targets = {h["object_id"] for h in hits}
                if len(targets) > 1:
                    lm.note = (f"prior decisions disagree ({', '.join(sorted(targets))}), none reused; " + lm.note)
                    continue
                if not hits:
                    continue
                hit = hits[0]
                lm.predicate, lm.confidence = hit["predicate"], hit["confidence"]
                lm.source = ("supplied mapping has no CL term; " if lm.unmapped_by_supplier else "") + (
                    f"reused:{hit['file']}:{hit['subject_id']} via {how}")
                lm.note = f"prior status {hit['status']}; prior label {hit['label']!r}"
                if hit["object_id"] == mapper.NO_TERM:
                    lm.cl_id = lm.cl_label = ""
                    lm.status = "not-a-cell-type" if hit["status"] == "not-a-cell-type" else "needs-review"
                    continue
                problem = _check_cl_id(hit["object_id"], onto)
                if problem:
                    out.errors.append(f"{side} label {lm.label!r}: prior mapping {problem}")
                    lm.cl_id = lm.cl_label = ""
                    lm.status, lm.note = "needs-review", f"prior mapping rejected: {problem}"
                    continue
                lm.cl_id, lm.cl_label = hit["object_id"], onto.terms[hit["object_id"]].name
                lm.status = "reused" if hit["status"] in ("auto", "curated") else "needs-review"
        made = Counter(lm.status for (s, _, _), lm in out.table.items() if s == side and lm.status != "supplied")
        detail = ", ".join(f"{n} {name}" for name, n in (
            ("reused from an earlier reviewed decision", made["reused"]), ("accepted automatically", made["auto"]),
            ("curated", made["curated"]), ("not yet reviewed", made["needs-review"]),
            ("ruled not a cell type", made["not-a-cell-type"])) if n)
        out.sources[side] = " and ".join(
            {"supplied": f"a supplied label-to-CL mapping ({args.supplied_names[side]})",
             "mapper": f"{mapper_tag} ({detail})"}[r] for r in sorted(routes, reverse=True)) or "no labels"
    out.unused_curations = [
        (c.get("subject_id") or c.get("subject_label") or "").strip()
        for n, c in enumerate(curations) if n not in used_curations]
    return out


# --------------------------------------------------------------------------- matching cells


def _normalisers(dataset: str) -> list[tuple[str, callable]]:
    prefix = re.compile(rf"^{re.escape(dataset)}:" if dataset else r"^[^:\s]+:")
    strip = lambda s: s.strip()  # noqa: E731
    unprefix = lambda s: prefix.sub("", s, count=1)  # noqa: E731
    return [("strip_whitespace", strip), ("strip_dataset_prefix", unprefix),
            ("strip_whitespace+strip_dataset_prefix", lambda s: unprefix(strip(s)))]


def match_cells(author_ids: pd.Index, our_ids: pd.Index, universe: set[str] | None, dataset: str,
                min_rate: float) -> dict:
    """Exact join on cell ID. Below min_rate, try named one-to-one normalisations; never fuzzy-match."""
    target = set(our_ids) | (universe or set())

    def rate(ids) -> float:
        return float(np.mean([i in target for i in ids])) if len(ids) else 0.0

    best = {"normalisation": "none", "match_rate": rate(author_ids), "author_ids": author_ids,
            "our_ids": our_ids, "universe": universe}
    if best["match_rate"] >= min_rate:
        return best
    for name, fn in _normalisers(dataset):
        a, b = author_ids.map(fn), our_ids.map(fn)
        if a.has_duplicates or b.has_duplicates:
            continue
        uni = {fn(u) for u in universe} if universe else None
        target = set(b) | (uni or set())
        r = rate(a)
        if r > best["match_rate"]:
            best = {"normalisation": name, "match_rate": r, "author_ids": a, "our_ids": b, "universe": uni}
    if best["match_rate"] < min_rate:
        raise SystemExit(
            f"ERROR: only {best['match_rate']:.1%} of the authors' cell IDs are in our table "
            f"(--min-match-rate {min_rate}). No named one-to-one normalisation fixes it and fuzzy matching is "
            f"never used. Author IDs look like {list(author_ids[:3])}; ours like {list(our_ids[:3])}.")
    return best


# --------------------------------------------------------------------------- one column pair


@dataclass
class PairResult:
    author_column: str
    our_column: str
    cells: pd.DataFrame
    status_counts: dict
    levels: dict
    per_class: list[dict]
    summary: list[dict]
    notes: dict


def assign_status(author: pd.Series, ours: pd.Series, in_ours: pd.Series, in_universe: pd.Series | None,
                  maps: Mappings, acol: str, bcol: str, no_label: dict[str, frozenset]) -> pd.DataFrame:
    """Status, CL terms and review flags for every author cell (one row each, in the authors' order)."""
    a_none, b_none = MISSING | no_label["author"], MISSING | no_label["ours"]
    a_lm = {lab: maps.get("author", acol, lab) for lab in set(author) - a_none}
    b_lm = {lab: maps.get("ours", bcol, lab) for lab in set(ours) - b_none}
    cells = pd.DataFrame({"author_label": author.to_numpy(), "our_label": ours.to_numpy()}, index=author.index)
    a_missing, b_missing = cells["author_label"].isin(a_none), cells["our_label"].isin(b_none)
    cells["author_missing"], cells["our_missing"] = a_missing, b_missing
    cells["author_cl_id"] = cells["author_label"].map(lambda v: a_lm[v].cl_id if v in a_lm else "")
    cells["our_cl_id"] = cells["our_label"].map(lambda v: b_lm[v].cl_id if v in b_lm else "")
    a_type = cells["author_label"].map(lambda v: a_lm[v].is_cell_type if v in a_lm else True)
    b_type = cells["our_label"].map(lambda v: b_lm[v].is_cell_type if v in b_lm else True)
    cells["author_reviewed"] = cells["author_label"].map(lambda v: a_lm[v].reviewed if v in a_lm else True)
    cells["our_reviewed"] = cells["our_label"].map(lambda v: b_lm[v].reviewed if v in b_lm else True)
    present = in_ours.to_numpy()
    unseen = np.zeros(len(cells), bool) if in_universe is None else ~in_universe.to_numpy() & ~present
    conditions = [
        a_missing.to_numpy(), ~a_type.to_numpy(), unseen, ~present, b_missing.to_numpy(), ~b_type.to_numpy(),
        (cells["author_cl_id"] == "").to_numpy(), (cells["our_cl_id"] == "").to_numpy()]
    cells["status"] = np.select(conditions, list(STATUSES[1:]), default="compared")
    cells.loc[cells["status"] != "compared", "our_cl_id"] = cells["our_cl_id"].where(
        ~cells["status"].isin(NO_CALL), "")
    return cells


def build_level(pairs: pd.DataFrame, donors: list[str], classes: list[str], onto, level: str, anchors):
    """LevelCounts for one level from donor x (author term, our term) counts.

    pairs has columns donor, a, b, n; b is '' where we made no call. Returns the
    counts, the per-pair membership of our set (for reporting) and the harmonised
    label names of the partition table.
    """
    st = load_stats()
    keys = sorted(set(zip(pairs["a"], pairs["b"])))
    index = {k: i for i, k in enumerate(keys)}
    counts = np.zeros((len(donors), len(keys)))
    donor_index = {d: i for i, d in enumerate(donors)}
    for d, a, b, n in zip(pairs["donor"], pairs["a"], pairs["b"], pairs["n"]):
        counts[donor_index[d], index[(a, b)]] += n
    shape = (len(keys), len(classes))
    inter, union, author, ours, unresolved = (np.zeros(shape) for _ in range(5))
    for r, (a, b) in enumerate(keys):
        for k, cls in enumerate(classes):
            ma, mb = membership(a, cls, onto), membership(b, cls, onto)
            if "unresolved" in (ma, mb):
                unresolved[r, k] = float("in" in (ma, mb))
                continue
            inter[r, k] = float(ma == "in" and mb == "in")
            union[r, k] = float(ma == "in" or mb == "in")
            author[r, k] = float(ma == "in")
            ours[r, k] = float(mb == "in")

    def level_label(term: str) -> str:
        return broad_class(term, onto, anchors)[0] if level == "broad" else term

    labels: dict[str, int] = {}
    rows, cols = np.zeros(len(keys), int), np.zeros(len(keys), int)
    for r, (a, b) in enumerate(keys):
        if not b:
            la, lb = level_label(a), NO_CALL_LABEL
        elif related(a, b, onto):
            la = lb = level_label(b if onto.is_descendant_or_self(a, b) else a)
        else:
            la, lb = level_label(a), level_label(b)
        rows[r] = labels.setdefault(la, len(labels))
        cols[r] = labels.setdefault(lb, len(labels))
    level_counts = st.LevelCounts(counts, inter, union, author, rows, cols, max(len(labels), 1))
    return level_counts, ours, unresolved, list(labels)


def evaluate_pair(cells: pd.DataFrame, onto, anchors, args, *, n_boot: int, acol: str, bcol: str,
                  n_naive: int = 0) -> PairResult:
    """Every statistic for one (author column, our column) pair."""
    st = load_stats()
    status_counts = {s: int((cells["status"] == s).sum()) for s in STATUSES}
    donors = sorted(cells["donor"].unique())
    compared = cells[cells["status"] == "compared"]
    strict = cells[cells["status"].isin(("compared", *NO_CALL))]
    a_terms, b_terms = set(compared["author_cl_id"]), set(compared["our_cl_id"])
    fine = fine_classes(a_terms | set(strict["author_cl_id"]), b_terms, onto)
    broad = broad_classes_in_use(a_terms | set(strict["author_cl_id"]), b_terms, onto, anchors)
    class_sets = {"broad": [c for c, _ in broad], "fine": fine["classes"]}
    roles = {"broad": dict(broad), "fine": dict.fromkeys(fine["classes"], "fine")}
    levels, per_class, summary = {}, [], []
    rng_seed = args.seed
    for den, frame in zip(DENOMINATORS, (compared, strict)):
        pairs = (frame.groupby(["donor", "author_cl_id", "our_cl_id"], sort=True).size().reset_index(name="n")
                 .rename(columns={"author_cl_id": "a", "our_cl_id": "b"}))
        for level in LEVELS:
            classes = class_sets[level]
            counts, ours_mat, unresolved, labels = build_level(pairs, donors, classes, onto, level, anchors)
            levels[(level, den)] = (counts, labels)
            size = float(counts.pair_counts.sum()) * max(len(labels), 1)
            scale = min(1.0, RESAMPLE_BUDGET / size) if size else 1.0
            nb = max(50, int(n_boot * scale)) if n_boot and scale < 1 else n_boot
            nn = max(50, int(n_naive * scale)) if n_naive and scale < 1 else n_naive
            for row in st.summarise_level(counts, n_boot=nb, seed=rng_seed, alpha=args.alpha,
                                          zero_variance=args.zero_variance, n_naive=nn):
                summary.append({"level": level, "denominator": den, **row, "n_boot": nb, "n_naive": nn})
            inter, union, author_n = counts.inter, counts.union, counts.author_n
            ours_n, unres_n = counts.pair_counts @ ours_mat, counts.pair_counts @ unresolved
            rng = np.random.default_rng(rng_seed)
            for k, cls in enumerate(classes):
                y, m = inter[:, k], union[:, k]
                r = st.clustered_proportion(y, m, alpha=args.alpha, zero_variance=args.zero_variance)
                b_lo, b_hi = st.bootstrap_proportion(y, m, n_boot, rng, args.alpha)
                with np.errstate(invalid="ignore", divide="ignore"):
                    per_donor = np.where(m > 0, y / np.where(m > 0, m, 1), np.nan)
                has = ~np.isnan(per_donor)
                row = {
                    "level": level, "denominator": den, "class_id": cls,
                    "class_label": onto.terms[cls].name if cls in onto.terms else cls,
                    "class_role": roles[level][cls], "jaccard": r["estimate"],
                    "n_intersection": int(y.sum()), "n_union": int(m.sum()),
                    "n_author": int(author_n[:, k].sum()), "n_ours": int(ours_n[:, k].sum()),
                    "n_too_coarse_to_judge": int(unres_n[:, k].sum()), "n_donors": r["n_donors"], "df": r["df"],
                    "n_eff": r["n_eff"], "n_eff_uncorrected": r["n_eff_uncorrected"],
                    "n_eff_design": r["n_eff_design"], "n_eff_kish": r["n_eff_kish"],
                    "icc": r["icc"], "zero_variance": r["zero_variance"],
                    **{f"{name}_{end}": r[f"{name}_{end}"] for name in st.CLUSTERED_INTERVALS
                       for end in ("lo", "hi")},
                    "bootstrap_lo": b_lo, "bootstrap_hi": b_hi,
                    "donor_mean_jaccard": float(per_donor[has].mean()) if has.any() else float("nan"),
                    "donor_min_jaccard": float(per_donor[has].min()) if has.any() else float("nan"),
                    "verdict": st.verdict(r["wilson_lo"], r["wilson_hi"], args.threshold),
                    "note": r["note"],
                }
                if m.sum() > 0 and author_n[:, k].sum() == 0:
                    row["note"] = "; ".join(x for x in ("the authors never use this class", row["note"]) if x)
                elif m.sum() > 0 and ours_n[:, k].sum() == 0:
                    row["note"] = "; ".join(x for x in ("we never call this class", row["note"]) if x)
                per_class.append(row)
    notes = {"coarser_on_other_side": fine["coarser_on_other_side"], "n_donors": len(donors)}
    return PairResult(acol, bcol, cells, status_counts, levels, per_class, summary, notes)


def headline(summary: list[dict]) -> dict:
    out: dict = {}
    for r in summary:
        out.setdefault(r["level"], {}).setdefault(r["denominator"], {})[r["metric"]] = {
            "estimate": _json(r["estimate"]), "primary_lo": _json(r["primary_lo"]),
            "primary_hi": _json(r["primary_hi"]), "primary_method": r["primary_method"]}
    return out


def _json(value):
    if isinstance(value, (float, np.floating)):
        return None if math.isnan(value) else float(value)
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    if isinstance(value, dict):
        return {str(k): _json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json(v) for v in value]
    return value


# --------------------------------------------------------------------------- label-free and checks


def raw_label_table(cells: pd.DataFrame) -> tuple[list[dict], dict]:
    """Jaccard between every raw author label and every raw label of ours: no ontology involved."""
    st = load_stats()
    both = cells[~cells["author_missing"] & ~cells["our_missing"] & cells["in_ours"]]
    if both.empty:
        return [], {"n_cells": 0}
    tab = both.groupby(["author_label", "our_label"], sort=True).size()
    n_a, n_b = both["author_label"].value_counts(), both["our_label"].value_counts()
    rows = []
    for (a, b), n in tab.items():
        union = int(n_a[a] + n_b[b] - n)
        rows.append({"author_label": a, "our_label": b, "n_author": int(n_a[a]), "n_ours": int(n_b[b]),
                     "n_intersection": int(n), "n_union": union, "jaccard": n / union})
    best_a, best_b = {}, {}
    for r in rows:
        key = (r["jaccard"], r["n_intersection"])
        if key > best_a.get(r["author_label"], ((-1, -1), None))[0]:
            best_a[r["author_label"]] = (key, r["our_label"])
        if key > best_b.get(r["our_label"], ((-1, -1), None))[0]:
            best_b[r["our_label"]] = (key, r["author_label"])
    for r in rows:
        r["best_for_author_label"] = best_a[r["author_label"]][1] == r["our_label"]
        r["best_for_our_label"] = best_b[r["our_label"]][1] == r["author_label"]
    a_names, b_names = sorted(n_a.index), sorted(n_b.index)
    size = max(len(a_names), len(b_names))
    square = np.zeros((size, size))
    for (a, b), n in tab.items():
        square[a_names.index(a), b_names.index(b)] = n
    pm = st.partition_metrics(square)
    weight = np.array([n_a[a] for a in a_names], float)
    best = np.array([best_a[a][0][0] for a in a_names])
    summary = {"n_cells": int(len(both)), "n_author_labels": len(a_names), "n_our_labels": len(b_names),
               "ari": pm["ari"], "ami": pm["ami"],
               "best_match_jaccard_weighted_by_author_cells": float(best @ weight / weight.sum())}
    return rows, summary


def crosswalk_aliases(args) -> dict[str, str]:
    """{prior label: deposit label} for the authors' labels that a crosswalk points at a prior decision."""
    if not args.crosswalk:
        return {}
    mapper = load_mapper()
    prior = read_prior([Path(p) for p in args.prior_mappings], args.dataset, args.prior_reviewed)
    by_id = {p["subject_id"]: p["label"] for p in prior}
    out = {}
    for r in mapper.read_tsv(Path(args.crosswalk)):
        if (r.get("side") or "author").strip() != "author":
            continue
        target = (r.get("prior_subject_id") or r.get("prior_label") or "").strip()
        out[by_id.get(target, target)] = (r.get("label") or "").strip()
    return out


def count_check(author: pd.DataFrame, columns: list[str], path: Path, dataset: str,
                aliases: dict[str, str] | None = None) -> list[dict]:
    """The authors' per-label totals in the deposit against the counts an extraction table reports."""
    mapper = load_mapper()
    aliases = aliases or {}
    expected = []
    for r in mapper.read_tsv(path):
        ds = (r.get("gse") or r.get("dataset") or "").strip()
        if dataset and ds and ds != dataset:
            continue
        expected.append(((r.get("cell_type_label") or r.get("label") or "").strip(), (r.get("n_cells") or "").strip()))
    deposit = {(c, lab): n for c in columns for lab, n in Counter(author[c]).items() if lab not in MISSING}
    rows, seen = [], set()
    for label, n_text in expected:
        hit = None
        named = [k for k in deposit if label in aliases and k[1] == aliases[label]]
        if named:
            hit = (max(named, key=lambda k: deposit[k]), "crosswalk")
            seen.update(named)
        for name, key in (() if hit else (("exact", lambda s: s), ("alnum_casefold", _alnum),
                                          ("mapper_normalise_label", mapper.normalise_label))):
            hits = [k for k in deposit if key(k[1]) == key(label) and key(label)]
            if hits:
                hit = (max(hits, key=lambda k: deposit[k]), name)
                seen.update(hits)
                break
        n_dep = deposit[hit[0]] if hit else 0
        n_exp = int(n_text) if re.fullmatch(r"\d+", n_text) else None
        rows.append({"label": label, "deposit_column": hit[0][0] if hit else "",
                     "deposit_label": hit[0][1] if hit else "", "matched_by": hit[1] if hit else "",
                     "n_in_deposit": n_dep, "n_expected": n_exp if n_exp is not None else n_text,
                     "difference": (n_dep - n_exp) if n_exp is not None and hit else None,
                     "note": "" if hit else "no such label in the author column(s) given"})
    for (c, lab), n in sorted(deposit.items()):
        if (c, lab) not in seen:
            rows.append({"label": lab, "deposit_column": c, "deposit_label": lab, "matched_by": "",
                         "n_in_deposit": n, "n_expected": "", "difference": None,
                         "note": "label in the deposit with no row in the extraction table"})
    return rows


def check_blindness(args, author: pd.DataFrame, author_columns: list[str], normalise) -> dict:
    """What can be checked about whether our labels were made without sight of the authors'."""
    st = load_stats()
    findings, unverified = [], ["how the annotation was run: the skill sees only its output"]
    checked = False
    if args.our_object:
        obs = read_cell_table(args.our_object)
        obs.index = obs.index.map(normalise)
        shared = obs.index.intersection(author.index)
        named = [c for c in author_columns if c in obs.columns]
        for col in named:
            findings.append(f"the object our annotator read has a column named {col!r}, the authors' label column")
        if len(shared) < 10:
            unverified.append(f"whether {Path(args.our_object).name} holds a copy of the authors' labels "
                              f"(only {len(shared)} of its cells could be aligned)")
        else:
            checked = True
            a, o = author.loc[shared], obs.loc[shared]
            for acol in author_columns:
                ref = a[acol]
                keep = ~ref.isin(MISSING)
                if ref[keep].nunique() < 2:
                    continue
                for col in obs.columns:
                    if col in named or not 2 <= o[col].nunique() <= 500:
                        continue
                    tab = pd.crosstab(ref[keep], o.loc[keep, col]).to_numpy(float)
                    size = max(tab.shape)
                    square = np.zeros((size, size))
                    square[:tab.shape[0], :tab.shape[1]] = tab
                    if st.partition_metrics(square)["ari"] > 0.999:
                        findings.append(f"column {col!r} of the object our annotator read is a relabelled copy "
                                        f"of the authors' {acol!r}")
    else:
        unverified.append("whether the authors' label column was absent from the object our annotator read "
                          "(no --our-object given)")
    studies = [s.strip() for s in (args.reference_studies or "").split(",") if s.strip()]
    overlap = bool(args.dataset) and args.dataset.lower() in {s.lower() for s in studies}
    if overlap:
        findings.append(f"the reference {args.reference_name or '(unnamed)'} was built from {args.dataset}, the "
                        "study under test, so agreement is inflated")
    if not args.reference_name and not studies:
        unverified.append("which reference the annotator used and which studies it was built from "
                          "(no --reference-name / --reference-studies given)")
    elif not studies:
        unverified.append("which studies the reference was built from (no --reference-studies given)")
    leak = any("column" in f for f in findings)
    verdict = ("leak_suspected" if leak else "reference_includes_study" if overlap
               else "no_leak_found" if checked else "not_verified")
    return {"verdict": verdict, "findings": findings, "could_not_be_verified": unverified,
            "annotator": args.annotator or "", "reference_name": args.reference_name or "",
            "reference_studies": studies}


def sensitivity(cells: pd.DataFrame, onto, anchors, args, acol: str, bcol: str, main: PairResult) -> list[dict]:
    """Headline numbers with every mapping, and with only the reviewed ones."""
    scenarios = {"all_mappings": main}
    unreviewed = ~(cells["author_reviewed"] & cells["our_reviewed"])
    kept = cells[~(unreviewed & cells["status"].isin(("compared", *NO_CALL)))]
    scenarios["accepted_mappings_only"] = evaluate_pair(kept, onto, anchors, args, n_boot=0, acol=acol, bcol=bcol)
    rows = []
    for name, res in scenarios.items():
        for level in LEVELS:
            for den in DENOMINATORS:
                got = {r["metric"]: r for r in res.summary if r["level"] == level and r["denominator"] == den}
                rows.append({"scenario": name, "level": level, "denominator": den,
                             "n_cells": got["agreement"]["n_cells"], "agreement": got["agreement"]["estimate"],
                             "pooled_jaccard": got["pooled_jaccard"]["estimate"],
                             "macro_jaccard": got["macro_jaccard"]["estimate"], "kappa": got["kappa"]["estimate"]})
    for level in LEVELS:
        for den in DENOMINATORS:
            sub = [r for r in rows if r["level"] == level and r["denominator"] == den]
            spread = {"scenario": "spread", "level": level, "denominator": den, "n_cells": ""}
            for metric in ("agreement", "pooled_jaccard", "macro_jaccard", "kappa"):
                vals = [r[metric] for r in sub if not math.isnan(r[metric])]
                spread[metric] = max(vals) - min(vals) if vals else float("nan")
            rows.append(spread)
    return rows


# --------------------------------------------------------------------------- Slurm script


def read_profile(path: str | None) -> dict:
    if not path:
        return {}
    import yaml
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise SystemExit(f"ERROR: {path} must be a YAML mapping of site settings")
    return data


def write_slurm_script(output_dir: Path, argv: list[str], profile: dict) -> Path:
    """Write a job script for this run. Nothing is submitted: the user reviews and submits it."""
    opts = SlurmOptions(job_name=str(profile.get("job_name", "celltype_concordance")),
                        partition=profile.get("partition"), account=profile.get("account"),
                        cpus=str(profile.get("cpus", 2)), mem=str(profile.get("mem", "16G")),
                        time=str(profile.get("time", "01:00:00")), email=profile.get("email"))
    keep, skip = [], 0
    for tok in argv:
        if skip:
            skip -= 1
        elif tok == "--slurm-only":
            pass
        elif tok == "--slurm-profile":
            skip = 1
        elif not tok.startswith("--slurm-profile="):
            keep.append(tok)
    script = str(profile.get("script", Path(__file__).resolve()))
    python = str(profile.get("python", "uv run python"))
    lines = [_slurm_header(opts), "#",
             f"# Written by {SKILL_NAME}. Nothing was submitted: review this script, then submit it yourself."]
    if profile.get("launcher"):
        env = " ".join(f"{k}={shlex.quote(str(v))}" for k, v in (profile.get("launcher_env") or {}).items())
        flags = " ".join(x for x in (
            f"--partition={opts.partition}" if opts.partition else "",
            f"--account={opts.account}" if opts.account else "",
            f"--cpus-per-task={opts.cpus}", f"--mem={opts.mem}", f"--time={opts.time}") if x)
        lines += ["# This site runs jobs through a launcher that sbatch reads in place of the directives above,",
                  "# so pass the resources on the command line:",
                  f"#   {env + ' ' if env else ''}sbatch {flags} {profile['launcher']} <this script>"]
    lines += ["", "set -euo pipefail", ""]
    if profile.get("workdir"):
        lines.append(f"cd {shlex.quote(str(profile['workdir']))}")
    lines += [str(s) for s in profile.get("setup") or []]
    lines += [f"{python} {shlex.quote(script)} " + " ".join(shlex.quote(a) for a in keep), ""]
    path = output_dir / "slurm" / "celltype_concordance.sbatch"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    path.chmod(path.stat().st_mode | 0o111)
    return path


# --------------------------------------------------------------------------- figures


def _figures(out: Path, res: PairResult, raw_rows: list[dict], threshold: float) -> list[Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    figs = out / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    written = []

    a_names = sorted({r["author_label"] for r in raw_rows})
    b_names = sorted({r["our_label"] for r in raw_rows})
    mat = np.zeros((max(len(a_names), 1), max(len(b_names), 1)))
    for r in raw_rows:
        mat[a_names.index(r["author_label"]), b_names.index(r["our_label"])] = r["n_intersection"] / r["n_author"]
    fig, ax = plt.subplots(figsize=(max(5, 0.38 * len(b_names) + 3.5), max(4, 0.3 * len(a_names) + 2)))
    im = ax.imshow(mat, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(b_names)), b_names, rotation=90, fontsize=7)
    ax.set_yticks(range(len(a_names)), a_names, fontsize=7)
    ax.set_xlabel(f"our label ({res.our_column})")
    ax.set_ylabel(f"author label ({res.author_column})")
    ax.set_title("Fraction of each author label's cells given each of our labels", fontsize=9)
    fig.colorbar(im, ax=ax, fraction=0.03)
    fig.tight_layout()
    written.append(figs / "confusion_heatmap.png")
    fig.savefig(written[-1], dpi=130)
    plt.close(fig)

    rows = [r for r in res.per_class if r["level"] == "fine" and r["denominator"] == "both_labelled"
            and not math.isnan(r["jaccard"])]
    rows.sort(key=lambda r: r["jaccard"])
    fig, ax = plt.subplots(figsize=(7.5, max(2.5, 0.32 * len(rows) + 1.5)))
    for i, r in enumerate(rows):
        if not math.isnan(r["clopper_pearson_lo"]):
            ax.plot([r["clopper_pearson_lo"], r["clopper_pearson_hi"]], [i, i], color="#9ecae1", lw=1.2)
            ax.plot([r["wilson_lo"], r["wilson_hi"]], [i, i], color="#08519c", lw=3, solid_capstyle="butt")
        ax.plot([r["naive_lo"], r["naive_hi"]], [i + 0.28, i + 0.28], color="#cb181d", lw=1.5)
        ax.plot(r["jaccard"], i, "o", color="black", ms=4)
    ax.axvline(threshold, color="grey", ls="--", lw=1)
    ax.set_yticks(range(len(rows)), [f"{r['class_label']} (n={r['n_union']})" for r in rows], fontsize=7)
    ax.set_xlim(0, 1.02)
    ax.set_xlabel("Jaccard index")
    ax.set_title("Per-class Jaccard, cells labelled on both sides. Blue: donor-level Wilson (thick) and\n"
                 "Clopper-Pearson (thin); red: naive cell-level; dashed: threshold", fontsize=8)
    fig.tight_layout()
    written.append(figs / "jaccard_intervals.png")
    fig.savefig(written[-1], dpi=130)
    plt.close(fig)

    counts = [(s, n) for s, n in res.status_counts.items() if n]
    total = sum(n for _, n in counts) or 1
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.add_patch(Polygon([(0, 0), (0.12, 0), (0.12, 1), (0, 1)], color="#525252"))
    ax.text(0.06, 0.5, f"author cells\n{total:,}", ha="center", va="center", color="white", fontsize=8,
            rotation=90)
    colours = {"compared": "#238b45"}
    y, gap = 0.0, 0.03
    span = 1 - gap * (len(counts) - 1)
    src = 0.0
    for s, n in counts:
        h = span * n / total
        colour = colours.get(s, "#fd8d3c" if s in NO_CALL else "#969696")
        ax.add_patch(Polygon([(0.12, src), (0.6, y), (0.6, y + h), (0.12, src + n / total)], color=colour,
                             alpha=0.35, lw=0))
        ax.add_patch(Polygon([(0.6, y), (0.66, y), (0.66, y + h), (0.6, y + h)], color=colour))
        ax.text(0.68, y + h / 2, f"{s.replace('_', ' ')}: {n:,} ({n / total:.1%})", va="center", fontsize=8)
        y += h + gap
        src += n / total
    ax.set_xlim(0, 1.25)
    ax.set_ylim(-0.02, 1.02)
    ax.axis("off")
    ax.set_title("What happened to every cell the authors labelled", fontsize=9)
    fig.tight_layout()
    written.append(figs / "cell_flow.png")
    fig.savefig(written[-1], dpi=130)
    plt.close(fig)
    return written


# --------------------------------------------------------------------------- report


def _md(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _digits(value: float, digits: int) -> str:
    """Fixed decimals, but more of them where rounding would print a value just short of 1 as 1 (or just above 0 as 0)."""
    text = f"{value:.{digits}f}"
    if value not in (0.0, 1.0) and float(text) in (0.0, 1.0):
        return f"{value:.6f}"
    return text


def _ci(lo, hi, digits: int = 3) -> str:
    if lo is None or hi is None or (isinstance(lo, float) and math.isnan(lo)):
        return "not estimable"
    a, b = _digits(lo, digits), _digits(hi, digits)
    if len(a) != len(b):  # one end needed more decimals: give both the same
        a, b = f"{lo:.6f}", f"{hi:.6f}"
    return f"{a} to {b}"


def _num(value, digits: int = 3) -> str:
    return "–" if value is None or (isinstance(value, float) and math.isnan(value)) else _digits(value, digits)


def build_report(ctx: dict) -> str:
    args, res, maps, onto = ctx["args"], ctx["primary"], ctx["maps"], ctx["onto"]
    status, total = res.status_counts, sum(res.status_counts.values())
    unreviewed = ctx["unreviewed"]
    lines = [generate_report_header(
        "Cell-Type Concordance Report", SKILL_NAME, skill_version(__file__),
        input_files=[Path(p) for p in ctx["input_files"]],
        extra_metadata={"Ontology": f"Cell Ontology {onto.version}", "Dataset": args.dataset or "(not named)",
                        "Compared": f"authors' `{res.author_column}` against our `{res.our_column}`"})]
    if unreviewed or maps.errors:
        lines += ["> **PROVISIONAL.** " + (
            f"{len(unreviewed)} label mapping(s) have not been reviewed ({ctx['n_unreviewed_primary']} of them "
            f"in the two columns compared in full here, covering {ctx['n_unreviewed_cells']:,} cells); they are "
            "used below but are not settled. " if unreviewed else "") + (
            f"{len(maps.errors)} mapping error(s) must be fixed. " if maps.errors else "") +
            "See *Label mappings* and `tables/mapping_review_queue.tsv`.", ""]
    if ctx["n_unknown_donor"]:
        lines += [f"> **{ctx['n_unknown_donor']:,} cells have no donor.** They are pooled as one pseudo-donor, "
                  "`(unknown donor)`, which distorts every interval below. Fix the donor source (check the "
                  "sample pattern against every cell ID format in the deposit) and re-run.", ""]
    if res.notes["n_donors"] < 2:
        lines += ["> **No donor-level interval.** Fewer than two donors were identified, so between-donor "
                  "variation cannot be estimated and every interval below is missing. Supply a donor column.", ""]

    m = ctx["matching"]
    lines += ["## Cells", "",
              f"- Author cells: **{total:,}**; cells in our table: **{ctx['n_our_cells']:,}**; donors: "
              f"**{res.notes['n_donors']}**; samples: **{ctx['n_samples']}**.",
              f"- Donor taken from: {ctx['donor_source']}.",
              f"- Match rate on exact cell ID: **{m['match_rate']:.2%}** (normalisation applied: "
              f"`{m['normalisation']}`). Fuzzy matching is never used.",
              f"- Our cells that are not in the authors' table: {m['our_cells_not_in_author']:,}.",
              "- Author cells absent from our table are counted as removed by our QC" + (
                  ", and this was verified against the list of cells our pipeline read."
                  if m["qc_removal_verified"] else
                  ". This was **not verified**: no list of the cells our pipeline read was given "
                  "(`--our-input-ids`), so an ID mismatch would look the same."), "",
              "| Status | Cells | Share |", "|---|---|---|"]
    lines += [f"| {s.replace('_', ' ')} | {n:,} | {n / total:.2%} |" for s, n in status.items() if n or s == "compared"]
    lines += [f"| **total** | **{total:,}** | 100% |", ""]
    said = [f"{side}: " + ", ".join(f"{_md(v)} ({n:,})" for v, n in sorted(vals.items()))
            for side, vals in (("authors' labels", ctx["declared"]["author"]), ("our labels", ctx["declared"]["ours"]))
            if vals]
    if said:
        lines += ["Values declared on the command line as meaning no label, and counted as such: "
                  + "; ".join(said) + ".", ""]
    lines += [
              "Two denominators are used throughout. **Both labelled**: the "
              f"{status['compared']:,} compared cells. **All author-labelled**: those plus "
              f"{sum(status[s] for s in NO_CALL):,} cells the authors labelled for which we made no usable call "
              "(removed by our QC, called doublet or low quality, unlabelled, or without a CL term); each "
              "counts against us.", ""]

    b = ctx["blindness"]
    lines += ["## Were our labels made blind to the authors'?", "",
              f"Verdict: **{b['verdict'].replace('_', ' ')}**." + (
                  f" Annotator: {b['annotator']}." if b["annotator"] else "") + (
                  f" Reference: {b['reference_name']}" + (
                      f" (built from {', '.join(b['reference_studies'])})" if b["reference_studies"] else "") + "."
                  if b["reference_name"] else ""), ""]
    lines += [f"- Finding: {f}." for f in b["findings"]]
    lines += [f"- This could not be verified: {u}." for u in b["could_not_be_verified"]]
    lines += ["", "The comparison only means something if our labels were made without sight of the authors'. "
              "The skill cannot enforce that; it reports what it could check.", ""]

    lines += ["## Label mappings", "",
              f"- Authors' labels: {maps.sources.get('author', '')}.", f"- Our labels: {maps.sources.get('ours', '')}.",
              "- A supplied mapping is taken as given: each CL ID is checked to exist and to be current in the "
              "loaded release, but the choice of term is the supplier's and was not reviewed here.", "",
              "| Side | Column | Status | Labels | Cells |", "|---|---|---|---|---|"]
    tally: dict = {}
    for lm in maps.table.values():
        key = (lm.side, lm.column, lm.status)
        tally[key] = (tally.get(key, (0, 0))[0] + 1, tally.get(key, (0, 0))[1] + lm.n_cells)
    lines += [f"| {s} | `{c}` | {stt} | {n} | {cells:,} |" for (s, c, stt), (n, cells) in sorted(tally.items())]
    lines.append("")
    left = [lm for lm in maps.table.values() if lm.unmapped_by_supplier]
    if left:
        lines += [f"{len(left)} label(s) covering {sum(lm.n_cells for lm in left):,} cells have no CL term in the "
                  "supplied mapping. They were passed to celltype-ontology-mapper instead, and its proposals "
                  "need review like any other: " + ", ".join(
                      f"{_md(lm.label)} ({lm.n_cells:,})" for lm in sorted(left, key=lambda x: -x.n_cells)[:20])
                  + (" …" if len(left) > 20 else "") + ".", ""]
    if unreviewed:
        lines += ["These mappings have not been reviewed. Record a decision for each in a curations file "
                  "(`--curations`), or point the label at an existing decision (`--crosswalk`), and re-run:", "",
                  "| Side | Column | Label | Cells | Proposed CL term |", "|---|---|---|---|---|"]
        lines += [f"| {lm.side} | `{lm.column}` | {_md(lm.label)} | {lm.n_cells:,} | "
                  f"{lm.cl_id or 'none'} {_md(lm.cl_label)} |" for lm in unreviewed]
        lines.append("")
    if maps.errors:
        lines += ["Mapping errors (the affected labels have no CL term):", ""] + [f"- {e}" for e in maps.errors] + [""]
    if maps.unused_curations:
        lines += ["Curations that matched no label in these tables: " + ", ".join(
            f"`{u}`" for u in maps.unused_curations) + ".", ""]

    head = ctx["headline"]
    names = {"agreement": "Overall agreement", "pooled_jaccard": "Pooled Jaccard", "macro_jaccard":
             "Mean Jaccard over classes", "weighted_jaccard": "Cell-weighted mean Jaccard", "kappa": "Cohen's kappa",
             "ari": "Adjusted Rand index", "ami": "Adjusted mutual information"}
    lines += ["## Overall agreement", "",
              "95% intervals treat the **donor** as the unit. *Broad* compares at the anchor classes; *fine* at "
              "the finest classes both sides resolve. A cell agrees when the two CL terms are the same or one is "
              "an `is_a` ancestor of the other (a difference of resolution is not a disagreement).", ""]
    lim = ctx["resolution"]
    if lim["n_cells"]:
        text = (f"{lim['n_cells']:,} of the {lim['n_compared']:,} compared cells ({lim['share_of_compared']:.1%}) "
                "carry a label on one side that is too coarse to place in a broad class "
                f"(authors' side {lim['n_author_side']:,}, ours {lim['n_our_side']:,}; "
                + ", ".join(f"{k}: {v:,}" for k, v in list(lim["terms"].items())[:4]) + "). A coarser label is "
                "not a disagreement, so these cells count as agreeing with whatever class the other side names, "
                "and for them the agreement below is an upper bound: a confusion between two classes under the "
                f"coarse term cannot be seen. Among the other {lim['n_excluding_them']:,} cells, broad-level "
                f"agreement is {_num(lim['broad_agreement_excluding_them'])}. The label-free check below does "
                "not depend on the mapping and is the better guide for these cells.")
        lines += [("> **Resolution-limited.** " + text) if lim["share_of_compared"] >= 0.05 else text, ""]
    for level in LEVELS:
        lines += [f"### {level.capitalize()} level", "",
                  "| Measure | Both labelled | 95% interval | All author-labelled | 95% interval |",
                  "|---|---|---|---|---|"]
        for metric, label in names.items():
            a, s2 = head[level]["both_labelled"][metric], head[level]["all_author_labelled"][metric]
            lines.append(f"| {label} | {_num(a['estimate'])} | {_ci(a['primary_lo'], a['primary_hi'])} | "
                         f"{_num(s2['estimate'])} | {_ci(s2['primary_lo'], s2['primary_hi'])} |")
        lines.append("")
    lines += ["Interval methods: overall agreement, Wilson on the donor-level effective sample size; pooled "
              "Jaccard, that interval transformed by a/(2−a); the rest, delete-one-donor jackknife with a t "
              "quantile. Both allow for donors of unequal size. The donor bootstrap (a cross-check) and the "
              "naive cell-level interval (shown only to make its narrowness visible) are in "
              "`tables/summary_metrics.tsv`.", ""]

    lines += ["## Per-class Jaccard", "",
              f"Threshold for a verdict: **{args.threshold}** ({ctx['threshold_source']}). *Concordant*: the whole "
              "interval is at or above it. *Discordant*: the whole interval is below it. Otherwise *inconclusive*. "
              "Identity cannot be proven; this states only which side of the threshold the data support.", ""]
    for level in LEVELS:
        strict = {r["class_id"]: r for r in res.per_class
                  if r["level"] == level and r["denominator"] == "all_author_labelled"}
        every = [r for r in res.per_class if r["level"] == level and r["denominator"] == "both_labelled"]
        rows = [r for r in every if r["n_union"] or r["n_too_coarse_to_judge"]
                or strict.get(r["class_id"], {}).get("n_union")]
        empty = [r["class_label"] for r in every if r not in rows]
        lines += [f"### {level.capitalize()} level", ""]
        if empty:
            lines += [f"No cell on either side, so no value: {', '.join(empty)}.", ""]
        lines += ["| Class | Author cells | Our cells | Too coarse to judge | Jaccard | Wilson 95% | "
                  "Clopper-Pearson 95% | Donor-unit 95% | Naive cell-level | Donors | Verdict | "
                  "Jaccard, all author-labelled |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            s2 = strict.get(r["class_id"], {})
            lines.append(
                f"| {r['class_id']} {_md(r['class_label'])} | {r['n_author']:,} | {r['n_ours']:,} | "
                f"{r['n_too_coarse_to_judge']:,} | {_num(r['jaccard'])} | {_ci(r['wilson_lo'], r['wilson_hi'])} | "
                f"{_ci(r['clopper_pearson_lo'], r['clopper_pearson_hi'])} | "
                f"{_ci(r['donor_unit_lo'], r['donor_unit_hi'])} | "
                f"{_ci(r['naive_lo'], r['naive_hi'], 4)} | {r['n_donors']} | {r['verdict']} | "
                f"{_num(s2.get('jaccard'))} ({_ci(s2.get('wilson_lo'), s2.get('wilson_hi'))}) |")
        lines.append("")
    lines += ["*Too coarse to judge*: cells in the class on one side whose label on the other side is an "
              "ancestor of the class, so it cannot be said whether they belong; they are left out of that class's "
              "Jaccard.", "",
              "*Wilson* is the primary interval and sets the verdict. *Donor-unit* counts each donor as one "
              "observation, so it holds however the disagreement is spread over donors; in simulation the "
              "primary interval's lower bound is too high when a class agrees almost perfectly and the few "
              "disagreements sit in a minority of donors, and there the donor-unit interval is the one to "
              "quote. *Naive* ignores donors and is shown only for contrast.", ""]
    coarse = res.notes["coarser_on_other_side"]
    if coarse:
        lines += ["Terms finer than the other side resolves are not classes at the fine level; their cells are "
                  "judged at the ancestor the other side uses:", ""]
        lines += [f"- {t} {onto.terms[t].name} → {a} {onto.terms[a].name}" for t, a in sorted(coarse.items())]
        lines.append("")

    rel = ctx["relation_counts"]
    lines += ["## How the two labels of each cell relate", "", "| Relation | Cells |", "|---|---|"]
    lines += [f"| {r.replace('_', ' ')} | {rel.get(r, 0):,} |" for r in RELATIONS if rel.get(r)]
    lines.append("")
    worst = ctx["top_disagreements"]
    if worst:
        lines += ["Largest disagreeing transitions:", "", "| Author label | Our label | Cells | Relation |",
                  "|---|---|---|---|"]
        lines += [f"| {_md(t['author_label'])} ({t['author_cl_id']}) | {_md(t['our_label'])} ({t['our_cl_id']}) | "
                  f"{t['n_cells']:,} | {t['relation'].replace('_', ' ')} |" for t in worst]
        lines.append("")

    lf = ctx["label_free"]
    if lf.get("n_cells"):
        lines += ["## Label-free check", "",
                  f"On the raw strings, with no ontology: ARI **{_num(lf['ari'])}**, AMI **{_num(lf['ami'])}**, "
                  f"best-match Jaccard per author label (weighted by cells) "
                  f"**{_num(lf['best_match_jaccard_weighted_by_author_cells'])}** over {lf['n_cells']:,} cells. "
                  "The full matrix is `tables/raw_label_jaccard.tsv`; it is also the route for comparing states "
                  "that CL has no terms for.", ""]
        if ctx["suspect_mapping"]:
            lines += ["> **Suspect the mapping first.** Label-free agreement is high but agreement on CL terms is "
                      "much lower, which is what a wrong label-to-CL mapping looks like.", ""]

    perm = ctx["permutation"]
    if perm:
        p = perm["agreement"]
        lines += ["## Chance floor", "",
                  f"Shuffling our labels among the cells of each donor ({p['n_perm']} permutations) gives agreement "
                  f"**{_num(p['null_mean'])}** on average (largest {_num(p['null_max'])}) against **"
                  f"{_num(p['observed'])}** observed; p = {_num(p['p_value'], 4)}. At these cell counts this test "
                  "almost always rejects, so it is a sanity check and not evidence that the labellings are "
                  "equivalent.", ""]

    sens = ctx["sensitivity"]
    lines += ["## Sensitivity to the mapping", "",
              "The donor intervals above cover sampling variation only. Uncertainty from the label-to-CL mapping "
              "and from the choice of level is separate, and is shown here as a spread.", "",
              "| Scenario | Level | Denominator | Cells | Agreement | Pooled Jaccard | Mean Jaccard |",
              "|---|---|---|---|---|---|---|"]
    lines += [f"| {r['scenario'].replace('_', ' ')} | {r['level']} | {r['denominator'].replace('_', ' ')} | "
              f"{r['n_cells'] if r['n_cells'] == '' else format(r['n_cells'], ',')} | {_num(r['agreement'])} | "
              f"{_num(r['pooled_jaccard'])} | {_num(r['macro_jaccard'])} |" for r in sens]
    lines.append("")

    check = ctx["count_check"]
    if check:
        bad = sorted((r for r in check if r.get("difference") not in (None, 0)),
                     key=lambda r: -abs(r["difference"]))
        absent = sum(1 for r in check if r.get("note", "").startswith("no such label"))
        lines += ["## Author totals against the extraction table", "",
                  f"{len(bad)} of {sum(r.get('difference') is not None for r in check)} labels with a published "
                  f"count differ from the deposit; {absent} label(s) of the extraction table are not in the "
                  "author column(s) given (`tables/label_count_check.tsv`). Largest differences first:"]
        lines += ["", "| Label | In deposit | Published | Difference |", "|---|---|---|---|"] if bad else []
        lines += [f"| {_md(r['label'])} | {r['n_in_deposit']:,} | {r['n_expected']:,} | {r['difference']:+,} |"
                  for r in bad[:25]]
        lines.append("")

    if len(ctx["level_pairs"]) > 1:
        lines += ["## Every column pair", "",
                  "| Author column | Our column | Compared | Agreement, broad | Agreement, fine | Mean Jaccard, fine |",
                  "|---|---|---|---|---|---|"]
        lines += [f"| `{r['author_column']}` | `{r['our_column']}` | {r['n_compared']:,} | "
                  f"{_num(r['broad_agreement'])} ({_ci(r['broad_agreement_lo'], r['broad_agreement_hi'])}) | "
                  f"{_num(r['fine_agreement'])} ({_ci(r['fine_agreement_lo'], r['fine_agreement_hi'])}) | "
                  f"{_num(r['fine_macro_jaccard'])} |" for r in ctx["level_pairs"]]
        lines.append("")

    lines += ["## Method", "",
              "- Jaccard for class k: among cells where both labels are specific enough to say whether the cell "
              "is a k, the cells both sides put in k divided by the cells either side puts in k. A label is in k "
              "when its CL term is k or an `is_a` descendant. A class empty on both sides has no value.",
              "- Per-class interval: variance of the ratio estimator from donor-level residuals, scaled to be "
              "unbiased for donors of unequal size; effective sample size J(1−J)/variance, deflated by (z/t)² "
              "on Satterthwaite degrees of freedom and truncated at the cell count; Wilson score interval.",
              f"- Zero variance estimate (for example a class that agrees perfectly in every donor): the "
              f"effective sample size is the number of **{args.zero_variance}**.",
              "- Donors with no cell of a class do not count towards that class's degrees of freedom.",
              f"- Bootstrap resamples: {args.n_boot}; permutations: {args.n_perm}; seed: {args.seed}." + (
                  " The summary measures used fewer resamples for the bootstrap and naive intervals, because "
                  "the table is large (numbers in `tables/summary_metrics.tsv`); the primary intervals are "
                  "unaffected." if any(r["n_boot"] < args.n_boot for r in res.summary) else ""),
              "- Sources and the coverage simulation behind these choices: `references/interval_design.md` in "
              "the skill.", "",
              f"A Slurm script that repeats this run was written to `slurm/celltype_concordance.sbatch`. It was "
              "not submitted."]
    lines.append(generate_report_footer())
    return "\n".join(lines)


# --------------------------------------------------------------------------- run


def _split(text: str | None) -> list[str]:
    return [t.strip() for t in (text or "").split(",") if t.strip()]


def _pairs_arg(text: str | None, flag: str) -> dict[str, str]:
    out = {}
    for item in _split(text):
        if "=" not in item:
            raise SystemExit(f"ERROR: {flag} takes column=cl_id_column pairs, got {item!r}")
        k, v = item.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def _apply_cluster_names(df: pd.DataFrame, path: Path, side: str) -> pd.DataFrame:
    rows = load_mapper().read_tsv(path)
    df = df.copy()
    for col in sorted({(r.get("column") or "").strip() for r in rows}):
        if col not in df.columns:
            raise SystemExit(f"ERROR: {path.name} names clusters of column {col!r}, which the {side} table lacks")
        names = {(r.get("cluster") or "").strip(): (r.get("label") or "").strip()
                 for r in rows if (r.get("column") or "").strip() == col}
        missing = sorted(set(df[col]) - set(names) - MISSING)
        if missing:
            raise SystemExit(f"ERROR: {path.name} has no name for {side} cluster(s) "
                             f"{', '.join(missing[:10])} in column {col!r}")
        df[f"{col}__cluster"] = df[col]
        df[col] = df[col].map(lambda v: names.get(v, v))
    return df


def _lookup(column: str | None, tables: list[tuple[str, pd.DataFrame]], index: pd.Index) -> pd.Series | None:
    """A per-author-cell column taken from the first table that has it, filled from the others."""
    if not column:
        return None
    out = None
    for _, df in tables:
        if column in df.columns:
            col = df[column].reindex(index)
            out = col if out is None else out.where(out.notna() & ~out.isin(MISSING), col)
    return out


def run(args, argv: list[str]) -> int:
    st = load_stats()
    mapper = load_mapper()
    out = Path(args.output)
    profile = read_profile(args.slurm_profile)
    if args.slurm_only:
        path = write_slurm_script(out, argv, profile)
        print(f"Wrote {path}. Nothing was submitted.")
        return 0

    onto = mapper.load_ontology(Path(args.ontology))
    try:
        anchors = load_broad_classes(args.broad_classes, onto)
    except ValueError as exc:
        raise SystemExit(f"ERROR: {exc}") from exc

    author = read_cell_table(args.input, args.author_id_column)
    ours = read_cell_table(args.ours, args.our_id_column)
    acols, bcols = _split(args.author_columns), _split(args.our_columns)
    for name, df, cols in (("author", author, acols), ("our", ours, bcols)):
        if not cols:
            raise SystemExit(f"ERROR: --{name}-columns is required: name the label column(s), coarse to fine")
        absent = [c for c in cols if c not in df.columns]
        if absent:
            raise SystemExit(f"ERROR: the {name} table has no column {', '.join(absent)}; it has "
                             f"{', '.join(df.columns)}")
    if args.author_cluster_names:
        author = _apply_cluster_names(author, Path(args.author_cluster_names), "author")
    if args.our_cluster_names:
        ours = _apply_cluster_names(ours, Path(args.our_cluster_names), "our")

    for name, df in (("author", author), ("our", ours)):
        if df.index.has_duplicates:
            if not (args.sample_column and args.sample_column in author.columns
                    and args.sample_column in ours.columns):
                raise SystemExit(f"ERROR: the {name} table repeats cell IDs. Barcodes that repeat across "
                                 "libraries need the sample to tell them apart: give --sample-column, present "
                                 "in both tables.")
    if author.index.has_duplicates or ours.index.has_duplicates:
        author.index = author.index + "|" + author[args.sample_column]
        ours.index = ours.index + "|" + ours[args.sample_column]
        if author.index.has_duplicates or ours.index.has_duplicates:
            raise SystemExit("ERROR: cell IDs repeat even within a sample")
    if args.our_qc_column:
        passing = set(_split(args.our_qc_pass)) or {"True", "true", "1", "pass", "PASS"}
        ours = ours[ours[args.our_qc_column].isin(passing)]

    universe = read_ids(args.our_input_ids) if args.our_input_ids else None
    match = match_cells(author.index, ours.index, universe, args.dataset, args.min_match_rate)
    normalise = dict(_normalisers(args.dataset)).get(match["normalisation"], lambda s: s)
    author.index, ours.index, universe = match["author_ids"], match["our_ids"], match["universe"]
    in_ours = pd.Series(author.index.isin(ours.index), index=author.index)
    in_universe = None if universe is None else pd.Series(author.index.isin(universe) | in_ours.to_numpy(),
                                                          index=author.index)

    tables = [("ours", ours), ("author", author)]
    if args.cell_meta:
        meta = read_cell_table(args.cell_meta, args.cell_meta_id_column)
        meta.index = meta.index.map(normalise)
        tables.insert(0, ("cell_meta", meta[~meta.index.duplicated()]))
    for flag, col in (("--donor-column", args.donor_column), ("--sample-column", args.sample_column)):
        if col and not any(col in df.columns for _, df in tables):
            raise SystemExit(f"ERROR: {flag} {col!r} is in none of the tables given. "
                             + "; ".join(f"{name}: {', '.join(df.columns)}" for name, df in tables))
    sample = _lookup(args.sample_column, tables, author.index)
    if sample is None and args.sample_regex:
        pattern = re.compile(args.sample_regex)
        found = author.index.to_series().map(lambda s: pattern.search(s))
        sample = found.map(lambda mm: args.sample_format.format(*mm.groups()) if mm else "")
    donor = _lookup(args.donor_column, tables, author.index)
    donor_source = f"column {args.donor_column!r}" if donor is not None else ""
    if donor is None and sample is not None and args.sample_table:
        st_df = read_cell_table(args.sample_table, args.sample_table_sample_column)
        if args.sample_table_donor_column not in st_df.columns:
            raise SystemExit(f"ERROR: no column {args.sample_table_donor_column!r} in {args.sample_table}")
        donor = sample.map(st_df[args.sample_table_donor_column].to_dict())
        donor_source = f"sample table {Path(args.sample_table).name}"
    if donor is None and sample is not None:
        donor, donor_source = sample.copy(), "the sample (no donor information was given)"
    if donor is None:
        donor, donor_source = pd.Series("all cells", index=author.index), "none: all cells treated as one donor"
    donor = donor.fillna("").astype(str).where(lambda s: ~s.isin(MISSING), "(unknown donor)")
    sample = pd.Series("", index=author.index) if sample is None else sample.fillna("").astype(str)
    n_unknown_donor = int((donor == "(unknown donor)").sum())

    args.no_label = {"author": frozenset(_split(args.author_no_label_values)),
                     "ours": frozenset(_split(args.our_no_call_values))}
    supplied, names = {}, {}
    for side, df, table_arg, col_arg, cols in (("author", author, args.author_mapping, args.author_cl_columns, acols),
                                               ("ours", ours, args.our_mapping, args.our_cl_columns, bcols)):
        got, label = {}, []
        if table_arg:
            got.update(read_supplied_mapping(Path(table_arg), cols))
            label.append(Path(table_arg).name)
        pairs = _pairs_arg(col_arg, "--author-cl-columns" if side == "author" else "--our-cl-columns")
        if pairs:
            got.update(supplied_from_cells(df, pairs, "author" if side == "author" else "our"))
            label.append("per-cell column " + ", ".join(pairs.values()))
        supplied[side], names[side] = got, "; ".join(label)
    args.supplied_names = names
    maps = build_mappings({"author": author, "ours": ours}, {"author": acols, "ours": bcols}, onto, args, supplied)

    primary = (args.primary or f"{acols[-1]}:{bcols[-1]}").split(":", 1)
    if len(primary) != 2 or primary[0] not in acols or primary[1] not in bcols:
        raise SystemExit(f"ERROR: --primary must be author_column:our_column from {acols} and {bcols}")
    results: dict[tuple[str, str], PairResult] = {}
    order = [(primary[0], primary[1])] + [(a, b) for a in acols for b in bcols if [a, b] != primary]
    for acol, bcol in order:
        cells = assign_status(author[acol], ours[bcol].reindex(author.index).fillna(""), in_ours, in_universe,
                              maps, acol, bcol, args.no_label)
        cells["donor"], cells["sample"], cells["in_ours"] = donor.to_numpy(), sample.to_numpy(), in_ours.to_numpy()
        is_primary = [acol, bcol] == primary
        results[(acol, bcol)] = evaluate_pair(cells, onto, anchors, args, n_boot=args.n_boot if is_primary else 0,
                                              acol=acol, bcol=bcol, n_naive=200 if is_primary else 0)
    res = results[(primary[0], primary[1])]
    cells = res.cells

    cells["relation"] = [relation(a, b, onto, anchors) if s == "compared" else "not_comparable"
                         for a, b, s in zip(cells["author_cl_id"], cells["our_cl_id"], cells["status"])]
    broad_of = {t: broad_class(t, onto, anchors)[0] for t in set(cells["author_cl_id"]) | set(cells["our_cl_id"])
                if t}
    name_of = lambda t: onto.terms[t].name if t in onto.terms else ""  # noqa: E731
    role_of = {t: broad_class(t, onto, anchors)[1] for t in broad_of}
    is_compared = cells["status"] == "compared"
    coarse_a = is_compared & (cells["author_cl_id"].map(role_of) == "above_anchor")
    coarse_b = is_compared & (cells["our_cl_id"].map(role_of) == "above_anchor")
    rest = is_compared & ~(coarse_a | coarse_b)
    same_broad = cells["author_cl_id"].map(broad_of) == cells["our_cl_id"].map(broad_of)
    coarse_terms = Counter(cells.loc[coarse_a, "author_cl_id"]) + Counter(cells.loc[coarse_b, "our_cl_id"])
    resolution = {
        "n_cells": int((coarse_a | coarse_b).sum()), "n_compared": int(is_compared.sum()),
        "share_of_compared": float((coarse_a | coarse_b).sum() / is_compared.sum()) if is_compared.any() else None,
        "n_author_side": int(coarse_a.sum()), "n_our_side": int(coarse_b.sum()), "n_excluding_them": int(rest.sum()),
        "broad_agreement_excluding_them": float(same_broad[rest].mean()) if rest.any() else None,
        "terms": {f"{t} {name_of(t)}": int(n) for t, n in coarse_terms.most_common(10)}}
    declared = {
        "author": {v: int(n) for v, n in Counter(cells["author_label"]).items() if v in args.no_label["author"]},
        "ours": {v: int(n) for v, n in Counter(cells.loc[cells["in_ours"], "our_label"]).items()
                 if v in args.no_label["ours"]}}
    per_cell = pd.DataFrame({
        "cell_id": cells.index, "donor": cells["donor"], "sample": cells["sample"], "status": cells["status"],
        **{f"author__{c}": author[c].to_numpy() for c in acols},
        **{f"ours__{c}": ours[c].reindex(author.index).fillna("").to_numpy() for c in bcols},
        "author_label": cells["author_label"], "our_label": cells["our_label"],
        "author_cl_id": cells["author_cl_id"], "author_cl_label": cells["author_cl_id"].map(name_of),
        "our_cl_id": cells["our_cl_id"], "our_cl_label": cells["our_cl_id"].map(name_of),
        "relation": cells["relation"],
        "author_broad_class": cells["author_cl_id"].map(lambda t: broad_of.get(t, "")),
        "our_broad_class": cells["our_cl_id"].map(lambda t: broad_of.get(t, "")),
        "author_mapping_reviewed": cells["author_reviewed"].map(int),
        "our_mapping_reviewed": cells["our_reviewed"].map(int),
    })
    tables_dir = out / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    written = [tables_dir / "per_cell.tsv.gz"]
    per_cell.to_csv(written[0], sep="\t", index=False, lineterminator="\n",
                    compression={"method": "gzip", "mtime": 0})

    compared = cells[cells["status"] == "compared"]
    trans = (compared.groupby(["author_label", "our_label", "author_cl_id", "our_cl_id", "relation"], sort=True)
             .size().reset_index(name="n_cells"))
    trans["author_cl_label"], trans["our_cl_label"] = trans["author_cl_id"].map(name_of), trans["our_cl_id"].map(name_of)
    a_tot = compared["author_label"].value_counts()
    trans["share_of_author_label"] = trans["n_cells"] / trans["author_label"].map(a_tot)
    t_cols = ["author_label", "our_label", "n_cells", "share_of_author_label", "relation", "author_cl_id",
              "author_cl_label", "our_cl_id", "our_cl_label"]
    written.append(write_tsv(tables_dir / "transitions.tsv", t_cols, trans.to_dict("records")))

    class_cols = ["level", "denominator", "class_id", "class_label", "class_role", "jaccard", "n_intersection",
                  "n_union", "n_author", "n_ours", "n_too_coarse_to_judge", "n_donors", "df", "n_eff",
                  "wilson_lo", "wilson_hi", "clopper_pearson_lo", "clopper_pearson_hi", "donor_unit_lo",
                  "donor_unit_hi", "bootstrap_lo", "bootstrap_hi", "jackknife_lo", "jackknife_hi", "naive_lo",
                  "naive_hi", "wilson_uncorrected_lo", "wilson_uncorrected_hi", "wilson_design_lo",
                  "wilson_design_hi", "wilson_kish_lo", "wilson_kish_hi", "wald_t_lo", "wald_t_hi",
                  "n_eff_uncorrected", "n_eff_design", "n_eff_kish", "icc", "zero_variance", "donor_mean_jaccard",
                  "donor_min_jaccard", "verdict", "note"]
    written.append(write_tsv(tables_dir / "jaccard_per_class.tsv", class_cols, res.per_class))
    sum_cols = ["level", "denominator", "metric", "estimate", "primary_method", "primary_lo", "primary_hi",
                "bootstrap_lo", "bootstrap_hi", "naive_lo", "naive_hi", "n_donors", "n_cells", "n_boot", "n_naive"]
    written.append(write_tsv(tables_dir / "summary_metrics.tsv", sum_cols, res.summary))

    donor_rows = []
    for (level, den), (counts, _) in res.levels.items():
        classes = [r["class_id"] for r in res.per_class if r["level"] == level and r["denominator"] == den]
        inter, union = counts.inter, counts.union
        for d, name in enumerate(sorted(cells["donor"].unique())):
            for k, cls in enumerate(classes):
                if union[d, k] > 0:
                    donor_rows.append({"level": level, "denominator": den, "donor": name, "class_id": cls,
                                       "class_label": name_of(cls), "n_intersection": int(inter[d, k]),
                                       "n_union": int(union[d, k]), "jaccard": inter[d, k] / union[d, k]})
    written.append(write_tsv(tables_dir / "jaccard_per_donor.tsv", ["level", "denominator", "donor", "class_id",
                             "class_label", "n_intersection", "n_union", "jaccard"], donor_rows))

    strict = cells[cells["status"].isin(("compared", *NO_CALL))]
    dcc = (strict.groupby(["donor", "author_cl_id", "our_cl_id"], sort=True).size().reset_index(name="n_cells"))
    dcc["author_cl_label"], dcc["our_cl_label"] = dcc["author_cl_id"].map(name_of), dcc["our_cl_id"].map(name_of)
    dcc["labelled_on_both_sides"] = (dcc["our_cl_id"] != "").map(int)
    written.append(write_tsv(tables_dir / "donor_class_counts.tsv",
                             ["donor", "author_cl_id", "author_cl_label", "our_cl_id", "our_cl_label", "n_cells",
                              "labelled_on_both_sides"], dcc.to_dict("records")))

    raw_rows, label_free = raw_label_table(cells)
    written.append(write_tsv(tables_dir / "raw_label_jaccard.tsv",
                             ["author_label", "our_label", "jaccard", "n_intersection", "n_union", "n_author",
                              "n_ours", "best_for_author_label", "best_for_our_label"], raw_rows))

    total = len(cells)
    acc = [{"group": "status", "status": s, "n_cells": n, "share": n / total if total else float("nan")}
           for s, n in res.status_counts.items()]
    acc.append({"group": "total", "status": "author cells", "n_cells": total, "share": 1.0})
    acc += [{"group": "denominator", "status": "both_labelled", "n_cells": res.status_counts["compared"]},
            {"group": "denominator", "status": "all_author_labelled",
             "n_cells": res.status_counts["compared"] + sum(res.status_counts[s] for s in NO_CALL)}]
    for (d, s), n in cells.groupby(["donor", "status"], sort=True).size().items():
        acc.append({"group": "donor", "status": s, "donor": d, "n_cells": int(n)})
    written.append(write_tsv(tables_dir / "cell_accounting.tsv", ["group", "status", "donor", "n_cells", "share"], acc))

    map_cols = ["side", "column", "label", "n_cells", "cl_id", "cl_label", "predicate", "confidence", "status",
                "reviewed", "source", "note", "subject_id", "unmapped_by_supplier"]
    map_rows = [{**vars(lm), "reviewed": lm.reviewed} for lm in maps.table.values()]
    written.append(write_tsv(tables_dir / "label_mappings.tsv", map_cols, map_rows))
    unreviewed = [lm for lm in maps.table.values() if lm.status == "needs-review"]
    queue = [{"subject_id": lm.subject_id, "side": lm.side, "column": lm.column, "label": lm.label,
              "n_cells": lm.n_cells, "subject_label": lm.label, "object_id": lm.cl_id,
              "object_label": lm.cl_label, "predicate_id": lm.predicate, "confidence": "", "justification": "",
              "proposal_note": lm.note, "candidates": lm.candidates} for lm in unreviewed]
    written.append(write_tsv(tables_dir / "mapping_review_queue.tsv",
                             ["subject_id", "subject_label", "object_id", "predicate_id", "confidence",
                              "justification", "side", "column", "label", "n_cells", "object_label",
                              "proposal_note", "candidates"], queue))
    primary_unreviewed = {(lm.side, lm.label) for lm in unreviewed
                          if (lm.side, lm.column) in (("author", primary[0]), ("ours", primary[1]))}
    n_unreviewed_cells = int((~(cells["author_reviewed"] & cells["our_reviewed"])).sum())

    check = (count_check(author, acols, Path(args.expected_counts), args.dataset, crosswalk_aliases(args))
             if args.expected_counts else [])
    written.append(write_tsv(tables_dir / "label_count_check.tsv",
                             ["label", "deposit_column", "deposit_label", "matched_by", "n_in_deposit",
                              "n_expected", "difference", "note"], check))

    pair_rows = []
    for (acol, bcol), r in results.items():
        got = {(x["level"], x["denominator"], x["metric"]): x for x in r.summary}
        row = {"author_column": acol, "our_column": bcol, "primary": [acol, bcol] == primary,
               "n_compared": r.status_counts["compared"],
               "n_all_author_labelled": r.status_counts["compared"] + sum(r.status_counts[s] for s in NO_CALL)}
        for level in LEVELS:
            for metric in ("agreement", "macro_jaccard", "kappa"):
                x = got[(level, "both_labelled", metric)]
                row[f"{level}_{metric}"] = x["estimate"]
                row[f"{level}_{metric}_lo"], row[f"{level}_{metric}_hi"] = x["primary_lo"], x["primary_hi"]
            row[f"{level}_agreement_all_author_labelled"] = got[(level, "all_author_labelled", "agreement")]["estimate"]
        pair_rows.append(row)
    written.append(write_tsv(tables_dir / "level_pairs.tsv", list(pair_rows[0]), pair_rows))

    sens = sensitivity(cells, onto, anchors, args, primary[0], primary[1], res)
    written.append(write_tsv(tables_dir / "sensitivity.tsv", ["scenario", "level", "denominator", "n_cells",
                             "agreement", "pooled_jaccard", "macro_jaccard", "kappa"], sens))

    perm = {}
    if args.n_perm > 0 and res.status_counts["compared"] > 0:
        perm = st.permutation_floor(res.levels[("fine", "both_labelled")][0].partition, args.n_perm, args.seed)
    written.append(write_tsv(tables_dir / "permutation_test.tsv",
                             ["metric", "observed", "null_mean", "null_max", "p_value", "n_perm"],
                             [{"metric": k, **v} for k, v in perm.items()]))

    written += _figures(out, res, raw_rows, args.threshold)
    written.append(write_slurm_script(out, argv, profile))

    head = headline(res.summary)
    fine_agree = head["fine"]["both_labelled"]["agreement"]["estimate"]
    best = label_free.get("best_match_jaccard_weighted_by_author_cells", float("nan"))
    suspect = bool(fine_agree is not None and not math.isnan(best) and best >= 0.8 and fine_agree <= best - 0.2)
    blindness = check_blindness(args, author, acols, normalise)
    our_extra = int((~ours.index.isin(author.index)).sum())
    matching = {"match_rate": match["match_rate"], "normalisation": match["normalisation"],
                "qc_removal_verified": universe is not None, "our_cells_not_in_author": our_extra,
                "min_match_rate": args.min_match_rate}
    disagreements = trans[trans["relation"].str.startswith("different")].sort_values(
        ["n_cells", "author_label", "our_label"], ascending=[False, True, True]).head(15).to_dict("records")
    mismatches = sum(1 for r in check if r.get("difference") not in (None, 0))
    n_samples = int(sample[sample != ""].nunique())
    ctx = {"args": args, "primary": res, "maps": maps, "onto": onto, "matching": matching,
           "n_our_cells": len(ours), "n_samples": n_samples, "blindness": blindness, "headline": head,
           "unreviewed": unreviewed, "n_unreviewed_cells": n_unreviewed_cells,
           "n_unreviewed_primary": len(primary_unreviewed), "n_unknown_donor": n_unknown_donor,
           "donor_source": donor_source, "resolution": resolution, "declared": declared,
           "relation_counts": Counter(cells["relation"]), "top_disagreements": disagreements,
           "label_free": label_free, "suspect_mapping": suspect, "permutation": perm, "sensitivity": sens,
           "count_check": check, "level_pairs": pair_rows, "threshold_source": (
               THRESHOLD_SOURCE if args.threshold == DEFAULT_THRESHOLD else "set by the user"),
           "input_files": [p for p in (args.input, args.ours) if p]}
    report = out / "report.md"
    report.write_text(build_report(ctx), encoding="utf-8")
    written.append(report)

    status = "error" if maps.errors else "provisional" if unreviewed else "ok"
    summary = {
        "dataset": args.dataset, "ontology_version": onto.version,
        "primary_pair": {"author_column": primary[0], "our_column": primary[1]},
        "n_author_cells": total, "n_our_cells": len(ours), "n_donors": res.notes["n_donors"],
        "n_samples": n_samples, "donor_source": donor_source, "n_cells_unknown_donor": n_unknown_donor,
        "status_counts": res.status_counts, "matching": matching, "headline": head,
        "threshold": args.threshold, "threshold_source": ctx["threshold_source"],
        "verdicts": dict(Counter(r["verdict"] for r in res.per_class
                                 if r["level"] == "fine" and r["denominator"] == "both_labelled")),
        "mapping_sources": maps.sources, "mapping_review_complete": not unreviewed,
        "n_unreviewed_labels": len(unreviewed), "n_unreviewed_labels_in_primary_pair": len(primary_unreviewed),
        "n_cells_on_unreviewed_mappings": n_unreviewed_cells, "mapping_errors": maps.errors,
        "label_count_mismatches": mismatches, "blindness": blindness, "label_free": _json(label_free),
        "resolution_limited": resolution, "declared_no_call": declared,
        "suspect_mapping": suspect, "permutation": _json(perm),
        "relation_counts": dict(Counter(cells["relation"])),
        "intervals": {"alpha": args.alpha, "unit": "donor", "per_class_primary": "wilson_effective_n",
                      "zero_variance": args.zero_variance, "n_boot": args.n_boot, "seed": args.seed},
    }
    data = {"per_class": _json(res.per_class), "summary_metrics": _json(res.summary),
            "level_pairs": _json(pair_rows), "sensitivity": _json(sens),
            "terms_judged_at_an_ancestor": res.notes["coarser_on_other_side"],
            "unused_curations": maps.unused_curations}
    checksum = hashlib.sha256(Path(args.input).read_bytes()).hexdigest()
    written.append(write_result_json(out, SKILL_NAME, skill_version(__file__), _json(summary), data,
                                     input_checksum=checksum, status=status, ok=not maps.errors))
    command = f"python {SCRIPT_REL} " + " ".join(shlex.quote(a) for a in argv)
    write_commands_sh(out, command)
    write_environment_yml(out, env_name="clawbio-celltype-concordance",
                          pip_deps=["numpy", "pandas", "scipy", "scikit-learn", "matplotlib", "anndata", "pyyaml"])
    write_checksums(written, out, anchor=out)

    a = head["fine"]["both_labelled"]["agreement"]
    print(f"{total:,} author cells, {res.status_counts['compared']:,} compared across {res.notes['n_donors']} "
          f"donor(s); fine-level agreement {_num(a['estimate'])} ({_ci(a['primary_lo'], a['primary_hi'])}); "
          f"status {status}")
    for e in maps.errors:
        print(f"MAPPING ERROR: {e}", file=sys.stderr)
    if unreviewed:
        print(f"WARNING: {len(unreviewed)} label mapping(s) have not been reviewed; results are provisional",
              file=sys.stderr)
    if n_unknown_donor:
        print(f"WARNING: {n_unknown_donor:,} cells have no donor and were pooled as one pseudo-donor; "
              "the intervals are not trustworthy until the donor source is fixed", file=sys.stderr)
    if maps.errors or (unreviewed and args.strict_review):
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Compare two cell-type labellings of the same cells on Cell Ontology terms.")
    p.add_argument("--input", help="Per-cell table of the authors' labels (.tsv/.csv[.gz] or .h5ad)")
    p.add_argument("--ours", help="Per-cell table of our labels (.tsv/.csv[.gz] or .h5ad)")
    p.add_argument("--output", required=True, help="Output directory")
    p.add_argument("--demo", action="store_true", help="Run on synthetic cells and the bundled CL subset")
    p.add_argument("--author-columns", help="Author label column(s), coarse to fine, comma-separated")
    p.add_argument("--our-columns", help="Our label column(s), coarse to fine, comma-separated")
    p.add_argument("--author-id-column", help="Cell ID column in the author table (default: first column)")
    p.add_argument("--our-id-column", help="Cell ID column in our table (default: first column)")
    p.add_argument("--primary", help="author_column:our_column reported in full (default: the finest of each)")
    p.add_argument("--cell-meta", help="Per-cell table or .h5ad holding donor and sample for the cells")
    p.add_argument("--cell-meta-id-column", help="Cell ID column in --cell-meta")
    p.add_argument("--donor-column", help="Donor column (looked for in --cell-meta, our table, the author table)")
    p.add_argument("--sample-column", help="Sample or library column")
    p.add_argument("--sample-regex", help="Regular expression whose groups give the sample from the cell ID "
                                          "(write --sample-regex=PATTERN when the pattern starts with a dash)")
    p.add_argument("--sample-format", default="{0}", help="How the groups form the sample name (default: {0})")
    p.add_argument("--sample-table", help="Table mapping sample to donor")
    p.add_argument("--sample-table-sample-column", default="sample_id")
    p.add_argument("--sample-table-donor-column", default="donor_id")
    p.add_argument("--our-input-ids", help="IDs of every cell our pipeline read, before its QC")
    p.add_argument("--our-qc-column", help="Column of our table flagging cells that passed our QC")
    p.add_argument("--our-qc-pass", help="Values of --our-qc-column that mean pass, comma-separated")
    p.add_argument("--author-no-label-values", help="Values of the author columns that mean 'no label', comma-separated")
    p.add_argument("--our-no-call-values", help="Values of our columns that mean 'no call was made', comma-separated")
    p.add_argument("--author-cluster-names", help="TSV (column, cluster, label) naming the authors' clusters")
    p.add_argument("--our-cluster-names", help="TSV (column, cluster, label) naming our clusters")
    p.add_argument("--ontology", help="Path to cl-basic.obo (default: the mapper's cached copy)")
    p.add_argument("--tissue", default="", help="Tissue of the study, for the mapper (e.g. 'cerebral cortex')")
    p.add_argument("--species", default="", help="Species of the study, for the mapper (e.g. 'human')")
    p.add_argument("--dataset", default="", help="Dataset name: prefix of subject IDs and of cell IDs")
    p.add_argument("--prior-mappings", default="", help="Reviewed mapping tables to reuse, comma-separated")
    p.add_argument("--prior-reviewed", action="store_true",
                   help="Treat every row of an SSSOM prior set without a status column as reviewed")
    p.add_argument("--crosswalk", help="TSV (side, label, prior_subject_id) pointing labels at prior decisions")
    p.add_argument("--curations", help="Adjudicated mappings for labels still without one (mapper format)")
    p.add_argument("--author-mapping", help="Supplied label-to-CL table for the authors' labels (label, cl_id)")
    p.add_argument("--our-mapping", help="Supplied label-to-CL table for our labels (label, cl_id)")
    p.add_argument("--author-cl-columns", help="column=cl_id_column pairs: per-cell CL IDs supplied with the authors' labels")
    p.add_argument("--our-cl-columns", help="column=cl_id_column pairs: per-cell CL IDs supplied with our labels")
    p.add_argument("--broad-classes", default=str(DEFAULT_ANCHORS), help="TSV (cl_id, cl_name) of broad-class anchors")
    p.add_argument("--expected-counts", help="Extraction table (cell_type_label, n_cells) to check author totals")
    p.add_argument("--our-object", help=".h5ad our annotator read, checked for a copy of the authors' labels")
    p.add_argument("--annotator", help="Name and version of the annotator that made our labels")
    p.add_argument("--reference-name", help="Reference the annotator used")
    p.add_argument("--reference-studies", help="Datasets the reference was built from, comma-separated")
    p.add_argument("--threshold", type=float, default=DEFAULT_THRESHOLD, help="Jaccard threshold for a verdict")
    p.add_argument("--alpha", type=float, default=0.05, help="1 - confidence level (default 0.05)")
    p.add_argument("--n-boot", type=int, default=2000, help="Donor bootstrap resamples for the cross-check")
    p.add_argument("--n-perm", type=int, default=200, help="Permutations for the chance floor")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--zero-variance", choices=["donors", "cells"], default="donors",
                   help="Effective sample size when the donor-level variance estimate is zero")
    p.add_argument("--min-match-rate", type=float, default=0.8,
                   help="Stop when fewer author cell IDs than this are found on our side")
    p.add_argument("--strict-review", action="store_true", help="Exit non-zero while any mapping is unreviewed")
    p.add_argument("--slurm-profile", help="YAML of site settings for the Slurm script (partition, account, ...)")
    p.add_argument("--slurm-only", action="store_true", help="Write the Slurm script and stop: no analysis is run")
    return p


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    if args.demo:
        mapper_examples = MAPPER_DIR / "examples"
        prov = json.loads((mapper_examples / "cl_subset.provenance.json").read_text(encoding="utf-8"))
        args.input = str(EXAMPLES / "synthetic_author_labels.tsv")
        args.ours = str(EXAMPLES / "synthetic_our_labels.tsv")
        args.author_columns, args.our_columns = "author_major,author_subtype", "our_class,our_subclass"
        args.donor_column, args.sample_column = "donor", "sample"
        args.our_input_ids = str(EXAMPLES / "synthetic_our_input_cells.txt")
        args.ontology = str(mapper_examples / prov["subset_file"])
        args.broad_classes = str(EXAMPLES / "synthetic_broad_classes.tsv")
        args.tissue, args.species, args.dataset = "forebrain", "human", "SYN"
        args.prior_mappings = str(EXAMPLES / "synthetic_prior_mappings.tsv")
        args.curations = str(EXAMPLES / "synthetic_curations.tsv")
        args.our_cl_columns = "our_subclass=our_subclass_CL_ID"
        args.expected_counts = str(EXAMPLES / "synthetic_extraction.tsv")
        args.annotator = args.annotator or "synthetic annotator (demo)"
        args.n_boot, args.n_perm = min(args.n_boot, 500), min(args.n_perm, 100)
        argv = ["--demo", "--output", str(args.output)]
    if not args.slurm_only:
        if not args.input or not args.ours:
            print("ERROR: --input and --ours are required unless --demo is given", file=sys.stderr)
            return 2
        if not args.ontology:
            cached = load_mapper().CACHE_DIR / "cl-basic.obo"
            if not cached.exists():
                print("ERROR: no ontology. Pass --ontology PATH, or fetch one with celltype-ontology-mapper "
                      "--fetch-ontology.", file=sys.stderr)
                return 2
            args.ontology = str(cached)
    args.prior_mappings = _split(args.prior_mappings)
    try:
        return run(args, argv)
    except SystemExit as exc:
        if isinstance(exc.code, str):
            print(exc.code, file=sys.stderr)
            return 2
        raise


if __name__ == "__main__":
    sys.exit(main())
