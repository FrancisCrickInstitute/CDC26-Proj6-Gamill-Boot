"""Section 1, data and design: pooled objects, donors and nuclei per study and condition, the flags, the
assessability of each half, and which flags split along study lines.

Inputs (B1, step 1, published before the rest of B1): analyses/metadata_structure/tables/
  donor_flags.tsv, library_flags.tsv, flag_donor_counts.tsv, flag_medians.json, object_keys.tsv,
  metadata_inventory.tsv; and analyses/report/inputs/nemo_object_stat.tsv (scripts/fetch_nemo_provenance.sh).
"""
from __future__ import annotations

import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch

import rstyle as S
from rcommon import (MIN_DONORS, REPORT, Values, analysis_dir, f_int, f_num, fig_block, figures_dir, file_stem,
                     frag, read_tsv, table_block, test_mode, words_list)

B1 = analysis_dir("metadata_structure") / "tables"
P_DONORS = B1 / "donor_flags.tsv"
P_LIBS = B1 / "library_flags.tsv"
P_COUNTS = B1 / "flag_donor_counts.tsv"
P_MEDIANS = B1 / "flag_medians.json"
P_KEYS = B1 / "object_keys.tsv"
P_INV = B1 / "metadata_inventory.tsv"
P_STAT = (analysis_dir("report_inputs") if test_mode() else REPORT / "inputs") / "nemo_object_stat.tsv"

POOLS = ["ALL", "excGSE263468"]
OBJECTS = ["EXC_custom", "EXC_fable", "EXC_clawbio", "ALL_custom", "ALL_fable"]
OBJ_LABEL = {"EXC_custom": "custom, excGSE263468", "EXC_fable": "fable5.1, excGSE263468",
             "EXC_clawbio": "ClawBio, excGSE263468", "ALL_custom": "custom, ALL", "ALL_fable": "fable5.1, ALL"}
FLAG_HALVES = {"sex": ("female", "male"), "chemistry": ("10x_v3", "other"), "region": ("frontal", "other"),
               "sort": ("sorted", "unsorted"), "apoe4": ("e4_carrier", "no_e4"), "age": ("ge_median", "lt_median"),
               "pmi": ("ge_median", "lt_median")}
LIBRARY_FLAGS = {"chemistry", "region", "sort"}
AC = ["AD", "Control"]


def flag_column(flag: str, pool: str) -> str:
    if flag in ("age", "pmi"):
        return f"{flag}_flag_{pool}"
    return f"{flag}_flag"


def load():
    d = read_tsv(P_DONORS, dtype=str)
    for c in [c for c in d.columns if c.startswith("cells_")] + ["n_libraries"]:
        d[c] = d[c].astype(int)
    for c in ["in_ALL", "in_excGSE263468", "donor_pooled"]:
        d[c] = d[c].astype(str).str.lower() == "true"
    lib = read_tsv(P_LIBS, dtype=str)
    counts = read_tsv(P_COUNTS)
    med = json.loads(P_MEDIANS.read_text())
    keys = read_tsv(P_KEYS, dtype=str)
    return d, lib, counts, med, keys


def donors_in_pool(d, pool):
    return d[d["in_ALL"]] if pool == "ALL" else d[d["in_excGSE263468"]]


def membership(d, lib, pool, flag):
    """Long table: donor, study, condition, half. A library-level flag puts a donor in each half where it has
    at least one library (B1's convention); a donor-level flag puts it in one half or in '(not recorded)'."""
    dp = donors_in_pool(d, pool)
    if flag in LIBRARY_FLAGS:
        lp = lib[lib["donor_id"].isin(dp["donor_id"])]
        m = lp[["donor_id", f"{flag}_flag"]].drop_duplicates().rename(columns={f"{flag}_flag": "half"})
    else:
        m = dp[["donor_id", flag_column(flag, pool)]].rename(columns={flag_column(flag, pool): "half"})
        m["half"] = m["half"].fillna("(not recorded)").replace("", "(not recorded)")
    m = m.merge(dp[["donor_id", "study", "condition"]], on="donor_id")
    return m


# ------------------------------------------------------------------------------------------------ tables
def table_objects(d, keys, V):
    stat = read_tsv(P_STAT, dtype=str) if P_STAT.exists() else pd.DataFrame(columns=["path", "bytes",
                                                                                    "modified_utc"])
    rows = []
    for _, k in keys.iterrows():
        obj = k["object"]
        n_cells = int(d[f"cells_{obj}"].sum())
        assert n_cells == int(k["n_cells"]), f"{obj}: nuclei in donor_flags != object_keys"
        n_donors = int((d[f"cells_{obj}"] > 0).sum())
        rel = k["path"].split("/results/", 1)[-1]
        st = stat[stat["path"] == rel]
        size = f"{int(st['bytes'].iloc[0]) / 1e9:.1f}" if len(st) and st["bytes"].iloc[0] else ""
        when = st["modified_utc"].iloc[0] if len(st) else ""
        rows.append({"Object": obj, "Team": k["team"], "Pool": k["pool"], "Nuclei": f_int(n_cells),
                     "Donors": f_int(n_donors), "Libraries": f_int(int(k["n_libraries"])),
                     "Genes": f_int(int(k["n_genes"])), "Graph built on": k["graph_built_on"],
                     "Annotated from": k["cluster_column_used_for_annotation"] or "(not recorded)",
                     "GB": size, "Modified (UTC)": when, "Path under results/": rel})
        V[f"nuclei_{obj}"] = f_int(n_cells)
        V[f"donors_{obj}"] = f_int(n_donors)
    t = pd.DataFrame(rows)
    claw_missing = stat[(stat["path"].str.startswith("clawbio_skill/TIER1_TIER2/")) &
                        (stat["modified_utc"] == "not present")]
    checked = stat["checked_utc"].iloc[0] if len(stat) else "not checked"
    V["stat_checked_utc"] = checked
    V["clawbio_all_present"] = "no" if len(claw_missing) else "yes"
    notes = (f"Nuclei and donors (a donor counts when it has at least one nucleus in the object) from "
             f"`donor_flags.tsv`, checked equal to `object_keys.tsv`; size and modification time read on NEMO with "
             f"`stat` at {checked} UTC (`inputs/nemo_object_stat.tsv`). "
             + ("ClawBio's ALL object (`clawbio_skill/TIER1_TIER2/data/final/`) was not present at that check, "
                "so B1's inventory covers five objects. " if len(claw_missing) else ""))
    table_block("objects", t, "The pooled objects behind every analysis: one row per team and pool. All are after "
                "each team's quality control, so the teams kept different nuclei.",
                [P_DONORS, P_KEYS, P_STAT], notes=notes, landscape=True,
                align=["l", "l", "l", "r", "r", "r", "r", "l", "l", "r", "l", "l"],
                widths=[11, 8, 12, 8, 6, 6, 6, 16, 14, 5, 14, 40])


def study_labels():
    inv = read_tsv(P_INV, dtype=str)
    lab = {}
    a = inv[(inv["object"] == "EXC_custom") & (inv["column"] == "study")]["values"]
    b = inv[(inv["object"] == "EXC_custom") & (inv["column"] == "study_label")]["values"]
    if len(a) and len(b):
        def parse(s):
            out = {}
            for part in s.iloc[0].split(" | "):
                name, rest = part.split(" (", 1)
                out[rest] = name
            return out
        pa, pb = parse(a), parse(b)
        for key, gse in pa.items():
            if key in pb:
                lab[gse] = pb[key]
    return lab


def table_studies(d, lib, V):
    labels = study_labels()
    rows = []
    for st in S.STUDY_ORDER:
        ds = d[d["study"] == st]
        ls = lib[lib["study"] == st]
        r = {"Study": st, "Label": labels.get(st, ""),
             "Region": "; ".join(sorted(ls["region"].unique())),
             "Chemistry": "; ".join(sorted(ls["chemistry_flag"].map({"10x_v3": "10x v3", "other": "other"})
                                           .unique())),
             "Sort fraction": "; ".join(sorted(ls["sort_fraction"].unique()))}
        for c in S.CONDITION_ORDER:
            r[c] = int((ds["condition"] == c).sum())
        r["Donors"] = len(ds)
        r["Libraries"] = len(ls)
        for obj in OBJECTS:
            r[obj] = int(ds[f"cells_{obj}"].sum())
        rows.append(r)
    t = pd.DataFrame(rows)
    tot = {"Study": "All", "Label": "", "Region": "", "Chemistry": "", "Sort fraction": ""}
    for c in S.CONDITION_ORDER + ["Donors", "Libraries"] + OBJECTS:
        tot[c] = int(t[c].sum())
    t = pd.concat([t, pd.DataFrame([tot])], ignore_index=True)
    show = t.copy()
    for c in OBJECTS:
        show[c] = show[c].map(lambda x: f_int(x) if x else "–")
    show = show.rename(columns={"Non-AD dementia": "Non-AD dem.", "Intermediate": "Interm.",
                                **{o: o.replace("_", " ") for o in OBJECTS}})
    pooled = d[d["donor_pooled"]]
    notes = (f"Donors by condition (shared definition, applied by B1): AD = `ad_path_stage` High; Control = Low; "
             f"Intermediate; Non-AD dementia = other neurodegenerative diagnoses whatever their stage. "
             f"{', '.join(sorted(pooled['study'].unique()))}: each of its {len(pooled)} units is a library pooling "
             f"two donors. The last five columns are nuclei in each pooled object (– : study not in that pool). "
             f"Chemistry 'other' includes GSE243292, whose chemistry B1 inferred as 10x v2 from its barcodes.")
    table_block("studies", show, "The seven studies: design, donors by condition, libraries, and nuclei kept by "
                "each team.", [P_DONORS, P_LIBS, P_INV], notes=notes, landscape=True,
                align=["l", "l", "l", "l", "l"] + ["r"] * 11,
                widths=[9, 22, 18, 8, 22, 3, 4, 4, 4, 4, 4, 7, 7, 7, 7, 7])
    # values for the text
    for c in S.CONDITION_ORDER:
        V[f"n_{c.replace(' ', '_').replace('-', '')}"] = f_int((d["condition"] == c).sum())
    V["n_donors"] = f_int(len(d))
    V["n_libraries"] = f_int(len(lib))
    V["n_studies"] = str(d["study"].nunique())
    V["n_pooled_units"] = str(len(pooled))
    for pool in POOLS:
        dp = donors_in_pool(d, pool)
        V[f"n_donors_{pool}"] = f_int(len(dp))
        V[f"n_AD_{pool}"] = f_int((dp["condition"] == "AD").sum())
        V[f"n_Control_{pool}"] = f_int((dp["condition"] == "Control").sum())
    cs = d[d["condition"] == "Control"]["control_strict"].fillna("")
    V["n_control_strict"] = f_int(cs.str.startswith("Control").sum())
    V["n_control_lowpath"] = f_int(cs.str.startswith("Low pathology").sum())
    lowpath = d[(d["condition"] == "Control") & cs.str.startswith("Low pathology")]
    V["control_lowpath_studies"] = words_list(sorted(lowpath["study"].unique()))
    # controls per study (power)
    ctrl = d[d["condition"] == "Control"].groupby("study").size()
    adn = d[d["condition"] == "AD"].groupby("study").size()
    few = [s for s in S.STUDY_ORDER if ctrl.get(s, 0) <= 4]
    V["few_control_studies"] = words_list([f"{s} ({ctrl.get(s, 0)} control, {adn.get(s, 0)} AD)" for s in few])
    V["condition_sources"] = "; ".join(
        f"{st}: {', '.join(sorted(x for x in set(g['ad_path_stage_source'].fillna('')) if x))}"
        for st, g in d.groupby("study"))
    # inferred sex
    inf = d[d["sex_source"].fillna("").str.contains("XIST|inferred", case=False)]
    V["n_sex_inferred"] = f_int(len(inf))
    V["sex_inferred_studies"] = words_list(sorted(inf["study"].unique()))
    V["n_sex_inferred_studies"] = str(inf["study"].nunique())
    # ClawBio object: which conditions it lacks
    obj = "EXC_clawbio"
    present = d[(d[f"cells_{obj}"] > 0)]
    exc = donors_in_pool(d, "excGSE263468")
    lacking = exc[~exc["donor_id"].isin(present["donor_id"])]
    V["clawbio_missing_donors"] = f_int(len(lacking))
    V["clawbio_missing_conditions"] = words_list([f"{n} {c}" for c, n in lacking["condition"].value_counts()
                                                 .items()])
    return t


def table_flags(d, lib, med, V):
    rows = []
    defs = {
        "sex": ("female; male", "donor", "recorded sex; where not recorded, the custom team's XIST/chrY call"),
        "chemistry": ("10x v3; other", "library", "10x v3 against any other chemistry (10x v2, Drop-seq)"),
        "region": ("frontal; other", "library", "frontal = BA9, DLPFC, prefrontal, frontal (BA10); other = BA7, "
                   "BA17, inferior temporal gyrus, entorhinal cortex"),
        "sort": ("sorted; unsorted", "library", "sorted = GSE263468's NeuN+ fraction and all of GSE327289; nuclei-"
                 "only (DAPI, DyeCycle) sorts count as unsorted"),
        "apoe4": ("ε4 carrier; no ε4", "donor", "at least one ε4 allele, none; recorded genotypes only"),
        "age": ("≥ median; < median", "donor",
                f"at or above the pool's donor median: ALL {f_num(med['age_flag_ALL_median'], 1)} y, "
                f"excGSE263468 {f_num(med['age_flag_excGSE263468_median'], 1)} y"),
        "pmi": ("≥ median; < median", "donor",
                f"at or above the pool's donor median: ALL {f_num(med['pmi_flag_ALL_median'], 1)} h, "
                f"excGSE263468 {f_num(med['pmi_flag_excGSE263468_median'], 1)} h"),
        "study": ("without S; S alone", "donor", "each study left out in turn"),
    }
    for flag in S.FLAG_ORDER:
        groups, unit, rule = defs[flag]
        if flag == "study":
            rec, studies = len(d), d["study"].nunique()
        elif flag in LIBRARY_FLAGS:
            rec = d["donor_id"].isin(lib[lib[f"{flag}_flag"].notna()]["donor_id"]).sum()
            studies = lib[lib[f"{flag}_flag"].notna()]["study"].nunique()
        else:
            col = flag_column(flag, "ALL")
            has = d[col].notna()
            rec, studies = int(has.sum()), d[has]["study"].nunique()
        rows.append({"Flag": S.FLAG_LABELS[flag], "Groups": groups, "Unit": unit, "Rule": rule,
                     "Donors with a value": f"{rec} of {len(d)}", "Studies": f"{studies} of {d['study'].nunique()}"})
        V[f"flag_{flag}_donors"] = str(rec)
        V[f"flag_{flag}_studies"] = str(studies)
    for k, v in med.items():
        V[k] = f_num(v, 1)
    for pool in POOLS:
        dp = donors_in_pool(d, pool)
        for f in ("age", "pmi"):
            has = dp[flag_column(f, pool)].notna()
            V[f"{f}_{pool}_donors"] = str(int(has.sum()))
            V[f"{f}_{pool}_studies"] = words_list(sorted(dp[has]["study"].unique()))
    t = pd.DataFrame(rows)
    notes = ("Definitions are the shared ones, as B1 applied them (`analyses/metadata_structure/README.md`). "
             "A library-level flag can put one donor in both groups: in GSE263468 one donor has several libraries "
             "that differ in chemistry, region and fraction.")
    table_block("flags", t, "The eight metadata flags: groups, unit, rule and coverage (all 184 donors, ALL pool).",
                [P_DONORS, P_LIBS, P_MEDIANS], notes=notes, widths=[8, 12, 6, 50, 8, 6])


def assessability(d, lib, counts, V):
    """Donors of each condition in each half, per pool; the halves that cannot test AD against control."""
    rows = []
    for pool in POOLS:
        dp = donors_in_pool(d, pool)
        for flag in FLAG_HALVES:
            m = membership(d, lib, pool, flag)
            for half in list(FLAG_HALVES[flag]) + ["(not recorded)"]:
                mh = m[m["half"] == half]
                n = {c: int(mh[mh["condition"] == c]["donor_id"].nunique()) for c in S.CONDITION_ORDER}
                if half == "(not recorded)" and sum(n.values()) == 0:
                    continue
                rows.append({"pool": pool, "flag": flag, "half": half, **n})
        for st in sorted(dp["study"].unique()):
            for half, sel in ((f"without {st}", dp["study"] != st), (f"{st} alone", dp["study"] == st)):
                ds = dp[sel]
                n = {c: int((ds["condition"] == c).sum()) for c in S.CONDITION_ORDER}
                rows.append({"pool": pool, "flag": "study", "half": half, **n})
    a = pd.DataFrame(rows)
    a["testable"] = np.where(a["half"] == "(not recorded)", "",
                             np.where((a["AD"] >= MIN_DONORS) & (a["Control"] >= MIN_DONORS), "yes",
                                      "not assessable"))
    # check against B1's own counts (deposited scope)
    dep = counts[counts["scope"] == "deposited"]
    for _, r in dep.iterrows():
        half = r["group"]
        if r["flag"] == "study":
            half = "without " + half.replace("leave out ", "")
        mine = a[(a["pool"] == r["pool"]) & (a["flag"] == r["flag"]) & (a["half"] == half)]
        assert len(mine) == 1, (r["pool"], r["flag"], half)
        for c in S.CONDITION_ORDER:
            assert int(mine[c].iloc[0]) == int(r[f"n_{c}"]), ("count mismatch with B1", r["pool"], r["flag"], half, c)
    # do the team objects differ from the deposited donors in AD or control counts?
    obj_diff = []
    for (pool, scope), g in counts[counts["scope"] != "deposited"].groupby(["pool", "scope"]):
        ref = dep[dep["pool"] == pool].set_index(["flag", "group"])
        gi = g.set_index(["flag", "group"])
        for c in AC:
            delta = (gi[f"n_{c}"] - ref.loc[gi.index, f"n_{c}"]).abs().sum()
            if delta:
                obj_diff.append(f"{scope} ({c})")
    V["objects_differ_in_AD_control"] = words_list(obj_diff) if obj_diff else "none"
    return a


def table_assessability(a, V):
    def cell(r):
        s = f"{r['AD']}/{r['Control']}"
        return f"**{s}** (n.a.)" if r["testable"] == "not assessable" else s

    rows = []
    for pool in POOLS:
        for flag in S.FLAG_ORDER:
            g = a[(a["pool"] == pool) & (a["flag"] == flag)]
            if flag == "study":
                for _, r in g[g["half"].str.endswith("alone")].iterrows():
                    st = r["half"].replace(" alone", "")
                    w = g[g["half"] == f"without {st}"].iloc[0]
                    rows.append({"Pool": pool, "Flag": f"Study: {st}", "Half 1": "without", "AD/Ctrl 1": cell(w),
                                 "Half 2": "alone", "AD/Ctrl 2": cell(r), "Not recorded": ""})
                continue
            h1, h2 = FLAG_HALVES[flag]
            r1 = g[g["half"] == h1].iloc[0]
            r2 = g[g["half"] == h2].iloc[0]
            nr = g[g["half"] == "(not recorded)"]
            rows.append({"Pool": pool, "Flag": S.FLAG_LABELS[flag], "Half 1": S.HALF_LABELS[h1],
                         "AD/Ctrl 1": cell(r1), "Half 2": S.HALF_LABELS[h2], "AD/Ctrl 2": cell(r2),
                         "Not recorded": f"{nr['AD'].iloc[0]}/{nr['Control'].iloc[0]}" if len(nr) else "0/0"})
    t = pd.DataFrame(rows)
    full = a.copy()
    notes = (f"AD/Ctrl: donors of each condition in the half (deposited donors; GSE138852 counted as pooled "
             f"libraries). **Bold (n.a.)**: fewer than {MIN_DONORS} AD or {MIN_DONORS} control donors, so the half "
             f"cannot test AD against control (not assessable). Library-level flags count a donor in each half where "
             f"it has a library. The team objects hold the same AD and control donors as the deposited data "
             f"(differences: {V['objects_differ_in_AD_control']}). Each analysis applies its own unit filters "
             f"(for example a minimum of nuclei per donor, or sorted libraries removed), so its own counts can be "
             f"smaller; each section gives them.")
    table_block("assessability", t, f"Assessability: AD and control donors in each half of each flag, per pool.",
                [P_DONORS, P_LIBS, P_COUNTS], notes=notes, tsv=full,
                widths=[12, 16, 10, 12, 10, 12, 8])
    na = a[a["testable"] == "not assessable"]
    for pool in POOLS:
        x = na[(na["pool"] == pool) & (na["flag"] != "study")]
        V[f"not_assessable_{pool}"] = words_list(
            [f"{S.FLAG_LABELS[r.flag]} {S.HALF_LABELS[r.half]} ({r.AD} AD, {r.Control} control)"
             for r in x.itertuples()])
        y = na[(na["pool"] == pool) & (na["flag"] == "study")]
        V[f"not_assessable_study_{pool}"] = words_list(
            [f"{r.half.replace(' alone', '')} ({r.AD} AD, {r.Control} control)" for r in y.itertuples()])
        V[f"n_not_assessable_{pool}"] = str(len(x))


def separability(d, lib, a, V):
    """Within-study variation of each flag among AD and control donors (libraries for library-level flags)."""
    rows = []
    for pool in POOLS:
        dp = donors_in_pool(d, pool)
        for flag in FLAG_HALVES:
            m = membership(d, lib, pool, flag)
            m = m[m["condition"].isin(AC) & (m["half"] != "(not recorded)")]
            h1, h2 = FLAG_HALVES[flag]
            rec = sorted(m["study"].unique())
            both1, both3 = [], []
            for st, g in m.groupby("study"):
                n = g.groupby(["half", "condition"])["donor_id"].nunique()
                k = [n.get((h, c), 0) for h in (h1, h2) for c in AC]
                if min(k) >= 1:
                    both1.append(st)
                if min(k) >= MIN_DONORS:
                    both3.append(st)
            # Cramér's V between study and half (AD and control donors; libraries for library-level flags)
            if flag in LIBRARY_FLAGS:
                lp = lib[lib["donor_id"].isin(dp["donor_id"]) & lib["condition"].isin(AC)]
                ct = pd.crosstab(lp["study"], lp[f"{flag}_flag"])
            else:
                ct = pd.crosstab(m["study"], m["half"])
            cv = cramers_v(ct)
            if not both1:
                reading = "not separable from study"
            elif not both3:
                reading = f"separable only within {words_list(both1)}, with fewer than {MIN_DONORS} donors " \
                          f"of a condition in a half there"
            else:
                reading = f"separable within {words_list(both3)}"
            rows.append({"pool": pool, "flag": flag, "unit": "library" if flag in LIBRARY_FLAGS else "donor",
                         "studies_recorded": len(rec), "studies_both_halves_both_conditions": len(both1),
                         "studies_list_1": ",".join(both1), "studies_both_halves_3each": len(both3),
                         "studies_list_3": ",".join(both3), "cramers_v": cv, "reading": reading})
    s = pd.DataFrame(rows)
    show = pd.DataFrame({
        "Pool": s["pool"], "Flag": s["flag"].map(S.FLAG_LABELS), "Unit": s["unit"],
        "Studies recording it": s["studies_recorded"],
        "Studies with both halves × both conditions": [f"{n} ({l.replace(',', ', ')})" if n else "0"
                                                       for n, l in zip(s["studies_both_halves_both_conditions"],
                                                                       s["studies_list_1"])],
        f"… with ≥ {MIN_DONORS} donors in each": s["studies_both_halves_3each"],
        "Cramér's V (study × half)": s["cramers_v"].map(lambda x: f_num(x, 2)),
        "Reading": s["reading"]})
    notes = ("A flag is separable from study only where it varies inside a study that holds both conditions: "
             "only there can a flag-by-condition interaction be told apart from a study-by-condition difference. "
             "Counts use AD and control donors with a recorded value (for library-level flags, a donor's libraries, "
             "so in GSE263468 the comparison is within donors). Cramér's V is descriptive: 1 means the half is "
             "fully determined by study. The study flag is not listed: leaving a study out is a study effect by "
             "definition.")
    table_block("separability", show, "Which flags split along study lines.", [P_DONORS, P_LIBS], notes=notes,
                tsv=s, widths=[12, 9, 7, 7, 30, 7, 7, 40])
    for pool in POOLS:
        x = s[s["pool"] == pool]
        ns = x[x["reading"] == "not separable from study"]["flag"].map(S.FLAG_LABELS).tolist()
        V[f"not_separable_{pool}"] = words_list(ns)
        V[f"n_not_separable_{pool}"] = str(len(ns))
        one = x[x["studies_both_halves_both_conditions"] == 1]
        V[f"one_study_only_{pool}"] = words_list(
            [f"{S.FLAG_LABELS[r.flag]} ({r.studies_list_1})" for r in one.itertuples()])
    return s


def cramers_v(ct: pd.DataFrame) -> float:
    if ct.shape[0] < 2 or ct.shape[1] < 2:
        return 1.0 if ct.shape[1] < 2 else float("nan")
    obs = ct.to_numpy(float)
    n = obs.sum()
    exp = obs.sum(1, keepdims=True) @ obs.sum(0, keepdims=True) / n
    chi2 = ((obs - exp) ** 2 / exp).sum()
    k = min(obs.shape) - 1
    return float(np.sqrt(chi2 / (n * k)))


# ------------------------------------------------------------------------------------------------ figures
def fig_cohort(d, t_studies):
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 2.5), gridspec_kw={"width_ratios": [1, 1.15],
                                                                                 "wspace": 0.55})
    ax = axes[0]
    studies = list(reversed(S.STUDY_ORDER))
    left = np.zeros(len(studies))
    for c in S.CONDITION_ORDER:
        vals = np.array([int(((d["study"] == s) & (d["condition"] == c)).sum()) for s in studies])
        ax.barh(studies, vals, left=left, color=S.CONDITION_COLOURS[c], edgecolor="white", linewidth=0.4, label=c,
                height=0.7)
        for i, (v, l0) in enumerate(zip(vals, left)):
            if v >= 4:
                ax.text(l0 + v / 2, i, str(v), ha="center", va="center", fontsize=6,
                        color="white" if c in ("AD", "Control") else "black")
        left += vals
    for i, s in enumerate(studies):
        ax.text(left[i] + 1, i, str(int(left[i])), va="center", fontsize=6.5)
    ax.set_xlabel("Donors")
    ax.set_xlim(0, left.max() * 1.15)
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.45, -0.2), handlelength=1, columnspacing=0.8)
    yl = ax.get_yticklabels()
    for lab in yl:
        if lab.get_text() == "GSE263468":
            lab.set_fontweight("bold")
    S.panel_label(ax, "a", x=-0.3)
    ax.set_title("Donors by condition", loc="left")

    ax = axes[1]
    objs = [("ALL_custom", "custom", True), ("ALL_fable", "fable5.1", True), ("EXC_custom", "custom", False),
            ("EXC_fable", "fable5.1", False), ("EXC_clawbio", "ClawBio", False)]
    offs = {"ALL_custom": -0.28, "ALL_fable": -0.14, "EXC_custom": 0.0, "EXC_fable": 0.14, "EXC_clawbio": 0.28}
    for obj, team, is_all in objs:
        y = np.arange(len(studies)) + offs[obj]
        x = np.array([d.loc[d["study"] == s, f"cells_{obj}"].sum() for s in studies]) / 1e3
        keep = x > 0
        ax.scatter(x[keep], y[keep], s=14, marker=S.TEAM_MARKERS[team],
                   facecolor=S.TEAM_COLOURS[team] if is_all else "white", edgecolor=S.TEAM_COLOURS[team],
                   linewidth=0.8, label=f"{team}, {'ALL' if is_all else 'excGSE263468'}", zorder=3)
    ax.set_yticks(np.arange(len(studies)), studies)
    ax.set_xscale("log")
    ax.set_xlabel("Nuclei in the pooled object (thousands, log scale)")
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.4, -0.2), handletextpad=0.2, columnspacing=0.8)
    S.panel_label(ax, "b", x=-0.3)
    ax.set_title("Nuclei kept by each team", loc="left")
    stem = S.save(fig, figures_dir() / file_stem("fig", "cohort"))
    n = len(d)
    n_pooled = int(d["donor_pooled"].sum())
    fig_block("cohort", stem,
              f"The pooled data. (a) Donors per study by condition, all {n} deposited donors ({n_pooled} GSE138852 "
              f"units are libraries pooling two donors). GSE263468, in bold, is the study left out of the "
              f"excGSE263468 pool. (b) Nuclei per study in each team's pooled object after its quality control "
              f"(filled: ALL; open: excGSE263468). Counts, no intervals. Source: B1 `donor_flags.tsv` (five pooled "
              f"objects, three teams).", [P_DONORS])


def fig_assessability(a):
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 4.6), sharex=True, gridspec_kw={"wspace": 0.75})
    for ax, pool in zip(axes, POOLS):
        g = a[(a["pool"] == pool) & (a["half"] != "(not recorded)")]
        g = g[~g["half"].str.startswith("without")]
        rows = []
        for flag in S.FLAG_ORDER:
            x = g[g["flag"] == flag]
            if flag != "study":
                x = x.set_index("half").loc[list(FLAG_HALVES[flag])].reset_index()
            rows += [r for _, r in x.iterrows()]
        n = len(rows)
        ys = np.arange(n)[::-1]
        for y, r in zip(ys, rows):
            na = r["testable"] == "not assessable"
            if na:
                ax.axhspan(y - 0.5, y + 0.5, color=S.VERDICT_COLOURS["not assessable"], zorder=0, linewidth=0)
            ax.barh(y + 0.18, r["AD"], height=0.34, color=S.CONDITION_COLOURS["AD"], zorder=2)
            ax.barh(y - 0.18, r["Control"], height=0.34, color=S.CONDITION_COLOURS["Control"], zorder=2)
            ax.text(max(r["AD"], r["Control"]) + 1.5, y, f"{r['AD']}/{r['Control']}" + ("  n.a." if na else ""),
                    va="center", fontsize=5.8, fontweight="bold" if na else "normal")
        labels = []
        for r in rows:
            if r["flag"] == "study":
                labels.append(r["half"].replace(" alone", " alone"))
            else:
                labels.append(f"{S.FLAG_LABELS[r['flag']]}: {S.HALF_LABELS[r['half']]}")
        ax.set_yticks(ys, labels)
        for lab, r in zip(ax.get_yticklabels(), rows):
            lab.set_color("black")
        # flag colour bar at the left
        for y, r in zip(ys, rows):
            ax.add_patch(plt.Rectangle((-0.02, y - 0.5), 0.012, 1, transform=ax.get_yaxis_transform(),
                                       color=S.FLAG_COLOURS[r["flag"]], clip_on=False))
        ax.axvline(MIN_DONORS, color="black", linestyle="--", linewidth=0.6, zorder=3)
        ax.set_ylim(-0.6, n - 0.4)
        ax.set_xlabel("Donors")
        ax.set_title(S.POOL_LABELS[pool], loc="left", fontsize=7.5)
    axes[1].set_xlim(0, max(a[a["half"].str.startswith("without") == False][["AD", "Control"]].max()) * 1.3)  # noqa
    handles = [Patch(color=S.CONDITION_COLOURS["AD"], label="AD donors"),
               Patch(color=S.CONDITION_COLOURS["Control"], label="Control donors"),
               Patch(color=S.VERDICT_COLOURS["not assessable"], label=f"not assessable (< {MIN_DONORS} of a "
                                                                      f"condition)"),
               plt.Line2D([], [], color="black", linestyle="--", linewidth=0.6, label=f"{MIN_DONORS} donors")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.04))
    stem = S.save(fig, figures_dir() / file_stem("fig", "assessability"))
    fig_block("assessability", stem,
              f"Assessability of each half. AD (upper bar) and control (lower bar) donors in each half of each flag, "
              f"and in each study alone (leaving a study out always leaves enough donors; the study alone may not). "
              f"Grey rows and 'n.a.': fewer than {MIN_DONORS} donors of a condition, so the half cannot test AD "
              f"against control. Deposited donors of each pool; counts, no intervals; the team objects hold the same "
              f"AD and control donors. Source: B1 `donor_flags.tsv`, `library_flags.tsv`, checked against "
              f"`flag_donor_counts.tsv`.", [P_DONORS, P_LIBS, P_COUNTS])


def fig_flag_study(d, lib):
    cols = [(f, h) for f in FLAG_HALVES for h in FLAG_HALVES[f]]
    fig, axes = plt.subplots(2, 1, figsize=(S.TEXT_WIDTH_IN, 4.2), gridspec_kw={"height_ratios": [7, 6],
                                                                                 "hspace": 0.55})
    for ax, pool in zip(axes, POOLS):
        dp = donors_in_pool(d, pool)
        studies = [s for s in S.STUDY_ORDER if s in set(dp["study"])]
        mat = np.zeros((len(studies), len(cols)))
        txt = [["" for _ in cols] for _ in studies]
        recorded = np.zeros_like(mat, dtype=bool)
        for j, (flag, half) in enumerate(cols):
            m = membership(d, lib, pool, flag)
            for i, st in enumerate(studies):
                ms = m[(m["study"] == st)]
                recorded[i, j] = (ms["half"] != "(not recorded)").any()
                mh = ms[ms["half"] == half]
                nad = mh[mh["condition"] == "AD"]["donor_id"].nunique()
                nc = mh[mh["condition"] == "Control"]["donor_id"].nunique()
                mat[i, j] = nad + nc
                if recorded[i, j] and nad + nc > 0:
                    txt[i][j] = f"{nad}/{nc}"
        vmax = mat.max()
        for i in range(len(studies)):
            for j in range(len(cols)):
                if not recorded[i, j]:
                    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="white", edgecolor="#CCCCCC",
                                               hatch="....", linewidth=0.3))
                    continue
                v = mat[i, j]
                shade = 0.08 + 0.8 * (v / vmax) if v > 0 else 0
                col = S.FLAG_COLOURS[cols[j][0]]
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=col, alpha=shade if v > 0 else 1,
                                           edgecolor="white" if v > 0 else "#DDDDDD", linewidth=0.5,
                                           **({} if v > 0 else {"fill": False})))
                if txt[i][j]:
                    dark = shade > 0.55 and cols[j][0] in ("chemistry", "age", "sort", "sex")
                    ax.text(j, i, txt[i][j], ha="center", va="center", fontsize=5.6,
                            color="white" if dark else "black")
        ax.set_xlim(-0.5, len(cols) - 0.5)
        ax.set_ylim(len(studies) - 0.5, -0.5)
        ax.set_yticks(range(len(studies)), studies)
        ax.set_xticks(range(len(cols)), [S.HALF_LABELS[h] for _, h in cols], rotation=0, fontsize=5.6)
        for k in range(1, len(FLAG_HALVES)):
            ax.axvline(2 * k - 0.5, color="black", linewidth=0.6)
        for k, f in enumerate(FLAG_HALVES):
            ax.text(2 * k + 0.5, -0.75, S.FLAG_LABELS[f], ha="center", va="bottom", fontsize=7, fontweight="bold",
                    color=S.FLAG_COLOURS[f] if f not in ("region", "apoe4") else "#555555")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
        ax.set_title(S.POOL_LABELS[pool], loc="left", fontsize=7.5, pad=12)
    stem = S.save(fig, figures_dir() / file_stem("fig", "flag-study"))
    fig_block("flag-study", stem,
              "Flags by study. Each cell gives the AD/control donors of a study in one half of a flag; the shade "
              "grows with their number. A study whose donors sit in one half only of a flag contributes nothing to "
              "telling that flag apart from study; a flag every study holds in one half only is not separable from "
              "study. Dotted cells: the flag is not recorded for that study. Library-level flags (chemistry, region, "
              "sort) count a donor in each half where it has a library. Age and PMI are split at each pool's own "
              "median. Deposited donors; counts, no intervals. Source: B1 `donor_flags.tsv`, `library_flags.tsv`.",
              [P_DONORS, P_LIBS])


def metadata_facts(d, lib, V):
    """Facts from B1's tables that every analysis depends on (corrected after the review of B1)."""
    g = lib[lib["study"] == "GSE327289"]
    bt = g.groupby(["condition", "batch"])["donor_id"].nunique()
    ad_batches = sorted(g[g["condition"] == "AD"]["batch"].unique())
    ctrl = g[g["condition"] == "Control"]
    n_ctrl = ctrl["donor_id"].nunique()
    other = ctrl[~ctrl["batch"].isin(ad_batches)]["donor_id"].nunique()
    short = lambda b: b.split("_")[-1]  # noqa: E731
    V["g327_ad_batch"] = words_list([short(b) for b in ad_batches])
    V["g327_n_ad_batches"] = str(len(ad_batches))
    V["g327_ctrl_other"] = f"{other} of its {n_ctrl} control donors"
    nad = g[g["condition"] == "Non-AD dementia"]
    V["g327_nonad_batch"] = words_list(sorted({short(b) for b in nad["batch"]}))
    sx = read_tsv(B1 / "sex_gene_detection_by_library.tsv", dtype={"XIST_measured": str})
    x = sx[sx["study"] == "GSE243292"]
    V["g243_xist_measured"] = "yes" if (x["XIST_measured"].str.lower() == "true").all() else "no"
    V["g243_xist_median"] = f"{x['frac_XIST'].median() * 100:.2f}%"
    V["g243_chry_range"] = f"{x['frac_any_chrY'].min() * 100:.0f}% to {x['frac_any_chrY'].max() * 100:.0f}%"
    V["g243_n_libs"] = str(len(x))
    lw = lib[lib["study"] == "GSE243292"]
    if "barcode_whitelist" in lw.columns:
        wl = sorted(set(lw["barcode_whitelist"].fillna("")))
        V["g243_kit"] = wl[0].split("(", 1)[1].rstrip(")") if len(wl) == 1 and "(" in wl[0] else "; ".join(wl)
    inv = read_tsv(P_INV, dtype=str)
    fields = ["ad_path_stage", "ad_stage", "ad_pathology_stage", "disease_group"]
    parts = []
    for obj in OBJECTS:
        have = [f for f in fields if ((inv["object"] == obj) & (inv["column"] == f)).any()]
        parts.append(f"{obj.replace('_', ' ')}: {', '.join('`' + h + '`' for h in have) or 'none of these'}")
    V["condition_fields"] = "; ".join(parts)


def main():
    V = Values("s1")
    d, lib, counts, med, keys = load()
    metadata_facts(d, lib, V)
    table_objects(d, keys, V)
    t_st = table_studies(d, lib, V)
    table_flags(d, lib, med, V)
    a = assessability(d, lib, counts, V)
    table_assessability(a, V)
    separability(d, lib, a, V)
    fig_cohort(d, t_st)
    fig_assessability(a)
    fig_flag_study(d, lib)
    # provenance of B1's tables (they are live: B1 may refresh them)
    from rcommon import source_record
    rec = source_record(P_DONORS)
    V["b1_flags_sha"] = rec["sha256"]
    V["b1_flags_time"] = rec["modified_utc"]
    V.write()
    frag("s1_status", "")


if __name__ == "__main__":
    main()
