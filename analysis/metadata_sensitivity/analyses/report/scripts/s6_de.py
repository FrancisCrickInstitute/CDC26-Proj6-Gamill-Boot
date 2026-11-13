"""Section 6, differential expression (B2): does each cell type's AD-against-control differential expression hold
in each half of each flag?

Reads B2's tables (analyses/metadata_sensitivity_de/tables/, or the folder analyses.json names), written by B2's
scripts/05_summarise.py (--set primary) from the summary tables of scripts/04_de_sensitivity.R and the pseudo-study
null of scripts/06_study_null.R, one set per pool (exc, all):
  verdicts_<pool>.tsv      one row per class and flag (or class and study left out): donors per half, r of each half
                           with the full data against the null criterion (a) uses, the interaction and its null
                           (study rows: the pseudo-study null, int_null), paired_donors (ALL's library flags),
                           criteria (a) and (b), verdict
  full_de_<pool>.tsv       the full-data fit per class
  interactions_<pool>.tsv  the flag-by-condition interaction per class and flag (estimable, method, permutation
                           quantiles)
  crosstabs_<pool>.tsv     units per class, flag, study, condition and level
  subsets_<pool>.tsv       (listed as a source)
  verdicts_<pool>_unrestricted.tsv, batch_restriction_effect.tsv: what restricting GSE327289 to one batch changed
  README.md                B2's own state of each pool's tables (final, partial with the classes still pending)
and B2's report.md, for two things its tables do not hold: the genes it names for a 'matters' study row, and the
interim count of a class still running. Both are quoted as B2's, and drop out when the tables carry them.
The verdicts are recomputed here from B2's numbers with B2's rule (methods.md section 6) and any disagreement is
reported, not overridden. Classes B2 marks pending are shown as awaiting result.
Writes table 6.1, figures 6.1-6.5, table A.x (de-full-table), values s6.*, the section body (frag s6_body),
build/plotdata/s6.tsv and build/verdicts/B2.tsv for the summary. Until B2 is included (analyses.json) the body is
the pending block. Test mode reads the synthetic tables of scripts/test_data/s6/ (see make_test_tables.py there).
"""
from __future__ import annotations

import re
import sys
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import rstyle as S
from rcommon import (ANALYSES, ANALYSES_META, MIN_DONORS, NUMBER_WORDS, NUMBERS, TEST_DATA, Values, analysis_dir,
                     build_root, f_int, f_num, f_p, f_range, fig_block, figures_dir, file_stem, frag, included, interim,
                     pending_block, read_tsv, table_block, tables_of, test_mode, words_list)

KEY = "B2"
FOLDER = "metadata_sensitivity_de"
D = (TEST_DATA / "s6") if test_mode() else analysis_dir(FOLDER)
# the verdict-table columns this script reads (B2's 05_summarise.py, interim version of 14:45 UTC)
READS = {"r_A", "null_med_A", "null_q05_A", "p_A", "int_nsig", "int_perm_q95", "int_p_nsig", "crit_a", "crit_b",
         "verdict", "contrast"}


def _readable(tdir):
    f = tdir / "verdicts_exc.tsv"
    if not f.exists():
        return False
    with open(f) as fh:
        return READS <= set(fh.readline().rstrip("\n").split("\t"))


def choose_tables():
    """B2's tables to read: the folder analyses.json pins; else tables/, if its format is one this script reads;
    else (B2 rewriting tables/ in a new format) the newest frozen version under superseded/, said in the text."""
    if test_mode():
        return D / "tables", ""
    pinned = ANALYSES_META[KEY].get("tables") or "tables"
    t = tables_of(KEY)
    if pinned != "tables" or _readable(t):
        return t, ""
    frozen = sorted((D / "superseded").glob("*/tables"), key=lambda p: p.stat().st_mtime, reverse=True)
    for f in frozen:
        if _readable(f):
            print(f"s6_de.py: WARNING B2's tables/ are in a format this script does not read yet; reading the frozen "
                  f"version {f.relative_to(D)}", file=sys.stderr)
            return f, str(f.parent.relative_to(D))
    return t, ""


T, FROZEN = choose_tables()
REPORT_MD = T.parent / "report.md" if (T.parent / "report.md").exists() else D / "report.md"
README = T / "README.md"
BATCH = T / "batch_restriction_effect.tsv"
REVIEW = (TEST_DATA / "s6" / "review" / "B2_de_review.md") if test_mode() else ANALYSES / "review" / "B2_de_review.md"
REVIEW_CHECKS = REVIEW.parent / "B2_checks"
REVIEW_REL = "analyses/review/B2_de_review.md"
# The review's reclassifications, applied only while B2's table still gives the verdict the review addressed
# ('from'): once B2's corrected tables change that verdict themselves, the rule no longer fires.
REVIEW_RULES = [
    {"mark": "†", "pools": ["exc", "all"], "fid": "study:GSE327289", "classes": ["microglial cell"],
     "from": {"matters"}, "to": "not assessable", "short": "cell-type mismatch, not a flag effect", "finding": 1},
    {"mark": "‡", "pools": ["all"], "fid": "chemistry", "classes": None, "from": {"matters", "no detectable effect"},
     "to": "not assessable", "short": "technology (Drop-seq against 10x v2), not AD biology", "finding": 2},
    {"mark": "§", "pools": ["all"], "fid": "study:GSE263468", "classes": ["GABAergic interneuron"],
     "from": {"matters"}, "to": "not assessable", "short": "no calibrated test", "finding": 3},
]
POOLS = ["exc", "all"]
POOL_LONG = {"exc": "excGSE263468", "all": "ALL"}
KINDS = ["verdicts", "full_de", "subsets", "interactions", "crosstabs"]
P = {(k, p): T / f"{k}_{p}.tsv" for k in KINDS for p in POOLS}
P_UNR = {p: T / f"verdicts_{p}_unrestricted.tsv" for p in POOLS}

ALPHA = 0.05
ALPHA_HALF = 0.025  # criterion (a) for a two-level flag: 0.05 split over the two levels (B2 methods, section 6)
LIB_FLAGS = {"chemistry", "region", "sort"}
DECIDED = ["matters", "no detectable effect"]
CLASS_ORDER = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
               "oligodendrocyte precursor cell", "microglial cell", "endothelial cell", "pericyte", "fibroblast",
               "T cell", "smooth muscle cell", "ependymal cell"]
CLS_SHORT = {"glutamatergic neuron": "Glutamatergic", "GABAergic interneuron": "GABAergic", "astrocyte": "Astrocyte",
             "oligodendrocyte": "Oligodendrocyte", "oligodendrocyte precursor cell": "OPC",
             "microglial cell": "Microglia (+PVM)", "endothelial cell": "Endothelial", "pericyte": "Pericyte",
             "fibroblast": "Fibroblast", "T cell": "T cell (+NK)", "smooth muscle cell": "Smooth muscle",
             "ependymal cell": "Ependymal"}
CLS_ALIAS = {**{c.lower(): c for c in CLASS_ORDER}, **{v.lower(): k for k, v in CLS_SHORT.items()},
             "opc": "oligodendrocyte precursor cell", "opcs": "oligodendrocyte precursor cell",
             "glutamatergic": "glutamatergic neuron", "inhibitory neuron": "GABAergic interneuron",
             "microglial": "microglial cell", "microglia": "microglial cell"}
POOL_MARKER = {"exc": "o", "all": "s"}
POOL_OFFSET = {"exc": -0.18, "all": 0.18}
VCOLS = (["pool", "class", "flag", "contrast", "AD_A", "C_A", "AD_B", "C_B", "repeated_donors", "null_used"]
         + [f"{m}_{s}" for s in "AB" for m in ["r", "null_med", "null_q05", "p", "J_lo", "J_hi", "J", "pi1", "sign",
                                                "p_study", "p_size"]]
         + ["int_nsig", "int_perm_q95", "int_p_nsig", "int_pi1_ref", "int_p_pi1", "r_AB", "r_AB_perm_q05", "p_r_AB",
            "crit_a", "crit_b", "verdict", "note", "int_null", "paired_donors"])

PLOT: list[dict] = []
WARN: list[str] = []
STATES_CACHE: dict = {}  # B2's pool states, for the review box


def warn(msg):
    WARN.append(msg)
    print(f"s6_de.py: WARNING {msg}", file=sys.stderr)


# ------------------------------------------------------------------------------------------------ helpers
def short(cl):
    return CLS_SHORT.get(cl, str(cl)[:1].upper() + str(cl)[1:])


def cls_key(cl):
    return CLASS_ORDER.index(cl) if cl in CLASS_ORDER else len(CLASS_ORDER)


def flag_base(fid):
    return "study" if str(fid).startswith("study") else fid


def flag_label(fid):
    return f"Study left out: {fid.split(':', 1)[1]}" if fid.startswith("study:") else S.FLAG_LABELS.get(fid, fid)


def flag_key(fid):
    b = flag_base(fid)
    st = fid.split(":", 1)[1] if fid.startswith("study:") else ""
    return (S.FLAG_ORDER.index(b) if b in S.FLAG_ORDER else 99,
            S.STUDY_ORDER.index(st) if st in S.STUDY_ORDER else 0, fid)


def half_label(level):
    return S.HALF_LABELS.get(level, str(level).replace("_", " "))


def levels_of(contrast):
    """'female vs male' (or '... x AD') -> ('female', 'male')."""
    parts = re.sub(r"\s*x AD$", "", str(contrast)).split(" vs ")
    return (parts[0].strip(), parts[1].strip()) if len(parts) == 2 else (str(contrast), "")


def fin(x) -> bool:
    try:
        return x is not None and np.isfinite(float(x))
    except (TypeError, ValueError):
        return False


def as_bool(x) -> bool:
    return str(x).strip().lower() in ("true", "1", "1.0", "yes")


def as_int(x):
    return int(round(float(x))) if fin(x) else None


def qfmt(x) -> str:
    """A null quantile: whole numbers as such, interpolated ones with two decimals."""
    if not fin(x):
        return "NA"
    return f_num(x, 0) if abs(x - round(x)) < 1e-9 else f_num(x, 2)


def genes(n) -> str:
    k = as_int(n)
    return "NA genes" if k is None else f"{f_int(k)} gene{'' if k == 1 else 's'}"


def count_words(n: int, noun: str, plural: str | None = None) -> str:
    """'no cases', 'one case', '12 cases' (number words up to ten, as the report's prose)."""
    w = NUMBER_WORDS.get(n, f_int(n))
    return f"{w} {noun if n == 1 else (plural or noun + 's')}"


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]


def rng_int(values) -> str:
    v = [int(round(float(x))) for x in values if fin(x)]
    if not v:
        return "–"
    lo, hi = min(v), max(v)
    return str(lo) if lo == hi else f"{lo}–{hi}"


def paired(x):
    """'5/3' -> (5, 3), else None."""
    m = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x)) if isinstance(x, str) else None
    return (int(m.group(1)), int(m.group(2))) if m else None


def tables_present(pool) -> bool:
    return all(P[(k, pool)].exists() for k in ["verdicts", "full_de", "interactions"])


def pools_present():
    return [p for p in POOLS if tables_present(p)]


def sources(pools, kinds, extra=()):
    out = [P[(k, p)] for p in pools for k in kinds if P[(k, p)].exists()]
    return out + [x for x in extra if x.exists()]


# ------------------------------------------------------------------------------------------------ B2's own states
def parse_classes(text):
    out = []
    for item in re.split(r",\s*|\s+and\s+", text.strip()):
        s = item.strip().strip("*").strip().lower()
        if not s:
            continue
        c = CLS_ALIAS.get(s) or CLS_ALIAS.get(s.rstrip("s"))
        if c is None:
            warn(f"B2's README names a pending class s6_de.py does not know: '{item}'")
            c = item.strip()
        out.append(c)
    return out


def b2_states():
    """B2's state of each pool's tables, from its tables/README.md: state (final, partial), the classes it lists as
    pending, and the running job. Without a README, a pool with tables counts as final."""
    st = {p: {"state": "final" if tables_present(p) else "pending", "pending": [], "job": "", "eta": "",
              "readme": False} for p in POOLS}
    if not README.exists():
        return st
    for line in README.read_text().splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        for p in POOLS:
            if f"`verdicts_{p}.tsv`" not in cells[0]:
                continue
            m = re.search(r"\*\*(final|partial|pending|interim)\*\*", cells[2], flags=re.I)
            st[p]["state"] = m.group(1).lower() if m else "unknown"
            st[p]["readme"] = True
            pend = re.search(r"\*\*([^*]+?)\s+pending\*\*", cells[2])
            if pend:
                st[p]["pending"] = parse_classes(pend.group(1))
            if len(cells) > 3:
                j = re.search(r"\((\d{6,}),\s*running;\s*expected about ([0-9:]+ ?UTC)\)", cells[3])
                if j:
                    st[p]["job"], st[p]["eta"] = j.group(1), j.group(2)
    return st


def b2_report_items():
    """What B2's report.md says that its tables do not hold: its interim status, the genes it names for a study row,
    and counts from a class still running."""
    out = {"interim": False, "written": "", "genes": [], "pending_counts": []}
    if not REPORT_MD.exists():
        return out
    text = REPORT_MD.read_text()
    first = next((ln for ln in text.splitlines() if ln.startswith("#")), "")
    out["interim"] = "interim" in first.lower()
    m = re.search(r"interim report written\**\s*([0-9:]+ ?UTC)", text)
    out["written"] = m.group(1) if m else ""
    pool = "exc"
    for para in re.split(r"\n\s*\n", text):
        h = re.match(r"#+ .*", para.strip())
        if h:
            pool = "all" if re.search(r"\bALL\b", h.group(0)) else ("exc" if "excGSE263468" in h.group(0) else pool)
        g = re.search(r"\(P = ([0-9.]+)\):\s*([^()]+?)\s*\(all weaker AD effects there\),\s*([^()]+?)\s*\(stronger\)",
                      para)
        if g:
            study = re.search(r"GSE\d+", para)
            cl = next((c for a, c in CLS_ALIAS.items() if re.search(rf"\b{re.escape(a)}\b", para.lower())), None)
            out["genes"].append({"pool": pool, "study": study.group(0) if study else "", "class": cl,
                                 "weaker": [x.strip() for x in g.group(2).split(",") if x.strip()],
                                 "stronger": [x.strip() for x in g.group(3).split(",") if x.strip()]})
        for line in para.splitlines():
            c = re.search(r"In the ([A-Za-z ]+?) (?:neurons|cells), the pending run shows ([\d,]+) interaction genes "
                          r"against a null 95th percentile of ([\d,.]+)", line)
            if c:
                fl = re.match(r"\s*-?\s*\*\*(\w+)", line)
                flag = fl.group(1).lower() if fl and fl.group(1).lower() in S.FLAG_LABELS else ""
                cl = CLS_ALIAS.get(c.group(1).strip().lower()) or CLS_ALIAS.get(c.group(1).strip().lower() + " neuron")
                out["pending_counts"].append({"pool": pool, "class": cl, "flag": flag,
                                              "n": int(c.group(2).replace(",", "")),
                                              "q95": float(c.group(3).replace(",", ""))})
    return out


# ------------------------------------------------------------------------------------------------ the review
def review_items():
    """What the independent review of B2 found, read from its prose and its check outputs (few of its numbers have
    a table behind them). Every item is optional: a pattern that no longer matches drops its sentence, with a
    warning."""
    R = {"present": REVIEW.exists()}
    if not R["present"]:
        return R
    text = REVIEW.read_text()

    def find(key, pat, conv=str, src=None, name=REVIEW.name):
        m = re.search(pat, text if src is None else src)
        if not m:
            warn(f"review item '{key}' not found in {name}; its sentence is left out")
            return
        g = [conv(x.replace(",", "")) if conv is not str else x for x in m.groups()]
        R[key] = g[0] if len(g) == 1 else tuple(g)
    find("verdict", r"\*\*(Sound[^*]+?)\.\*\*")
    find("opp", r"For (\d+) of the (\d+) exc interaction genes, the AD effect in GSE327289 has the opposite sign", int)
    find("near0", r"; (\w+) is near zero there")
    find("keep_exc", r"every one of the (\d+) full-data microglia genes keeps its sign", int)
    find("keep_all", r"In ALL, all (\d+) genes keep their sign", int)
    find("loo_exc", r"Leaving out one GSE327289 donor gives anywhere from (\d+) to (\d+) genes", int)
    find("loo_exc_drop", r"Dropping any one of (\w+) donors")
    find("loo_all", r"The (\d+) genes are stable: (\d+)–(\d+) when one donor is left out", int)
    find("chem_donors", r"\*\*(\d+) AD and (\d+) control\*\*", int)
    find("chem_region", r"In (\d+) of the (\d+) donors the v3 and .other. units come from different regions", int)
    find("chem_depth", r"ranges from ([\d.]+) to ([\d,]+) across the eight donors")
    find("pseudo_any", r"probability (\d+)% to (\d+)% \(median (\d+)%\)", int)
    find("pseudo_gaba", r"For GABAergic interneurons in ALL it is (\d+)–(\d+)%", int)
    find("gaba_share", r"GSE263468 holds (\d+)% of the class's counts", int)
    find("spearman", r"Spearman ([\d.]+) \(exc, \d+ rows\) and ([\d.]+) \(ALL, \d+ rows\)", float)
    find("vasc_share", r"GSE327289 holds (\d+)% of the endothelial counts, (\d+)% of the pericyte counts and (\d+)% "
                       r"of the fibroblast counts, and all of the T cells", int)
    find("relabel_max", r"the maxima reach ([\d,]+) genes")
    chem = REVIEW_CHECKS / "out_r3b_chem_indep.txt"
    if chem.exists():
        rs = [float(x) for x in re.findall(r"FDR<0\.05 genes ([\d.]+)", chem.read_text())]
        if rs:
            R["chem_r"] = (min(rs), max(rs))
    pc = REVIEW_CHECKS / "out_p_checks.txt"
    if pc.exists():
        find("fdr_any", r"sets (\d+) P\(>=1\) median ([\d.]+) share of sets with P\(>=1\) > 0\.05: ([\d.]+)", float,
             pc.read_text(), pc.name)
    return R


def apply_review(v, RV):
    """The review's reclassifications (REVIEW_RULES), then 'one criterion only' on the verdict shown."""
    if RV.get("present"):
        for ru in REVIEW_RULES:
            m = v["pool"].isin(ru["pools"]) & (v["fid"] == ru["fid"]) & v["verdict_r"].isin(ru["from"])
            if ru["classes"]:
                m &= v["class"].isin(ru["classes"])
            v.loc[m, "vrep"] = ru["to"]
            v.loc[m, "mark"] = ru["mark"]
            v.loc[m, "rev_short"] = ru["short"]
    v["one"] = ""
    nde = v["vrep"] == "no detectable effect"
    v.loc[nde & v["crit_a"] & ~v["crit_b"], "one"] = "a"
    v.loc[nde & v["crit_b"] & ~v["crit_a"], "one"] = "b"
    return v


def marks_used(v):
    return [ru for ru in REVIEW_RULES if (v["mark"] == ru["mark"]).any()]


def pct(a, b=None):
    return f"{a}%" if b is None or a == b else f"{a}–{b}%"


# ------------------------------------------------------------------------------------------------ load and check
def read_verdicts(path, pool):
    v = read_tsv(path)
    v["pool"] = pool
    for c in VCOLS:
        if c not in v.columns:
            v[c] = np.nan
    v["note"] = v["note"].fillna("").astype(str)
    v["int_null"] = v["int_null"].astype(object).fillna("").astype(str)
    v["paired_donors"] = v["paired_donors"].map(lambda x: x if isinstance(x, str) else "")
    v["fid"] = [f"study:{str(c).replace('leave out ', '').strip()}" if f == "study" else f
                for f, c in zip(v["flag"], v["contrast"])]
    return v


def load(pools, states):
    vs, its, fulls, xts = [], [], [], []
    for pool in pools:
        v = read_verdicts(P[("verdicts", pool)], pool)
        pend = set(states[pool]["pending"])
        if pend & set(v["class"]):
            warn(f"{POOL_LONG[pool]}: B2 lists {sorted(pend & set(v['class']))} as pending but its verdict table has "
                 f"rows for them; shown as pending, as B2's state says")
            v = v[~v["class"].isin(pend)]
        vs.append(v)
        it = read_tsv(P[("interactions", pool)])
        it["pool"] = pool
        its.append(it[~it["class"].isin(pend)])
        f = read_tsv(P[("full_de", pool)])
        f["pool"] = pool
        fulls.append(f[~f["class"].isin(pend)])
        if P[("crosstabs", pool)].exists():
            x = read_tsv(P[("crosstabs", pool)])
            x["pool"] = pool
            xts.append(x[~x["class"].isin(pend)])
    v = pd.concat(vs, ignore_index=True)
    it = pd.concat(its, ignore_index=True)
    full = pd.concat(fulls, ignore_index=True)
    xt = pd.concat(xts, ignore_index=True) if xts else pd.DataFrame(columns=["pool", "class", "flag", "study",
                                                                             "level"])
    v["verdict_r"] = v["verdict"].map(S.VERDICT_SYNONYMS)
    assert v["verdict_r"].notna().all(), f"unknown verdict words: {set(v.loc[v['verdict_r'].isna(), 'verdict'])}"
    for c in ["crit_a", "crit_b"]:
        v[c] = v[c].map(as_bool)
    v["vrep"] = v["verdict_r"]  # the verdict this report shows: B2's, or the review's reclassification
    v["mark"] = ""
    v["rev_short"] = ""
    v["lev_A"] = [levels_of(c)[0] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    v["lev_B"] = [levels_of(c)[1] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    it_flags = it[it["flag"] != "study"].copy()
    it_flags["estimable_b"] = it_flags["estimable"].map(as_bool)
    keep = ["pool", "class", "flag", "estimable_b"] + [c for c in ["perm_pi1_ref_q95", "int_method", "n_perm"]
                                                        if c in it.columns]
    v = v.merge(it_flags[keep], on=["pool", "class", "flag"], how="left")
    if "int_method" not in v.columns:
        v["int_method"] = ""
    v["int_method"] = v["int_method"].fillna("").astype(str)
    v["study"] = [f.split(":", 1)[1] if f.startswith("study:") else "" for f in v["fid"]]
    v["pseudo"] = (v["flag"] == "study") & (v["int_null"] == "pseudo-study") & v["int_perm_q95"].map(fin)
    v = v.sort_values(["pool", "fid", "class"], key=lambda s: s.map(
        {"pool": lambda x: POOLS.index(x), "fid": flag_key, "class": cls_key}[s.name])).reset_index(drop=True)
    return v, it, full, xt


def rule(r):
    """B2's verdict rule (methods.md section 6), applied to B2's numbers: (verdict, a, b)."""
    if r["flag"] == "study":
        if not fin(r["r_A"]):
            return "not assessable", False, False
        a = fin(r["p_A"]) and r["p_A"] < ALPHA
        b = fin(r["int_nsig"]) and r["int_nsig"] >= 1  # unchanged by the pseudo-study null, reported beside it
    else:
        cnt = [r["AD_A"], r["C_A"], r["AD_B"], r["C_B"]]
        if not all(fin(x) and x >= MIN_DONORS for x in cnt):
            return "not assessable", False, False
        pr = paired(r["paired_donors"])
        if pr is not None and min(pr) < MIN_DONORS:
            return "not assessable", False, False
        est = r.get("estimable_b")
        if est is not None and not (isinstance(est, float) and np.isnan(est)) and not bool(est):
            return "not separable", False, False
        a = any(fin(r[f"p_{s}"]) and r[f"p_{s}"] < ALPHA_HALF for s in "AB")
        b = bool((fin(r["int_p_nsig"]) and r["int_p_nsig"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1)
                 or (fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA))
    return ("matters" if a and b else "no detectable effect"), bool(a), bool(b)


def check(v, V):
    """Recompute each verdict and check the null each row used; report disagreements with B2's table."""
    out = [rule(r) for _, r in v.iterrows()]
    v["verdict_check"] = [o[0] for o in out]
    mism = v[v["verdict_check"] != v["verdict_r"]]
    crit = v[v["verdict_r"].isin(DECIDED) & ((v["crit_a"] != [o[1] for o in out]) |
                                             (v["crit_b"] != [o[2] for o in out]))]
    want_study = (v["pool"] == "all") & v["flag"].isin(LIB_FLAGS)
    used_study = v["null_used"].fillna("").astype(str).str.startswith("study")
    nulls = v[(v["flag"] != "study") & (want_study != used_study)]
    V["n_rule_mismatch"] = str(len(mism))
    V["n_crit_mismatch"] = str(len(crit))
    V["n_null_mismatch"] = str(len(nulls))
    V["rule_mismatches"] = words_list([f"{POOL_LONG[r.pool]} {flag_label(r.fid)} {short(r['class'])} (B2: "
                                       f"{r.verdict_r}; rule: {r.verdict_check})" for _, r in mism.iterrows()])
    for what, x in [("verdict", mism), ("criteria", crit), ("null", nulls)]:
        if len(x):
            warn(f"{len(x)} {what} disagreement(s) between B2's table and its rule:\n"
                 + x[["pool", "class", "fid", "verdict", "verdict_check"]].to_string(index=False))
    return v


# ------------------------------------------------------------------------------------------------ table 6.1
def halves_cell(g):
    """Donors (AD/control) per half, as a range over the classes of this flag."""
    r0 = g.iloc[0]
    if r0["flag"] == "study":
        return f"without it {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}"
    s = (f"{half_label(r0['lev_A'])} {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}; "
         f"{half_label(r0['lev_B'])} {rng_int(g['AD_B'])}/{rng_int(g['C_B'])}")
    pr = [paired(x) for x in g["paired_donors"]]
    pr = [x for x in pr if x]
    if pr:
        s += f"; paired test: {rng_int([x[0] for x in pr])}/{rng_int([x[1] for x in pr])} with both levels"
    return s


def verdict_cell(g, n_pending=0):
    """The verdicts this report shows for one flag over the classes; review reclassifications carry their mark."""
    n = len(g)
    parts = []
    for cat in ["matters", "no detectable effect", "not separable", "not assessable"]:
        x = g[(g["vrep"] == cat) & (g["mark"] == "")]
        if not len(x):
            continue
        if cat == "matters":
            parts.append(f"matters for {words_list([short(c) for c in x['class']])}")
        elif len(x) == n and not n_pending:
            parts.append(f"{cat} ({'the one class' if n == 1 else f'all {n} classes'})")
        else:
            parts.append(f"{cat} ({len(x)} {'class' if len(x) == 1 else 'classes'})")
    for _, r in g[g["mark"] != ""].iterrows():
        parts.append(f"{r['mark']} {short(r['class'])}: {r['rev_short']} (B2's rule: {r['verdict_r']})")
    if n_pending:
        parts.append(f"awaiting result ({n_pending} {'class' if n_pending == 1 else 'classes'})")
    return "; ".join(parts)


def crit_a_text(r, name=True):
    who = f"{r['mark'] + ' ' if r['mark'] else ''}{short(r['class'])} " if name else ""
    if r["flag"] == "study":
        return (f"{who}(r {f_num(r['r_A'])}, random subsets median {f_num(r['null_med_A'])}, 5th pct "
                f"{f_num(r['null_q05_A'])}, P {f_p(r['p_A'])})")
    bits = []
    ref = "within-donor swap" if str(r["null_used"]).startswith("study") else "random"
    for s in "AB":
        if fin(r[f"p_{s}"]) and r[f"p_{s}"] < ALPHA_HALF:
            bits.append(f"{half_label(r[f'lev_{s}'])}: r {f_num(r[f'r_{s}'])}, {ref} 5th pct "
                        f"{f_num(r[f'null_q05_{s}'])}, P {f_p(r[f'p_{s}'])}")
    return f"{who}({'; '.join(bits)})"


def study_null_text(r):
    if r["pseudo"]:
        return f"post hoc pseudo-study check: 95th pct {qfmt(r['int_perm_q95'])}, P {f_p(r['int_p_nsig'])}"
    return "no pseudo-study null could be drawn"


def crit_b_text(r, name=True):
    who = f"{r['mark'] + ' ' if r['mark'] else ''}{short(r['class'])} " if name else ""
    if r["flag"] == "study":
        return f"{who}({genes(r['int_nsig'])}; {study_null_text(r)})"
    bits = []
    test = "paired test, " if r["int_method"].startswith("paired") else ""
    if fin(r["int_p_nsig"]) and r["int_p_nsig"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1:
        pr = paired(r["paired_donors"])
        dn = f"{pr[0]} AD and {pr[1]} control donors, " if pr else ""
        bits.append(f"{test}{dn}{genes(r['int_nsig'])}, permutation 95th pct {qfmt(r['int_perm_q95'])}, "
                    f"P {f_p(r['int_p_nsig'])}")
    if fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA:
        q = f", permutation 95th pct {f_num(r['perm_pi1_ref_q95'])}" if fin(r.get("perm_pi1_ref_q95")) else ""
        bits.append(f"π1 {f_num(r['int_pi1_ref'])}{q}, P {f_p(r['int_p_pi1'])}")
    return f"{who}({'; '.join(bits)})"


def halves_ab_cell(g):
    """The two halves against each other (they share no donor): the comparison the review recommends."""
    x = g[g["verdict_r"].isin(DECIDED) & g["r_AB"].map(fin)]
    if not len(x):
        return "–"
    low = x[x["p_r_AB"].map(fin) & (x["p_r_AB"] < ALPHA)]
    s = f"r {f_range(x['r_AB'], 2)}"
    if len(low):
        s += "; below its null in " + ", ".join(f"{short(c)} (P {f_p(p)})" for c, p in zip(low["class"], low["p_r_AB"]))
    return s


def pool_cell(pool, states):
    s = states[pool]
    if s["state"] == "final":
        return f"{POOL_LONG[pool]} (final)"
    n = len(s["pending"])
    return f"{POOL_LONG[pool]} ({s['state']}" + (f"; {n} {'class' if n == 1 else 'classes'} pending)" if n else ")")


def review_note_text(v, RV):
    """The review's reclassifications, for table notes and captions."""
    used = marks_used(v)
    if not used:
        return ""
    return ("Marked by the independent review of B2 (`" + REVIEW_REL + "`), until B2's corrected tables arrive: "
            + "; ".join(f"{ru['mark']} {ru['short']} (finding {ru['finding']})" for ru in used)
            + "; each is shown as not assessable, with B2's own verdict beside it. ")


def headline_table(v, pools, states, RV):
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool]
        npend = len(states[pool]["pending"])
        for fid in sorted(x["fid"].unique(), key=flag_key):
            g = x[x["fid"] == fid]
            dec = g[g["verdict_r"].isin(DECIDED)]
            a = [crit_a_text(r) for _, r in dec.iterrows() if r["crit_a"]]
            b = [crit_b_text(r) for _, r in dec.iterrows() if r["crit_b"]]
            r0 = g.iloc[0]
            name = flag_label(fid) if fid.startswith("study:") else \
                f"{flag_label(fid)} ({half_label(r0['lev_A'])}; {half_label(r0['lev_B'])})"
            if r0["flag"] in LIB_FLAGS and pool == "all":
                name += ", paired test"
            rows.append({"Pool (B2's state)": pool_cell(pool, states), "Flag (half 1; half 2)": name,
                         "AD/control donors per half (range over classes)": halves_cell(g),
                         "Verdict by cell type": verdict_cell(g, npend),
                         "(a) Half against the full data, below random subsets": "; ".join(a) or "–",
                         "Half against half": halves_ab_cell(g) if r0["flag"] != "study" else "",
                         "(b) Interaction beyond its null": "; ".join(b) or "–"})
    t = pd.DataFrame(rows)
    full = v[["pool", "class", "fid", "contrast", "AD_A", "C_A", "AD_B", "C_B", "paired_donors", "null_used", "r_A",
              "null_med_A", "null_q05_A", "p_A", "r_B", "null_med_B", "null_q05_B", "p_B", "int_method", "int_nsig",
              "int_null", "int_perm_q95", "int_p_nsig", "int_pi1_ref", "int_p_pi1", "r_AB", "r_AB_perm_q05", "p_r_AB",
              "crit_a", "crit_b", "verdict", "note", "verdict_check", "vrep", "mark", "rev_short"]].rename(
        columns={"fid": "flag", "verdict": "verdict_B2", "verdict_check": "verdict_rule_recomputed",
                 "vrep": "verdict_shown", "mark": "review_mark", "rev_short": "review_reason"})
    pend = [f"{POOL_LONG[p]}: {words_list([short(c) for c in states[p]['pending']])}" for p in pools
            if states[p]["pending"]]
    sp = RV.get("spearman")
    notes = (review_note_text(v, RV)
             + f"Verdict rule (B2, written down before any sensitivity result was seen): a flag matters for a cell "
             f"type only if (a) the correlation r of a half's log fold changes with the full data's, over the full "
             f"data's reference genes, is below that of random donor subsets of the same numbers of AD and control "
             f"donors (one-sided P < {ALPHA_HALF} for either half; for a study left out, P < {ALPHA}), and (b) the "
             f"flag-by-condition interaction, fitted within studies in one model of all donors, has more genes at "
             f"FDR < 0.05 (at least one) or a larger π1 over the reference genes than 95% of 100 permutations of the "
             f"flag within study and condition. For a study left out, (b) is at least one gene at FDR < 0.05 for that "
             f"study against the rest, which random pseudo-studies of the same size also meet"
             + (f" {pct(*RV['pseudo_any'][:2])} of the time (median {RV['pseudo_any'][2]}%; review)"
                if RV.get("pseudo_any") else "")
             + "; the pseudo-study P is a check B2 added after its first results, reported beside the rule. "
             f"Criterion (a) mostly measures how much of the full data a half holds (review"
             + (f": for a study left out, r's shortfall tracks the study's share of the class's counts, Spearman "
                f"{f_num(sp[0])} and {f_num(sp[1])}" if sp else "")
             + "); 'Half against half' is the independent comparison: the correlation of the two halves' log fold "
             f"changes (they share no donor) over the reference genes, against the flag permuted within study and "
             f"condition. Not assessable: a half has fewer than {MIN_DONORS} AD or {MIN_DONORS} control donors (paired "
             f"test: fewer than {MIN_DONORS} of either with both levels). Not separable: the interaction cannot be "
             f"estimated within any study holding both conditions. Paired test: library flags of the ALL pool, varying "
             f"inside donors of GSE263468; criterion (a) uses the flag swapped within donor (B2's amendment, written "
             f"before the full runs), and the interaction is a paired test on within-donor differences, AD against "
             f"control, with the AD labels permuted for its null. Each entry under (a) and (b) is a cell type meeting "
             f"that criterion, whatever the verdict. P values from 100 draws (resolution about 0.01); no correction "
             f"across the verdicts; limma's nominal interaction FDR is optimistic here (review), so gene counts are "
             f"read only against their nulls. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of "
             f"the class; GSE327289 restricted to its shared sequencing batch. Custom team's labels. "
             + (f"Pending (B2's state, `tables/README.md`): {'; '.join(pend)}. " if pend else "")
             + "The table file holds every class and flag.")
    table_block("de-headline", t, "Differential expression: verdict for each flag and pool, over the cell types, with "
                "the cell types meeting either criterion of the rule and the agreement between the two halves.",
                sources(pools, ["verdicts", "interactions", "subsets", "crosstabs"], [README])
                + ([REVIEW] if RV.get("present") else []), notes=notes,
                landscape=True, small=True, tsv=full, widths=[12, 20, 24, 30, 36, 18, 36])
    return t


def full_table_appendix(v, pools, states, RV):
    """Every class and flag (tab de-full-table, appendix)."""
    if ("tab", "de-full-table") not in NUMBERS:
        return
    rows = []
    for _, r in v.iterrows():
        decided = r["verdict_r"] in DECIDED

        def half(s):
            if not fin(r[f"r_{s}"]) or not decided:  # untested flags: no number shown as an effect
                return "–"
            return (f"{half_label(r[f'lev_{s}']) + ' ' if r['flag'] != 'study' else ''}"
                    f"{as_int(r[f'AD_{s}'])}/{as_int(r[f'C_{s}'])}: r {f_num(r[f'r_{s}'])} (random "
                    f"{f_num(r[f'null_med_{s}'])} [{f_num(r[f'null_q05_{s}'])}]), P {f_p(r[f'p_{s}'])}")
        if r["flag"] == "study":
            inter = f"{genes(r['int_nsig'])} ({study_null_text(r)})" if fin(r["int_nsig"]) and decided else "–"
        elif decided:
            pr = paired(r["paired_donors"])
            inter = (f"{f'paired, {pr[0]}/{pr[1]} donors: ' if pr else ''}{genes(r['int_nsig'])} (perm. 95th "
                     f"{qfmt(r['int_perm_q95'])}, P {f_p(r['int_p_nsig'])}); π1 {f_num(r['int_pi1_ref'])} "
                     f"(P {f_p(r['int_p_pi1'])})")
        else:
            inter = "–"
        vt = r["vrep"] + (" (a only)" if r["one"] == "a" else " (b only)" if r["one"] == "b" else "")
        if r["mark"]:
            vt = f"{r['mark']} {r['vrep']}: {r['rev_short']} (B2's rule: {r['verdict_r']})"
        rows.append({"Pool": POOL_LONG[r["pool"]], "Flag": flag_label(r["fid"]), "Class": short(r["class"]),
                     "Half 1 (or the data without the study)": half("A"),
                     "Half 2": half("B") if r["flag"] != "study" else "",
                     "Interaction": inter,
                     "Half against half, r (perm. P)": f"{f_num(r['r_AB'])} ({f_p(r['p_r_AB'])})"
                     if fin(r["r_AB"]) and decided else "–",
                     "Verdict": vt})
    table_block("de-full-table", pd.DataFrame(rows), "Differential expression: every flag, cell type and pool.",
                sources(pools, ["verdicts", "interactions"]) + ([REVIEW] if RV.get("present") else []),
                landscape=True, small=True,
                notes=review_note_text(v, RV)
                + "Half: AD/control donors, r of the half's log fold changes with the full data's over the "
                  "reference genes, the median and 5th percentile of r over the random subsets criterion (a) "
                  "uses, and the one-sided P; this r mostly measures how much of the full data the half holds "
                  "(review). Half against half: correlation of the two halves' log fold changes (they share no "
                  "donor), with its permutation P: the independent comparison. Interaction: genes at FDR < 0.05 "
                  "with the 95th percentile and P of its null (flags: permutations within study and condition, or "
                  "of the AD labels for the paired test; a study left out: the post hoc pseudo-study check), and "
                  "π1 over the reference genes with its permutation P. 'a only', 'b only': one criterion of the "
                  "rule met. Rows of untested flags (not assessable, not separable) show no number."
                  + pending_note(pools, states),
                widths=[10, 18, 14, 34, 34, 34, 12, 24])


# ------------------------------------------------------------------------------------------------ figures
def fig_verdicts(v, pools, states, RV):
    flags = {p: sorted(v[v["pool"] == p]["fid"].unique(), key=flag_key) for p in pools}
    classes = {p: sorted(set(v[v["pool"] == p]["class"]) | set(states[p]["pending"]), key=cls_key) for p in pools}
    heights = [len(flags[p]) for p in pools]
    fig, axes = plt.subplots(len(pools), 1, figsize=(S.TEXT_WIDTH_IN, 0.19 * sum(heights) + 1.1 * len(pools)),
                             gridspec_kw={"height_ratios": heights, "hspace": 0.55}, squeeze=False)
    any_pending = False
    for ax, pool in zip(axes[:, 0], pools):
        fl, cl = flags[pool], classes[pool]
        x = v[v["pool"] == pool].set_index(["fid", "class"])
        pend = set(states[pool]["pending"])
        for i, fid in enumerate(fl):
            for j, c in enumerate(cl):
                if c in pend:
                    any_pending = True
                    ax.add_patch(plt.Rectangle((j - 0.45, i - 0.45), 0.9, 0.9, facecolor="white",
                                               edgecolor="#555555", linestyle="--", linewidth=0.5))
                    continue
                if (fid, c) not in x.index:
                    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="white", edgecolor="#E3E3E3",
                                               linewidth=0.5))
                    continue
                r = x.loc[(fid, c)]
                cat = "one criterion only" if r["one"] else r["vrep"]
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[cat],
                                           edgecolor="white", linewidth=0.8, hatch=S.VERDICT_HATCH.get(cat, "")))
                if r["one"] or r["mark"]:
                    ax.text(j, i, r["mark"] or r["one"], ha="center", va="center", fontsize=7 if r["mark"] else 6.5,
                            color="black", fontweight="bold")
                # the value starts with B2's own verdict (check_outputs compares it with B2's table)
                PLOT.append({"figure": "de-verdicts", "pool": pool, "class": c, "flag": fid, "level": "",
                             "quantity": "verdict", "value": r["verdict_r"] + (f" ({r['one']} only)" if r["one"]
                                                                                else "")
                             + (f"; shown as {r['vrep']} {r['mark']} after the review" if r["mark"] else ""),
                             "axis_label": flag_label(fid), "x_label": short(c)})
        ax.set_xlim(-0.5, len(cl) - 0.5)
        ax.set_ylim(len(fl) - 0.5, -0.5)
        ax.set_yticks(range(len(fl)), [flag_label(f) for f in fl], fontsize=6.3)
        ax.set_xticks(range(len(cl)), [short(c) + (" (pending)" if c in pend else "") for c in cl], rotation=35,
                      ha="right", fontsize=6.5)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(f"{S.POOL_LABELS[pool]}, {states[pool]['state']}", fontsize=7.5)
        for i, fid in enumerate(fl):
            ax.add_patch(plt.Rectangle((-0.62, i - 0.5), 0.1, 1, color=S.FLAG_COLOURS.get(flag_base(fid), "#999999"),
                                       clip_on=False))
    cats = ["matters", "one criterion only", "no detectable effect", "not separable", "not assessable"]
    handles = [S.verdict_patch(c) for c in cats]
    if any_pending:
        handles.append(S.verdict_patch("awaiting result"))
    handles.append(Patch(facecolor="white", edgecolor="#BBBBBB", linewidth=0.5, label="not applicable"))
    for ru in marks_used(v):
        handles.append(Line2D([], [], marker=f"${ru['mark']}$", color="black", linestyle="", markersize=6,
                              label=f"{ru['short']} (review)"))
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.55, -0.11 if marks_used(v) else -0.05),
               fontsize=6.3)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-verdicts"))
    pend = [f"{POOL_LONG[p]}: {words_list([short(c) for c in states[p]['pending']])}" for p in pools
            if states[p]["pending"]]
    fig_block("de-verdicts", stem,
              "Differential expression verdicts. One row per flag (and per study left out), one column per cell "
              "type, one panel per pool, titled with B2's state of its tables. Colour: the verdict of B2's rule, "
              "which needs both (a) a half replicating the full data's log fold changes worse than random donor "
              "subsets of its size and (b) a flag-by-condition interaction beyond its null (for a study left out: at "
              "least one interaction gene). 'One criterion only' (letter: which) leaves the verdict at 'no detectable "
              "effect'. " + review_note_text(v, RV) + "Not separable: the interaction cannot be estimated within any study holding both "
              "conditions. Not assessable: a half has fewer than 3 AD or 3 control donors. Not applicable: the study "
              "holds no AD and control donors of that cell type, so there is nothing to leave out. "
              + (f"Awaiting result (dashed): classes B2 is still running ({'; '.join(pend)}). " if pend else "")
              + "Cell types: the custom team's labels mapped to the common class names (microglia include "
              "perivascular macrophages and T cells NK cells; in excGSE263468 smooth muscle cells are counted with "
              "pericytes). Donors per half are in the headline table of this section; no interval: verdicts. Units: "
              "donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 "
              "`verdicts_<pool>.tsv` and `tables/README.md` (custom team's pooled objects and labels)"
              + ("; review: `" + REVIEW_REL + "`." if marks_used(v) else "."),
              sources(pools, ["verdicts"], [README]) + ([REVIEW] if marks_used(v) else []))


def half_records(v):
    recs = []
    for _, r in v[v["verdict_r"].isin(DECIDED)].iterrows():
        if r["flag"] == "study":
            if fin(r["r_A"]):
                recs.append({"pool": r["pool"], "class": r["class"], "fid": r["fid"], "level": "",
                             "row": (flag_key(r["fid"]), 0), "label": f"without {r['study']}", "r": r["r_A"],
                             "med": r["null_med_A"], "q05": r["null_q05_A"], "p": r["p_A"], "thr": ALPHA,
                             "nAD": r["AD_A"], "nC": r["C_A"], "null": str(r["null_used"]), "mark": r["mark"]})
            continue
        for k, s in enumerate("AB"):
            if fin(r[f"r_{s}"]):
                recs.append({"pool": r["pool"], "class": r["class"], "fid": r["fid"], "level": r[f"lev_{s}"],
                             "row": (flag_key(r["fid"]), k),
                             "label": f"{flag_label(r['fid'])}: {half_label(r[f'lev_{s}'])}", "r": r[f"r_{s}"],
                             "med": r[f"null_med_{s}"], "q05": r[f"null_q05_{s}"], "p": r[f"p_{s}"],
                             "thr": ALPHA_HALF, "nAD": r[f"AD_{s}"], "nC": r[f"C_{s}"], "null": str(r["null_used"]),
                             "mark": r["mark"]})
    return pd.DataFrame(recs)


def empty_figure(ident, message, caption, srcs):
    fig, ax = plt.subplots(figsize=(S.TEXT_WIDTH_IN, 1.2))
    ax.axis("off")
    ax.text(0.5, 0.5, message, ha="center", va="center", fontsize=8)
    stem = S.save(fig, figures_dir() / file_stem("fig", ident))
    fig_block(ident, stem, caption, srcs)


def pending_note(pools, states):
    pend = [f"{POOL_LONG[p]}: {words_list([short(c) for c in states[p]['pending']])}" for p in pools
            if states[p]["pending"]]
    return f" Not yet in (B2 still running): {'; '.join(pend)}." if pend else ""


def rep_caveat(RV):
    """The review's reading of criterion (a), wherever the replication r is shown."""
    if not RV.get("present"):
        return ""
    sp = RV.get("spearman")
    return ("This r mostly measures how much of the full data the half holds, not replication: the full data contain "
            "the half and the reference genes are chosen on them, so a half carrying a large share of the class "
            "(as a study left out often does) correlates less with the rest"
            + (f" (the shortfall tracks the left-out study's share of the class's counts, Spearman {f_num(sp[0])} in "
               f"excGSE263468 and {f_num(sp[1])} in ALL)" if sp else "")
            + ", and with a top-100 reference set r is high even without signal (independent review). The independent "
              "comparison is the two halves against each other, which share no donor (headline table, 'Half "
              "against half'). ")


def marks_caption(h):
    if not len(h) or not (h["mark"] != "").any():
        return ""
    used = [ru for ru in REVIEW_RULES if (h["mark"] == ru["mark"]).any()]
    return "Marked points: " + "; ".join(f"{ru['mark']} {ru['short']}" for ru in used) + " (review). "


def fig_replication(v, pools, states, V, RV):
    h = half_records(v)
    srcs = sources(pools, ["verdicts", "subsets"])
    if not len(h):
        empty_figure("de-replication", "No half of any flag could be tested (all not assessable or not separable).",
                     "Replication of the full data by each half: nothing to show, because no flag half was both "
                     "assessable and separable. Source: B2 `verdicts_<pool>.tsv`.", srcs)
        return h
    rows = sorted(h["row"].unique())
    labels = {rw: h[h["row"] == rw]["label"].iloc[0] for rw in rows}
    ypos = {rw: i for i, rw in enumerate(rows)}
    cls = sorted(h["class"].unique(), key=cls_key)
    ncol = min(4, len(cls))
    nrow = int(np.ceil(len(cls) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, (0.075 * len(rows) + 0.55) * nrow + 0.5),
                             sharey=True, squeeze=False, gridspec_kw={"wspace": 0.12, "hspace": 0.45})
    axes = axes.ravel()
    for ax, c in zip(axes, cls):
        g = h[h["class"] == c]
        for _, r in g.iterrows():
            y = ypos[r["row"]] + POOL_OFFSET[r["pool"]]
            col = S.FLAG_COLOURS.get(flag_base(r["fid"]), "#999999")
            if fin(r["q05"]) and fin(r["med"]):
                ax.hlines(y, r["q05"], r["med"], color=S.NULL_COLOUR, linewidth=2.0, zorder=1)
                ax.scatter(r["med"], y, marker="|", s=14, color="#777777", linewidth=0.8, zorder=2)
            below = fin(r["p"]) and r["p"] < r["thr"]
            ax.scatter(r["r"], y, marker=POOL_MARKER[r["pool"]], s=12, facecolor=col if below else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            if r["mark"]:
                ax.annotate(r["mark"], (r["r"], y), xytext=(3, 0), textcoords="offset points", fontsize=6,
                            va="center", fontweight="bold")
            PLOT.append({"figure": "de-replication", "pool": r["pool"], "class": c, "flag": r["fid"],
                         "level": r["level"], "quantity": "r", "value": r["r"], "axis_label": labels[r["row"]],
                         "x_label": short(c)})
        ax.set_title(f"{short(c)}\n{rng_int(g['nAD'])} AD / {rng_int(g['nC'])} control", fontsize=6.3)
        ax.tick_params(axis="x", labelsize=5.5)
        ax.tick_params(axis="y", labelsize=5.6)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    for ax in axes[len(cls):]:
        ax.axis("off")
    axes[0].set_yticks(range(len(rows)), [labels[rw] for rw in rows], fontsize=5.6)
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    fig.supxlabel("r: correlation of the half's log fold changes with the full data's, over the reference genes",
                  fontsize=6.8, y=0.0)
    handles = [Line2D([], [], marker=POOL_MARKER[p], color="#555555", linestyle="", markersize=4,
                      markerfacecolor="#555555", label=f"{POOL_LONG[p]}") for p in pools]
    handles += [Line2D([], [], marker="o", color="#555555", markerfacecolor="white", linestyle="", markersize=4,
                       label="open: within the random subsets"),
                Line2D([], [], marker="o", color="#555555", linestyle="", markersize=4,
                       label="filled: below them (criterion a)"),
                Line2D([], [], color=S.NULL_COLOUR, linewidth=2.0, label="random subsets: 5th pct to median")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07 if nrow > 1 else -0.18),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-replication"))
    V["rep_n_halves"] = str(len(h))
    V["rep_r_range"] = f_range(h["r"], 2)
    lib = "; for chemistry, region and sort in ALL, the flag swapped within donor (depth-matched)" \
        if any(h["null"].str.startswith("study")) else ""
    fig_block("de-replication", stem,
              f"Does each half replicate the full data's differential expression as well as random donor subsets of "
              f"its size? One panel per cell type (with the range of AD and control donors in its halves), one row "
              f"per half of each flag that could be tested there (assessable and separable) and per study left out; "
              f"circles excGSE263468, squares ALL; colour: the flag. Point: r, the correlation of the half's AD-"
              f"against-control log fold changes with the full data's over the full data's reference genes (genes "
              f"at FDR < 0.05, or the 100 smallest P values where fewer than 20 reach it). Grey bar: 5th percentile "
              f"to median (tick) of r over 100 random subsets with the half's numbers of AD and control donors, "
              f"drawn from all the cell type's donors{lib}. Filled: r below the random subsets, one-sided P < "
              f"{ALPHA_HALF} (a study left out: P < {ALPHA}), criterion (a) of the rule; it decides nothing alone. "
              f"{rep_caveat(RV)}{marks_caption(h)}Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class.{pending_note(pools, states)} "
              f"Source: B2 `verdicts_<pool>.tsv`, from `subsets_<pool>.tsv` (custom team's pooled objects and "
              f"labels)" + ("; review: `" + REVIEW_REL + "`." if RV.get("present") else "."),
              srcs + ([REVIEW] if RV.get("present") else []))
    return h


def fig_interaction(v, pools, states, V, RV):
    flags_rows = v[(v["flag"] != "study") & v["verdict_r"].isin(DECIDED)].copy()
    st_hit = v[(v["flag"] == "study") & v["verdict_r"].isin(DECIDED) & (v["int_nsig"].fillna(0) >= 1)]
    st_keys = set(zip(st_hit["fid"], st_hit["class"]))
    in_keys = np.array([k in st_keys for k in zip(v["fid"], v["class"])], dtype=bool)
    study_rows = v[((v["flag"] == "study") & v["verdict_r"].isin(DECIDED)).to_numpy() & in_keys].copy()
    x = pd.concat([flags_rows, study_rows], ignore_index=True)
    srcs = sources(pools, ["verdicts", "interactions"])
    n_st_zero = int(((v["flag"] == "study") & v["verdict_r"].isin(DECIDED)).sum()) - len(study_rows)
    if not len(x):
        empty_figure("de-interaction", "No flag could be tested for an interaction (none assessable and separable).",
                     "Flag-by-condition interaction: nothing to show, because no flag was both assessable and "
                     "separable in any cell type. Source: B2 `interactions_<pool>.tsv`.", srcs)
        return x
    x["row"] = [(flag_key(f), cls_key(c)) for f, c in zip(x["fid"], x["class"])]
    rows = sorted(x["row"].unique())
    ypos = {rw: i for i, rw in enumerate(rows)}

    def lab(g):
        f, c = g["fid"].iloc[0], g["class"].iloc[0]
        mk = "".join(sorted(set(g["mark"]) - {""}))
        base = f"{f.split(':', 1)[1]} vs rest · {short(c)}" if f.startswith("study:") else f"{flag_label(f)} · {short(c)}"
        return f"{mk} {base}" if mk else base
    labels = {rw: lab(g) for rw, g in x.groupby("row")}
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 0.11 * len(rows) + 1.3), sharey=True,
                             gridspec_kw={"wspace": 0.08})
    panels = [("int_nsig", "int_perm_q95", "int_p_nsig", "Genes with flag × AD at FDR < 0.05"),
              ("int_pi1_ref", "perm_pi1_ref_q95", "int_p_pi1", "π1 of the interaction P values, reference genes")]
    for ax, (val, q95, pcol, title) in zip(axes, panels):
        for _, r in x.iterrows():
            y = ypos[r["row"]] + POOL_OFFSET[r["pool"]]
            col = S.FLAG_COLOURS.get(flag_base(r["fid"]), "#999999")
            is_study = r["flag"] == "study"
            has_null = (r["pseudo"] if val == "int_nsig" else False) if is_study else fin(r.get(q95))
            if has_null:
                ax.hlines(y, 0, r[q95], color=S.NULL_COLOUR, linewidth=2.0, zorder=1)
                ax.scatter(r[q95], y, marker="|", s=14, color="#777777", linewidth=0.8, zorder=2)
            if not fin(r[val]):
                continue
            hit = has_null and fin(r[pcol]) and r[pcol] < ALPHA and (val != "int_nsig" or r[val] >= 1)
            ax.scatter(r[val], y, marker=POOL_MARKER[r["pool"]], s=12, facecolor=col if hit else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            if is_study and val == "int_nsig" and not has_null:
                ax.scatter(r[val], y, marker="x", s=9, color="black", linewidth=0.6, zorder=4)
            PLOT.append({"figure": "de-interaction", "pool": r["pool"], "class": r["class"], "flag": r["fid"],
                         "level": "", "quantity": val, "value": r[val], "axis_label": labels[r["row"]],
                         "x_label": ""})
        ax.set_title(title, fontsize=7)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        ax.tick_params(axis="x", labelsize=6)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    axes[0].set_xscale("symlog", linthresh=1)
    top = np.nanmax(np.r_[x["int_nsig"].to_numpy(float), x["int_perm_q95"].to_numpy(float), 1.0])
    axes[0].set_xlim(-0.3, top * 1.8)
    ticks = [t for t in [0, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000] if t <= top * 1.8] or [0, 1]
    axes[0].set_xticks(ticks, [str(t) for t in ticks])
    axes[0].xaxis.set_minor_locator(plt.NullLocator())
    axes[1].set_xlim(-0.02, 1.0)
    axes[0].set_yticks(range(len(rows)), [labels[rw] for rw in rows], fontsize=5.8)
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    handles = [Line2D([], [], marker=POOL_MARKER[p], color="#555555", linestyle="", markersize=4,
                      label=POOL_LONG[p]) for p in pools]
    handles += [Line2D([], [], marker="o", color="#555555", linestyle="", markersize=4,
                       label="filled: beyond its null (P < 0.05)"),
                Line2D([], [], color=S.NULL_COLOUR, linewidth=2.0, label="null: 0 to 95th percentile"),
                Line2D([], [], marker="x", color="black", linestyle="", markersize=4,
                       label="study: no pseudo-study null could be drawn")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07 if len(rows) > 20 else -0.16),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-interaction"))
    nd = [f"{POOL_LONG[p]} {rng_int(pd.concat([g['AD_A'], g['AD_B']]))} AD and "
          f"{rng_int(pd.concat([g['C_A'], g['C_B']]))} control donors per half"
          for p, g in flags_rows.groupby("pool", sort=False)]
    fig_block("de-interaction", stem,
              f"The direct test: does the AD effect differ between the two halves of a flag, or between a study and "
              f"the rest? One row per flag and cell type that could be tested (assessable and separable; "
              f"{'; '.join(nd) if nd else 'none'}), then the studies left out with at least one interaction gene "
              f"({count_words(n_st_zero, 'other study row')}, all with none, not shown); circles excGSE263468, "
              f"squares ALL. Flags: limma-voom on donor pseudobulk, ~ 0 + study + study:AD + flag + flag:AD, so the "
              f"flag-by-AD term is estimated within studies; the null permutes the flag within study and condition. "
              f"Chemistry, region and sort in ALL: a paired test on within-donor differences between the two levels "
              f"(GSE263468 donors with both), AD against control; the null permutes the AD labels. Study against the "
              f"rest: ~ study + AD + (study = s):AD; the null is B2's pseudo-study null (100 random groups of the "
              f"study's numbers of AD and control donors drawn from the other studies), a check added after its first "
              f"results and not part of the rule; ×: none could be drawn, because the study is larger than the donors "
              f"outside it. Limma's nominal interaction FDR is optimistic here, so a count means something only "
              f"against its null (independent review). {marks_caption(x)}Left: genes "
              f"with the interaction at FDR < 0.05 (symmetric log axis); right: π1 = 1 − π0 (Storey, λ = 0.5) of the "
              f"interaction P values over the full data's reference genes (no null for study rows). Grey bar: 0 to "
              f"the null's 95th percentile (tick). Filled: beyond the null, one-sided P < 0.05 (left: with at least "
              f"one gene). For flags this is criterion (b) of the rule; for a study, criterion (b) is at least one "
              f"gene, and the pseudo-study null is reported beside it.{pending_note(pools, states)} Source: B2 "
              f"`verdicts_<pool>.tsv`, `interactions_<pool>.tsv` (custom team's pooled objects and labels)"
              + ("; review: `" + REVIEW_REL + "`." if RV.get("present") else "."),
              srcs + ([REVIEW] if RV.get("present") else []))
    return x


def fig_full(full, pools, states):
    """The finding being tested (fig de-full)."""
    if ("fig", "de-full") not in NUMBERS:
        return
    f = full[full["status"] == "tested"].copy()
    pend = {p: set(states[p]["pending"]) for p in pools}
    cls = sorted(set(f["class"]) | set().union(*pend.values()), key=cls_key)
    fig, axes = plt.subplots(1, len(pools), figsize=(S.TEXT_WIDTH_IN, 0.3 * len(cls) + 1.0), sharey=True,
                             squeeze=False, gridspec_kw={"wspace": 0.08})
    top = max(10.0, float(f[["n_up", "n_down"]].to_numpy(float).max())) if len(f) else 10.0
    for ax, pool in zip(axes[0], pools):
        g = f[f["pool"] == pool].set_index("class")
        present = set(full[full["pool"] == pool]["class"])
        for i, c in enumerate(cls):
            if c in pend[pool]:
                ax.text(0, i, "  awaiting result (B2 running)", va="center", fontsize=5.5, color="#555555",
                        style="italic")
                continue
            if c not in g.index:
                ax.text(0, i, "  not tested" if c in present else "  not a class of this pool", va="center",
                        fontsize=5.5, color="#777777")
                continue
            r = g.loc[c]
            ax.barh(i, r["n_up"], color=S.CONDITION_COLOURS["AD"], height=0.6)
            ax.barh(i, -r["n_down"], color=S.CONDITION_COLOURS["Control"], height=0.6)
            ax.text(max(r["n_up"], 1) * 1.1, i, f" {f_int(r['n_sig'])} ({int(r['n_AD'])}/{int(r['n_Control'])})",
                    va="center", fontsize=5.3)
            PLOT.append({"figure": "de-full", "pool": pool, "class": c, "flag": "", "level": "",
                         "quantity": "n_sig", "value": r["n_sig"], "axis_label": short(c), "x_label": ""})
        ax.axvline(0, color="#999999", linewidth=0.6)
        ax.set_xscale("symlog", linthresh=10)
        ax.set_xlim(-top * 1.3, top * 40)  # room on the right for the labels
        ticks = [t for t in [10, 100, 1000, 10000] if t <= top * 1.3]
        ticks = [-t for t in reversed(ticks)] + [0] + ticks
        ax.set_xticks(ticks, [f_int(abs(t)) for t in ticks])
        ax.xaxis.set_minor_locator(plt.NullLocator())
        ax.set_title(f"{S.POOL_LABELS[pool]}, {states[pool]['state']}", fontsize=7)
        ax.tick_params(axis="x", labelsize=6)
    axes[0, 0].set_yticks(range(len(cls)), [short(c) for c in cls])
    axes[0, 0].set_ylim(len(cls) - 0.5, -0.5)
    fig.supxlabel("Genes at FDR < 0.05, AD against control: lower in AD (left), higher in AD (right)", fontsize=6.8)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-full"))
    fig_block("de-full", stem,
              "The finding being tested: genes differentially expressed between AD and control donors in each cell "
              "type, full data (limma-voom on donor pseudobulk, TMM, robust empirical Bayes, ~ study + condition, "
              "over the studies holding both conditions in that cell type; GSE327289 restricted to its shared "
              "sequencing batch). Bars: genes at Benjamini-Hochberg FDR < 0.05, higher (right) and lower (left) in "
              "AD; label: total, with AD/control donors. Counts, no interval. Not tested: fewer than 3 AD or 3 "
              f"control donors with 10 nuclei.{pending_note(pools, states)} Source: B2 `full_de_<pool>.tsv` (custom "
              "team's pooled objects and labels).", sources(pools, ["full_de"]))


# ------------------------------------------------------------------------------------------------ values
def within_studies(xt, pool, flag, classes):
    """Studies in which the flag has both levels, among the given classes (B2's crosstabs)."""
    x = xt[(xt["pool"] == pool) & (xt["flag"] == flag) & xt["class"].isin(classes)]
    if not len(x):
        return []
    n = x.groupby(["class", "study"])["level"].nunique().reset_index()
    return sorted(set(n[n["level"] > 1]["study"]), key=lambda s: S.STUDY_ORDER.index(s) if s in S.STUDY_ORDER else 99)


def values(v, full, xt, pools, states, rep, V):
    V["pools"] = words_list([POOL_LONG[p] for p in pools])
    V["pools_missing"] = words_list([POOL_LONG[p] for p in POOLS if p not in pools])
    for pool in pools:
        st = states[pool]
        V[f"state_{pool}"] = st["state"]
        V[f"pending_{pool}"] = words_list([short(c) for c in st["pending"]])
        V[f"n_pending_{pool}"] = str(len(st["pending"]))
        V[f"job_{pool}"] = st["job"]
        V[f"eta_{pool}"] = st["eta"]
        f = full[full["pool"] == pool]
        ft = f[f["status"] == "tested"].copy().sort_values("class", key=lambda s: s.map(cls_key))
        V[f"n_classes_{pool}"] = str(len(ft))
        V[f"classes_untested_{pool}"] = words_list([short(c) for c in f[f["status"] != "tested"]["class"]])
        V[f"full_list_{pool}"] = "; ".join(f"{short(r['class'])} {f_int(r['n_sig'])}" for _, r in ft.iterrows())
        V[f"donors_{pool}"] = f"{rng_int(ft['n_AD'])} AD and {rng_int(ft['n_Control'])} control donors per cell type"
        V[f"limma_edger_r_{pool}"] = f_range(ft["r_logFC_limma_edgeR"], 2) if len(ft) else "NA"
        V[f"limma_edger_j_{pool}"] = f_range(ft["jaccard_limma_edgeR"], 2) if len(ft) else "NA"
        x = v[v["pool"] == pool]
        cnt = Counter(x["vrep"])
        V[f"n_rows_{pool}"] = str(len(x))
        for cat, k in [("matters", "matters"), ("no detectable effect", "nde"), ("not separable", "ns"),
                       ("not assessable", "na")]:
            V[f"n_{k}_{pool}"] = str(cnt.get(cat, 0))
        V[f"n_matters_b2_{pool}"] = str(int((x["verdict_r"] == "matters").sum()))
        V[f"n_marked_{pool}"] = str(int((x["mark"] != "").sum()))
        dec = x[x["vrep"].isin(DECIDED)]
        V[f"n_decided_{pool}"] = str(len(dec))
        V[f"exp_a_{pool}"] = f_num(ALPHA * len(dec), 1)
        for flag in [f for f in S.FLAG_ORDER if f != "study"]:
            g = x[x["fid"] == flag]
            if len(g):
                V[f"flag_{flag}_{pool}"] = verdict_cell(g, len(st["pending"]))
                ws = within_studies(xt, pool, flag, g[g["verdict_r"].isin(DECIDED)]["class"])
                V[f"within_{flag}_{pool}"] = words_list(ws) if ws else "none"
        sx = x[x["flag"] == "study"]
        V[f"n_study_tested_{pool}"] = str(int(sx["verdict_r"].isin(DECIDED).sum()))
        V[f"n_study_pseudo_{pool}"] = str(int(sx["pseudo"].sum()))
        q = x[x["verdict_r"].isin(DECIDED) & (x["flag"] != "study") & x["int_perm_q95"].map(fin)]
        if len(q):
            r = q.loc[q["int_perm_q95"].idxmax()]
            V[f"perm_q95_max_{pool}"] = qfmt(r["int_perm_q95"])
            V[f"perm_q95_max_where_{pool}"] = f"{flag_label(r['fid'])}, {short(r['class'])}"
        hab = x[(x["flag"] != "study") & x["verdict_r"].isin(DECIDED) & x["r_AB"].map(fin)]
        low = hab[hab["p_r_AB"].map(fin) & (hab["p_r_AB"] < ALPHA)]
        V[f"ab_n_low_crit_b_{pool}"] = str(int(low["crit_b"].sum()))
        V[f"ab_n_{pool}"] = str(len(hab))
        V[f"ab_range_{pool}"] = f_range(hab["r_AB"], 2) if len(hab) else "NA"
        V[f"ab_low_{pool}"] = words_list([f"{flag_label(f)} for {short(c)} (P {f_p(p)})" for f, c, p in
                                          zip(low["fid"], low["class"], low["p_r_AB"])]) if len(low) else "none"
        V[f"ab_n_low_{pool}"] = str(len(low))
    V["rep_n_halves"] = str(len(rep))


def batch_values(v, V):
    """What restricting GSE327289 to its shared batch changed (B2's batch_restriction_effect.tsv)."""
    if not BATCH.exists():
        V["batch_available"] = "no"
        return
    b = read_tsv(BATCH)
    V["batch_available"] = "yes"
    for pool in POOLS:
        x = b[b["pool"] == pool].copy().sort_values("class", key=lambda s: s.map(cls_key))
        if not len(x):
            continue
        ch = x[x["n_sig_unrestricted"] != x["n_sig_restricted"]]
        V[f"batch_changed_{pool}"] = words_list([f"{short(r['class'])} {f_int(r['n_sig_unrestricted'])} → "
                                                 f"{f_int(r['n_sig_restricted'])}" for _, r in ch.iterrows()])
        V[f"batch_n_changed_{pool}"] = str(len(ch))
        V[f"batch_n_same_{pool}"] = str(len(x) - len(ch))
        rr = x.loc[ch.index, "r_logFC_union"].dropna() if len(ch) else x["r_logFC_union"].dropna()
        V[f"batch_r_min_{pool}"] = f_num(rr.min(), 2) if len(rr) else "NA"
        if P_UNR[pool].exists():
            u = read_verdicts(P_UNR[pool], pool)
            m = v[(v["pool"] == pool) & (v["verdict_r"] == "matters") & (v["flag"] == "study")]
            pairs = []
            for _, r in m.iterrows():
                w = u[(u["fid"] == r["fid"]) & (u["class"] == r["class"])]
                if len(w) and fin(w["int_nsig"].iloc[0]):
                    pairs.append(f"{short(r['class'])} without {r['study']}: {f_int(w['int_nsig'].iloc[0])} → "
                                 f"{f_int(r['int_nsig'])} interaction genes")
            V[f"batch_matters_{pool}"] = words_list(pairs) if pairs else "none"


def gse327289_donors(xt, pool, classes):
    """GSE327289's AD/control donors per class (B2's crosstabs, sex rows), grouped where equal."""
    x = xt[(xt["pool"] == pool) & (xt["flag"] == "sex") & (xt["study"] == "GSE327289") & xt["class"].isin(classes)]
    if not len(x):
        return ""
    g = x.groupby(["class", "condition"])["donors"].sum().unstack()
    by = {}
    for c in sorted(g.index, key=cls_key):
        key = (as_int(g.loc[c].get("AD")), as_int(g.loc[c].get("Control")))
        by.setdefault(key, []).append(f"{c}s")
    return "; ".join(f"{a} AD and {c} control donors in {words_list(cs)}" for (a, c), cs in by.items())


# ------------------------------------------------------------------------------------------------ text
def review_box(v, xt, RV, rep_items, V):
    """The independent review of B2, as it bears on what this section shows."""
    if not RV.get("present"):
        return ""
    used = {ru["mark"]: ru for ru in marks_used(v)}
    items = []
    if "†" in used:
        x = v[v["mark"] == "†"]
        s = (f"**† {cap(used['†']['short'])}: microglia without GSE327289.** GSE327289's microglia-class nuclei "
             f"are perivascular macrophages (its authors label no microglia), so leaving it out compares the AD effect "
             f"in two cell types")
        if RV.get("opp"):
            s += (f"; for {RV['opp'][0]} of the {RV['opp'][1]} interaction genes in excGSE263468 the AD effect in "
                  f"GSE327289 has the opposite sign, not a weaker one")
        s += "."
        if RV.get("loo_exc") and RV.get("loo_exc_drop"):
            s += (f" The result is fragile in excGSE263468 (leaving out one GSE327289 donor gives "
                  f"{RV['loo_exc'][0]} to {RV['loo_exc'][1]} genes; dropping any one of {RV['loo_exc_drop']} donors "
                  f"gives none)")
            if RV.get("loo_all"):
                s += (f" and stable in ALL ({RV['loo_all'][1]}–{RV['loo_all'][2]} of its {RV['loo_all'][0]} genes "
                      f"when one donor is left out)")
            s += "."
        if RV.get("keep_exc"):
            s += (f" Without GSE327289 every one of the {f_int(RV['keep_exc'])} full-data microglia genes keeps its sign"
                  + (f" ({f_int(RV['keep_all'])} of {f_int(RV['keep_all'])} in ALL)" if RV.get("keep_all") else "")
                  + ".")
        s += f" Shown in {words_list(sorted({POOL_LONG[p] for p in x['pool']}, key=lambda p: p != 'excGSE263468'))} as not assessable."
        items.append(s)
    if "‡" in used:
        x = v[v["mark"] == "‡"]
        pr = [paired(p) for p in x["paired_donors"]]
        pr = [p for p in pr if p]
        dn = (f"{rng_int([p[0] for p in pr])} AD and {rng_int([p[1] for p in pr])} control donors"
              if pr else (f"{RV['chem_donors'][0]} AD and {RV['chem_donors'][1]} control donors"
                          if RV.get("chem_donors") else "a few donors"))
        s = (f"**‡ Chemistry in ALL: {used['‡']['short']}.** The paired test uses {dn} of GSE263468. Their "
             f"'other' libraries are Drop-seq in every AD donor and mostly 10x v2 in the controls, so the interaction "
             f"is a Drop-seq against 10x v2 contrast")
        if RV.get("chem_r"):
            s += (f": its genes' effects correlate {f_range(list(RV['chem_r']), 2)} with a pure technology "
                  f"contrast from donors outside the analysis")
        extra = []
        if RV.get("chem_region"):
            extra.append(f"region ({RV['chem_region'][0]} of the {RV['chem_region'][1]} pairs)")
        if RV.get("chem_depth"):
            extra.append(f"depth (ratio {RV['chem_depth'][0]} to {RV['chem_depth'][1]})")
        if extra:
            s += f"; {words_list(extra)} differ within the pairs too"
        s += ". Shown as not assessable"
        if any(pc["flag"] == "chemistry" and pc["class"] in STATES_CACHE.get("all", {}).get("pending", [])
               for pc in rep_items["pending_counts"]):
            s += ", and the pending glutamatergic count reads the same way"
        items.append(s + ".")
    if "§" in used:
        s = (f"**§ GABAergic neurons without GSE263468: {used['§']['short']}.** The study rule's criterion (b), at "
             f"least one interaction gene, is met by random pseudo-studies"
             + (f" {pct(*RV['pseudo_gaba'])} of the time for GABAergic neurons in ALL" if RV.get("pseudo_gaba")
                else " often")
             + ", and no pseudo-study null can be drawn for GSE263468, so its two genes are uncalibrated"
             + (f"; the replication shortfall reflects GSE263468's {RV['gaba_share']}% share of the class's counts"
                if RV.get("gaba_share") else "")
             + ". Shown as not assessable.")
        items.append(s)
    sp = RV.get("spearman")
    items.append("**The replication r mostly measures data share.** Criterion (a) correlates a half with full data "
                 "that contain it, over genes chosen on those data, so a half that holds much of the class "
                 "correlates less" + (f" (for a study left out, r's shortfall tracks the study's share of the class's "
                                      f"counts, Spearman {f_num(sp[0])} and {f_num(sp[1])})" if sp else "")
                 + ". The independent comparison is the two halves against each other, which share no donor: "
                 + "; ".join(f"in {POOL_LONG[p]}, r {V[f'ab_range_{p}']} over {V[f'ab_n_{p}']} tested flag-and-class "
                             f"pairs, below its permutation null in {V[f'ab_low_{p}']}" for p in ["exc", "all"]
                             if f"ab_n_{p}" in V.d and V[f"ab_n_{p}"] != "0")
                 + " ('Half against half' in {{tab:de-headline}}).")
    cal = "**Calibration and provenance.** Limma's nominal interaction FDR is optimistic here"
    if RV.get("fdr_any"):
        n, med, share = RV["fdr_any"]
        cal += (f": across {int(n)} relabelling nulls, the chance of at least one FDR < 0.05 gene has median "
                f"{int(round(med * 100))}% and exceeds 5% in {int(round(share * 100))}% of them"
                + (f" (maxima {RV['relabel_max']} genes)" if RV.get("relabel_max") else ""))
    cal += (", so a gene count means something only against its own null. The pseudo-study P values are a check B2 "
            "added after its first results (file times confirm the order), reported beside its rule, not part of it.")
    vasc = ["endothelial cell", "pericyte", "fibroblast", "T cell"]
    dn = gse327289_donors(xt, "exc", vasc)
    if RV.get("vasc_share"):
        a, b_, c = RV["vasc_share"]
        cal += (f" The endothelial, pericyte, fibroblast and T-cell findings rest mostly on GSE327289 ({a}%, {b_}% "
                f"and {c}% of the first three classes' counts in excGSE263468, and all the T cells"
                + (f"; {dn}" if dn else "") + "), a single sorted study, so leaving it out removes most of their data; "
                "zero interaction genes from that uncalibrated test is not evidence of no difference.")
    items.append(cal)
    head = (f"**Independent review of B2: {RV.get('verdict', 'see the review').lower()}** (`{REVIEW_REL}`, checks in "
            f"`analyses/review/B2_checks/`). B2 is applying the corrections. Until its corrected tables arrive, this "
            f"section shows its interim tables with the review's reclassifications marked; B2's own verdict stays "
            f"beside each.")
    return "::: {.caveat}\n" + head + "\n\n" + "\n".join(f"- {it}" for it in items) + "\n:::"




def study_row_sentence(r, rep_items, RV):
    st, c = r["study"], short(r["class"])
    s = (f"leaving out {st} meets both criteria of B2's rule for {c} (r {f_num(r['r_A'])} against a median of "
         f"{f_num(r['null_med_A'])} for random subsets, P {f_p(r['p_A'])}; {genes(r['int_nsig'])} for {st} against "
         f"the rest")
    s += (f", post hoc pseudo-study check 95th percentile {qfmt(r['int_perm_q95'])}, P {f_p(r['int_p_nsig'])})"
          if r["pseudo"] else ", no pseudo-study null)")
    if r["mark"]:
        s = f"{cap(s)}, but {r['mark']} {r['rev_short']} (review box)."
    else:
        s = f"{cap(s)}; provisional (B2)."
    for gi in rep_items["genes"]:
        if gi["pool"] == r["pool"] and gi["study"] == st and gi["class"] == r["class"]:
            if r["mark"] == "†" and RV.get("opp"):
                s += (f" B2 reads its named genes ({words_list(gi['weaker'])}; {words_list(gi['stronger'])}) as "
                      f"weaker or stronger AD effects in {st}; the review finds the opposite sign there for "
                      f"{RV['opp'][0]} of the {RV['opp'][1]}" + (f" ({RV['near0']} near zero)" if RV.get("near0")
                                                                 else "") + ".")
            elif not r["mark"]:
                s += (f" B2 names, among them, {words_list(gi['weaker'])} with a weaker AD effect in {st} and "
                      f"{words_list(gi['stronger'])} with a stronger one (`report.md`).")
    return s


def one_criterion_sentence(x):
    a = x[x["one"] == "a"]
    b = x[x["one"] == "b"]
    parts = []
    if len(b):
        parts.append("the interaction criterion in " + "; ".join(
            f"{flag_label(r['fid']).replace('Study left out: ', 'without ')}, {short(r['class'])} "
            f"{crit_b_text(r, name=False)}" for _, r in b.iterrows()))
    if len(a):
        parts.append("the replication criterion, which mostly measures data share, in " + "; ".join(
            f"{flag_label(r['fid']).replace('Study left out: ', 'without ')}, {short(r['class'])} "
            f"{crit_a_text(r, name=False)}" for _, r in a.iterrows()))
    if not parts:
        return "No flag meets one criterion alone."
    return "One criterion alone, which leaves the verdict at 'no detectable effect', is met by " + \
        " and by ".join(parts) + "."


def pool_paragraph(v, xt, pool, states, rep_items, RV, V):
    x = v[v["pool"] == pool]
    st = states[pool]
    lp = POOL_LONG[pool]
    head = f"**{lp} ({st['state']}" + (f"; {V[f'pending_{pool}']} still running" if st["pending"] else "") + ").**"
    out = [head]
    for flag in ["sex", "age", "apoe4", "pmi"]:
        g = x[x["fid"] == flag]
        if not len(g):
            continue
        s = f"{S.FLAG_LABELS[flag]}: {V[f'flag_{flag}_{pool}']}"
        ws = V.d.get(f"within_{flag}_{pool}", "none")
        if g["verdict_r"].isin(DECIDED).any() and ws != "none" and len(ws.split(" and ")) <= 2 and "," not in ws:
            s += f"; it varies within a study only in {ws}, so that is where it is tested"
        out.append(s + ".")
    lib = x[x["flag"].isin(LIB_FLAGS)]
    if len(lib):
        dec = lib[lib["verdict_r"].isin(DECIDED)]
        cats = Counter(lib["vrep"])
        if not len(dec):
            na_txt = f", and not assessable in the other {cats['not assessable']}" if cats.get("not assessable") else ""
            out.append(f"Chemistry, region and sort cannot be tested here: each is constant within every study "
                       f"holding both conditions, so they are not separable from study wherever they are assessable "
                       f"({cats.get('not separable', 0)} flag-and-class pairs{na_txt}); the leave-one-study-out "
                       f"rows stand in for them.")
        else:
            pr = [paired(p) for p in dec["paired_donors"]]
            pr = [p for p in pr if p]
            ws = sorted({s for f in LIB_FLAGS for s in within_studies(xt, pool, f, dec["class"])})
            m = dec[dec["vrep"] == "matters"]
            s = (f"Chemistry, region and sort vary inside donors of {words_list(ws) if ws else 'one study'} and are "
                 f"tested there" + (f" by B2's paired within-donor test ({rng_int([p[0] for p in pr])} AD and "
                                    f"{rng_int([p[1] for p in pr])} control donors with both levels)" if pr else "")
                 + f", in {count_words(len(dec), 'flag-and-class pair')}: "
                 + (f"{len(m)} matter ({words_list([f'{flag_label(f)} for {short(c)}' for f, c in zip(m['fid'], m['class'])])})"
                    if len(m) else "none matters so far" if st["pending"] else "none matters") + ".")
            mk = dec[dec["mark"] != ""]
            for _, r in mk.iterrows():
                s += (f" {flag_label(r['fid'])} in {short(r['class'])} has {genes(r['int_nsig'])} with an interaction "
                      f"(permutation 95th percentile {qfmt(r['int_perm_q95'])}, P {f_p(r['int_p_nsig'])}), which "
                      f"B2's rule records as one criterion only; {r['mark']} it is {r['rev_short']} (review box).")
            out.append(s)
    for pc in rep_items["pending_counts"]:
        if pc["pool"] == pool and pc["class"] in st["pending"]:
            s = (f"B2's interim report adds, from the run still going, {f_int(pc['n'])} "
                 f"{S.FLAG_LABELS.get(pc['flag'], pc['flag']).lower()} interaction genes in {pc['class']}s against "
                 f"a permutation 95th percentile of {qfmt(pc['q95'])}; that verdict is pending")
            ru = next((r for r in REVIEW_RULES if r["fid"] == pc["flag"] and pool in r["pools"]), None)
            if ru and RV.get("present"):
                s += f", and the review reads it the same way ({ru['mark']} {ru['short']})"
            out.append(s + ".")
    sx = x[x["flag"] == "study"]
    for _, r in sx[sx["verdict_r"] == "matters"].iterrows():
        out.append(study_row_sentence(r, rep_items, RV))
    others = sx[(sx["vrep"] == "no detectable effect")]
    if len(sx):
        n_na = int(((sx["vrep"] == "not assessable") & (sx["mark"] == "")).sum())
        out.append(f"Every other study left out that could be tested shows no detectable effect ({len(others)} "
                   f"study-and-class pairs" + (f"; {NUMBER_WORDS.get(n_na, n_na)} more not assessable" if n_na else "")
                   + ").")
    out.append(one_criterion_sentence(x))
    return " ".join(out)


def body(v, xt, pools, states, rep_items, RV, V):
    """The section text. Every number comes from B2's tables, or, where said, from its report.md or the review."""
    any_partial = any(states[p]["state"] != "final" for p in pools) or V["pools_missing"] != "none"
    is_interim = any_partial or rep_items["interim"] or interim(KEY)
    V["interim"] = "yes" if is_interim else "no"
    parts = []
    if is_interim:
        st_txt = []
        for p in POOLS:
            if p not in pools:
                st_txt.append(f"{POOL_LONG[p]}: not in yet")
                continue
            s = states[p]
            t = f"{POOL_LONG[p]} {s['state']}"
            if s["pending"]:
                t += (f", with {V[f'pending_{p}']} still running"
                      + (f" (job {s['job']}, expected about {s['eta']})" if s["job"] else ""))
            st_txt.append(t)
        when = f", written {rep_items['written']}," if rep_items["written"] else ""
        rel = str(T.relative_to(D)) if T.is_relative_to(D) else str(T)
        frozen = (f" B2 is now rewriting `tables/` with the review's corrections, so this section reads the interim "
                  f"version as B2 froze it in `{FROZEN}/`." if FROZEN else
                  (f" Tables read from `{rel}/`." if rel != "tables" else ""))
        parts.append("::: {.caveat}\n**Interim.** This section is built from B2's interim hand-back"
                     f"{when} and its table states (`{rel}/README.md`): {'; '.join(st_txt)}. Classes still "
                     "running are shown as awaiting result and counted nowhere." + frozen + " The section is rebuilt "
                     "from B2's corrected tables when they are handed back.\n:::")
    box = review_box(v, xt, RV, rep_items, V)
    if box:
        parts.append(box)
    fl = [f"In {POOL_LONG[p]}, {V[f'n_classes_{p}']} cell types could be tested"
          f"{' so far' if states[p]['pending'] else ''} ({V[f'donors_{p}']}); genes at FDR < 0.05: "
          f"{V[f'full_list_{p}']}." for p in pools]
    parts.append("**The finding being tested.** For each cell type, the genes that differ between AD and control "
                 "donors in the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a "
                 "covariate, AD against control, GSE327289 restricted to its shared sequencing batch (B2 "
                 "`methods.md`). " + " ".join(fl)
                 + (" The 'microglial cell' class mixes microglia with GSE327289's perivascular macrophages "
                    "(review box)." if (v["mark"] == "†").any() else ""))
    if ("fig", "de-full") in NUMBERS:
        parts += ["{{fig:de-full}} shows them by direction.", "{{insert:fig:de-full}}"]
    b2m = v[v["verdict_r"] == "matters"]
    shown_m = v[v["vrep"] == "matters"]
    n_tests = sum(int(V[f"n_rows_{p}"]) for p in pools)
    so_far = " so far" if any_partial else ""
    grp = {}
    for p, f, c, mk in zip(b2m["pool"], b2m["fid"], b2m["class"], b2m["mark"]):
        grp.setdefault((f, c, mk), []).append(POOL_LONG[p])
    m_list = words_list([(f"{mk} " if mk else "") + (f"{short(c)} without {f.split(':', 1)[1]}" if f.startswith("study:")
                                                     else f"{flag_label(f)} for {short(c)}")
                         + (" in both pools" if len(ps) == len(pools) > 1 else f" in {words_list(ps)}")
                         for (f, c, mk), ps in sorted(grp.items(), key=lambda kv: (flag_key(kv[0][0]),
                                                                                   cls_key(kv[0][1])))])
    lead = (f"**Does it hold in each half?** Of the {n_tests} tests of a flag in a cell type{so_far} (each study left "
            f"out counts as a flag), ")
    if not len(b2m):
        lead += "none meets both criteria of B2's rule."
    else:
        lead += (f"B2's rule gives {count_words(len(b2m), chr(39) + 'matters' + chr(39) + ' verdict')}"
                 + (", all from leaving out a study" if (b2m["flag"] == "study").all() and len(b2m) > 1 else "")
                 + f" ({m_list}).")
        if len(shown_m) == 0 and (b2m["mark"] != "").all():
            lead += " After the independent review, none stands as an effect of a flag."
        elif len(shown_m):
            lead += f" {count_words(len(shown_m), 'stands', 'stand')} after the review, provisionally."
    if not len(v[(v["vrep"] == "matters") & (v["flag"] != "study")]):
        lead += f" No donor or library flag matters detectably anywhere it can be tested{so_far}."

    def nw(k, p):
        return NUMBER_WORDS.get(int(V[f"{k}_{p}"]), V[f"{k}_{p}"])
    counts = []
    for p in pools:
        nm = int(V[f"n_matters_{p}"])
        t = (f"In {POOL_LONG[p]}, as shown here: "
             f"{'none matters' if nm == 0 else nw('n_matters', p) + (' matters' if nm == 1 else ' matter')}, "
             f"{nw('n_nde', p)} show no detectable effect, "
             f"{nw('n_ns', p)} are not separable from study and {nw('n_na', p)} are not assessable"
             + (f" ({nw('n_marked', p)} of them by the review)" if V[f"n_marked_{p}"] != "0" else "")
             + f"; if no flag mattered, about {V[f'exp_a_{p}']} of its {V[f'n_decided_{p}']} tested rows would meet "
               f"the replication criterion by chance.")
        counts.append(t)
    ab = [f"{V[f'ab_range_{p}']} in {POOL_LONG[p]}" for p in pools if V.d.get(f"ab_n_{p}", "0") != "0"]
    if ab:
        n_low = sum(int(V[f"ab_n_low_{p}"]) for p in pools)
        counts.append(f"The two halves of a flag, compared with each other (the comparison the review recommends), "
                      f"agree with r {' and '.join(ab)}; agreement falls below its permutation null in "
                      + (count_words(n_low, "pair") + " (" + "; ".join(V[f"ab_low_{p}"] for p in pools
                                                                     if V[f"ab_low_{p}"] != "none") + ")"
                         if n_low else "no pair")
                      + (", none of them with an interaction beyond its null." if n_low and
                         sum(int(V[f"ab_n_low_crit_b_{p}"]) for p in pools) == 0 else
                         f", {sum(int(V[f'ab_n_low_crit_b_{p}']) for p in pools)} of them with an interaction beyond "
                         f"its null." if n_low else "."))
    parts.append(lead + " " + " ".join(counts))
    for p in pools:
        parts.append(pool_paragraph(v, xt, p, states, rep_items, RV, V))
    unmarked = shown_m[shown_m["flag"] == "study"]
    if len(unmarked):
        parts.append("**Provisional.** Leaving out a study removes its sort, its region and its sequencing depth "
                     "together, so which of these, or which other difference of its donors, is responsible for a "
                     "'matters' verdict on a study cannot be told apart (B2 `report.md`, section 4).")
    mx = [(float(V[f"perm_q95_max_{p}"]), V[f"perm_q95_max_where_{p}"], p) for p in pools
          if f"perm_q95_max_{p}" in V.d]
    cal = "relabelled data give many nominal interaction genes"
    if mx:
        top = max(mx)
        cal += (f" (the permutation 95th percentile reaches {qfmt(top[0])} genes, for {top[1]} in "
                f"{POOL_LONG[top[2]]})")
    exists = " and ".join(f"{V[f'n_study_pseudo_{p}']} of the {V[f'n_study_tested_{p}']} tested study rows in "
                          f"{POOL_LONG[p]}" for p in pools)
    parts.append(
        "**Calibrating the test of a study.** Study labels cannot be permuted within studies, so the test of a study "
        f"against the rest has no permutation null. Because {cal}, B2 added a pseudo-study null after its first "
        "results, as a check: 100 random groups with the left-out study's numbers of AD and control donors, drawn "
        "from the other studies and tested the same way. On study rows, `int_perm_q95` and `int_p_nsig` hold it. It "
        f"exists for {exists}; where none could be drawn, the study is larger than the donors outside it. B2's rule "
        "for a study is unchanged (criterion (b): at least one interaction gene); the review recommends putting the "
        "null into the rule, with 'not assessable' where it cannot be drawn, which B2 is doing.")
    if V.d.get("batch_available") == "yes" and "batch_changed_exc" in V.d:
        s = ("**What restricting GSE327289 to one batch changed.** B1 found that all of GSE327289's AD donors were "
             "sequenced in one batch and some of its controls in both, so B2's primary runs keep only that shared "
             "batch (no donor lost), with the earlier runs kept as 'unrestricted' "
             "(`tables/batch_restriction_effect.tsv`); the review finds the restriction sound. "
             f"In excGSE263468 the number of genes at FDR < 0.05 changed in "
             f"{count_words(int(V['batch_n_changed_exc']), 'class', 'classes')} ({V['batch_changed_exc']}) and in "
             f"none of the other {NUMBER_WORDS.get(int(V['batch_n_same_exc']), V['batch_n_same_exc'])}; the log fold "
             f"changes of the classes that changed still correlate {V['batch_r_min_exc']} or more.")
        if V.d.get("batch_matters_exc", "none") != "none":
            s += f" The GSE327289 heterogeneity B2's rule flagged fell: {V['batch_matters_exc']}."
        if "batch_changed_all" in V.d:
            s += (f" In ALL{' (the classes in so far)' if states['all']['pending'] else ''}, genes at FDR < 0.05: "
                  f"{V['batch_changed_all']}. No ALL verdict is compared: B2 marks its unrestricted ALL runs partial "
                  f"and not to be used for results.")
        parts.append(s)
    parts.append(
        "**Amendments to the rule.** For chemistry, region and sort in ALL, a half is a donor's libraries at one "
        "level, with fewer nuclei than the whole donors from which random subsets are drawn; B2 amended criterion (a) "
        "for these flags, in `methods.md` before the full runs, to use the flag swapped within donor. The interaction "
        "for these flags is a paired test on within-donor differences, which needs at least "
        f"{NUMBER_WORDS[MIN_DONORS]} AD and {NUMBER_WORDS[MIN_DONORS]} control donors with both levels; it replaced a "
        "first version whose null was invalid, before any verdict was read, though that version's counts were "
        "already on disk (B2 `methods.md`, `actions_reasons_log.txt`; review).")
    check = ("The verdicts were recomputed for this report from B2's numbers with B2's rule and agree in every row."
             if V["n_rule_mismatch"] == "0" and V["n_crit_mismatch"] == "0" and V["n_null_mismatch"] == "0" else
             f"**Check:** recomputing the verdicts from B2's numbers with B2's rule disagrees with B2's table in the "
             f"verdict of {count_words(int(V['n_rule_mismatch']), 'row')} ({V['rule_mismatches']}), in the criteria "
             f"of {count_words(int(V['n_crit_mismatch']), 'row')} and in the null used in "
             f"{count_words(int(V['n_null_mismatch']), 'row')}; B2's verdicts are shown, and the disagreement has "
             f"been reported to B2.")
    parts.append(check)
    figs = {"de-verdicts": "{{fig:de-verdicts}} shows every verdict, with the review's reclassifications marked; the "
                           "rows behind it, with donors, the criteria met and the halves' agreement with each other, "
                           "are in {{tab:de-headline}}.",
            "de-replication": "Criterion (a), each half against the full data and random donor subsets of the same "
                              "size, is in {{fig:de-replication}}; as the review box says, it mostly measures how much "
                              "of the data a half holds, and the halves' agreement with each other is the independent "
                              "comparison.",
            "de-interaction": "Criterion (b), the direct test of whether the AD effect differs between the halves or "
                              "between a study and the rest, is in {{fig:de-interaction}}."}
    order = sorted([k for k in figs if ("fig", k) in NUMBERS], key=lambda k: NUMBERS[("fig", k)])
    tab_done = False
    for k in order:
        parts += [figs[k], "{{insert:fig:" + k + "}}"]
        if k == "de-verdicts":
            parts.append("{{insert:tab:de-headline}}")
            tab_done = True
    if not tab_done:
        parts.insert(len(parts) - 2 * len(order), "{{insert:tab:de-headline}}")
    parts.append(
        "**Caveats specific to this analysis.**\n\n"
        "- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is "
        "blind. Only one team's labels were used, and its 'microglial cell' class includes perivascular macrophages.\n"
        "- The random subsets of criterion (a) match each half's numbers of AD and control donors, not their "
        "studies; B2's study-matched permutations, which do, are its secondary null (in its tables).\n"
        "- P values come from 100 draws or permutations (resolution about 0.01) and are not corrected across the "
        f"{sum(int(V[f'n_decided_{p}']) for p in pools)} tested rows.\n"
        "- Most interactions rest on cells of three to five donors, so 'no detectable effect' means no large "
        "modification (review).\n"
        "- A flag that is not separable or not assessable is untested, not robust; in excGSE263468 that is most "
        "flags other than sex.\n"
        + ("- Interim: classes still running are absent from every count above.\n" if any_partial else ""))
    return "\n\n".join(parts) + "\n"


# ------------------------------------------------------------------------------------------------ outputs
def write_verdicts(v, pools, states):
    """Per pool and flag, the summary category for the report's flag-by-finding matrix, on the verdicts shown
    (B2's, with the review's reclassifications)."""
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool].copy()
        x["base"] = x["fid"].map(flag_base)
        npend = len(states[pool]["pending"])
        for flag in [f for f in S.FLAG_ORDER if f in set(x["base"])]:
            g = x[x["base"] == flag]
            cats = Counter(g["vrep"])
            npart = int((g["one"] != "").sum())
            n_nde = cats.get("no detectable effect", 0)
            unit = ("leave-out" if n_nde == 1 else "leave-outs") if flag == "study" else \
                ("class" if n_nde == 1 else "classes")
            if cats.get("matters"):
                cat = "matters"
                m = g[g["vrep"] == "matters"]
                detail = "for " + words_list(sorted({short(c) + (f" without {s}" if s else "")
                                                     for c, s in zip(m["class"], m["study"])})) + "; provisional"
            elif n_nde:
                cat = "no detectable effect"
                detail = f"{n_nde} {unit} tested" + (f"; 1 crit. in {npart}" if npart else "")
            else:
                ns, na = cats.get("not separable", 0), cats.get("not assessable", 0)
                cat = "not separable" if ns >= na else "not assessable"
                detail = "split along study lines" if cat == "not separable" else \
                    f"< {MIN_DONORS} donors of a condition in a half"
            mk = g[g["mark"] != ""]
            if len(mk):
                detail += "; " + "; ".join(
                    f"{r['mark']} {short(r['class'])}{' without ' + r['study'] if r['study'] else ''}: "
                    f"{r['rev_short']} (B2's rule: {r['verdict_r']}; review)" for _, r in mk.iterrows())
            if npend:
                detail += f"; {npend} {'class' if npend == 1 else 'classes'} awaiting"
            rows.append({"analysis": KEY, "pool": POOL_LONG[pool], "flag": flag, "flag_detail": flag, "category": cat,
                         "detail": detail, "partial": npart})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


def write_plotdata():
    out = build_root() / "plotdata"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(PLOT).to_csv(out / "s6.tsv", sep="\t", index=False)


def main():
    V = Values("s6")
    pools = pools_present()
    if not included(KEY) or not pools:
        if included(KEY):
            print(f"s6_de.py: B2 is marked included but its tables are missing in {T}; section 6 stays pending",
                  file=sys.stderr)
        frag("s6_body", pending_block(KEY))
        V["status"] = "pending"
        V.write()
        return
    states = b2_states()
    STATES_CACHE.update(states)
    rep_items = b2_report_items()
    RV = review_items()
    v, it, full, xt = load(pools, states)
    v = apply_review(v, RV)
    v = check(v, V)
    rep = half_records(v)
    values(v, full, xt, pools, states, rep, V)
    batch_values(v, V)
    headline_table(v, pools, states, RV)
    full_table_appendix(v, pools, states, RV)
    fig_full(full, pools, states)
    fig_verdicts(v, pools, states, RV)
    fig_replication(v, pools, states, V, RV)
    fig_interaction(v, pools, states, V, RV)
    write_verdicts(v, pools, states)
    write_plotdata()
    V["status"] = "included"
    V["review"] = "yes" if RV.get("present") else "no"
    V["review_marked"] = words_list([f"{r['mark']} {POOL_LONG[r['pool']]} {flag_label(r['fid'])} {short(r['class'])}"
                                     for _, r in v[v["mark"] != ""].iterrows()])
    frag("s6_body", body(v, xt, pools, states, rep_items, RV, V))
    V["n_warnings"] = str(len(WARN))
    V.write()


if __name__ == "__main__":
    main()
