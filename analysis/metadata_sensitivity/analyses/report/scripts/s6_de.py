"""Section 6, differential expression (B2): does each cell type's AD-against-control differential expression hold
in each half of each flag?

Reads B2's tables, version 2 (analyses/metadata_sensitivity_de/tables/, or the folder analyses.json names), written
by B2's scripts/05_summarise.py version 2, 07_compare_batch.py and 08_paired_composition_check.py:
  verdicts_<pool>.tsv      one row per class and flag (or class and study left out): donors per half; the halves'
                           agreement with each other (r_AB) against within-study relabelling, criterion (a); the
                           interaction with its null's mean and 95th percentile, P and SAM-style FDR, criterion (b)
                           (study rows: the pseudo-study null, added after B2's first results); each subset against
                           the full data (description only); null_false_matters, reason, verdict
  full_de_<pool>.tsv       the full-data fit per class, with its largest study's share of counts
  interactions_<pool>.tsv  the interaction per class and flag (estimable, π1 null)
  crosstabs_<pool>.tsv     units per class, flag, study, condition and level
  paired_composition_check_all.tsv  Drop-seq share and depth of the paired GSE263468 units (ALL's library flags)
  batch_restriction_effect.tsv      the GSE327289 batch restriction against the unrestricted fits
  README.md                B2's state of its tables
and B2's report.md and methods.md (section 6b) for its own wording of what version 2 changed, and the independent
review (analyses/review/B2_de_review.md) for its verdict. B2's verdicts are recomputed here with B2's version 2
rule and any disagreement is reported, not overridden. Classes B2 marks pending are shown as awaiting result.
Writes table 6.1, figures 6.1-6.4, table A.x (de-full-table), values s6.*, the section body (frag s6_body),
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
from rcommon import (ANALYSES, ANALYSES_META, MIN_DONORS, NUMBER_WORDS, NUMBERS, PKG, TEST_DATA, Values,
                     analysis_dir, build_root, f_int, f_num, f_p, f_range, fig_block, figures_dir, file_stem, frag,
                     included, pending_block, read_tsv, table_block, tables_of, test_mode, words_list)

KEY = "B2"
FOLDER = "metadata_sensitivity_de"
D = (TEST_DATA / "s6") if test_mode() else analysis_dir(FOLDER)
# the verdict-table columns this script reads (B2's 05_summarise.py, version 2)
READS = {"contrast", "r_AB", "r_AB_null_q05", "p_r_AB", "int_nsig", "int_null_mean", "int_null_q95", "int_p",
         "sam_fdr", "crit_a", "crit_b", "verdict", "reason"}


def _readable(tdir):
    f = tdir / "verdicts_exc.tsv"
    if not f.exists():
        return False
    with open(f) as fh:
        return READS <= set(fh.readline().rstrip("\n").split("\t"))


def choose_tables():
    """B2's tables to read: the folder analyses.json pins; else tables/, if its format is one this script reads;
    else the newest version under superseded/ that it reads, said in the text."""
    if test_mode():
        return D / "tables", ""
    pinned = ANALYSES_META[KEY].get("tables") or "tables"
    t = tables_of(KEY)
    if pinned != "tables" or _readable(t):
        if not _readable(t):
            print(f"s6_de.py: WARNING the tables analyses.json pins for B2 ({pinned}) are not in the format this "
                  f"script reads (B2 version 2)", file=sys.stderr)
        return t, ""
    for f in sorted((D / "superseded").glob("*/tables"), key=lambda p: p.stat().st_mtime, reverse=True):
        if _readable(f):
            print(f"s6_de.py: WARNING B2's tables/ are not in a format this script reads; reading {f.relative_to(D)}",
                  file=sys.stderr)
            return f, str(f.parent.relative_to(D))
    return t, ""


T, FROZEN = choose_tables()
REPORT_MD = T.parent / "report.md" if (T.parent / "report.md").exists() else D / "report.md"
METHODS_MD = T.parent / "methods.md" if (T.parent / "methods.md").exists() else D / "methods.md"
README = T / "README.md"
BATCH = T / "batch_restriction_effect.tsv"
PAIRED = T / "paired_composition_check_all.tsv"
REVIEW = (TEST_DATA / "s6" / "review" / "B2_de_review.md") if test_mode() else ANALYSES / "review" / "B2_de_review.md"
REVIEW_CHECKS = REVIEW.parent / "B2_checks"
REVIEW_REL = "analyses/review/B2_de_review.md"
# a dispatched follow-up check of B2's version 2 (the orchestrator's prompt), until the review carries an addendum
FOLLOW_UP = (TEST_DATA / "s6" / "review") if test_mode() else PKG / "docs" / "prompts" / "track-b" / "dispatched"
POOLS = ["exc", "all"]
POOL_LONG = {"exc": "excGSE263468", "all": "ALL"}
KINDS = ["verdicts", "full_de", "subsets", "interactions", "crosstabs"]
P = {(k, p): T / f"{k}_{p}.tsv" for k in KINDS for p in POOLS}

ALPHA = 0.05
LIB_FLAGS = {"chemistry", "region", "sort"}
CONFOUNDED_ALL = {"chemistry", "region"}  # B2 version 2: technical confounds inside GSE263468 donors (methods 6b)
DECIDED = ["matters", "no detectable effect"]
PVM = "perivascular macrophage (GSE327289)"
CLASS_ORDER = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
               "oligodendrocyte precursor cell", "microglial cell", PVM, "endothelial cell", "pericyte", "fibroblast",
               "T cell", "smooth muscle cell", "ependymal cell"]
CLS_SHORT = {"glutamatergic neuron": "Glutamatergic", "GABAergic interneuron": "GABAergic", "astrocyte": "Astrocyte",
             "oligodendrocyte": "Oligodendrocyte", "oligodendrocyte precursor cell": "OPC",
             "microglial cell": "Microglia", PVM: "PVM (GSE327289)", "endothelial cell": "Endothelial",
             "pericyte": "Pericyte", "fibroblast": "Fibroblast", "T cell": "T cell (+NK)",
             "smooth muscle cell": "Smooth muscle", "ependymal cell": "Ependymal"}
CLS_PLURAL = {"glutamatergic neuron": "glutamatergic neurons", "GABAergic interneuron": "GABAergic neurons",
              "astrocyte": "astrocytes", "oligodendrocyte": "oligodendrocytes", "oligodendrocyte precursor cell": "OPCs",
              "microglial cell": "microglia", PVM: "GSE327289's perivascular macrophages",
              "endothelial cell": "endothelial cells", "pericyte": "pericytes", "fibroblast": "fibroblasts",
              "T cell": "T cells", "smooth muscle cell": "smooth muscle cells", "ependymal cell": "ependymal cells"}
CLS_ALIAS = {**{c.lower(): c for c in CLASS_ORDER}, **{v.lower(): k for k, v in CLS_SHORT.items()},
             "opc": "oligodendrocyte precursor cell", "opcs": "oligodendrocyte precursor cell",
             "glutamatergic": "glutamatergic neuron", "inhibitory neuron": "GABAergic interneuron",
             "microglial": "microglial cell", "microglia": "microglial cell"}
POOL_MARKER = {"exc": "o", "all": "s"}
POOL_OFFSET = {"exc": -0.18, "all": 0.18}
VCOLS = ["pool", "class", "flag", "contrast", "AD_A", "C_A", "AD_B", "C_B", "int_method", "r_full_A", "null_med_A",
         "p_size_A", "p_study_A", "r_full_B", "null_med_B", "p_size_B", "p_study_B", "r_AB", "r_AB_null_q05", "p_r_AB",
         "int_nsig", "int_null_q95", "int_p", "int_pi1_ref", "int_p_pi1", "n_perm", "int_null_mean",
         "int_null_p_ge1", "sam_fdr", "int_null_median", "sam_fdr_median", "null_false_matters", "crit_a", "crit_b",
         "verdict", "paired_donors", "reason",
         "study_share_of_counts", "null_q05_A", "other_studies_nsig", "int_null", "note"]

PLOT: list[dict] = []
WARN: list[str] = []


def warn(msg):
    WARN.append(msg)
    print(f"s6_de.py: WARNING {msg}", file=sys.stderr)


# ------------------------------------------------------------------------------------------------ helpers
def short(cl):
    return CLS_SHORT.get(cl, str(cl)[:1].upper() + str(cl)[1:])


def plural(cl):
    return CLS_PLURAL.get(cl, f"{cl}s")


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
    """A null quantile or mean: whole numbers as such, others with two decimals (one if 10 or more)."""
    if not fin(x):
        return "NA"
    if abs(x - round(x)) < 1e-9:
        return f_num(x, 0)
    return f_num(x, 1 if abs(x) >= 10 else 2)


def genes(n) -> str:
    k = as_int(n)
    return "NA genes" if k is None else f"{f_int(k)} gene{'' if k == 1 else 's'}"


def count_words(n: int, noun: str, plural_: str | None = None) -> str:
    """'no cases', 'one case', '12 cases' (number words up to ten, as the report's prose)."""
    w = NUMBER_WORDS.get(n, f_int(n))
    return f"{w} {noun if n == 1 else (plural_ or noun + 's')}"


def nword(n: int) -> str:
    return NUMBER_WORDS.get(n, f_int(n))


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]


def rng_int(values) -> str:
    v = [int(round(float(x))) for x in values if fin(x)]
    if not v:
        return "–"
    lo, hi = min(v), max(v)
    return str(lo) if lo == hi else f"{lo}–{hi}"


def at_chance(r) -> bool:
    """B2 marks a 'matters' call as chance level in its note (review follow-up)."""
    return str(r["note"]).lower().startswith("chance level")


def poisson_sf(n: int, mu: float) -> float:
    """P(N >= n) for N ~ Poisson(mu)."""
    if n <= 0:
        return 1.0
    term, cdf = np.exp(-mu), 0.0
    for k in range(n):
        cdf += term
        term *= mu / (k + 1)
    return max(0.0, 1.0 - cdf)


def pct_range(values) -> str:
    v = [abs(float(x)) * 100 for x in values if fin(x)]
    lo, hi = int(round(min(v))), int(round(max(v)))
    return f"{lo}" if lo == hi else f"{lo}–{hi}"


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


def find(text, pat, default=None):
    """A phrase from B2's or the reviewer's prose (no table behind it); None, with a warning, if it is gone."""
    m = re.search(pat, text or "", flags=re.S)
    if not m:
        warn(f"pattern not found in the prose read: {pat[:60]}")
        return default
    return m.groups() if len(m.groups()) > 1 else m.group(1)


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
    """B2's state of each pool's tables, from its tables/README.md: a whole-README 'All are **final**', or a state
    per pool's row (final, partial, with the classes still pending). Without a README, tables present are final."""
    st = {p: {"state": "final" if tables_present(p) else "pending", "pending": [], "job": "", "eta": ""}
          for p in POOLS}
    if not README.exists():
        return st
    text = README.read_text()
    if re.search(r"All are \*\*final\*\*|nothing is pending", text):
        return st
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        for p in POOLS:
            if f"`verdicts_{p}.tsv`" not in cells[0]:
                continue
            m = re.search(r"\*\*(final|partial|pending|interim)\*\*", " ".join(cells[1:]), flags=re.I)
            if m:
                st[p]["state"] = m.group(1).lower()
            pend = re.search(r"\*\*([^*]+?)\s+pending\*\*", " ".join(cells[1:]))
            if pend:
                st[p]["pending"] = parse_classes(pend.group(1))
            j = re.search(r"\((\d{6,}),\s*running;\s*expected about ([0-9:]+ ?UTC)\)", " ".join(cells[1:]))
            if j:
                st[p]["job"], st[p]["eta"] = j.group(1), j.group(2)
    return st


def b2_prose():
    """What B2's report.md and methods.md say in words: its version and state, its reply to the review, what it
    did not do, and the reading of 'does not matter detectably'."""
    rep = REPORT_MD.read_text() if REPORT_MD.exists() else ""
    met = METHODS_MD.read_text() if METHODS_MD.exists() else ""
    first = next((ln for ln in rep.splitlines() if ln.startswith("#")), "")
    out = {"interim": "interim" in first.lower(), "text": rep}
    v = re.search(r"\*\*Version (\d+), ([0-9:]+ UTC): (\w+)\.\*\*", rep)
    out["version"] = v.groups() if v else None
    out["agree"] = find(rep, r"I agree with all (\w+) findings")
    out["not_done"] = find(rep, r"\*\*Not done\*\*[^:]*:\s*(.+?)\.\s")
    out["power"] = find(rep, r"no large modification detectable with ([^*]+?) donors per cell")

    out["has_6b"] = "## 6b" in met
    return out


def review_state():
    R = {"present": REVIEW.exists()}
    if not R["present"]:
        return R
    text = REVIEW.read_text()
    R["verdict"] = find(text, r"\*\*(Sound[^*]+?)\.\*\*")
    add = re.search(r"^#+ .*(?:[Aa]ddendum|version 2).*$", text, flags=re.M)
    R["addendum"] = add.group(0).lstrip("# ").strip() if add else ""
    R["follow_up"] = bool(list(FOLLOW_UP.glob("*check-b2-version-2*"))) if FOLLOW_UP.exists() else False
    R["opp"] = find(text, r"For (\d+) of the (\d+) exc interaction genes, the AD effect in GSE327289 has the opposite")
    fu = text[text.find("## Addendum"):] if "## Addendum" in text else ""
    R["fu_verdict"] = find(fu, r"### Verdict on version 2\s*\n\s*\*\*(\w+)\.\*\*") if fu else None
    R["fu_no_change"] = bool(re.search(r"No verdict changes", fu))
    R["pvm_fdr"] = find(fu, r"All 6 genes have FDR (0\.\d+)–(0\.\d+)") if fu else None
    R["pvm_adjusted"] = bool(re.search(r"Adjusted for the score, none of the 6 stays at FDR < 0\.05", fu))
    R["pvm_lyve1"] = bool(re.search(r"keep LYVE1 alone", fu))
    R["opc_all"] = find(fu, r"In ALL, (\d+) of the (\d+) single-library drops give 0 genes") if fu else None
    R["shared_donors"] = bool(re.search(r"The two pools are not independent", fu))
    chem = REVIEW_CHECKS / "out_r3b_chem_indep.txt"
    if chem.exists():
        rs = [float(x) for x in re.findall(r"FDR<0\.05 genes ([\d.]+)", chem.read_text())]
        R["chem_r"] = (min(rs), max(rs)) if rs else None
    return R


# ------------------------------------------------------------------------------------------------ load and check
def read_verdicts(path, pool):
    v = read_tsv(path)
    v["pool"] = pool
    for c in VCOLS:
        if c not in v.columns:
            v[c] = np.nan
    for c in ["note", "reason", "int_null", "int_method", "other_studies_nsig"]:
        v[c] = v[c].astype(object).where(v[c].notna(), "").astype(str)
    v["paired_donors"] = v["paired_donors"].map(lambda x: x if isinstance(x, str) else "")
    v["fid"] = [f"study:{str(c).replace('leave out ', '').strip()}" if f == "study" else f
                for f, c in zip(v["flag"], v["contrast"])]
    return v


def load(pools, states):
    vs, its, fulls, xts = [], [], [], []
    for pool in pools:
        pend = set(states[pool]["pending"])
        v = read_verdicts(P[("verdicts", pool)], pool)
        if pend & set(v["class"]):
            warn(f"{POOL_LONG[pool]}: B2 lists {sorted(pend & set(v['class']))} as pending but its verdict table has "
                 f"rows for them; shown as pending, as B2's state says")
        vs.append(v[~v["class"].isin(pend)])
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
    v["one"] = ""
    nde = v["verdict_r"] == "no detectable effect"
    v.loc[nde & v["crit_a"] & ~v["crit_b"], "one"] = "a"
    v.loc[nde & v["crit_b"] & ~v["crit_a"], "one"] = "b"
    v["lev_A"] = [levels_of(c)[0] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    v["lev_B"] = [levels_of(c)[1] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    itf = it[it["flag"] != "study"].copy()
    itf["estimable_b"] = itf["estimable"].map(as_bool)
    keep = ["pool", "class", "flag", "estimable_b"] + [c for c in ["perm_pi1_ref_q95"] if c in it.columns]
    v = v.merge(itf[keep], on=["pool", "class", "flag"], how="left")
    if "perm_pi1_ref_q95" not in v.columns:
        v["perm_pi1_ref_q95"] = np.nan
    v["study"] = [f.split(":", 1)[1] if f.startswith("study:") else "" for f in v["fid"]]
    v["pseudo"] = (v["flag"] == "study") & v["int_null"].str.startswith("pseudo") & v["int_null_q95"].map(fin)
    v = v.sort_values(["pool", "fid", "class"], key=lambda s: s.map(
        {"pool": lambda x: POOLS.index(x), "fid": flag_key, "class": cls_key}[s.name])).reset_index(drop=True)
    return v, it, full, xt


def rule(r):
    """B2's version 2 rule (methods.md section 6b), applied to B2's numbers: (verdict, a, b)."""
    if r["flag"] == "study":
        if not (fin(r["AD_A"]) and r["AD_A"] >= MIN_DONORS and fin(r["C_A"]) and r["C_A"] >= MIN_DONORS):
            return "not assessable", False, False
        if not r["pseudo"]:
            return "not assessable", False, False
        b = fin(r["int_p"]) and r["int_p"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1
        return ("matters" if b else "no detectable effect"), False, bool(b)
    cnt = [r["AD_A"], r["C_A"], r["AD_B"], r["C_B"]]
    if not all(fin(x) and x >= MIN_DONORS for x in cnt):
        return "not assessable", False, False
    pr = paired(r["paired_donors"])
    if pr is not None and min(pr) < MIN_DONORS:
        return "not assessable", False, False
    est = r.get("estimable_b")
    if est is not None and not (isinstance(est, float) and np.isnan(est)) and not bool(est):
        return "not separable", False, False
    if r["pool"] == "all" and r["flag"] in CONFOUNDED_ALL:
        return "not separable", False, False
    a = fin(r["p_r_AB"]) and r["p_r_AB"] < ALPHA
    b = bool((fin(r["int_p"]) and r["int_p"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1)
             or (fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA))
    return ("matters" if a and b else "no detectable effect"), bool(a), bool(b)


def check(v, V):
    out = [rule(r) for _, r in v.iterrows()]
    v["verdict_check"] = [o[0] for o in out]
    mism = v[v["verdict_check"] != v["verdict_r"]]
    two = v["verdict_r"].isin(DECIDED) & (v["flag"] != "study")
    crit = v[two & ((v["crit_a"] != [o[1] for o in out]) | (v["crit_b"] != [o[2] for o in out]))]
    V["n_rule_mismatch"] = str(len(mism))
    V["n_crit_mismatch"] = str(len(crit))
    V["rule_mismatches"] = words_list([f"{POOL_LONG[r.pool]} {flag_label(r.fid)} {short(r['class'])} (B2: "
                                       f"{r.verdict_r}; rule: {r.verdict_check})" for _, r in mism.iterrows()])
    for what, x in [("verdict", mism), ("criteria", crit)]:
        if len(x):
            warn(f"{len(x)} {what} disagreement(s) between B2's table and its version 2 rule:\n"
                 + x[["pool", "class", "fid", "verdict", "verdict_check"]].to_string(index=False))
    return v


def chance(v, pool):
    """Expected false 'matters' verdicts if no flag mattered (B2 methods 6b): two-level rows, the sum of each row's
    own chance (null_false_matters); study rows, the same where B2 gives it (review follow-up), else 0.05 per decided
    row, an upper bound."""
    x = v[(v["pool"] == pool) & v["verdict_r"].isin(DECIDED)]
    two = x[x["flag"] != "study"]
    st = x[x["flag"] == "study"]
    own = len(st) and st["null_false_matters"].notna().all()  # B2's own per-row chance (review follow-up)
    return {"exp_two": float(two["null_false_matters"].fillna(0).sum()), "n_two": len(two),
            "obs_two": int((two["verdict_r"] == "matters").sum()),
            "exp_study": float(st["null_false_matters"].sum()) if own else ALPHA * len(st),
            "exp_study_bound": ALPHA * len(st), "study_own": bool(own),
            "n_study": len(st), "obs_study": int((st["verdict_r"] == "matters").sum())}


# ------------------------------------------------------------------------------------------------ table 6.1
def reason_short(r):
    s = str(r["reason"])
    if s.startswith("not separable ("):
        return "technical confound: " + ("Drop-seq against 10x v2" if r["flag"] == "chemistry" else
                                         "Drop-seq share differs in the controls" if r["flag"] == "region" else
                                         "see B2")
    return {"fewer than 3 donors of a condition in a level": f"< {MIN_DONORS} donors of a condition in a half",
            "fewer than 3 donors of a condition in a level (or with both levels)":
                f"< {MIN_DONORS} donors of a condition in a half, or with both levels",
            "flag constant within every study holding both conditions": "constant within studies",
            "fewer than 3 donors of a condition without the study": f"< {MIN_DONORS} donors without the study",
            }.get(s, "no pseudo-study null" if s.startswith("no pseudo-study null") else s)


def halves_cell(g):
    r0 = g.iloc[0]
    if r0["flag"] == "study":
        return f"without it {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}"
    s = (f"{half_label(r0['lev_A'])} {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}; "
         f"{half_label(r0['lev_B'])} {rng_int(g['AD_B'])}/{rng_int(g['C_B'])}")
    pr = [p for p in (paired(x) for x in g["paired_donors"]) if p]
    if pr:
        s += f"; with both levels {rng_int([p[0] for p in pr])}/{rng_int([p[1] for p in pr])}"
    return s


def verdict_cell(g, n_pending=0):
    n = len(g)
    parts = []
    for cat in ["matters", "no detectable effect", "not separable", "not assessable"]:
        x = g[g["verdict_r"] == cat]
        if not len(x):
            continue
        if cat == "matters":
            ch_ = x.apply(at_chance, axis=1)
            if ch_.any():
                parts.append(f"matters‡ for {words_list([short(c) for c in x[ch_]['class']])} (chance level, carried by "
                             f"one control library)")
            if (~ch_).any():
                parts.append(f"matters for {words_list([short(c) for c in x[~ch_]['class']])}")
            continue
        why = ""
        if cat in ("not separable", "not assessable"):
            rs = list(dict.fromkeys(reason_short(r) for _, r in x.iterrows()))
            rs = [a for a in rs if not any(b != a and b.startswith(a) for b in rs)]
            why = "; " + " / ".join(rs) if rs else ""
        if len(x) == n and not n_pending:
            parts.append(f"{cat} ({'the one class' if n == 1 else f'all {n} classes'}{why})")
        else:
            parts.append(f"{cat} ({len(x)} {'class' if len(x) == 1 else 'classes'}{why})")
    if n_pending:
        parts.append(f"awaiting result ({n_pending} {'class' if n_pending == 1 else 'classes'})")
    return "; ".join(parts)


def crit_a_text(r, name=True):
    who = f"{short(r['class'])} " if name else ""
    return (f"{who}(r_AB {f_num(r['r_AB'])}, relabelled 5th pct {f_num(r['r_AB_null_q05'])}, "
            f"P {f_p(r['p_r_AB'])})")


def null_text(r):
    """An interaction count with its null: mean, 95th percentile, P, SAM-style FDR."""
    if r["flag"] == "study" and not r["pseudo"]:
        return f"{genes(r['int_nsig'])}; no pseudo-study null"
    kind = "post hoc pseudo-study null" if r["flag"] == "study" else "relabelling null"
    med = f", median {qfmt(r['int_null_median'])}" if fin(r["int_null_median"]) else ""
    s = (f"{genes(r['int_nsig'])}; {kind} mean {qfmt(r['int_null_mean'])}{med}, 95th pct {qfmt(r['int_null_q95'])}"
         + (f", ≥ 1 gene in {int(round(r['int_null_p_ge1'] * 100))}% of draws" if fin(r['int_null_p_ge1']) else "")
         + f", P {f_p(r['int_p'])}")
    if fin(r["sam_fdr"]):
        s += f"; {sam_text(r)}"
    return s


def sam_text(r):
    """The SAM-style FDR, a warning used in no verdict: capped at 1, with the median-based value beside it."""
    v = f"1 (capped)" if r["sam_fdr"] >= 1 else f_num(r["sam_fdr"])
    return f"SAM FDR {v}" + (f", by the null median {qfmt(r['sam_fdr_median'])}" if fin(r["sam_fdr_median"]) else "")


def crit_b_text(r, name=True):
    who = f"{short(r['class'])} " if name else ""
    bits = []
    if r["flag"] == "study":
        bits.append(null_text(r))
        if r["other_studies_nsig"]:
            bits.append(f"other studies {r['other_studies_nsig'].replace(';', ',')}")
    else:
        pr = paired(r["paired_donors"])
        if pr:
            bits.append(f"paired test, {pr[0]} AD and {pr[1]} control donors")
        if fin(r["int_p"]) and r["int_p"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1:
            bits.append(null_text(r))
        if fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA:
            q = f", permutation 95th pct {f_num(r['perm_pi1_ref_q95'])}" if fin(r.get("perm_pi1_ref_q95")) else ""
            bits.append(f"π1 {f_num(r['int_pi1_ref'])}{q}, P {f_p(r['int_p_pi1'])}")
    return f"{who}({'; '.join(bits)})"


def pool_cell(pool, states):
    s = states[pool]
    if s["state"] == "final":
        return POOL_LONG[pool]
    n = len(s["pending"])
    return f"{POOL_LONG[pool]} ({s['state']}" + (f"; {n} {'class' if n == 1 else 'classes'} pending)" if n else ")")


def rule_note():
    return (f"Verdict rule (B2 version 2, `methods.md` §6b, written after the independent review and so after version "
            f"1's results were known). Matters, for a two-level flag: (a) the two halves, which share no donor, agree "
            f"less with each other than halves relabelled within study and condition (correlation r_AB of their AD "
            f"log fold changes over the full data's reference genes; P < {ALPHA} over 100 relabellings), and (b) the "
            f"flag-by-AD interaction, fitted within studies, has more genes at FDR < 0.05 than relabelled data (with "
            f"at least one) or a larger π1 over the reference genes (P < {ALPHA}). For a study left out: its study-by-"
            f"AD interaction against random pseudo-studies of its numbers of AD and control donors drawn from the "
            f"other studies (P < {ALPHA}, at least one gene); that null was added after B2's first results, so its P "
            f"values are post hoc, and where it cannot be drawn (the study holds more donors than are left outside "
            f"it) the row is not assessable. Not assessable: fewer than {MIN_DONORS} AD or {MIN_DONORS} control "
            f"donors in a half (ALL's library flags: also among donors with both levels). Not separable: the "
            f"interaction cannot be estimated within studies, or (ALL chemistry and region) a technical confound "
            f"inside GSE263468 donors. Interaction counts carry their null's mean, median and 95th percentile, "
            f"because limma's nominal interaction FDR is optimistic here, and a SAM-style FDR (null mean ÷ observed, "
            f"capped at 1, with the null median's version beside it): a warning, used in no verdict, biased low and "
            f"swayed by single draws (review follow-up). How well each "
            f"half reproduces the full data is description only (appendix), as it mostly measures how much of the "
            f"data the half holds. P values from 100 draws (smallest 0.0099); no correction across verdicts. Units: "
            f"donors (GSE138852: pooled libraries) with at least 10 nuclei of the class; GSE327289 restricted to its "
            f"shared sequencing batch; microglia without GSE327289, whose microglia-class nuclei are perivascular "
            f"macrophages (analysed apart). Custom team's labels. ")


def headline_table(v, pools, states):
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool]
        npend = len(states[pool]["pending"])
        for fid in sorted(x["fid"].unique(), key=flag_key):
            g = x[x["fid"] == fid]
            dec = g[g["verdict_r"].isin(DECIDED)]
            r0 = g.iloc[0]
            a = [crit_a_text(r) for _, r in dec.iterrows() if r["crit_a"]]
            b = [crit_b_text(r) for _, r in dec.iterrows() if r["crit_b"]]
            name = flag_label(fid) if fid.startswith("study:") else \
                f"{flag_label(fid)} ({half_label(r0['lev_A'])}; {half_label(r0['lev_B'])})"
            if r0["flag"] in LIB_FLAGS and pool == "all":
                name += ", paired test"
            rows.append({"Pool": pool_cell(pool, states), "Flag (half 1; half 2)": name,
                         "AD/control donors per half (range over classes)": halves_cell(g),
                         "Verdict by cell type": verdict_cell(g, npend),
                         "(a) Halves agree less than relabelled halves": ("; ".join(a) or "–")
                         if r0["flag"] != "study" else "not used for a study",
                         "(b) Interaction beyond its null": "; ".join(b) or "–"})
    t = pd.DataFrame(rows)
    cols = ["pool", "class", "fid", "contrast", "AD_A", "C_A", "AD_B", "C_B", "paired_donors", "int_method", "r_AB",
            "r_AB_null_q05", "p_r_AB", "int_nsig", "int_null_mean", "int_null_q95", "int_p", "sam_fdr", "int_pi1_ref",
            "int_p_pi1", "null_false_matters", "r_full_A", "null_med_A", "r_full_B", "null_med_B",
            "study_share_of_counts", "other_studies_nsig", "int_null", "crit_a", "crit_b", "verdict", "reason", "note",
            "verdict_check"]
    full = v[cols].rename(columns={"fid": "flag", "verdict_check": "verdict_rule_recomputed"})
    ch = {p: chance(v, p) for p in pools}
    notes = (rule_note()
             + "Expected false 'matters' verdicts if no flag mattered: "
             + "; ".join(f"{POOL_LONG[p]} {f_num(ch[p]['exp_two'], 1)} two-level and {f_num(ch[p]['exp_study'], 1)} "
                         f"study (observed {ch[p]['obs_two']} and {ch[p]['obs_study']})" for p in pools)
             + " (the pools share donors). "
             + "".join(f"‡: B2's note: {n}. " for n in dict.fromkeys(
                 str(x) for x in v.loc[v["verdict_r"] == "matters", "note"] if at_chance({"note": x})))
             + "Each entry under (a) and (b) is a cell type meeting that criterion, whatever the verdict. "
             + pending_note(pools, states) + " The table file holds every class and flag.")
    table_block("de-headline", t, "Differential expression: verdict for each flag and pool, over the cell types, with "
                "the cell types meeting either criterion of B2's version 2 rule.",
                sources(pools, ["verdicts", "interactions", "crosstabs"], [README, METHODS_MD]), notes=notes,
                landscape=True, small=True, tsv=full, widths=[11, 20, 24, 36, 32, 44])
    return t


def full_table_appendix(v, pools, states):
    if ("tab", "de-full-table") not in NUMBERS:
        return
    rows = []
    for _, r in v.iterrows():
        decided = r["verdict_r"] in DECIDED

        def sub(s):
            if not fin(r[f"r_full_{s}"]) or not decided:  # untested flags: no number shown as an effect
                return "–"
            lab = f"{half_label(r[f'lev_{s}'])} " if r["flag"] != "study" else ""
            return (f"{lab}{as_int(r[f'AD_{s}'])}/{as_int(r[f'C_{s}'])}: r {f_num(r[f'r_full_{s}'])} "
                    f"(random {f_num(r[f'null_med_{s}'])})")
        if not decided:
            inter = "–"
        elif r["flag"] == "study":
            inter = null_text(r) + (f"; other studies {r['other_studies_nsig'].replace(';', ',')}"
                                    if r["other_studies_nsig"] else "")
        else:
            pr = paired(r["paired_donors"])
            inter = ((f"paired, {pr[0]}/{pr[1]} donors: " if pr else "") + null_text(r)
                     + f"; π1 {f_num(r['int_pi1_ref'])} (P {f_p(r['int_p_pi1'])})")
        ab = (f"{f_num(r['r_AB'])} ({f_num(r['r_AB_null_q05'])}; P {f_p(r['p_r_AB'])})"
              if decided and r["flag"] != "study" and fin(r["r_AB"]) else "–")
        vt = r["verdict_r"] + (" (halves disagree only)" if r["one"] == "a" else
                               " (interaction only)" if r["one"] == "b" else "")
        if r["verdict_r"] == "matters" and at_chance(r):
            vt += "‡: chance level, carried by one control library; not a finding"
        if r["verdict_r"] in ("not separable", "not assessable") and r["reason"]:
            vt += f": {reason_short(r)}"
        rows.append({"Pool": POOL_LONG[r["pool"]], "Flag": flag_label(r["fid"]), "Class": short(r["class"]),
                     "Halves agree: r_AB (relabelled 5th pct; P)": ab, "Interaction": inter,
                     "Half 1 against the full data (description)": sub("A"),
                     "Half 2 against the full data (description)": sub("B") if r["flag"] != "study" else "",
                     "Verdict": vt})
    table_block("de-full-table", pd.DataFrame(rows), "Differential expression: every flag, cell type and pool.",
                sources(pools, ["verdicts", "interactions"]), landscape=True, small=True,
                notes="Halves agree: correlation of the two halves' AD log fold changes (they share no donor) over "
                      "the full data's reference genes, with the 5th percentile of 100 within-study relabellings and "
                      "its P: criterion (a). Interaction: genes at FDR < 0.05 with its null's mean, 95th percentile "
                      "and P, the SAM-style FDR (null mean ÷ observed), and π1 over the reference genes with its "
                      "permutation P: criterion (b); for a study left out, the post hoc pseudo-study null and the "
                      "other studies' own counts. Half against the full data: r of the half's AD log fold changes with "
                      "the full data's, with the median over random subsets of the same size; description only, as it "
                      "mostly measures how much of the data the half holds. Rows of untested flags (not assessable, "
                      "not separable) show no number." + pending_note(pools, states),
                widths=[10, 18, 14, 18, 40, 22, 22, 26])


# ------------------------------------------------------------------------------------------------ figures
def pending_note(pools, states):
    pend = [f"{POOL_LONG[p]}: {words_list([short(c) for c in states[p]['pending']])}" for p in pools
            if states[p]["pending"]]
    return f" Not yet in (B2 still running): {'; '.join(pend)}." if pend else ""


def empty_figure(ident, message, caption, srcs):
    fig, ax = plt.subplots(figsize=(S.TEXT_WIDTH_IN, 1.2))
    ax.axis("off")
    ax.text(0.5, 0.5, message, ha="center", va="center", fontsize=8)
    stem = S.save(fig, figures_dir() / file_stem("fig", ident))
    fig_block(ident, stem, caption, srcs)


def fig_full(full, pools, states):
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
            big = (f" · {r['largest_study']} {int(round(r['largest_study_share'] * 100))}%"
                   if fin(r.get("largest_study_share")) and r["largest_study_share"] >= 0.5 else "")
            ax.text(max(r["n_up"], 1) * 1.1, i, f" {f_int(r['n_sig'])} ({int(r['n_AD'])}/{int(r['n_Control'])}){big}",
                    va="center", fontsize=5.3)
            PLOT.append({"figure": "de-full", "pool": pool, "class": c, "flag": "", "level": "",
                         "quantity": "n_sig", "value": r["n_sig"], "axis_label": short(c), "x_label": ""})
        ax.axvline(0, color="#999999", linewidth=0.6)
        ax.set_xscale("symlog", linthresh=10)
        ax.set_xlim(-top * 1.3, top * 60)
        ticks = [t for t in [10, 100, 1000, 10000] if t <= top * 1.3]
        ticks = [-t for t in reversed(ticks)] + [0] + ticks
        ax.set_xticks(ticks, [f_int(abs(t)) for t in ticks])
        ax.xaxis.set_minor_locator(plt.NullLocator())
        ax.set_title(f"{S.POOL_LABELS[pool]}" + ("" if states[pool]["state"] == "final" else
                                                 f", {states[pool]['state']}"), fontsize=7)
        ax.tick_params(axis="x", labelsize=6)
    axes[0, 0].set_yticks(range(len(cls)), [short(c) for c in cls])
    axes[0, 0].set_ylim(len(cls) - 0.5, -0.5)
    fig.supxlabel("Genes at FDR < 0.05, AD against control: lower in AD (left), higher in AD (right)", fontsize=6.8)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-full"))
    fig_block("de-full", stem,
              "The finding being tested: genes differentially expressed between AD and control donors in each cell "
              "type, full data (limma-voom on donor pseudobulk, TMM, robust empirical Bayes, ~ study + condition, "
              "over the studies holding both conditions in that cell type; GSE327289 restricted to its shared "
              "sequencing batch). Microglia exclude GSE327289, whose microglia-class nuclei are perivascular "
              "macrophages, analysed apart (one study). Bars: genes at Benjamini-Hochberg FDR < 0.05, higher (right) "
              "and lower (left) in AD; label: total, with AD/control donors, and the largest study where it holds at "
              "least half of the class's counts. Counts, no interval. Not tested: fewer than 3 AD or 3 control donors "
              f"with 10 nuclei.{pending_note(pools, states)} Source: B2 `full_de_<pool>.tsv` (custom team's pooled "
              "objects and labels).", sources(pools, ["full_de"]))


def fig_verdicts(v, pools, states):
    flags = {p: sorted(v[v["pool"] == p]["fid"].unique(), key=flag_key) for p in pools}
    classes = {p: sorted(set(v[v["pool"] == p]["class"]) | set(states[p]["pending"]), key=cls_key) for p in pools}
    heights = [len(flags[p]) for p in pools]
    fig, axes = plt.subplots(len(pools), 1, figsize=(S.TEXT_WIDTH_IN, 0.19 * sum(heights) + 1.15 * len(pools)),
                             gridspec_kw={"height_ratios": heights, "hspace": 0.6}, squeeze=False)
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
                cat = "one criterion only" if r["one"] else r["verdict_r"]
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[cat],
                                           edgecolor="white", linewidth=0.8, hatch=S.VERDICT_HATCH.get(cat, "")))
                if r["one"]:
                    ax.text(j, i, r["one"], ha="center", va="center", fontsize=6.5, fontweight="bold")
                if r["verdict_r"] == "matters" and at_chance(r):
                    ax.text(j, i, "‡", ha="center", va="center", fontsize=7.5, fontweight="bold")
                if r["verdict_r"] == "not separable" and str(r["reason"]).startswith("not separable ("):
                    ax.text(j, i, "T", ha="center", va="center", fontsize=6, color="white", fontweight="bold")
                if r["verdict_r"] == "not assessable" and str(r["reason"]).startswith("no pseudo-study null"):
                    ax.text(j, i, "∅", ha="center", va="center", fontsize=6.5, color="#555555")
                PLOT.append({"figure": "de-verdicts", "pool": pool, "class": c, "flag": fid, "level": "",
                             "quantity": "verdict", "value": r["verdict_r"] + (f" ({r['one']} only)" if r["one"]
                                                                                else ""),
                             "axis_label": flag_label(fid), "x_label": short(c)})
        ax.set_xlim(-0.5, len(cl) - 0.5)
        ax.set_ylim(len(fl) - 0.5, -0.5)
        ax.set_yticks(range(len(fl)), [flag_label(f) for f in fl], fontsize=6.3)
        ax.set_xticks(range(len(cl)), [short(c) + (" (pending)" if c in pend else "") for c in cl], rotation=35,
                      ha="right", fontsize=6.5)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool] + ("" if states[pool]["state"] == "final" else f", {states[pool]['state']}"),
                     fontsize=7.5)
        for i, fid in enumerate(fl):
            ax.add_patch(plt.Rectangle((-0.62, i - 0.5), 0.1, 1, color=S.FLAG_COLOURS.get(flag_base(fid), "#999999"),
                                       clip_on=False))
    handles = [S.verdict_patch(c) for c in ["matters", "one criterion only", "no detectable effect", "not separable",
                                            "not assessable"]]
    if any_pending:
        handles.append(S.verdict_patch("awaiting result"))
    handles.append(Patch(facecolor="white", edgecolor="#BBBBBB", linewidth=0.5, label="not applicable"))
    chance_rows = v[(v["verdict_r"] == "matters") & v["note"].map(lambda n: at_chance({"note": n}))]
    if len(chance_rows):
        handles.append(Line2D([], [], marker="$‡$", color="black", linestyle="", markersize=6,
                              label="matters‡: chance level, carried by one control library"))
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.55, -0.08), fontsize=6.3)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-verdicts"))
    ch = {p: chance(v, p) for p in pools}
    dag = (f" ‡: B2's note on {words_list(sorted({short(c) + ' without ' + st for c, st in zip(chance_rows['class'], chance_rows['study'])}))}: "
           f"{chance_rows['note'].iloc[0]}." if len(chance_rows) else "")
    fig_block("de-verdicts", stem,
              "Differential expression verdicts under B2's version 2 rule. One row per flag (and per study left out), "
              "one column per cell type, one panel per pool. Two-level flags: 'matters' needs (a) the two halves "
              "agreeing less with each other than relabelled halves and (b) an interaction beyond its relabelling "
              "null; 'one criterion only' (a: halves disagree only; b: interaction only) leaves 'no detectable "
              "effect'. A study left out is decided on its interaction against random pseudo-studies, a post hoc "
              "null; ∅: none can be drawn (the study holds more donors than are left outside it), so not assessable. "
              "Not separable: constant within studies, or T, a technical confound inside GSE263468 donors (ALL "
              "chemistry and region). Not assessable: fewer than 3 AD or 3 control donors in a half. Not applicable: "
              "the study holds no AD and control donors of that cell type. 'Matters' calls against those expected by "
              "chance if no flag mattered: "
              + "; ".join(f"{POOL_LONG[p]} {ch[p]['obs_two']} two-level against {f_num(ch[p]['exp_two'], 1)}, "
                          f"{ch[p]['obs_study']} study against {f_num(ch[p]['exp_study'], 1)}" for p in pools)
              + " (the pools share donors)." + dag + " Microglia exclude GSE327289; its perivascular macrophages are their own column (excGSE263468 only). "
              + pending_note(pools, states).strip() + " Donors per half are in the headline table of this section; "
              "no interval: verdicts. Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the "
              "class. Source: B2 `verdicts_<pool>.tsv` (custom team's pooled objects and labels).",
              sources(pools, ["verdicts"], [README]))


def fig_replication(v, pools, states, V):
    """Criterion (a): the two halves against each other, against relabelled halves."""
    x = v[(v["flag"] != "study") & v["verdict_r"].isin(DECIDED) & v["r_AB"].map(fin)].copy()
    srcs = sources(pools, ["verdicts"])
    if not len(x):
        empty_figure("de-replication", "No flag could be tested (none assessable and separable).",
                     "Agreement of each flag's two halves: nothing to show. Source: B2 `verdicts_<pool>.tsv`.", srcs)
        return x
    rows = sorted(x["fid"].unique(), key=flag_key)
    ypos = {f: i for i, f in enumerate(rows)}
    cls = sorted(x["class"].unique(), key=cls_key)
    ncol = min(4, len(cls))
    nrow = int(np.ceil(len(cls) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, (0.17 * len(rows) + 0.6) * nrow + 0.5),
                             sharey=True, sharex=True, squeeze=False, gridspec_kw={"wspace": 0.1, "hspace": 0.55})
    axes = axes.ravel()
    lo = float(np.nanmin(np.r_[x["r_AB"].to_numpy(float), x["r_AB_null_q05"].to_numpy(float)]))
    for ax, c in zip(axes, cls):
        g = x[x["class"] == c]
        for _, r in g.iterrows():
            y = ypos[r["fid"]] + POOL_OFFSET[r["pool"]]
            col = S.FLAG_COLOURS.get(r["flag"], "#999999")
            if fin(r["r_AB_null_q05"]):
                ax.hlines(y, r["r_AB_null_q05"], 1.0, color=S.NULL_COLOUR, linewidth=2.0, zorder=1)
                ax.scatter(r["r_AB_null_q05"], y, marker="|", s=16, color="#777777", linewidth=0.8, zorder=2)
            low = fin(r["p_r_AB"]) and r["p_r_AB"] < ALPHA
            ax.scatter(r["r_AB"], y, marker=POOL_MARKER[r["pool"]], s=13, facecolor=col if low else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            PLOT.append({"figure": "de-replication", "pool": r["pool"], "class": c, "flag": r["fid"], "level": "",
                         "quantity": "r_AB", "value": r["r_AB"], "axis_label": flag_label(r["fid"]),
                         "x_label": short(c)})
        ax.set_title(short(c), fontsize=6.5)
        ax.tick_params(axis="x", labelsize=5.5)
        ax.tick_params(axis="y", labelsize=6)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    for ax in axes[len(cls):]:
        ax.axis("off")
    axes[0].set_yticks(range(len(rows)), [flag_label(f) for f in rows])
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    axes[0].set_xlim(max(0.0, lo - 0.05), 1.0)
    fig.supxlabel("r_AB: correlation of the two halves' AD log fold changes over the full data's reference genes",
                  fontsize=6.8, y=0.0)
    handles = [Line2D([], [], marker=POOL_MARKER[p], color="#555555", linestyle="", markersize=4,
                      markerfacecolor="#555555", label=POOL_LONG[p]) for p in pools]
    handles += [Line2D([], [], marker="o", color="#555555", markerfacecolor="white", linestyle="", markersize=4,
                       label="open: within relabelled halves"),
                Line2D([], [], marker="o", color="#555555", linestyle="", markersize=4,
                       label="filled: below them, P < 0.05 (criterion a)"),
                Line2D([], [], color=S.NULL_COLOUR, linewidth=2.0, label="relabelled halves: 5th pct and above")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.08 if nrow > 1 else -0.2),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-replication"))
    nd = [f"{POOL_LONG[p]} {rng_int(pd.concat([g['AD_A'], g['AD_B']]))} AD and "
          f"{rng_int(pd.concat([g['C_A'], g['C_B']]))} control donors per half" for p, g in x.groupby("pool", sort=False)]
    fig_block("de-replication", stem,
              f"Criterion (a) of B2's version 2 rule: do a flag's two halves agree with each other as well as halves "
              f"relabelled within study and condition do? One panel per cell type, one row per flag that could be "
              f"tested there (assessable and separable; {'; '.join(nd)}); circles excGSE263468, squares ALL; colour: "
              f"the flag. Point: r_AB, the correlation of the two halves' AD-against-control log fold changes over "
              f"the full data's reference genes (genes at FDR < 0.05, or the 100 smallest P values where fewer than "
              f"20 reach it); the halves share no donor. Grey bar: from the 5th percentile of r_AB over 100 within-"
              f"study relabellings (tick) upwards. Filled: agreement below the relabelled halves, P < 0.05; it "
              f"decides nothing alone. This replaces version 1's comparison of each half with the full data, which "
              f"mostly measured how much of the data a half holds (independent review); that comparison is kept as "
              f"description in the appendix. ALL's library flags: halves within GSE263468 donors.{pending_note(pools, states)} "
              f"Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 "
              f"`verdicts_<pool>.tsv` (custom team's pooled objects and labels).", srcs)
    V["ab_n"] = str(len(x))
    return x


def fig_interaction(v, pools, states, V):
    two = v[(v["flag"] != "study") & v["verdict_r"].isin(DECIDED)].copy()
    st_dec = v[(v["flag"] == "study") & v["verdict_r"].isin(DECIDED)]
    hit = set(zip(st_dec[st_dec["int_nsig"].fillna(0) >= 1]["fid"], st_dec[st_dec["int_nsig"].fillna(0) >= 1]["class"]))
    st_rows = st_dec[[k in hit for k in zip(st_dec["fid"], st_dec["class"])]].copy()
    x = pd.concat([two, st_rows], ignore_index=True)
    srcs = sources(pools, ["verdicts", "interactions"])
    n_st_zero = len(st_dec) - len(st_rows)
    if not len(x):
        empty_figure("de-interaction", "No flag could be tested for an interaction.",
                     "Interaction: nothing to show. Source: B2 `verdicts_<pool>.tsv`.", srcs)
        return x
    x["row"] = [(flag_key(f), cls_key(c)) for f, c in zip(x["fid"], x["class"])]
    rows = sorted(x["row"].unique())
    ypos = {rw: i for i, rw in enumerate(rows)}

    def lab(g):
        f, c = g["fid"].iloc[0], g["class"].iloc[0]
        return f"{f.split(':', 1)[1]} vs rest · {short(c)}" if f.startswith("study:") else f"{flag_label(f)} · {short(c)}"
    labels = {rw: lab(g) for rw, g in x.groupby("row")}
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 0.11 * len(rows) + 1.3), sharey=True,
                             gridspec_kw={"wspace": 0.08})
    panels = [("int_nsig", "int_null_q95", "int_p", "Genes with the interaction at FDR < 0.05"),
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
                if val == "int_nsig" and fin(r["int_null_median"]):
                    ax.scatter(r["int_null_median"], y, marker="D", s=7, color="#777777", zorder=2)
            if not fin(r[val]):
                continue
            hit_ = has_null and fin(r[pcol]) and r[pcol] < ALPHA and (val != "int_nsig" or r[val] >= 1)
            ax.scatter(r[val], y, marker=POOL_MARKER[r["pool"]], s=12, facecolor=col if hit_ else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            PLOT.append({"figure": "de-interaction", "pool": r["pool"], "class": r["class"], "flag": r["fid"],
                         "level": "", "quantity": val, "value": r[val], "axis_label": labels[r["row"]],
                         "x_label": ""})
        ax.set_title(title, fontsize=7)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        ax.tick_params(axis="x", labelsize=6)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    axes[0].set_xscale("symlog", linthresh=1)
    top = np.nanmax(np.r_[x["int_nsig"].to_numpy(float), x["int_null_q95"].to_numpy(float), 1.0])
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
                Line2D([], [], marker="D", color="#777777", linestyle="", markersize=3, label="null median")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07 if len(rows) > 20 else -0.16),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-interaction"))
    nd = [f"{POOL_LONG[p]} {rng_int(pd.concat([g['AD_A'], g['AD_B']]))} AD and "
          f"{rng_int(pd.concat([g['C_A'], g['C_B']]))} control donors per half" for p, g in two.groupby("pool", sort=False)]
    fig_block("de-interaction", stem,
              f"Criterion (b): does the AD effect differ between the two halves of a flag, or between a study and the "
              f"rest? One row per flag and cell type that could be tested (assessable and separable; "
              f"{'; '.join(nd) if nd else 'none'}), then the decided study rows with at least one interaction gene "
              f"({count_words(n_st_zero, 'other decided study row')}, all with none, not shown); circles excGSE263468, "
              f"squares ALL. Flags: limma-voom on donor pseudobulk, ~ 0 + study + study:AD + flag + flag:AD, so the "
              f"flag-by-AD term is estimated within studies; the null relabels the flag within study and condition. "
              f"Sort in ALL: a paired test on within-donor differences between the two levels (GSE263468 donors with "
              f"both); the null permutes the AD labels. Study against the rest: ~ study + AD + (study = s):AD, against "
              f"100 random pseudo-studies of the study's size drawn from the other studies, a null added after B2's "
              f"first results (post hoc). Left: genes with the interaction at FDR < 0.05 (symmetric log axis), with "
              f"the null's median (diamond) and 0 to its 95th percentile (bar); the null's mean, swayed by single "
              f"draws, is in the tables. Limma's nominal interaction FDR is optimistic here, so a count means "
              f"something only against its null. Right: π1 = 1 − π0 (Storey, λ = 0.5) of the interaction P values over the full data's "
              f"reference genes (no null for study rows). Filled: beyond the null, one-sided P < 0.05 (left: with at "
              f"least one gene). Chemistry and region in ALL are not separable and not shown.{pending_note(pools, states)} "
              f"Source: B2 `verdicts_<pool>.tsv`, `interactions_<pool>.tsv` (custom team's pooled objects and "
              f"labels).", srcs)
    return x


# ------------------------------------------------------------------------------------------------ values
def within_studies(xt, pool, flag, classes):
    x = xt[(xt["pool"] == pool) & (xt["flag"] == flag) & xt["class"].isin(classes)]
    if not len(x):
        return []
    n = x.groupby(["class", "study"])["level"].nunique().reset_index()
    return sorted(set(n[n["level"] > 1]["study"]), key=lambda s: S.STUDY_ORDER.index(s) if s in S.STUDY_ORDER else 99)


def values(v, full, xt, pools, states, V):
    V["pools"] = words_list([POOL_LONG[p] for p in pools])
    V["pools_missing"] = words_list([POOL_LONG[p] for p in POOLS if p not in pools])
    for pool in pools:
        st = states[pool]
        V[f"state_{pool}"] = st["state"]
        V[f"pending_{pool}"] = words_list([short(c) for c in st["pending"]])
        f = full[full["pool"] == pool]
        ft = f[f["status"] == "tested"].copy().sort_values("class", key=lambda s: s.map(cls_key))
        V[f"n_classes_{pool}"] = str(len(ft))
        V[f"classes_untested_{pool}"] = words_list([short(c) for c in f[f["status"] != "tested"]["class"]])
        V[f"full_list_{pool}"] = "; ".join(f"{short(r['class'])} {f_int(r['n_sig'])}" for _, r in ft.iterrows())
        V[f"donors_{pool}"] = f"{rng_int(ft['n_AD'])} AD and {rng_int(ft['n_Control'])} control donors per cell type"
        x = v[v["pool"] == pool]
        cnt = Counter(x["verdict_r"])
        V[f"n_rows_{pool}"] = str(len(x))
        for cat, k in [("matters", "matters"), ("no detectable effect", "nde"), ("not separable", "ns"),
                       ("not assessable", "na")]:
            V[f"n_{k}_{pool}"] = str(cnt.get(cat, 0))
        ch = chance(v, pool)
        V[f"exp_two_{pool}"] = f_num(ch["exp_two"], 2)
        V[f"exp_study_{pool}"] = f_num(ch["exp_study"], 2)
        V[f"obs_two_{pool}"] = str(ch["obs_two"])
        V[f"obs_study_{pool}"] = str(ch["obs_study"])
        V[f"n_study_decided_{pool}"] = str(ch["n_study"])
        m = x[x["verdict_r"] == "matters"]
        V[f"matters_{pool}"] = words_list([f"{flag_label(f)} for {short(c)}" for f, c in zip(m["fid"], m["class"])]) \
            if len(m) else "none"
        for flag in [f for f in S.FLAG_ORDER if f != "study"]:
            g = x[x["fid"] == flag]
            if len(g):
                V[f"flag_{flag}_{pool}"] = verdict_cell(g, len(st["pending"]))
                ws = within_studies(xt, pool, flag, g[g["verdict_r"].isin(DECIDED)]["class"])
                V[f"within_{flag}_{pool}"] = words_list(ws) if ws else "none"
        big = ft[ft["largest_study_share"].map(fin) & (ft["largest_study_share"] >= 0.5)]
        V[f"big_{pool}"] = ", ".join(f"{plural(r['class'])} {r['largest_study']} {int(round(r['largest_study_share'] * 100))}%"
                                     for _, r in big.iterrows() if r["class"] != PVM)
        V[f"flags_tested_{pool}"] = words_list([S.FLAG_LABELS[f].lower() if f not in ("apoe4", "pmi") else
                                                S.FLAG_LABELS[f] for f in S.FLAG_ORDER
                                                if f != "study" and (x[(x["fid"] == f)]["verdict_r"].isin(DECIDED)).any()])


def batch_values(V):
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


def paired_values(V):
    """Drop-seq share and depth of ALL's paired GSE263468 units (B2's 08_paired_composition_check.py)."""
    if not PAIRED.exists():
        return
    pc = read_tsv(PAIRED)
    ok = pc[pc["paired_donors"] >= MIN_DONORS]
    for flag in ["region", "sort", "chemistry"]:
        for cond, k in [("AD", "ad"), ("Control", "c")]:
            x = ok[(ok["flag"] == flag) & (ok["condition"] == cond)]
            if len(x):
                V[f"pc_{flag}_{k}"] = pct_range(x["mean_dropseq_share_A_minus_B"])
                V[f"pc_{flag}_{k}_max"] = f_num(x["mean_dropseq_share_A_minus_B"].abs().max(), 2)
    x = pc[pc["flag"] == "chemistry"]
    both = x.groupby("class")["paired_donors"].min()
    x = x[x["class"].isin(both[both >= MIN_DONORS].index)]  # the classes the paired test could use
    if len(x):
        V["pc_chem_depth"] = f"{f_num(x['min_depth_ratio'].min(), 1)} to {f_int(round(x['max_depth_ratio'].max()))}"


# ------------------------------------------------------------------------------------------------ text
def review_box(RV, BP, v):
    if not RV.get("present"):
        return ""
    ver = BP.get("version")
    head = f"**Independent review of B2** (`{REVIEW_REL}`). First review: {(RV.get('verdict') or 'see the review').lower()}. "
    if RV.get("fu_verdict"):
        head += (f"**B2 version {ver[0] if ver else 2}: {RV['fu_verdict'].lower()} (follow-up)**"
                 + (", with no verdict changes" if RV.get("fu_no_change") else "") + ". ")
    if ver:
        head += (f"B2 agrees with {('all ' + BP['agree']) if BP.get('agree') else 'the'} findings of the first review "
                 f"and applies them (B2 `report.md` §6, `methods.md` §6b): a new criterion (a), study rows decided "
                 f"against a post hoc pseudo-study null, interaction counts with their nulls, chance levels per pool, "
                 f"GSE327289 out of the microglia class, and chemistry and region in ALL not separable (region going "
                 f"further than the review). ")
        if BP.get("not_done"):
            head += f"Not done: {BP['not_done']}. "
    if RV.get("fu_verdict"):
        fixes = []
        if v["sam_fdr_median"].notna().any():
            fixes.append("the SAM-style FDR is capped at 1 and given with its null median beside the mean")
        if v[(v["flag"] == "study")]["null_false_matters"].notna().any():
            fixes.append("chance calls for study rows come from each row's own null")
        if v["note"].map(lambda x: str(x).lower().startswith("chance level")).any():
            fixes.append("the 'matters' call on OPC without GSE138852 is marked as chance level")
        if RV.get("pvm_fdr"):
            fixes.append("the perivascular macrophages' genes are a borderline signal, not findings")
        if fixes:
            head += "The follow-up's corrections, carried here: " + "; ".join(fixes) + "."
    elif RV.get("follow_up"):
        head += "A follow-up check of version 2 by the reviewer is under way."
    return "::: {.caveat}\n" + head.strip() + "\n:::"


def study_sentence(r):
    ge1 = (f", at least one gene in {int(round(r['int_null_p_ge1'] * 100))}% of draws"
           if fin(r["int_null_p_ge1"]) else "")
    return (f"leaving out {r['study']} gives {genes(r['int_nsig'])} for {plural(r['class'])}, against a post hoc "
            f"pseudo-study null with mean {qfmt(r['int_null_mean'])}, 95th percentile {qfmt(r['int_null_q95'])}{ge1} "
            f"(P {f_p(r['int_p'])}; {sam_text(r)}; other studies left out "
            f"{', '.join(x.split(':')[1] for x in r['other_studies_nsig'].split('; ') if ':' in x)})")


def one_sentence(x):
    a = x[x["one"] == "a"]
    b = x[x["one"] == "b"]
    parts = []
    if len(a):
        parts.append("the halves agree less than relabelled halves, with no interaction, in " + "; ".join(
            f"{flag_label(r['fid'])} for {short(r['class'])} {crit_a_text(r, name=False)}" for _, r in a.iterrows()))
    if len(b):
        parts.append("an interaction beyond its null, with halves that agree, in " + "; ".join(
            f"{flag_label(r['fid']).replace('Study left out: ', 'without ')} for {short(r['class'])} "
            f"{crit_b_text(r, name=False)}" for _, r in b.iterrows()))
    return ("One criterion alone (verdict 'no detectable effect'): " + "; and ".join(parts) + ".") if parts else ""


def not_assessable_studies(sx, pool):
    na = sx[sx["verdict_r"] == "not assessable"]
    nn = na[na["reason"].str.startswith("no pseudo-study null")]
    few = na[~na["reason"].str.startswith("no pseudo-study null")]

    def with_share(r):
        sh = r["study_share_of_counts"]
        return plural(r["class"]) + (f" ({int(round(sh * 100))}%)" if fin(sh) else "")
    out = []
    if len(nn):
        by = {}
        for _, r in nn.iterrows():
            by.setdefault(r["study"], []).append(r)
        out.append("No pseudo-study null can be drawn, so not assessable: "
                   + "; ".join(f"{st} for {words_list([with_share(r) for r in rs])}" for st, rs in by.items())
                   + " (the study's share of the class's counts in brackets).")
    if len(few):
        byf = {}
        for _, r in few.iterrows():
            byf.setdefault(r["study"], []).append(plural(r["class"]))
        out.append("Fewer than three donors of a condition are left without "
                   + "; ".join(f"{st} for {words_list(cs)}" for st, cs in byf.items()) + ".")
    return " ".join(out)


def pool_paragraph(v, xt, pool, states, V, RV):
    x = v[v["pool"] == pool]
    st = states[pool]
    head = f"**{POOL_LONG[pool]}" + ("" if st["state"] == "final" else
                                     f" ({st['state']}; {V[f'pending_{pool}']} still running)") + ".**"
    out = [head]
    for flag in ["sex", "age", "apoe4", "pmi"]:
        g = x[x["fid"] == flag]
        if not len(g):
            continue
        s = f"{S.FLAG_LABELS[flag]}: {V[f'flag_{flag}_{pool}']}"
        ws = V.d.get(f"within_{flag}_{pool}", "none")
        if g["verdict_r"].isin(DECIDED).any() and ws != "none" and "," not in ws and len(ws.split(" and ")) <= 2:
            s += f"; it varies within a study only in {ws}"
        out.append(s + ".")
    lib = x[x["flag"].isin(LIB_FLAGS)]
    if len(lib):
        if pool == "all":
            srt = lib[lib["flag"] == "sort"]
            s = f"Sort, by B2's paired test within GSE263468 donors: {verdict_cell(srt, len(st['pending']))}"
            if "pc_sort_ad_max" in V.d:
                s += (f"; its halves are balanced in chemistry (Drop-seq share differs by at most "
                      f"{V['pc_sort_ad_max'] if float(V['pc_sort_ad_max']) >= float(V['pc_sort_c_max']) else V['pc_sort_c_max']} "
                      f"between them)")
            out.append(s + ".")
            ch = lib[lib["flag"] == "chemistry"]
            chs = ch[ch["verdict_r"] == "not separable"]
            if len(chs):
                pr = [p for p in (paired(q) for q in chs["paired_donors"]) if p]
                conf = chs[chs["reason"].str.startswith("not separable (")]
                s = (f"Chemistry is not separable: a technical confound. Inside GSE263468 donors, the 'other' units "
                     f"are Drop-seq in every AD donor and mostly 10x v2 in the controls"
                     + (f" (the 'other' unit holds {V['pc_chemistry_ad']} percentage points more Drop-seq material "
                        f"than the 10x v3 unit in AD donors, {V['pc_chemistry_c']} in controls)"
                        if "pc_chemistry_ad" in V.d else "")
                     + (f"; only {pr[0][0]} AD and {pr[0][1]} control donors enter" if pr else "")
                     + (f", and the depth ratio of the paired units runs {V['pc_chem_depth']}" if "pc_chem_depth" in V.d
                        else "") + ".")
                big = conf[conf["int_nsig"].map(fin) & (conf["int_nsig"] > 0)]
                if len(big):
                    s += (" Its interaction genes ("
                          + words_list([f"{f_int(r['int_nsig'])} in {plural(r['class'])}, SAM FDR {f_num(r['sam_fdr'])}"
                                        for _, r in big.iterrows()])
                          + ") are a chemistry difference"
                          + (f": they correlate {f_range(list(RV['chem_r']), 2)} with an independent 10x v2 against "
                             f"Drop-seq contrast (review)" if RV.get("chem_r") else "")
                          + ", not a change of the AD effect.")
                out.append(s)
            rg = lib[(lib["flag"] == "region") & lib["reason"].str.startswith("not separable (")]
            if len(rg):
                s = "Region is not separable either"
                if "pc_region_c" in V.d:
                    s += (f": in the paired controls the frontal units hold {V['pc_region_c']} percentage points less "
                          f"Drop-seq material than the other-region units, against {V['pc_region_ad']} in AD donors, so "
                          f"region × AD is "
                          f"confounded with chemistry")
                out.append(s + f" ({count_words(len(rg), 'class', 'classes')}; B2's check after the review).")
        else:
            cats = Counter(lib["verdict_r"])
            na_txt = f", and not assessable in the other {cats['not assessable']}" if cats.get("not assessable") else ""
            out.append(f"Chemistry, region and sort cannot be tested here: each is constant within every study holding "
                       f"both conditions, so they are not separable from study wherever they are assessable "
                       f"({cats.get('not separable', 0)} flag-and-class pairs{na_txt}); the leave-one-study-out rows "
                       f"stand in for them.")
    sx = x[x["flag"] == "study"]
    if len(sx):
        dec = sx[sx["verdict_r"].isin(DECIDED)]
        m = dec[dec["verdict_r"] == "matters"]
        s = (f"Studies left out: {count_words(len(dec), 'study-and-class pair')} decided against the pseudo-study "
             f"null; ")
        if len(m):
            ch = chance(v, pool)
            s += ("; ".join(study_sentence(r) for _, r in m.iterrows())
                  + f": 'matters' by the rule (‡), but {count_words(len(m), 'such call')} against about "
                    f"{f_num(ch['exp_study'], 1)} expected by chance over the {ch['n_study']} decided study rows, so "
                    f"chance level, as B2 reports it. ")
            if pool == "all" and RV.get("opc_all") and (m["class"] == "oligodendrocyte precursor cell").any():
                s += (f"Here too it rests on single libraries: {RV['opc_all'][0]} of the {RV['opc_all'][1]} "
                      f"single-library drops give no gene (review follow-up). ")
        else:
            s += "none matters. "
        others = dec[(dec["verdict_r"] == "no detectable effect") & (dec["int_nsig"].fillna(0) >= 1)]
        if len(others):
            s += ("With interaction genes but within the null: "
                  + "; ".join(study_sentence(r) for _, r in others.iterrows()) + ". ")
        s += not_assessable_studies(sx, pool)
        out.append(s.strip())
    one = one_sentence(x[x["flag"] != "study"])
    if one:
        out.append(one)
    return " ".join(out)


def body(v, xt, full, pools, states, RV, BP, V):
    any_partial = any(states[p]["state"] != "final" for p in pools) or V["pools_missing"] != "none"
    is_interim = any_partial or BP["interim"] or bool(FROZEN)
    V["interim"] = "yes" if is_interim else "no"
    parts = []
    if is_interim:
        st_txt = [f"{POOL_LONG[p]} {states[p]['state']}" + (f", with {V[f'pending_{p}']} still running"
                                                            if states[p]["pending"] else "")
                  for p in pools]
        parts.append("::: {.caveat}\n**Interim.** Built from B2's tables in their current state: "
                     + "; ".join(st_txt) + "."
                     + (f" B2's `tables/` are not in a format this section reads, so it shows `{FROZEN}/`."
                        if FROZEN else "") + " Classes still running are shown as awaiting result.\n:::")
    box = review_box(RV, BP, v)
    if box:
        parts.append(box)
    # how B2 decides
    parts.append(
        "**How B2 decides (version 2).** B2's rule was rewritten after the independent review, so after version 1's "
        "results were known (`methods.md` §6b). For a two-level flag, 'matters' needs both (a) the two halves, which "
        "share no donor, agreeing with each other less than halves relabelled within study and condition, and (b) a "
        "flag-by-AD interaction, fitted within studies, beyond its relabelling null. How well each half reproduces "
        "the full data is now description only: it mostly measures how much of the data the half holds. A study "
        "left out is decided on its study-by-AD interaction alone, against random pseudo-studies of its size drawn "
        "from the other studies; that null was added after B2's first results, so its P values are post hoc, and "
        "where it cannot be drawn the row is not assessable. Because limma's nominal interaction FDR is optimistic "
        "here, every interaction count carries its null's mean, median and 95th percentile, and the number of "
        "'matters' calls expected by chance is given for each pool. A SAM-style false-discovery estimate (null mean "
        "÷ observed, capped at 1, with the null median's version beside it) is shown as a warning only; it enters no "
        "verdict.")
    # the finding
    fl = []
    for p in pools:
        fl.append(f"In {POOL_LONG[p]}, {V[f'n_classes_{p}']} cell types could be tested"
                  f"{' so far' if states[p]['pending'] else ''} ({V[f'donors_{p}']}); genes at FDR < 0.05: "
                  f"{V[f'full_list_{p}']}.")
    mic = full[(full["class"] == "microglial cell") & (full["status"] == "tested")]
    pvm = full[(full["class"] == PVM) & (full["status"] == "tested")]
    s = ("**The finding being tested.** For each cell type, the genes that differ between AD and control donors in "
         "the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a covariate, AD "
         "against control, GSE327289 restricted to its shared sequencing batch. " + " ".join(fl))
    if len(mic) and len(pvm):
        pv = pvm.iloc[0]
        s += (f" GSE327289's microglia-class nuclei are perivascular macrophages (its authors label no microglia), so "
              f"B2 now takes GSE327289 out of the microglia class: microglia rest on "
              f"{words_list([f'{nword(int(r.n_studies))} studies in {POOL_LONG[r.pool]} ({f_int(r.n_sig)} genes)' for r in mic.itertuples()])}, and "
              f"GSE327289's perivascular macrophages, analysed apart ({int(pv['n_AD'])} AD and {int(pv['n_Control'])} "
              f"control donors), have {genes(pv['n_sig'])} ({f_int(pv['n_up'])} higher and {f_int(pv['n_down'])} "
              f"lower in AD). That is a small, borderline signal found by limma only")
        bits = []
        if RV.get("pvm_fdr"):
            bits.append(f"all {as_int(pv['n_sig'])} sit at FDR {RV['pvm_fdr'][0]}–{RV['pvm_fdr'][1]}")
        if fin(pv.get("n_sig_edgeR")):
            bits.append(f"edgeR finds {'none' if as_int(pv['n_sig_edgeR']) == 0 else f_int(pv['n_sig_edgeR'])}")
        if RV.get("pvm_adjusted"):
            bits.append("none survives adjusting for the residual microglia in the class")
        s += (": " + ", ".join(bits) if bits else "") + " (review follow-up)"
        if RV.get("pvm_lyve1"):
            s += "; only LYVE1, higher in AD, holds under the authors' own label and after that adjustment"
        s += ". It is not read as a finding."
    bigs = [f"in {POOL_LONG[p]}, {V[f'big_{p}']}" for p in pools if V.d.get(f"big_{p}")]
    if bigs:
        s += (" Several findings rest mostly on one study (largest study's share of the class's counts): "
              + "; ".join(bigs) + ".")
    parts.append(s)
    if ("fig", "de-full") in NUMBERS:
        parts += ["{{fig:de-full}} shows them by direction.", "{{insert:fig:de-full}}"]
    # results
    two_m = v[(v["flag"] != "study") & (v["verdict_r"] == "matters")]
    st_m = v[(v["flag"] == "study") & (v["verdict_r"] == "matters")]
    so_far = " so far" if any_partial else ""
    lead = (f"**Does it hold in each half?** "
            + ("No two-level flag matters anywhere" + so_far + ". " if not len(two_m) else
               f"{count_words(len(two_m), 'two-level row')} {'matters' if len(two_m) == 1 else 'matter'}: "
               f"{words_list([f'{flag_label(f)} for {short(c)}' for f, c in zip(two_m['fid'], two_m['class'])])}. ")
            + "Sex, APOE ε4, age, PMI and sort do not detectably change the AD findings where they can be tested. ")
    chs = {p: chance(v, p) for p in pools}
    if len(st_m):
        grp = {}
        for p, f, c in zip(st_m["pool"], st_m["fid"], st_m["class"]):
            grp.setdefault((f, c), []).append(POOL_LONG[p])
        lead += ("Among studies left out, B2's rule gives one 'matters' call per pool"
                 if all(chs[p]["obs_study"] == 1 for p in pools) else "Among studies left out, B2's rule gives "
                 + words_list([f"{chs[p]['obs_study']} 'matters' in {POOL_LONG[p]}" for p in pools]))
        lead += (" (" + words_list([f"{short(c)} without {f.split(':', 1)[1]}‡" + (" in both pools" if len(ps) == len(pools)
                                                                                   > 1 else f" in {words_list(ps)}")
                                    for (f, c), ps in grp.items()]) + "), at chance level. ")
    own = all(chs[p]["study_own"] for p in pools)
    lead += ("If no flag mattered, each row's own null predicts about "
             + "; ".join(f"{f_num(chs[p]['exp_two'], 1)} two-level and {f_num(chs[p]['exp_study'], 1)} study 'matters' "
                         f"calls in {POOL_LONG[p]} (observed {chs[p]['obs_two']} and {chs[p]['obs_study']})" for p in pools)
             + (" (for study rows, 0.05 per decided row would give at most "
                + " and ".join(f_num(chs[p]["exp_study_bound"], 2) for p in pools) + ")" if own else "")
             + ". ")
    if len(pools) > 1 and len(st_m):
        lead += ("The two pools share donors (ALL holds every excGSE263468 donor), so one call per pool is one "
                 "observation made twice" + (" (review follow-up)" if RV.get("shared_donors") else "") + ". ")
    notes_ = list(dict.fromkeys(str(n) for n in st_m["note"] if at_chance({"note": n})))
    if notes_:
        lead += f"‡ B2's note on this call: {notes_[0]}. "
    lead += " ".join(
        f"Overall in {POOL_LONG[p]}: {V[f'n_nde_{p}']} tests show no detectable effect, {V[f'n_ns_{p}']} are not "
        f"separable and {V[f'n_na_{p}']} not assessable, of {V[f'n_rows_{p}']}." for p in pools)
    parts.append(lead.strip())
    for p in pools:
        parts.append(pool_paragraph(v, xt, p, states, V, RV))
    # what changed from version 1 (B2 report section 4), each statement from B2's tables or the review
    ch = []
    opp = RV.get("opp")
    ch.append("microglia without GSE327289 compared perivascular macrophages with microglia"
              + (f" (for {opp[0]} of its {opp[1]} genes the effect reversed sign; review finding 1)" if opp else
                 " (review finding 1)") + ", and GSE327289 is now out of the microglia class")
    g63 = v[(v["pool"] == "all") & (v["fid"] == "study:GSE263468") & (v["class"] == "GABAergic interneuron")]
    if len(g63) and g63["verdict_r"].iloc[0] == "not assessable":
        ch.append("GABAergic neurons without GSE263468 are not assessable (no pseudo-study null can be drawn)")
    chem = v[(v["pool"] == "all") & (v["flag"] == "chemistry") & v["reason"].str.startswith("not separable (")
             & v["int_nsig"].map(fin) & (v["int_nsig"] > 0)]
    chem_txt = (f"chemistry in ALL, whose {words_list([f_int(n) for n in chem['int_nsig']])} interaction genes "
                f"version 1 recorded as one criterion only or pending, is a technical confound"
                if len(chem) else "chemistry in ALL is a technical confound")
    if (v[(v["pool"] == "all") & (v["flag"] == "region")]["reason"].str.startswith("not separable (")).any():
        chem_txt += ", and region in ALL joins it"
    vasc = v[(v["fid"] == "study:GSE327289") & v["class"].isin(["endothelial cell", "pericyte", "fibroblast"])
             & (v["verdict_r"] == "not assessable") & (v["pool"] == "exc")]
    vasc_txt = (f"{words_list([plural(c) for c in vasc['class']])} without GSE327289, which version 1 read as lost "
                f"precision, are not assessable: their AD findings are mostly GSE327289's, and lost precision cannot be "
                f"told apart from a different effect" if len(vasc) else "")
    opc = v[(v["fid"] == "study:GSE138852") & (v["class"] == "oligodendrocyte precursor cell")
            & (v["verdict_r"] == "matters")]
    parts.append("**What changed from version 1** (B2 `report.md` §4). Version 1's 'matters' verdicts on studies are "
                 "gone: " + "; ".join(ch) + ". " + cap(chem_txt) + ". "
                 + (cap(vasc_txt) + ". " if vasc_txt else "")
                 + ("OPC without GSE138852 moves from 'interaction only' to 'matters' under the new study rule, at "
                    "chance level. " if len(opc) else "")
                 + "Nothing changed in the sex, APOE ε4, age, PMI or sort conclusions.")
    if V.d.get("batch_available") == "yes" and "batch_changed_exc" in V.d:
        s = ("**What restricting GSE327289 to one batch changed.** All of GSE327289's AD donors were sequenced in one "
             "batch and some of its controls in both, so B2 keeps only the shared batch (no donor lost); the review "
             "finds this sound. Against the unrestricted fits (`batch_restriction_effect.tsv`), in excGSE263468 the "
             f"genes at FDR < 0.05 changed in {count_words(int(V['batch_n_changed_exc']), 'class', 'classes')} "
             f"({V['batch_changed_exc']}; microglia here still include GSE327289) and in none of the other "
             f"{nword(int(V['batch_n_same_exc']))}; the log fold changes of the classes that changed correlate "
             f"{V['batch_r_min_exc']} or more.")
        if "batch_changed_all" in V.d:
            s += f" In ALL: {V['batch_changed_all']}."
        parts.append(s)
    check = ("The verdicts were recomputed for this report from B2's numbers with B2's version 2 rule and agree in "
             "every row." if V["n_rule_mismatch"] == "0" and V["n_crit_mismatch"] == "0" else
             f"**Check:** recomputing the verdicts from B2's numbers with B2's version 2 rule disagrees with B2's "
             f"table in the verdict of {count_words(int(V['n_rule_mismatch']), 'row')} ({V['rule_mismatches']}) and "
             f"in the criteria of {count_words(int(V['n_crit_mismatch']), 'row')}; B2's verdicts are shown, and the "
             f"disagreement has been reported to B2.")
    parts.append(check)
    figs = {"de-verdicts": "{{fig:de-verdicts}} shows every verdict; the rows behind it, with donors, the criteria "
                           "met and each interaction's null, are in {{tab:de-headline}}.",
            "de-replication": "Criterion (a), the agreement of each flag's two halves with each other, is in "
                              "{{fig:de-replication}}.",
            "de-interaction": "Criterion (b), the interaction against its null, is in {{fig:de-interaction}}."}
    order = sorted([k for k in figs if ("fig", k) in NUMBERS], key=lambda k: NUMBERS[("fig", k)])
    tab_done = False
    for k in order:
        parts += [figs[k], "{{insert:fig:" + k + "}}"]
        if k == "de-verdicts":
            parts.append("{{insert:tab:de-headline}}")
            tab_done = True
    if not tab_done:
        parts.insert(len(parts) - 2 * len(order), "{{insert:tab:de-headline}}")
    power = (f"'does not matter detectably' means no large modification detectable with {BP['power']} donors per "
             f"cell (B2), not no effect" if BP.get("power") else
             "'does not matter detectably' means no large modification, not no effect")
    parts.append(
        "**Caveats specific to this analysis.**\n\n"
        "- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is "
        "blind. Only one team's labels were used.\n"
        f"- Power: {power}.\n"
        "- P values come from 100 draws or permutations (smallest 0.0099) and are not corrected across verdicts; "
        "the chance levels above are the check on that.\n"
        "- The pseudo-study null that decides study rows was added after the first results.\n"
        "- The vascular and T-cell findings are mostly GSE327289's, a single sorted study, and the neuronal findings "
        "in ALL mostly GSE263468's; leaving out those studies cannot be assessed by this method.\n"
        "- A flag that is not separable or not assessable is untested, not robust"
        + (f"; in excGSE263468, besides leaving out studies, only {V['flags_tested_exc']} can be tested"
           if V.d.get("flags_tested_exc")
           else "") + ".\n"
        + ("- Interim: classes still running are absent from every count above.\n" if any_partial else ""))
    return "\n\n".join(parts) + "\n"


# ------------------------------------------------------------------------------------------------ outputs
def write_verdicts(v, pools, states):
    """Per pool and flag, the summary category for the report's flag-by-finding matrix. A flag whose 'matters' calls
    are no more than chance predicts for it (B2 methods 6b; for study rows, 0.05 per decided row) is 'no detectable
    effect', with the call in the detail, as B2 reports it."""
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool].copy()
        x["base"] = x["fid"].map(flag_base)
        npend = len(states[pool]["pending"])
        for flag in [f for f in S.FLAG_ORDER if f in set(x["base"])]:
            g = x[x["base"] == flag]
            cats = Counter(g["verdict_r"])
            npart = int((g["one"] != "").sum())
            dec = g[g["verdict_r"].isin(DECIDED)]
            exp = chance(v, pool)["exp_study"] if flag == "study" else float(dec["null_false_matters"].fillna(0).sum())
            n_m = cats.get("matters", 0)
            n_nde = cats.get("no detectable effect", 0)
            unit = ("leave-out" if len(dec) == 1 else "leave-outs") if flag == "study" else \
                ("class" if len(dec) == 1 else "classes")
            m_rows = g[g["verdict_r"] == "matters"]
            chance_level = bool(n_m) and (poisson_sf(n_m, exp) >= ALPHA or m_rows.apply(at_chance, axis=1).all())
            if n_m and not chance_level:
                cat = "matters"
                m = g[g["verdict_r"] == "matters"]
                detail = "for " + words_list(sorted({short(c) + (f" without {s}" if s else "")
                                                     for c, s in zip(m["class"], m["study"])}))
            elif n_m or n_nde:
                cat = "no detectable effect"
                detail = f"{len(dec)} {unit} tested" + (f"; 1 crit. in {npart}" if npart else "")
                if n_m:
                    m = g[g["verdict_r"] == "matters"]
                    detail += (f"; {n_m} 'matters' call ({words_list([short(c) + (f' without {s}' if s else '') for c, s in zip(m['class'], m['study'])])}) "
                               f"at chance level, ~{f_num(exp, 1)} expected"
                               + ("; carried by single libraries" if m["note"].str.contains("library").any() else ""))
            else:
                # not separable wherever it can be assessed: the flag is confounded (with study, or technically)
                cat = "not separable" if cats.get("not separable", 0) else "not assessable"
                conf = g[g["reason"].str.startswith("not separable (")]
                detail = ("technical confound in GSE263468 donors" if len(conf) else "split along study lines") \
                    if cat == "not separable" else f"< {MIN_DONORS} donors of a condition in a half"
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
    BP = b2_prose()
    RV = review_state()
    v, it, full, xt = load(pools, states)
    v = check(v, V)
    values(v, full, xt, pools, states, V)
    batch_values(V)
    paired_values(V)
    headline_table(v, pools, states)
    full_table_appendix(v, pools, states)
    fig_full(full, pools, states)
    fig_verdicts(v, pools, states)
    fig_replication(v, pools, states, V)
    fig_interaction(v, pools, states, V)
    write_verdicts(v, pools, states)
    write_plotdata()
    V["status"] = "included"
    V["b2_version"] = " ".join(BP["version"]) if BP.get("version") else ""
    frag("s6_body", body(v, xt, full, pools, states, RV, BP, V))
    V["n_warnings"] = str(len(WARN))
    V.write()


if __name__ == "__main__":
    main()
