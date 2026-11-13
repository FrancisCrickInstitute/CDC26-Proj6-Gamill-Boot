"""Shared paths, registries and writers for the Track B report scripts.

Every number in the report is produced here or in a section script from a table, and reaches report.md only
through a placeholder that assemble.py fills:

    {{v:<section>.<name>}}      a value written by a section script (build/values/<section>.json)
    {{fig:<id>}} / {{tab:<id>}} the number of a figure or table ("Figure 5.1"), from NUMBERING below
    {{insert:fig:<id>}}         the figure block (image and caption) written by a section script
    {{insert:tab:<id>}}         the table block (caption, table, notes) written by a section script
    {{insert:frag:<name>}}      any other generated markdown (build/fragments/frag__<name>.md)

Test mode (environment REPORT_TEST_MODE=1) reads the synthetic tables under scripts/test_data/ and writes only
under build/test_out/. Nothing produced in test mode can reach figures/, tables/ or report.md.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

SCRIPTS = Path(__file__).resolve().parent
REPORT = SCRIPTS.parent
ANALYSES = REPORT.parent
PKG = ANALYSES.parent
TEST_DATA = SCRIPTS / "test_data"

NEMO_ROOT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
NEMO_ANALYSES = f"{NEMO_ROOT}/results/sort_audit/analyses"
GITHUB_REPO = "FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot"
GITHUB_BRANCH = "metadata-sensitivity"
GITHUB_ANALYSES = "analysis/metadata_sensitivity/analyses"

MIN_DONORS = 3  # the shared definition: fewer than 3 donors of a condition in a half cannot test the contrast


def test_mode() -> bool:
    return os.environ.get("REPORT_TEST_MODE", "") == "1"


def test_section() -> str:
    """In test mode each section script writes under build/test_out/<script name>/, so that test runs of
    different sections (by different agents) never delete or overwrite each other's outputs."""
    import sys
    return os.environ.get("REPORT_TEST_SECTION") or Path(sys.argv[0]).stem or "interactive"


def out_root() -> Path:
    return REPORT / "build" / "test_out" / test_section() if test_mode() else REPORT


def build_root() -> Path:
    return REPORT / "build" / "test_out" / test_section() / "build" if test_mode() else REPORT / "build"


def figures_dir() -> Path:
    d = out_root() / "figures"
    d.mkdir(parents=True, exist_ok=True)
    return d


def tables_dir() -> Path:
    d = out_root() / "tables"
    d.mkdir(parents=True, exist_ok=True)
    return d


def analysis_dir(folder: str) -> Path:
    """Where an analysis's outputs are read from: the real folder, or its synthetic stand-in in test mode."""
    return (TEST_DATA / folder) if test_mode() else (ANALYSES / folder)


# ------------------------------------------------------------------ the five analyses
ANALYSES_META = json.loads((SCRIPTS / "analyses.json").read_text())


def tables_of(key: str) -> Path:
    """The tables folder of an analysis, at the version this report reads (analyses.json, key 'tables')."""
    m = ANALYSES_META[key]
    return analysis_dir(m["folder"]) / (m.get("tables") or "tables") if not test_mode() else \
        analysis_dir(m["folder"]) / "tables"


def interim(key: str) -> bool:
    """Whether an included analysis is in on interim results (analyses.json, key 'interim')."""
    return bool(ANALYSES_META.get(key, {}).get("interim", False)) and not test_mode()


def included(key: str) -> bool:
    """Whether an analysis has been brought into the report (set by hand in analyses.json when it finishes)."""
    if test_mode():
        return True
    return bool(ANALYSES_META[key]["included"])


# ------------------------------------------------------------------ figure and table numbering
# Numbers are by section ("Figure 5.2"), so that a figure added to one section never renumbers another.
# Section 0 is the summary; "A" is the appendix. Items of analyses not yet in are listed too, so that their
# numbers are reserved and the skeleton shows what will come.
NUMBERING: list[tuple[str, str, str, str]] = [
    # kind, id, section, short description (used for the planned-figure lists of pending sections)
    ("fig", "summary-matrix", "0", "Flag by finding type: which metadata matters for which finding"),
    ("tab", "summary-matrix", "0", "Flag by finding type, with the counts behind each cell"),
    ("tab", "objects", "1", "The pooled objects: team, pool, nuclei, donors, date"),
    ("fig", "cohort", "1", "Donors per study and condition; nuclei per study in each pooled object"),
    ("tab", "studies", "1", "The seven studies: region, chemistry, sort, donors by condition, nuclei per object"),
    ("tab", "flags", "1", "The eight flags: definition, unit, coverage"),
    ("fig", "assessability", "1", "Donors of each condition in each half of each flag"),
    ("tab", "assessability", "1", "Assessability: donors of each condition in each half, per pool"),
    ("fig", "flag-study", "1", "Flags by study: which flags split along study lines"),
    ("tab", "separability", "1", "Separability of each flag from study"),
    ("tab", "analyses", "2", "The five analyses: unit, model, test of a flag, calibration, verdicts, status"),
    ("fig", "structure-ranking", "3", "Covariates ranked by how strongly they structure each team's embedding, "
                                      "against a permutation null"),
    ("tab", "structure-ranking", "3", "Covariate ranking per team, with the null and the level of variation"),
    ("fig", "structure-mixing", "3", "Neighbourhood mixing per covariate and team"),
    ("fig", "structure-dominance", "3", "Cluster-by-covariate composition, clusters one value defines marked"),
    ("tab", "structure-defined", "3", "Clusters defined by one metadata value, with donors and studies behind them"),
    ("tab", "structure-teams", "3", "Agreement between the teams' clusterings and broad classes"),
    ("fig", "structure-umap", "3", "UMAPs of the three teams coloured by the leading covariates (display only)"),
    ("tab", "clustering-headline", "4", "Flag by half: each stability measure, its percentile among matched "
                                        "random subsets, verdict"),
    ("fig", "clustering-calibration", "4", "Each stability measure per flag half against matched random subsets "
                                           "and the seed-to-seed ceiling"),
    ("fig", "clustering-recovery", "4", "Recovery of each full-data cluster in each half"),
    ("tab", "clustering-ceiling", "4", "Seed-to-seed variation of the full-data clustering"),
    ("fig", "clustering-umap", "4", "Full-data and half UMAPs coloured by the full-data clusters (display only)"),
    ("fig", "comp-full", "5", "Composition: the full-data AD-against-control effects, study fixed and random"),
    ("fig", "comp-verdicts", "5", "Composition: verdict for each flag and core class, both pools"),
    ("tab", "comp-headline", "5", "Composition: flag by pool summary"),
    ("tab", "comp-robust", "5", "Composition: the q < 0.05 results, leaving out one donor at a time"),
    ("fig", "comp-int-exc", "5", "Composition: every within-study interaction, excGSE263468"),
    ("fig", "comp-int-all", "5", "Composition: every within-study interaction, ALL"),
    ("fig", "comp-sort", "5", "Composition: sorted material, corrected"),
    ("tab", "comp-labelling", "5", "Composition: agreement between the three teams' labels"),
    ("tab", "comp-units", "5", "Composition: AD and control units per study in the analysis"),
    ("tab", "comp-astro", "5", "Composition addendum: the GFAP-high astrocyte share"),
    ("tab", "comp-lamp5", "5", "Composition addendum: Lamp5 interneurons, within GABAergic neurons and against "
                              "references outside them"),
    ("fig", "de-full", "6", "Differential expression: the full-data AD-against-control genes per cell type, both pools"),
    ("fig", "de-verdicts", "6", "Differential expression: verdict for each flag and cell type"),
    ("tab", "de-headline", "6", "Differential expression: flag by cell type, replication against matched random "
                                "subsets, interaction, verdict"),
    ("fig", "de-replication", "6", "Differential expression: agreement of each half with the full data against "
                                   "matched random subsets"),
    ("fig", "de-interaction", "6", "Differential expression: genes with a flag-by-condition interaction against "
                                   "the permutation null"),
    ("fig", "claims-grid", "7", "Claims: verdict of each claim in each flag half, with the share of matched "
                                "random subsets that reproduce it"),
    ("tab", "claims-summary", "7", "Claims: summary per study and per flag"),
    ("tab", "claims-scenarios", "7", "Claims: reproduced counts under the registry rule and the claim-level rule, "
                                     "primary and sensitivity analyses"),
    ("fig", "claims-summary", "7", "Claims: per study and flag, how many claims hold in every half"),
    ("tab", "claims-s6", "7", "Claims: the Chia DLB/PDD claims with the striatal tissue taken into account (S6)"),
    ("tab", "claims-untestable", "7", "Claims: the untestable claims and why"),
    ("tab", "claims-headline", "7", "Claims: claim by flag half, verdict, random-subset share, interaction"),
    ("fig", "synthesis-matrix", "8", "Flag by finding, both pools, every analysis"),
    ("tab", "synthesis-robust", "8", "Findings robust to every flag tested"),
    ("tab", "software", "A", "Software versions"),
    ("tab", "sources", "A", "Every table behind every figure and table, with its paths and checksum"),
    ("tab", "comp-full-table", "A", "Composition: every flag and class, effects, calibration, interaction, verdict"),
    ("tab", "de-full-table", "A", "Differential expression: every flag, cell type and pool"),
]


def _numbers() -> dict[tuple[str, str], str]:
    counters: dict[tuple[str, str], int] = {}
    out = {}
    for kind, ident, sec, _ in NUMBERING:
        counters[(kind, sec)] = counters.get((kind, sec), 0) + 1
        out[(kind, ident)] = f"{sec}.{counters[(kind, sec)]}"
    return out


NUMBERS = _numbers()


def num(kind: str, ident: str) -> str:
    word = {"fig": "Figure", "tab": "Table"}[kind]
    return f"{word} {NUMBERS[(kind, ident)]}"


def planned(section: str) -> list[tuple[str, str, str]]:
    return [(num(k, i), i, d) for k, i, s, d in NUMBERING if s == section]


def file_stem(kind: str, ident: str) -> str:
    n = NUMBERS[(kind, ident)].replace(".", "-")
    return f"{kind}{n}_{ident}"


# ------------------------------------------------------------------ generated fragments and values
def _write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def frag(name: str, markdown: str):
    _write(build_root() / "fragments" / f"frag__{name}.md", markdown.rstrip() + "\n")


class Values:
    """Named values for one section, written to build/values/<section>.json and placed by assemble.py."""

    def __init__(self, section: str):
        self.section = section
        self.d: dict[str, str] = {}

    def __setitem__(self, key, value):
        self.d[key] = str(value)

    def __getitem__(self, key):
        return self.d[key]

    def write(self):
        _write(build_root() / "values" / f"{self.section}.json", json.dumps(self.d, indent=1, ensure_ascii=False))


# ------------------------------------------------------------------ provenance of input tables
def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def source_record(path: Path) -> dict:
    """Paths of one input table: local (package-relative), GitHub and NEMO, with its checksum and time."""
    path = Path(path).resolve()
    try:
        rel = path.relative_to(PKG)
    except ValueError:
        rel = path
    rec = {"local": str(rel), "sha256": sha256(path)[:12] if path.exists() else "missing",
           "modified_utc": datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).strftime("%Y-%m-%d %H:%M")
           if path.exists() else ""}
    parts = rel.parts
    if len(parts) >= 2 and parts[0] == "analyses":
        sub = Path(*parts[1:])
        rec["github"] = f"{GITHUB_BRANCH}:{GITHUB_ANALYSES}/{sub}"
        if parts[1] != "report" and len(parts) >= 3:
            rec["nemo"] = f"{NEMO_ANALYSES}/{sub}"
        else:
            rec["nemo"] = ""
    else:
        rec["github"] = ""
        rec["nemo"] = ""
    return rec


def register_sources(kind: str, ident: str, paths: list[Path]):
    recs = [source_record(p) for p in paths]
    _write(build_root() / "sources" / f"{kind}__{ident}.json", json.dumps(recs, indent=1))


# ------------------------------------------------------------------ markdown writers
def md_escape(x) -> str:
    s = "" if x is None or (isinstance(x, float) and math.isnan(x)) else str(x)
    return s.replace("|", "\\|").replace("\n", " ")


def md_table(df: pd.DataFrame, align: list[str] | None = None, widths: list[int] | None = None) -> str:
    """A pipe table. The dashes of the separator line set the relative column widths in the PDF."""
    cols = list(df.columns)
    body = [[md_escape(v) for v in row] for row in df.itertuples(index=False)]
    if widths is None:
        widths = []
        for i, c in enumerate(cols):
            longest = max([len(str(c))] + [len(r[i]) for r in body]) if body else len(str(c))
            widths.append(max(3, min(40, longest)))
    align = align or ["l"] * len(cols)
    seps = []
    for w, a in zip(widths, align):
        dash = "-" * max(3, w)
        seps.append({"l": dash, "r": dash[:-1] + ":", "c": ":" + dash[:-2] + ":"}[a])
    lines = ["| " + " | ".join(md_escape(c) for c in cols) + " |", "|" + "|".join(seps) + "|"]
    for r in body:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def fig_block(ident: str, stem: dict, caption: str, sources: list[Path], landscape: bool = False):
    """Write the markdown block of one figure. The caption must state donors, interval and source objects."""
    rel = Path(stem["png"]).relative_to(out_root())
    number = num("fig", ident)
    md = f"![**{number}.** {caption.strip()}]({rel}){{#fig-{ident} width=100%}}\n"
    if landscape:
        md = f"::: {{.landscape}}\n{md}:::\n"
    _write(build_root() / "fragments" / f"fig__{ident}.md", md)
    register_sources("fig", ident, sources)


def table_block(ident: str, df: pd.DataFrame, caption: str, sources: list[Path], notes: str = "",
                align: list[str] | None = None, widths: list[int] | None = None, landscape: bool = False,
                tsv: pd.DataFrame | None = None, small: bool = False):
    """Write one table: its TSV under tables/ (the full version if given) and its markdown block."""
    number = num("tab", ident)
    stem = file_stem("tab", ident)
    path = tables_dir() / f"{stem}.tsv"
    (tsv if tsv is not None else df).to_csv(path, sep="\t", index=False)
    rel = path.relative_to(out_root())
    md = [f"[]{{#tbl-{ident}}}", "", md_table(df, align, widths), "",
          f": **{number}.** {caption.strip()}", ""]
    tail = f"Table file: `analyses/report/{rel}`."
    md.append(f"::: {{.tablenote}}\n{(notes.strip() + ' ') if notes else ''}{tail}\n:::\n")
    text = "\n".join(md)
    classes = []
    if landscape:
        classes.append(".landscape")
    if small:
        classes.append(".smalltable")
    if classes:
        text = f"::: {{{' '.join(classes)}}}\n{text}:::\n"
    _write(build_root() / "fragments" / f"tab__{ident}.md", text)
    register_sources("tab", ident, sources + [path])


def pending_block(key: str) -> str:
    """Placeholder for a section whose analysis has not finished: who fills it, and the reserved numbers."""
    m = ANALYSES_META[key]
    lines = [f"::: {{.pending}}",
             f"**Running: {key}** (`analyses/{m['folder']}/`). {m['question']} "
             f"This section is filled when {key} hands back its report, methods and tables; nothing from its "
             f"partial outputs is used here.",
             "", "Planned figures and tables (numbers reserved):", ""]
    for number, _, desc in planned(m["section"]):
        lines.append(f"- {number}: {desc}.")
    lines.append(":::")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ number formatting
def f_int(x) -> str:
    return f"{int(x):,}"


def f_num(x, d=2, signed=False) -> str:
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return "NA"
    s = f"{x:+.{d}f}" if signed else f"{x:.{d}f}"
    return s.replace("-", "−")


def f_ci(est, lo, hi, d=2) -> str:
    return f"{f_num(est, d, True)} [{f_num(lo, d, True)}, {f_num(hi, d, True)}]"


def f_p(p) -> str:
    if p is None or (isinstance(p, float) and not np.isfinite(p)):
        return "NA"
    if p < 0.001:
        return "< 0.001"
    if p < 0.1:
        return f"{p:.3f}"
    return f"{p:.2f}"


def f_range(values, d=2, signed=False) -> str:
    v = [x for x in values if x is not None and np.isfinite(x)]
    lo, hi = min(v), max(v)
    if f_num(lo, d, signed) == f_num(hi, d, signed):
        return f_num(lo, d, signed)
    return f"{f_num(lo, d, signed)} to {f_num(hi, d, signed)}"


def words_list(items: list[str]) -> str:
    items = list(items)
    if not items:
        return "none"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


NUMBER_WORDS = {0: "no", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
                9: "nine", 10: "ten"}


def read_tsv(path: Path, **kw) -> pd.DataFrame:
    return pd.read_csv(path, sep="\t", keep_default_na=False, na_values=["", "NA", "nan", "NaN"], **kw)


def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
