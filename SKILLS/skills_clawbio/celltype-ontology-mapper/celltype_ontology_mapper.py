#!/usr/bin/env python3
"""celltype-ontology-mapper: map author cell-type labels to the Cell Ontology (CL).

Reads a TSV of cell-type labels (one per row, optionally with parent class,
marker genes, tissue and species), ranks Cell Ontology candidates by lexical,
synonym, abbreviation, marker-gene and hierarchy evidence, proposes an SSSOM
mapping per label, applies agent-adjudicated curations, checks parent/child
consistency against the CL is_a hierarchy, and writes an SSSOM mapping set.

Usage:
    python celltype_ontology_mapper.py --input labels.tsv --ontology cl-basic.obo --output out/
    python celltype_ontology_mapper.py --input labels.tsv --curations curations.tsv --output out/
    python celltype_ontology_mapper.py --demo --output /tmp/celltype_map_demo
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import re
import shlex
import sys
import urllib.request
from dataclasses import dataclass, field, replace
from datetime import date
from pathlib import Path

_SKILL_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _SKILL_DIR.parent.parent
for _p in (str(_PROJECT_ROOT), str(_SKILL_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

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

SKILL_NAME = "celltype-ontology-mapper"
EXAMPLES = _SKILL_DIR / "examples"
CL_URL = "https://purl.obolibrary.org/obo/cl/cl-basic.obo"
CACHE_DIR = Path.home() / ".cache" / "clawbio" / "cell-ontology"
NO_TERM = "sssom:NoTermFound"
ALLOWED_PREDICATES = (
    "skos:exactMatch", "skos:closeMatch", "skos:broadMatch", "skos:narrowMatch", "skos:relatedMatch",
)
REVIEW_THRESHOLD = 0.5

# Abbreviations used in single-cell cluster labels. Class abbreviations follow
# common snRNA-seq usage; IT/ET/NP/CT follow the BICCN projection-class
# nomenclature (BICCN 2021, Nature 598:86) that CL's cortical neuron terms use.
ABBREVIATIONS = {
    "ex": "excitatory neuron", "exc": "excitatory neuron", "excit": "excitatory neuron",
    "inh": "inhibitory neuron", "inhib": "inhibitory neuron",
    "ast": "astrocyte", "astro": "astrocyte",
    "mic": "microglial cell", "micro": "microglial cell", "microglia": "microglial cell",
    "oli": "oligodendrocyte", "olig": "oligodendrocyte", "oligo": "oligodendrocyte", "odc": "oligodendrocyte",
    "opc": "oligodendrocyte precursor cell",
    "end": "endothelial cell", "endo": "endothelial cell", "endothelial": "endothelial cell",
    "peri": "pericyte", "smc": "smooth muscle cell", "musc": "muscle cell",
    "vlmc": "vascular leptomeningeal cell", "fib": "fibroblast", "fibro": "fibroblast",
    "epend": "ependymal cell", "ependymal": "ependymal cell",
    "it": "intratelencephalic projecting", "et": "extratelencephalic projecting",
    "np": "near projecting", "ct": "corticothalamic projecting",
}
# "in" means "inhibitory" only as the first token (cluster prefixes such as In4).
FIRST_TOKEN_ABBREVIATIONS = {"in": "inhibitory neuron"}

# Label wordings that CL names differently. Matches through these are
# skos:closeMatch, never exactMatch, because the two names are defined differently
# (function versus neurotransmitter; "progenitor" versus "precursor").
EQUIVALENCES = {
    "excitatory neuron": "glutamatergic neuron",
    "inhibitory neuron": "gabaergic interneuron",
    "inhibitory interneuron": "gabaergic interneuron",
    "oligodendrocyte progenitor cell": "oligodendrocyte precursor cell",
    "oli progenitor": "oligodendrocyte precursor cell",
}

HEAD_NOUNS = (
    "oligodendrocyte precursor cell", "vascular leptomeningeal cell", "smooth muscle cell", "endothelial cell",
    "ependymal cell", "microglial cell", "astrocyte", "oligodendrocyte", "pericyte", "fibroblast",
    "macrophage", "interneuron", "neuron", "t cell", "b cell",
)

# Gene symbols that CL uses inside subclass names (e.g. "sst GABAergic interneuron").
# A term whose name carries one of these is only chosen when the label carries it too.
CL_NAME_MARKERS = frozenset({
    "sst", "pvalb", "vip", "lamp5", "lhx6", "sncg", "pax6", "chodl", "car3", "cck", "npy", "reln", "chat", "oxtr",
})
GENERIC_NAME_TOKENS = frozenset({
    "gabaergic", "interneuron", "neuron", "cell", "glutamatergic", "cortical", "projecting",
})
NON_TOKEN_MARKERS = frozenset({
    "OLI", "AST", "MIC", "OPC", "END", "EX", "IN", "IT", "ET", "NP", "CT", "NONE", "NA", "VLMC", "SMC", "ODC",
    "ARM", "DAM", "EC", "PC", "WM", "GM",
})

# Tissue phrases, most specific first. Used to pick tissue-qualified CL terms
# (e.g. "astrocyte of the cerebral cortex") and to penalise terms from other regions.
TISSUE_CHAINS = {
    "cerebral cortex": ("cerebral cortex", "cortex", "cortical", "brain", "central nervous system"),
    "neocortex": ("cerebral cortex", "cortex", "cortical", "brain", "central nervous system"),
    # Cortex dissected with its underlying white matter: do not claim cortex-only terms.
    "forebrain": ("forebrain", "brain", "central nervous system"),
    "cerebrum": ("forebrain", "brain", "central nervous system"),
    "cortex": ("cerebral cortex", "cortex", "cortical", "brain", "central nervous system"),
    "brain": ("brain", "central nervous system"),
}
# A CL definition that pins a cell to a layer or compartment cannot be accepted on name alone.
LOCATION_IN_DEFINITION = re.compile(
    r"\b(layers?|white matter|gr[ae]y matter|subpial|pial|perivascular|interlaminar)\b", re.I)
PARENT_FALLBACK_SCORE = 0.7
STRONG_SOURCES = ("label", "alias", "expanded", "parent_context")
REGION_WORDS = (
    "primary motor cortex", "striatum", "striatal", "hippocampus", "hippocampal", "dentate", "retina", "retinal",
    "spinal", "cerebellum", "cerebellar", "olfactory", "amygdala", "thalamic", "thalamus", "hypothalamus",
    "hypothalamic", "midbrain", "basal ganglia", "ganglion", "enteric", "myenteric", "kidney", "lung", "liver",
)

NON_CELL_TYPE = re.compile(
    r"\b(doublets?|multiplets?|contaminants?|contamination|unassigned|unannotated|unknown|ambiguous|"
    r"low[ _-]?quality|debris|artefacts?|artifacts?|none|unclassified)\b", re.I)
NON_CELL_TYPE_CONTEXT = re.compile(
    r"\b(doublets?|contaminants?|contamination|artefacts?|artifacts?|not a cell type)\b", re.I)
STATE_HINT = re.compile(
    r"\b(reactive|homeostatic|activated|responsive|dystrophic|motile|disease|associated|resting|proliferating|"
    r"stressed|inflammatory|interferon|myelinating)\b", re.I)


# --------------------------------------------------------------------------- ontology


@dataclass
class Term:
    id: str
    name: str = ""
    definition: str = ""
    synonyms: list[tuple[str, str]] = field(default_factory=list)
    is_a: list[str] = field(default_factory=list)
    obsolete: bool = False
    replaced_by: list[str] = field(default_factory=list)


@dataclass
class Ontology:
    terms: dict[str, Term]
    version: str = ""
    _ancestors: dict[str, frozenset[str]] = field(default_factory=dict, repr=False)
    _children: dict[str, list[str]] | None = field(default=None, repr=False)
    _index: dict | None = field(default=None, repr=False)

    def ancestors(self, tid: str) -> frozenset[str]:
        if tid in self._ancestors:
            return self._ancestors[tid]
        seen: set[str] = set()
        stack = list(self.terms[tid].is_a) if tid in self.terms else []
        while stack:
            cur = stack.pop()
            if cur in seen or cur == tid:
                continue
            seen.add(cur)
            if cur in self.terms:
                stack.extend(self.terms[cur].is_a)
        self._ancestors[tid] = frozenset(seen)
        return self._ancestors[tid]

    def is_descendant_or_self(self, child: str, parent: str) -> bool:
        return child == parent or parent in self.ancestors(child)

    def descendants(self, tid: str) -> list[str]:
        if self._children is None:
            children: dict[str, list[str]] = {}
            for t in self.terms.values():
                for p in t.is_a:
                    children.setdefault(p, []).append(t.id)
            self._children = children
        out: set[str] = set()
        stack = list(self._children.get(tid, []))
        while stack:
            cur = stack.pop()
            if cur not in out:
                out.add(cur)
                stack.extend(self._children.get(cur, []))
        return sorted(out)


_QUOTED = r'"((?:[^"\\]|\\.)*)"'


def _unescape(text: str) -> str:
    return text.replace('\\"', '"').replace("\\\\", "\\")


def parse_obo(text: str) -> Ontology:
    """Parse OBO 1.2 text. Only [Term] stanzas are read; every other stanza is skipped."""
    version = ""
    terms: dict[str, Term] = {}
    current: Term | None = None
    in_term = False
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("["):
            if current is not None:
                terms[current.id] = current
            current = None
            in_term = line == "[Term]"
            continue
        if not line or ":" not in line:
            continue
        tag, value = line.split(":", 1)
        value = value.strip()
        if not in_term:
            if tag == "data-version" and not terms and current is None:
                version = value
            continue
        if tag == "id":
            current = Term(id=value)
        elif current is None:
            continue
        elif tag == "name":
            current.name = value
        elif tag == "def":
            mm = re.match(_QUOTED, value)
            current.definition = _unescape(mm.group(1)) if mm else value
        elif tag == "synonym":
            mm = re.match(_QUOTED + r"\s+(EXACT|BROAD|NARROW|RELATED)", value)
            if mm:
                current.synonyms.append((_unescape(mm.group(1)), mm.group(2)))
        elif tag == "is_a":
            current.is_a.append(value.split()[0])
        elif tag == "is_obsolete":
            current.obsolete = value.lower() == "true"
        elif tag == "replaced_by":
            current.replaced_by.append(value.split()[0])
    if current is not None:
        terms[current.id] = current
    return Ontology(terms=terms, version=version)


def load_ontology(path: Path) -> Ontology:
    return parse_obo(Path(path).read_text(encoding="utf-8"))


def fetch_ontology(dest_dir: Path = CACHE_DIR) -> Path:
    """Download cl-basic.obo (public reference data; nothing about the user is sent)."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "cl-basic.obo"
    with urllib.request.urlopen(CL_URL, timeout=120) as resp:  # noqa: S310 - fixed https PURL
        dest.write_bytes(resp.read())
    return dest


# --------------------------------------------------------------------------- normalisation

_PAREN = re.compile(r"\([^()]*\)|\[[^\[\]]*\]")
_INDEX_PREFIX = re.compile(r"^\s*([A-Za-z][A-Za-z0-9_]{0,10})\s*:\s*")
_PUNCT = re.compile(r"[-_|:;,+.()\[\]{}\"'`]")


def _singular(token: str) -> str:
    # Only plain words are pluralised; touching anything else can strip its only letter.
    if not re.fullmatch(r"[a-z]+", token) or len(token) <= 3:
        return token
    if token.endswith("ytes"):
        return token[:-1]
    if token.endswith("s") and not token.endswith(("ss", "us", "is")):
        return token[:-1]
    return token


def _tokens(text: str) -> list[str]:
    text = _PUNCT.sub(" ", text.lower())
    out = []
    for tok in text.split():
        if not any(ch.isalnum() for ch in tok):
            continue
        out.append(_singular(tok))
    return out


def normalise_label(label: str) -> str:
    """Lower-case, alias- and qualifier-free form of a label. Idempotent."""
    text = _PAREN.sub(" ", label or "")
    text = " ".join(text.split())
    if " / " in text:
        text = text.split(" / ", 1)[0]
    text = _INDEX_PREFIX.sub("", text, count=1)
    return " ".join(_tokens(text))


def _norm_name(text: str) -> str:
    """Normalise a CL name or synonym (no index prefix stripping)."""
    return " ".join(_tokens(_PAREN.sub(" ", text or "")))


def _expand(norm: str) -> str:
    toks = norm.split()
    out = []
    for i, tok in enumerate(toks):
        if i == 0 and tok in FIRST_TOKEN_ABBREVIATIONS:
            out.append(FIRST_TOKEN_ABBREVIATIONS[tok])
        else:
            out.append(ABBREVIATIONS.get(tok, tok))
    return " ".join(_tokens(" ".join(out)))


def extract_markers(label: str, markers_field: str = "") -> list[str]:
    """Gene symbols from a marker-style label (e.g. 'In4 : LHX6-SST-MSR1') and a markers column."""
    out: list[str] = []
    main = _PAREN.sub(" ", label or "")
    main = main.split(" / ", 1)[0]
    main = _INDEX_PREFIX.sub("", main, count=1)
    for tok in re.split(r"[\s\-_/|:;,+]+", main):
        if re.fullmatch(r"[A-Z][A-Z0-9]{1,11}", tok) and tok not in NON_TOKEN_MARKERS and not re.match(r"L\d", tok):
            if any(ch.isdigit() for ch in tok) or len(tok) <= 6:
                out.append(tok)
    for tok in re.split(r"[;,\s]+", markers_field or ""):
        tok = tok.strip()
        if tok:
            out.append(tok)
    seen: set[str] = set()
    return [t for t in out if not (t.upper() in seen or seen.add(t.upper()))]


def non_cell_type_reason(label: str, context: str = "") -> str | None:
    """Why a label is not a cell type (doublet, contaminant, unassigned...), or None."""
    hit = NON_CELL_TYPE.search(label or "")
    if hit:
        return f"label names a non-cell-type population ({hit.group(1).lower()})"
    hit = NON_CELL_TYPE_CONTEXT.search(context or "")
    if hit:
        return f"source describes it as {hit.group(1).lower()}"
    return None


# --------------------------------------------------------------------------- candidate scoring


@dataclass
class Candidate:
    object_id: str
    object_label: str
    score: float
    match_type: str
    matched_text: str
    definition: str = ""


@dataclass
class MappingResult:
    subject_id: str
    subject_label: str
    parent_class: str
    object_id: str
    object_label: str
    predicate_id: str
    confidence: float
    mapping_justification: str
    status: str
    match_type: str
    matched_text: str
    comment: str
    base_id: str = ""
    parent_base_id: str = ""
    definition: str = ""
    candidates: list[Candidate] = field(default_factory=list)


def _index(onto: Ontology) -> dict:
    if onto._index is not None:
        return onto._index
    exact: dict[str, list[tuple[str, str]]] = {}
    token_index: dict[str, set[str]] = {}
    texts: dict[str, list[tuple[str, str]]] = {}
    for t in onto.terms.values():
        if t.obsolete or not t.id.startswith("CL:") or not t.name:
            continue
        entries = [(_norm_name(t.name), "NAME")] + [(_norm_name(s), scope) for s, scope in t.synonyms]
        entries = [(n, s) for n, s in entries if n]
        texts[t.id] = entries
        for n, scope in entries:
            exact.setdefault(n, []).append((t.id, scope))
            for tok in n.split():
                token_index.setdefault(tok, set()).add(t.id)
    df_cap = max(50, len(texts) // 8)
    rare = {tok: ids for tok, ids in token_index.items() if len(ids) <= df_cap}
    onto._index = {"exact": exact, "tokens": rare, "texts": texts}
    return onto._index


_EXACT_SCORE = {"NAME": (1.0, "exact_name"), "EXACT": (0.95, "exact_synonym"),
                "RELATED": (0.85, "related_synonym"), "NARROW": (0.85, "related_synonym"),
                "BROAD": (0.85, "related_synonym")}
_SOURCE_FACTOR = {"label": 1.0, "alias": 1.0, "expanded": 0.95, "parent_context": 1.0,
                  "label_paren": 0.85, "equivalence": 0.9, "head": 0.8, "index": 0.8}


def _fuzzy(phrase: str, text: str) -> float:
    p, n = set(phrase.split()), set(text.split())
    shared = p & n
    if not shared:
        return 0.0
    containment = len(shared) / len(p)
    coverage = len(shared) / len(n)
    ratio = difflib.SequenceMatcher(None, phrase, text).ratio()
    return min(0.8, 0.45 * containment + 0.35 * coverage + 0.2 * ratio)


def _phrases(row: dict) -> list[tuple[str, str]]:
    label = row.get("label", "")
    norm = normalise_label(label)
    out: list[tuple[str, str]] = []

    def add(text: str, source: str) -> None:
        text = " ".join(t for t in text.split() if not t.isdigit())
        if text and (text, source) not in out:
            out.append((text, source))

    add(norm, "label")
    expanded = _expand(norm)
    add(expanded, "expanded")
    for alias in label.split(" / ")[1:]:
        a = normalise_label(alias)
        add(a, "alias")
        add(_expand(a), "alias")
    for inner in re.findall(r"\(([^()]*)\)", label):
        add(_expand(normalise_label(inner)), "label_paren")
    has_parent = bool(row.get("parent_class"))
    idx = _INDEX_PREFIX.match(_PAREN.sub(" ", label).split(" / ", 1)[0].strip())
    if idx and not has_parent:
        add(_expand(_norm_name(re.sub(r"\d+", " ", idx.group(1)))), "index")
    for phrase, _ in list(out):
        for src, dst in EQUIVALENCES.items():
            if re.search(rf"(^| ){re.escape(src)}( |$)", phrase):
                add(dst, "equivalence")
    for phrase in (norm, expanded):
        for head in HEAD_NOUNS:
            if re.search(rf"(^| ){re.escape(head)}( |$)", phrase) and phrase != head:
                add(head, "head")
                break
    for inner in re.findall(r"\(([^()]*)\)", row.get("parent_class", "") or ""):
        ctx = normalise_label(inner)
        add(ctx, "parent_context")
        add(_expand(ctx), "parent_context")
    return out


def _tissue_chain(tissue: str) -> tuple[str, ...]:
    t = (tissue or "").strip().lower()
    for key, chain in TISSUE_CHAINS.items():
        if key in t:
            return chain
    return (t,) if t else ()


def _penalty(term: Term, species: str, tissue: str) -> tuple[float, str]:
    name = term.name.lower()
    pen, notes = 0.0, []
    sp = (species or "").lower()
    taxon = re.search(r"\((mmus|homo sapiens|primate|[^)]*)\)\s*$", name)
    if taxon:
        tag = taxon.group(1)
        if tag == "mmus":
            pen += 0.4 if sp in ("human", "homo sapiens", "hsap") else 0.1
        elif tag == "homo sapiens":
            pen += 0.4 if sp in ("mouse", "mus musculus", "mmus") else 0.05
        else:
            pen += 0.1
        notes.append(f"species-specific variant ({tag})")
    context = " ".join(_tissue_chain(tissue))
    for region in REGION_WORDS:
        if region in name and region not in context:
            pen += 0.3
            notes.append(f"region-specific term ({region})")
            break
    return pen, "; ".join(notes)


def _anchor(row: dict, onto: Ontology, cache: dict) -> str:
    parent = (row.get("parent_class") or "").strip()
    if not parent or parent == "-":
        return ""
    key = (parent, row.get("species", ""), row.get("tissue", ""))
    if key not in cache:
        sub = {"label": _PAREN.sub(" ", parent), "species": row.get("species", ""), "tissue": row.get("tissue", "")}
        ranked = _rank(sub, onto, anchor="", markers=[], marker_vocab=frozenset())
        cache[key] = ranked[0].object_id if ranked and ranked[0].score >= REVIEW_THRESHOLD else ""
    return cache[key]


def _rank(row: dict, onto: Ontology, *, anchor: str, markers: list[str],
          marker_vocab: frozenset[str]) -> list[Candidate]:
    idx = _index(onto)
    best: dict[str, Candidate] = {}

    def offer(tid: str, score: float, match_type: str, text: str) -> None:
        if tid not in idx["texts"]:
            return
        cur = best.get(tid)
        if cur is None or score > cur.score:
            t = onto.terms[tid]
            best[tid] = Candidate(tid, t.name, score, match_type, text, t.definition)

    for phrase, source in _phrases(row):
        factor = _SOURCE_FACTOR[source]
        for tid, scope in idx["exact"].get(phrase, []):
            base, kind = _EXACT_SCORE[scope]
            offer(tid, base * factor, f"{kind}:{source}", phrase)
        pool: set[str] = set()
        for tok in phrase.split():
            pool |= idx["tokens"].get(tok, set())
        for tid in pool:
            score = max(_fuzzy(phrase, text) for text, _ in idx["texts"][tid])
            if score > 0:
                offer(tid, score * factor, f"fuzzy:{source}", phrase)

    lower = {m.lower() for m in markers}
    order = {m.lower(): i for i, m in enumerate(markers)}
    if lower:
        vocab = CL_NAME_MARKERS | marker_vocab
        for tok in lower:
            for tid in idx["tokens"].get(tok, set()) | {i for i, _ in idx["exact"].get(tok, [])}:
                name_toks = set(_norm_name(onto.terms[tid].name).split())
                matched = name_toks & lower
                if not matched or not (name_toks & vocab) <= lower:
                    continue
                if anchor and not onto.is_descendant_or_self(tid, anchor):
                    continue
                extra = name_toks - matched - GENERIC_NAME_TOKENS - {"homo", "sapiens", "mmus", "primate"}
                # Hierarchical labels (LHX6-SST-NPY) name the broader class first, so an
                # earlier marker wins a tie against a later one.
                first = min(order[t] for t in matched)
                score = 0.78 + 0.03 * (len(matched) - 1) - 0.01 * len(extra) - 0.005 * first
                if not anchor:
                    score -= 0.08
                offer(tid, score, "marker", "+".join(sorted(matched)))

    if anchor and anchor in idx["texts"]:
        offer(anchor, PARENT_FALLBACK_SCORE, "parent_class:parent", row.get("parent_class", ""))

    ranked = []
    for cand in best.values():
        pen, _ = _penalty(onto.terms[cand.object_id], row.get("species", ""), row.get("tissue", ""))
        score = cand.score - pen
        if anchor and not onto.is_descendant_or_self(cand.object_id, anchor):
            score -= 0.3
        ranked.append(replace(cand, score=round(max(0.0, min(1.0, score)), 4)))
    ranked.sort(key=lambda c: (-c.score, len(c.object_label), c.object_id))
    return ranked


def _tissue_refine(tid: str, onto: Ontology, tissue: str) -> str:
    chain = _tissue_chain(tissue)
    if not chain:
        return tid
    base = _norm_name(onto.terms[tid].name)
    desc = [d for d in onto.descendants(tid) if d in _index(onto)["texts"]]
    for phrase in chain:
        p = _norm_name(phrase)
        for d in desc:
            name = _norm_name(onto.terms[d].name)
            if p not in name:
                continue
            residual = re.sub(rf"\b(of the |of )?{re.escape(p)}\b", " ", name)
            if " ".join(residual.split()) == base:
                return d
    return tid


def candidates(row: dict, onto: Ontology, *, top_k: int = 5, anchor: str = "",
               marker_vocab: frozenset[str] = frozenset()) -> list[Candidate]:
    """Ranked CL candidates for one label (before tissue refinement)."""
    markers = extract_markers(row.get("label", ""), row.get("markers", ""))
    return _rank(row, onto, anchor=anchor, markers=markers, marker_vocab=marker_vocab)[:top_k]


def _slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return s or "label"


def normalise_input_rows(rows: list[dict]) -> list[dict]:
    """Accept the plain label table or a cell-type extraction table (cell_type_label, gse/dataset, study)."""
    out: list[dict] = []
    seen: dict[str, int] = {}
    for raw in rows:
        row = {k.strip(): (v or "").strip() for k, v in raw.items() if k}
        label = row.get("label") or row.get("cell_type_label") or row.get("subject_label") or ""
        dataset = row.get("dataset") or row.get("gse") or ""
        study = row.get("study", "")
        parent = row.get("parent_class", "")
        sid = row.get("subject_id", "")
        if not sid:
            prefix = re.sub(r"[^A-Za-z0-9_]", "_", dataset) or "LABEL"
            local = "-".join(p for p in (_slug(study) if study else "", _slug(label)) if p)
            sid = f"{prefix}:{local}"
        n = seen.get(sid, 0)
        seen[sid] = n + 1
        if n:
            sid = f"{sid}-{n + 1}"
        context = row.get("context", "")
        for extra in ("changes_identified", "comment"):
            if row.get(extra):
                context = f"{context} {row[extra]}".strip()
        out.append({
            "subject_id": sid, "label": label, "parent_class": "" if parent == "-" else parent,
            "markers": row.get("markers", ""), "tissue": row.get("tissue", ""),
            "species": row.get("species", ""), "context": context,
        })
    return out


def _unexplained(label_norm: str, term: Term, phrase_used: str) -> list[str]:
    explained = set(_norm_name(term.name).split()) | set(phrase_used.split())
    for s, _ in term.synonyms:
        explained |= set(_norm_name(s).split())
    for src, dst in EQUIVALENCES.items():
        if dst == phrase_used:
            explained |= set(src.split())
    expanded = set(_expand(label_norm).split())
    out = []
    for tok in label_norm.split():
        if tok in explained or tok.isdigit():
            continue
        if ABBREVIATIONS.get(tok) and set(_tokens(ABBREVIATIONS[tok])) & explained:
            continue
        if tok in expanded and tok in explained:
            continue
        out.append(tok)
    return out


def _source(c: Candidate) -> str:
    return c.match_type.partition(":")[2] if ":" in c.match_type else c.match_type


def _prefer_specific(ranked: list[Candidate], onto: Ontology, anchor: str, label_markers: set[str]) -> Candidate:
    """Prefer a better-evidenced, more specific term inside the lineage over a class-level pick."""
    top = ranked[0]

    def label_supported(c: Candidate) -> bool:
        # Markers and the authors' parent context (e.g. a layer) count at any score >= 0.5;
        # a fuzzy match on the label itself must reach 0.6, so a generic token ("IN") cannot.
        kind, source = c.match_type.partition(":")[0], _source(c)
        if c.match_type == "marker" or source == "parent_context":
            return True
        return source in STRONG_SOURCES and (kind != "fuzzy" or c.score >= 0.6)

    if top.match_type.startswith("parent_class"):
        # The parent fallback yields to any in-lineage subtype supported by the label itself.
        for c in ranked[1:]:
            if (c.score >= REVIEW_THRESHOLD and c.object_id != anchor
                    and onto.is_descendant_or_self(c.object_id, anchor) and label_supported(c)):
                return c
        return top
    # Only a class-level pick (equivalence, head noun, cluster prefix) is lifted to a marker subclass.
    if _source(top) in ("equivalence", "head", "index") and label_markers:
        for c in ranked[1:]:
            if (c.match_type == "marker" and c.score >= top.score - 0.15
                    and set(c.matched_text.split("+")) & label_markers
                    and c.object_id != top.object_id and onto.is_descendant_or_self(c.object_id, top.object_id)):
                return c
    return top


def _location_restriction(definition: str, tissue: str) -> str:
    hit = LOCATION_IN_DEFINITION.search(definition or "")
    if hit:
        return hit.group(0)
    context = " ".join(_tissue_chain(tissue))
    for region in REGION_WORDS:
        if region in (definition or "").lower() and region not in context:
            return region
    return ""


def map_rows(rows: list[dict], onto: Ontology, *, default_tissue: str = "", default_species: str = "",
             top_k: int = 5) -> list[MappingResult]:
    rows = normalise_input_rows(rows)
    for row in rows:
        row["tissue"] = row["tissue"] or default_tissue
        row["species"] = row["species"] or default_species
    marker_vocab = frozenset(m.lower() for r in rows for m in extract_markers(r["label"], r["markers"]))
    anchor_cache: dict = {}
    results: list[MappingResult] = []
    for row in rows:
        label = row["label"]
        reason = non_cell_type_reason(label, row["context"])
        if reason:
            results.append(MappingResult(
                row["subject_id"], label, row["parent_class"], NO_TERM, "", "skos:exactMatch", 1.0,
                "semapv:LexicalMatching", "not-a-cell-type", "rule", "", f"not a cell type: {reason}"))
            continue
        anchor = _anchor(row, onto, anchor_cache)
        markers = extract_markers(label, row["markers"])
        ranked = _rank(row, onto, anchor=anchor, markers=markers, marker_vocab=marker_vocab)
        top = ranked[:top_k]
        if not ranked or ranked[0].score < REVIEW_THRESHOLD:
            best = f"best {ranked[0].object_id} {ranked[0].object_label} ({ranked[0].score})" if ranked else "none"
            results.append(MappingResult(
                row["subject_id"], label, row["parent_class"], NO_TERM, "", "skos:exactMatch", 0.5,
                "semapv:LexicalMatching", "needs-review", "none", "",
                f"no candidate scored >= {REVIEW_THRESHOLD}; {best}", parent_base_id=anchor, candidates=top))
            continue
        label_markers = extract_markers(label, "")
        best = _prefer_specific(ranked, onto, anchor, {x.lower() for x in label_markers})
        notes: list[str] = []
        kind, _, source = best.match_type.partition(":")
        if kind == "parent_class":
            notes.append("no CL term finer than the parent class matched; mapped to the parent's CL term")
        label_norm = normalise_label(label)
        unexplained = _unexplained(label_norm, onto.terms[best.object_id], best.matched_text)
        specific = (bool(unexplained) or bool(label_markers) or kind in ("marker", "parent_class")
                    or source in ("parent_context", "head", "index") or bool(re.search(r"\d", label_norm)))
        if specific:
            predicate = "skos:broadMatch"
        elif kind in ("exact_name", "exact_synonym") and source in ("label", "alias", "expanded"):
            predicate = "skos:exactMatch"
        else:
            predicate = "skos:closeMatch"
        state = unexplained if (any(STATE_HINT.search(t) for t in unexplained) or source == "head") else []
        if state:
            notes.append("state/qualifier not represented in CL: " + " ".join(state))
        elif unexplained:
            notes.append("label tokens finer than the CL term: " + " ".join(unexplained))
        stripped = [p.strip() for p in re.findall(r"\(([^()]*)\)", label)]
        qualifiers = [p for p in stripped if _expand(normalise_label(p)) not in (
            _expand(label_norm), _norm_name(best.object_label))]
        if qualifiers:
            notes.append("qualifier stripped from label, check the CL definition: " + "; ".join(qualifiers))
        pen, pen_note = _penalty(onto.terms[best.object_id], row["species"], row["tissue"])
        if pen_note:
            notes.append(pen_note)
        final = _tissue_refine(best.object_id, onto, row["tissue"])
        if final != best.object_id:
            notes.append(f"tissue-refined from {best.object_id} {best.object_label}")
        restriction = _location_restriction(onto.terms[final].definition, row["tissue"])
        if restriction:
            notes.append(f"CL definition restricts location ('{restriction}'): confirm the authors' cells "
                         "come from there")
        auto = (predicate == "skos:exactMatch" and best.score >= 0.95 and not qualifiers and not restriction)
        results.append(MappingResult(
            subject_id=row["subject_id"], subject_label=label, parent_class=row["parent_class"],
            object_id=final, object_label=onto.terms[final].name, predicate_id=predicate,
            confidence=best.score, mapping_justification="semapv:LexicalMatching",
            status="auto" if auto else "needs-review", match_type=best.match_type,
            matched_text=best.matched_text, comment="; ".join(notes), base_id=best.object_id,
            parent_base_id=anchor, definition=onto.terms[final].definition, candidates=top))
    return results


# --------------------------------------------------------------------------- curation and checks


def read_tsv(path: Path) -> list[dict]:
    with Path(path).open(newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader((l for l in fh if not l.startswith("#")), delimiter="\t")]


def apply_curations(results: list[MappingResult], curations: list[dict],
                    onto: Ontology) -> tuple[list[MappingResult], list[str]]:
    """Apply agent-adjudicated decisions. Returns (results, errors); nothing is applied on error rows."""
    out = list(results)
    by_id = {r.subject_id: i for i, r in enumerate(out)}
    errors: list[str] = []
    for n, cur in enumerate(curations, start=1):
        cur = {k: (v or "").strip() for k, v in cur.items() if k}
        sid, obj = cur.get("subject_id", ""), cur.get("object_id", "")
        where = f"curation row {n} ({sid or cur.get('subject_label', '')})"
        if not sid:
            hits = [i for i, r in enumerate(out) if r.subject_label == cur.get("subject_label", "")]
            sid = out[hits[0]].subject_id if len(hits) == 1 else ""
        if sid not in by_id:
            errors.append(f"{where}: no input row for subject_id {sid or '(blank)'}")
            continue
        if obj != NO_TERM and obj not in onto.terms:
            errors.append(f"{where}: object_id {obj} not in ontology {onto.version}")
            continue
        if obj != NO_TERM and onto.terms[obj].obsolete:
            repl = ", ".join(onto.terms[obj].replaced_by) or "none listed"
            errors.append(f"{where}: object_id {obj} is obsolete; replaced_by: {repl}")
            continue
        pred = cur.get("predicate_id", "")
        if pred not in ALLOWED_PREDICATES:
            errors.append(f"{where}: predicate {pred!r} not allowed; use one of {', '.join(ALLOWED_PREDICATES)}")
            continue
        try:
            conf = float(cur.get("confidence", ""))
        except ValueError:
            conf = -1.0
        if not 0.0 <= conf <= 1.0:
            errors.append(f"{where}: confidence must be a number in [0, 1], got {cur.get('confidence')!r}")
            continue
        if not cur.get("justification"):
            errors.append(f"{where}: justification is required")
            continue
        old = out[by_id[sid]]
        label = onto.terms[obj].name if obj != NO_TERM else ""
        note = cur["justification"]
        if old.object_id != obj:
            note += f" | automatic proposal was {old.object_id} {old.object_label} ({old.predicate_id})"
        out[by_id[sid]] = replace(
            old, object_id=obj, object_label=label, predicate_id=pred, confidence=conf,
            mapping_justification="semapv:ManualMappingCuration", status="curated", comment=note,
            definition=onto.terms[obj].definition if obj != NO_TERM else "")
    return out, errors


def check_consistency(results: list[MappingResult], onto: Ontology) -> list[dict]:
    """Subtype mappings must sit at or below the parent's base (untissue-refined) CL term."""
    issues = []
    for r in results:
        if not r.parent_base_id or r.object_id == NO_TERM or r.object_id not in onto.terms:
            continue
        if not onto.is_descendant_or_self(r.object_id, r.parent_base_id):
            issues.append({
                "subject_id": r.subject_id, "subject_label": r.subject_label, "object_id": r.object_id,
                "object_label": r.object_label, "parent_class": r.parent_class,
                "parent_base_id": r.parent_base_id,
                "parent_base_label": onto.terms[r.parent_base_id].name if r.parent_base_id in onto.terms else "",
                "message": "mapped term is not a descendant of the parent class's CL term",
            })
    return issues


# --------------------------------------------------------------------------- outputs


def _write_tsv(path: Path, header: list[str], rows: list[list]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def write_sssom(path: Path, results: list[MappingResult], onto: Ontology, *, set_id: str = "") -> Path:
    prefixes = sorted({r.subject_id.split(":", 1)[0] for r in results if ":" in r.subject_id})
    digest = hashlib.sha256("\n".join(r.subject_id for r in results).encode()).hexdigest()[:12]
    header = [
        "#curie_map:",
        "#  CL: http://purl.obolibrary.org/obo/CL_",
        "#  skos: http://www.w3.org/2004/02/skos/core#",
        "#  semapv: https://w3id.org/semapv/vocab/",
        "#  sssom: https://w3id.org/sssom/",
    ] + [f"#  {p}: https://w3id.org/clawbio/local/{p}/" for p in prefixes] + [
        f"#mapping_set_id: {set_id or 'https://w3id.org/clawbio/celltype-ontology-mapper/' + digest}",
        "#license: https://creativecommons.org/licenses/by/4.0/",
        "#object_source: http://purl.obolibrary.org/obo/cl/cl-basic.obo",
        f"#object_source_version: {onto.version}",
        f"#mapping_tool: {SKILL_NAME}",
        f"#mapping_date: {date.today().isoformat()}",
    ]
    cols = ["subject_id", "subject_label", "predicate_id", "object_id", "object_label",
            "mapping_justification", "confidence", "comment"]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        fh.write("\n".join(header) + "\n")
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in results:
            w.writerow([r.subject_id, r.subject_label, r.predicate_id, r.object_id, r.object_label,
                        r.mapping_justification, f"{r.confidence:.2f}", r.comment])
    return path


def _md(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def build_report(results, issues, errors, onto, input_path, curations_path) -> str:
    from collections import Counter
    status = Counter(r.status for r in results)
    preds = Counter(r.predicate_id for r in results if r.object_id != NO_TERM)
    lines = [generate_report_header(
        "Cell Ontology Mapping Report", SKILL_NAME, skill_version(__file__),
        input_files=[p for p in (input_path, curations_path) if p],
        extra_metadata={"Ontology": f"Cell Ontology {onto.version}", "Labels": str(len(results))})]
    lines += ["## Summary", "", "| Status | Labels |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(status.items())]
    lines += ["", "| Predicate | Labels |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in sorted(preds.items())]
    lines += ["", f"Curation errors: **{len(errors)}** · Hierarchy issues: **{len(issues)}**", ""]
    if errors:
        lines += ["## Curation errors (nothing applied for these rows)", ""] + [f"- {e}" for e in errors] + [""]
    if issues:
        lines += ["## Hierarchy issues", "", "| Subject | Mapped to | Parent class term |", "|---|---|---|"]
        lines += [f"| {_md(i['subject_label'])} | {i['object_id']} {_md(i['object_label'])} | "
                  f"{i['parent_base_id']} {_md(i['parent_base_label'])} |" for i in issues] + [""]
    lines += ["## Mappings", "", "| Label | CL term | Predicate | Status | Notes |", "|---|---|---|---|---|"]
    for r in results:
        term = f"{r.object_id} {_md(r.object_label)}".strip()
        lines.append(f"| {_md(r.subject_label)} | {term} | `{r.predicate_id}` | {r.status} | {_md(r.comment)} |")
    review = [r for r in results if r.status == "needs-review"]
    if review:
        lines += ["", "## Review queue", "",
                  "Compare each label with the CL **definition**, not just the name. Record decisions in a "
                  "curations TSV and re-run with `--curations`.", ""]
        for r in review:
            lines.append(f"### {r.subject_label} (`{r.subject_id}`)")
            lines.append(f"Proposed: {r.object_id} {r.object_label} · `{r.predicate_id}` · {r.comment or '—'}")
            for c in r.candidates[:3]:
                lines.append(f"- {c.object_id} **{c.object_label}** ({c.score}, {c.match_type}): "
                             f"{_md(c.definition[:220])}")
            lines.append("")
    lines.append(generate_report_footer())
    return "\n".join(lines)


def run(input_path: Path, output_dir: Path, ontology_path: Path, curations_path: Path | None,
        tissue: str, species: str, top_k: int, command: str) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    onto = load_ontology(ontology_path)
    rows = read_tsv(input_path)
    results = map_rows(rows, onto, default_tissue=tissue, default_species=species, top_k=top_k)
    errors: list[str] = []
    if curations_path:
        results, errors = apply_curations(results, read_tsv(curations_path), onto)
    issues = check_consistency(results, onto)

    tables = output_dir / "tables"
    written = [write_sssom(tables / "mapping.sssom.tsv", results, onto)]
    written.append(_write_tsv(
        tables / "mappings.tsv",
        ["subject_id", "subject_label", "parent_class", "object_id", "object_label", "predicate_id",
         "confidence", "status", "match_type", "matched_text", "base_id", "parent_base_id", "comment",
         "definition"],
        [[r.subject_id, r.subject_label, r.parent_class, r.object_id, r.object_label, r.predicate_id,
          f"{r.confidence:.2f}", r.status, r.match_type, r.matched_text, r.base_id, r.parent_base_id,
          r.comment, r.definition] for r in results]))
    written.append(_write_tsv(
        tables / "candidates.tsv",
        ["subject_id", "subject_label", "rank", "object_id", "object_label", "score", "match_type",
         "matched_text", "definition"],
        [[r.subject_id, r.subject_label, i, c.object_id, c.object_label, c.score, c.match_type,
          c.matched_text, c.definition] for r in results for i, c in enumerate(r.candidates, 1)]))
    issue_cols = ["subject_id", "subject_label", "object_id", "object_label", "parent_class",
                  "parent_base_id", "parent_base_label", "message"]
    written.append(_write_tsv(tables / "consistency_issues.tsv", issue_cols,
                              [[i[c] for c in issue_cols] for i in issues]))
    report = output_dir / "report.md"
    report.write_text(build_report(results, issues, errors, onto, input_path, curations_path), encoding="utf-8")
    written.append(report)

    from collections import Counter
    status = Counter(r.status for r in results)
    summary = {
        "rows": len(results), "ontology_version": onto.version,
        "mapped": sum(r.object_id != NO_TERM for r in results),
        "unmapped": sum(r.object_id == NO_TERM and r.status != "not-a-cell-type" for r in results),
        "not_a_cell_type": status.get("not-a-cell-type", 0), "auto": status.get("auto", 0),
        "needs_review": status.get("needs-review", 0), "curated": status.get("curated", 0),
        "curation_errors": len(errors), "consistency_issues": len(issues),
    }
    data = {"mappings": [{k: v for k, v in vars(r).items() if k != "candidates"} for r in results],
            "curation_errors": errors, "consistency_issues": issues}
    checksum = hashlib.sha256(Path(input_path).read_bytes()).hexdigest()
    written.append(write_result_json(output_dir, SKILL_NAME, skill_version(__file__), summary, data,
                                     input_checksum=checksum, status="error" if errors else "ok",
                                     ok=not errors))
    write_commands_sh(output_dir, command)
    write_environment_yml(output_dir, env_name="clawbio-celltype-ontology-mapper", pip_deps=[])
    write_checksums(written, output_dir, anchor=output_dir)
    print(f"{len(results)} labels mapped against {onto.version}: {summary}")
    for e in errors:
        print(f"CURATION ERROR: {e}", file=sys.stderr)
    return 1 if errors else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Map cell-type labels to the Cell Ontology (CL) as SSSOM.")
    p.add_argument("--input", type=Path, help="TSV of labels (label, parent_class, markers, tissue, species...)")
    p.add_argument("--output", type=Path, required=True, help="Output directory")
    p.add_argument("--demo", action="store_true", help="Run on synthetic labels and the bundled CL subset")
    p.add_argument("--ontology", type=Path, help="Path to cl-basic.obo (default: cached copy)")
    p.add_argument("--fetch-ontology", action="store_true", help="Download cl-basic.obo into the cache if missing")
    p.add_argument("--curations", type=Path, help="TSV of adjudicated mappings to apply")
    p.add_argument("--tissue", default="", help="Tissue for rows without one (e.g. 'cerebral cortex')")
    p.add_argument("--species", default="", help="Species for rows without one (e.g. 'human')")
    p.add_argument("--top-k", type=int, default=5, help="Candidates kept per label")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.demo:
        prov = (EXAMPLES / "cl_subset.provenance.json").read_text(encoding="utf-8")
        subset = EXAMPLES / re.search(r'"subset_file":\s*"([^"]+)"', prov).group(1)
        args.input = EXAMPLES / "synthetic_celltype_labels.tsv"
        args.ontology = subset
        args.curations = EXAMPLES / "synthetic_curations.tsv"
    if not args.input:
        print("ERROR: --input is required unless --demo is given", file=sys.stderr)
        return 2
    ontology = args.ontology
    if ontology is None:
        cached = CACHE_DIR / "cl-basic.obo"
        if not cached.exists():
            if not args.fetch_ontology:
                print(f"ERROR: no ontology. Pass --ontology PATH or --fetch-ontology (downloads {CL_URL}).",
                      file=sys.stderr)
                return 2
            cached = fetch_ontology()
        ontology = cached
    script = "python skills/celltype-ontology-mapper/celltype_ontology_mapper.py"
    parts = ["--demo"] if args.demo else ["--input", str(args.input), "--ontology", str(ontology)]
    if args.curations and not args.demo:
        parts += ["--curations", str(args.curations)]
    for flag, val in (("--tissue", args.tissue), ("--species", args.species)):
        if val:
            parts += [flag, val]
    parts += ["--top-k", str(args.top_k), "--output", str(args.output)]
    command = script + " " + " ".join(shlex.quote(p) for p in parts)
    return run(args.input, args.output, ontology, args.curations, args.tissue, args.species, args.top_k, command)


if __name__ == "__main__":
    sys.exit(main())
