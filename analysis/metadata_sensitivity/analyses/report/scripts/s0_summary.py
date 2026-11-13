"""Summary (section 0): the flag-by-finding matrix, from the verdict files each section script writes
(build/verdicts/<analysis>.tsv) and the design facts of section 1. Analyses not yet in show as 'awaiting result'.
Reviewer notes (scripts/review_notes.tsv: text only, each with its source) are marked on the cells they concern.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd

import rstyle as S
from rcommon import (ANALYSES_META, SCRIPTS, Values, build_root, fig_block, figures_dir, file_stem, included,
                     interim, read_tsv, table_block)

FINDINGS = [("B1", "Embedding structure"), ("B4", "Cell populations (clustering)"), ("B3", "Composition"),
            ("B2", "Differential expression"), ("B5", "Published claims")]
POOLS = ["excGSE263468", "ALL"]
NOTES = SCRIPTS / "review_notes.tsv"


def load():
    rows = []
    for key, _ in FINDINGS:
        p = build_root() / "verdicts" / f"{key}.tsv"
        if included(key) and p.exists():
            rows.append(read_tsv(p, dtype=str))
    v = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(
        columns=["analysis", "pool", "flag", "category", "detail"])
    notes = read_tsv(NOTES, dtype=str) if NOTES.exists() else pd.DataFrame(columns=["analysis", "pool", "flag",
                                                                                     "note"])
    return v, notes


def cell(v, notes, key, pool, flag):
    if not included(key) or not (build_root() / "verdicts" / f"{key}.tsv").exists():
        return "awaiting result", "running", ""
    x = v[(v["analysis"] == key) & (v["pool"] == pool) & (v["flag"] == flag)]
    if not len(x):
        if key == "B5" and pool == "ALL":
            return "not assessable", "claims are from the six excGSE263468 studies", ""
        if interim(key) and not len(v[(v["analysis"] == key) & (v["pool"] == pool)]):
            return "awaiting result", "interim: this pool still running", ""
        return "not assessable", "not tested", ""
    r = x.iloc[0].copy()
    n = notes[(notes["analysis"] == key) & (notes["pool"].isin([pool, "*"])) & (notes["flag"].isin([flag, "*"]))]
    if "category_override" in n.columns:
        ov = n[n["category_override"].fillna("") != ""]
        if len(ov) and ov["category_override"].iloc[0] != r["category"]:
            r["detail"] = f"{r['category']} in the analysis's table; {ov['category_override'].iloc[0]} per the review"
            r["category"] = ov["category_override"].iloc[0]
    specific = n[(n["pool"] != "*") | (n["flag"] != "*")]
    note = "; ".join(specific["note"]) if len(specific) else ""
    if len(n) and r["category"] == "no detectable effect" and not note:
        note = "; ".join(n["note"])
    elif len(n[(n["pool"] == "*") & (n["flag"] == "*")]) and r["category"] == "no detectable effect" and note:
        note += "; " + "; ".join(n[(n["pool"] == "*") & (n["flag"] == "*")]["note"])
    return r["category"], r["detail"], note


B1_OBJ = {"EXC_custom": ("custom", "excGSE263468"), "EXC_fable": ("fable5.1", "excGSE263468"),
          "EXC_clawbio": ("ClawBio", "excGSE263468"), "ALL_custom": ("custom", "ALL"), "ALL_fable": ("fable5.1", "ALL")}
GROUP_COVS = {"condition": "condition", "AD_vs_Control": "AD against control", "sex": "sex", "apoe4": "APOE",
              "age": "age", "age_flag": "age", "pmi": "PMI", "pmi_flag": "PMI"}


def b1_values(V):
    """The summary's statements about B1, computed here from B1's tables (independent of section 3's script)."""
    from rcommon import ANALYSES, analysis_dir, f_p, f_range, words_list
    ANALYSES_REVIEW = ANALYSES / "review"
    t = analysis_dir("metadata_structure") / "tables"
    c = read_tsv(t / "covariate_ranking.tsv")
    d = read_tsv(t / "clusters_defined_by_metadata.tsv")
    df = read_tsv(t / "donor_flags.tsv", dtype=str)
    dn = c[c["covariate"] == "donor"]["r2_within_class"] * 100
    V["b1_donor_range"] = f"{dn.min():.1f}% to {dn.max():.1f}%"
    ad = c[(c["covariate"] == "AD_vs_Control") & (c["p_r2"] < 0.05)]
    V["b1_ad_sig_teams"] = words_list(sorted({B1_OBJ[o][0] for o in ad["object"]}))
    V["b1_n_ad_sig_teams"] = str(len({B1_OBJ[o][0] for o in ad["object"]}))
    sx = c[c["covariate"] == "sex"]
    V["b1_n_sex_sig"] = str(int((sx["p_r2"] < 0.05).sum()))
    V["b1_n_sex_objects"] = str(len(sx))
    V["b1_n_defined"] = str(len(d))
    g = d[d["covariate"].isin(GROUP_COVS)]
    absent = sorted({v for k, v in GROUP_COVS.items()} - {GROUP_COVS[k] for k in g["covariate"]},
                    key=list(dict.fromkeys(GROUP_COVS.values())).index)
    V["b1_group_covs_absent"] = (", ".join(absent[:-1]) + " or " + absent[-1]) if len(absent) > 1 else \
        "".join(absent)
    parts = []
    for r in g.itertuples():
        team, pool = B1_OBJ[r.object]
        col = {"pmi_flag": f"pmi_flag_{pool}", "age_flag": f"age_flag_{pool}"}.get(r.covariate, None)
        rec = ""
        if col and col in df.columns:
            inpool = df[df[f"in_{pool}"].str.lower() == "true"] if f"in_{pool}" in df.columns else df
            st = sorted(inpool[inpool[col].fillna("") != ""]["study"].unique())
            rec = f"; in that pool {GROUP_COVS[r.covariate]} is recorded only for {words_list(st)}" \
                if len(st) == 1 else f"; in that pool {GROUP_COVS[r.covariate]} is recorded for {len(st)} studies"
            rec = rec.replace("; in that pool", ". In that pool")
        if r.covariate in ("pmi_flag", "age_flag"):
            parts.append(f"{team}'s {pool} cluster {r.cluster} ({r.team_label}, {int(r.n_cells):,} nuclei, "
                         f"{r.top_study_share * 100:.0f}% of them from {r.top_study}){rec}, so only those nuclei "
                         f"carry a value, and {r.share * 100:.0f}% of them are "
                         f"{'below' if str(r.value).startswith('lt') else 'at or above'} the pool's median")
        else:
            parts.append(f"{team}'s {pool} cluster {r.cluster} ({r.team_label}, {int(r.n_cells):,} nuclei), "
                         f"{GROUP_COVS[r.covariate]} = {r.value}, top study {r.top_study} "
                         f"({r.top_study_share * 100:.0f}%){rec}")
    # B1 version 2: tests with the library design held fixed, and the Lamp5 candidate
    dft = t / "covariate_tests_design_fixed.tsv"
    if dft.exists():
        x = read_tsv(dft)
        ad = x[(x["covariate"] == "AD_vs_Control") & (x["p_r2"] < 0.05)]
        V["v2_ad_objects"] = words_list([f"{B1_OBJ[o][1]} {B1_OBJ[o][0]} (p {f_p(p)}, q {f_p(q)})"
                                         for o, p, q in zip(ad["object"], ad["p_r2"], ad["q_r2"])]) or "no object"
        ag = x[x["object"].isin(ad["object"]) & (x["covariate"] == "age") & (x["p_r2"] < 0.05)]
        V["v2_ad_age"] = words_list([f"age is beyond its null too (p {f_p(p)})" for p in ag["p_r2"]]) or \
            "age is within its null there"
        # version 3: neighbourhoods judged on the combined neighbour p (mixing and enrichment)
        if "p_combined" in x.columns:
            nb = x[(x["covariate"] == "AD_vs_Control") & (x["p_combined"] < 0.05)]
            V["v3_ad_neigh"] = words_list([f"{B1_OBJ[o][1]} {B1_OBJ[o][0]} (combined p {f_p(p)})"
                                           for o, p in zip(nb["object"], nb["p_combined"])]) or "no object"
            V["v3_ad_neigh_teams"] = words_list(sorted({B1_OBJ[o][0] for o in nb["object"]}))
            nn = x[(x["covariate"] == "AD_vs_Control") & ~(x["p_combined"] < 0.05)]
            V["v3_ad_neigh_not"] = words_list(sorted({B1_OBJ[o][0] for o in nn["object"]} -
                                                     {B1_OBJ[o][0] for o in nb["object"]}))
            sn = x[(x["covariate"] == "sex") & (x["p_combined"] < 0.05)]
            V["v3_sex_neigh"] = words_list([f"{B1_OBJ[o][1]} {B1_OBJ[o][0]} (combined p {f_p(p)}, q {f_p(q)})"
                                            for o, p, q in zip(sn["object"], sn["p_combined"], sn["q_combined"])]) \
                or "no object"
        sx = x[x["covariate"] == "sex"]
        V["v2_sex_r2"] = str(int((sx["p_r2"] < 0.05).sum()))
        both = sx[(sx["p_mixing"] < 0.05) & (sx["p_enrichment"] < 0.05)]
        one = sx[((sx["p_mixing"] < 0.05) ^ (sx["p_enrichment"] < 0.05))]
        V["v2_sex_neigh_both"] = str(len(both))
        V["v2_sex_neigh_one"] = words_list([f"{B1_OBJ[r.object][1]} {B1_OBJ[r.object][0]} (mixing p "
                                            f"{f_p(r.p_mixing)}, enrichment p {f_p(r.p_enrichment)})"
                                            for r in one.itertuples()]) or "no object"
    lamp = t / "cluster_ad_design_check_ALL_custom.tsv"
    if lamp.exists():
        L = read_tsv(lamp)
        d25 = L[(L["cluster"].astype(str) == "25") & L["scheme"].str.startswith("design: unit")].iloc[0]
        V["lamp5"] = f"{d25['diff_AD_minus_Control'] * 100:+.1f} percentage points of AD donors' inhibitory neurons " \
                     f"(p {f_p(d25['p'])})".replace("-", "−")
        per = [float(z.split()[1]) for z in str(d25["per_study"]).split(";")]
        V["lamp5_studies"] = f"{sum(1 for v in per if v > 0)} of {len(per)}"
        lo = L[(L["cluster"].astype(str) == "25") & L["scheme"].str.startswith("design, leave out")]
        V["lamp5_loso_pmax"] = f_p(lo["p"].max())
    ntests = t / "cluster_donor_level_tests_all.tsv"
    if ntests.exists():
        tt = read_tsv(ntests)
        V["b1_n_cluster_tests"] = str(len(tt))
        if lamp.exists():
            ad_t = tt[tt["covariate"] == "AD_vs_Control"]
            n_all = int((ad_t["object"] == "ALL_custom").sum())
            n_any = len(ad_t)
            p0 = float(d25["p"])
            V["lamp5_bonf_obj"] = f"{min(1, p0 * n_all):.2f} (Bonferroni over its object's {n_all} AD tests)"
            V["lamp5_bonf_all"] = f"{min(1, p0 * n_any):.2f} (over all {n_any} AD tests of the five objects)"
    # the review of B1 (analyses/review/B1_checks/): the design held fixed, and the cluster rule under chance
    rv = ANALYSES_REVIEW / "B1_checks"
    if (rv / "rv_perm_all_objects.tsv").exists():
        r = read_tsv(rv / "rv_perm_all_objects.tsv")
        fx = r[r["variant"] == "strata study x design cell; donors within study"]
        ad = fx[(fx["covariate"] == "AD_vs_Control") & (fx["p"] < 0.05)]
        V["rv_ad_objects"] = words_list([f"{B1_OBJ[o][0]}'s {B1_OBJ[o][1]} object" for o in ad["object"]]) or "no object"
        also = fx[fx["object"].isin(ad["object"]) & fx["covariate"].isin(["age", "age_flag", "pmi_flag", "pmi"])
                  & (fx["p"] < 0.05)]
        nm = {"age": "age", "age_flag": "the age split", "pmi_flag": "the PMI split", "pmi": "PMI"}
        V["rv_ad_also"] = words_list(list(dict.fromkeys(nm[c] for c in also["covariate"]))) or "nothing else"
        cond = fx[fx["covariate"] == "condition"]
        V["rv_cond"] = f"{int((cond['p'] < 0.05).sum())} of {len(cond)}"
    if (rv / "cluster_rule_null.tsv").exists():
        n = read_tsv(rv / "cluster_rule_null.tsv")
        n = n[n["covariate"] != "(cluster sizes)"]
        V["rv_chance_range"] = f_range(n["null_mean_after_nesting"], 1)
        V["rv_chance_obj_range"] = f_range(n.groupby("object")["null_mean_after_nesting"].sum(), 1)
    V["b1_n_group_cov_clusters"] = str(len(g))
    V["b1_group_cov_clusters"] = "; ".join(parts) if parts else "none"
    # the mixing test, where the variance test does not flag the covariate
    lab = {"sex": "sex", "apoe4": "APOE", "age_flag": "age", "AD_vs_Control": "AD against control"}
    mx = c[c["covariate"].isin(lab) & (c["q_mixing"] < 0.05) & ~(c["p_r2"] < 0.05)]
    V["b1_n_mixing_only"] = str(len(mx))
    V["b1_mixing_only"] = words_list([f"{lab[r.covariate]} in {B1_OBJ[r.object][1]} {B1_OBJ[r.object][0]} "
                                      f"(q {f_p(r.q_mixing)})" for r in mx.itertuples()])
    # PMI: the median split and the numeric covariate
    pf = c[(c["covariate"] == "pmi_flag") & (c["p_r2"] < 0.05) & (c["q_r2"] < 0.05)]
    V["b1_pmi_flag_sig"] = words_list([f"{B1_OBJ[r.object][1]} {B1_OBJ[r.object][0]} (p {f_p(r.p_r2)}, "
                                       f"q {f_p(r.q_r2)})" for r in pf.itertuples()]) or "no object"
    V["b1_pmi_flag_sig_pools"] = words_list(sorted({B1_OBJ[o][1] for o in pf["object"]})) or "no pool"
    pn = c[c["covariate"] == "pmi"]
    V["b1_pmi_numeric"] = "within its null in every object" if not (pn["p_r2"] < 0.05).any() else \
        "beyond its null in " + words_list([B1_OBJ[o][1] + " " + B1_OBJ[o][0] for o in pn[pn["p_r2"] < 0.05]["object"]])


def _words(keys):
    from rcommon import words_list
    return words_list(list(keys))


def b2_values(V, m):
    """B2 (final) for the summary line, from B2's verdicts_<pool>.tsv and full_de_<pool>.tsv and the matrix."""
    from rcommon import f_num, tables_of, words_list
    from s6_de import plural
    t = tables_of("B2")
    decided = ["does not matter detectably", "matters"]
    two, study, sorted_rows = [], [], []
    for pool, long in (("exc", "excGSE263468"), ("all", "ALL")):
        v = read_tsv(t / f"verdicts_{pool}.tsv")
        d = v[v["verdict"].isin(decided)]
        two.append(d[d["flag"] != "study"].assign(pool=long))
        study.append(d[d["flag"] == "study"].assign(pool=long))
        f = read_tsv(t / f"full_de_{pool}.tsv")
        sorted_rows.append(f[(f["largest_study"] == "GSE327289") & (f["largest_study_share"] > 0.5) &
                             (f["n_sig"] > 0) & ~f["class"].str.contains("perivascular")].assign(pool=long))
        if pool == "exc":
            pvm = f[f["class"].str.contains("perivascular")]
    two, study, srt = pd.concat(two), pd.concat(study), pd.concat(sorted_rows)
    V["b2_two_tested"] = str(len(two))
    if (two["verdict"] == "matters").any():
        print("WARN s0: a two-level flag 'matters' in B2; the hand-written B2 summary line says none does")
    V["b2_two_matters"] = {0: "none"}.get(int((two["verdict"] == "matters").sum()),
                                           str(int((two["verdict"] == "matters").sum())))
    b2 = m[(m["analysis"] == "B2") & (m["flag"] != "study")]
    for pool in POOLS:
        x = b2[(b2["pool"] == pool) & (b2["category"] == "no detectable effect")]
        labs = [S.FLAG_LABELS[f] if S.FLAG_LABELS[f].isupper() else S.FLAG_LABELS[f].lower() for f in x["flag"]]
        V[f"b2_nde_{'exc' if pool != 'ALL' else 'all'}"] = words_list(labs)
    ns = [b2[(b2["pool"] == "ALL") & (b2["flag"] == f)]["category"].iloc[0] for f in ("chemistry", "region")]
    V["b2_chem_region_all"] = ns[0] if ns[0] == ns[1] else f"{ns[0]} (chemistry) and {ns[1]} (region)"
    V["b2_study_tested"] = " and ".join(f"{int((study['pool'] == p).sum())} in {p}" for p in POOLS)
    calls = study[study["verdict"] == "matters"]
    V["b2_study_calls"] = words_list(sorted({f"{plural(r['class'])} without "
                                              f"{str(r['contrast']).replace('leave out ', '')}"
                                              for _, r in calls.iterrows()}))
    V["b2_study_n_calls"] = " and ".join(str(int((calls["pool"] == p).sum())) for p in POOLS)
    V["b2_study_exp"] = " and ".join(f_num(study[study["pool"] == p]["null_false_matters"].sum(), 1) for p in POOLS)
    r = pvm.iloc[0]
    V["b2_pvm_limma"] = str(int(r["n_sig"]))
    V["b2_pvm_edger"] = {0: "none"}.get(int(r["n_sig_edgeR"]), str(int(r["n_sig_edgeR"])))
    V["b2_pvm_donors"] = f"{int(r['n_AD'])} AD and {int(r['n_Control'])} control donors"
    order = list(dict.fromkeys(srt["class"]))
    V["b2_sorted_classes"] = words_list([plural(c) for c in order])
    lo, hi = srt["largest_study_share"].min() * 100, srt["largest_study_share"].max() * 100
    V["b2_sorted_share"] = f"{lo:.0f}–{hi:.0f}%"


def main():
    V = Values("s0")
    v, notes = load()
    rows = []
    for pool in POOLS:
        for flag in S.FLAG_ORDER:
            for key, name in FINDINGS:
                cat, det, note = cell(v, notes, key, pool, flag)
                rows.append({"pool": pool, "flag": flag, "analysis": key, "finding": name, "category": cat,
                             "detail": det, "review_note": note})
    m = pd.DataFrame(rows)
    # figure
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 3.9), gridspec_kw={"wspace": 0.08})
    for ax, pool in zip(axes, POOLS):
        g = m[m["pool"] == pool]
        for i, flag in enumerate(S.FLAG_ORDER):
            for j, (key, name) in enumerate(FINDINGS):
                r = g[(g["flag"] == flag) & (g["analysis"] == key)].iloc[0]
                cat = r["category"]
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[cat],
                                           edgecolor="#444444" if cat == "awaiting result" else "white",
                                           linestyle="--" if cat == "awaiting result" else "-",
                                           linewidth=0.6 if cat == "awaiting result" else 1.0,
                                           hatch=S.VERDICT_HATCH.get(cat, "")))
                if interim(key) and cat != "awaiting result":
                    ax.text(j - 0.38, i - 0.3, "i", fontsize=6.5, ha="center", va="center", fontweight="bold",
                            color="black" if cat not in ("no detectable effect", "not separable") else "white")
                if r["review_note"]:
                    ax.text(j + 0.38, i - 0.3, "†", fontsize=8, ha="center", va="center", fontweight="bold",
                            color="black" if cat not in ("no detectable effect", "not separable") else "white")
        ax.set_xlim(-0.5, len(FINDINGS) - 0.5)
        ax.set_ylim(len(S.FLAG_ORDER) - 0.5, -0.5)
        short = {"B1": "Embed-\nding", "B4": "Clusters", "B3": "Compo-\nsition", "B2": "DE", "B5": "Claims"}
        ax.set_xticks(range(len(FINDINGS)), [f"{short[k]}\n({k}{', interim' if interim(k) else ''})"
                                             for k, _ in FINDINGS], fontsize=6.3)
        ax.set_yticks(range(len(S.FLAG_ORDER)), [S.FLAG_LABELS[f] for f in S.FLAG_ORDER] if pool == POOLS[0]
                      else [""] * len(S.FLAG_ORDER))
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool], fontsize=7.2)
    cats = ["matters", "candidate", "no detectable effect", "not separable", "not assessable", "awaiting result"]
    handles = [S.verdict_patch(c) for c in cats]
    handles.append(plt.Line2D([], [], marker="$†$", color="black", linestyle="", markersize=6,
                              label="a caveat qualifies this cell (review or analysis)"))
    if any(interim(k) for k, _ in FINDINGS):
        handles.append(plt.Line2D([], [], marker="$i$", color="black", linestyle="", markersize=6,
                                  label="interim result: may change when the analysis finishes"))
    fig.legend(handles=handles, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.02), fontsize=6.4)
    stem = S.save(fig, figures_dir() / file_stem("fig", "summary-matrix"))
    fig_block("summary-matrix", stem,
              "Which metadata matters for which finding, so far. Rows: the eight flags; columns: the five kinds of "
              "finding, one per analysis; one panel per pool. Colour: the analysis's verdict for that flag over all "
              "the cell classes, clusters or claims it tested (any 'matters' makes the cell 'matters'). "
              "'Matters' for the embedding (B1) means the flag explains more within-study variance than a restricted "
              "permutation of donors gives; for the other analyses it means the flag changes the AD-against-control "
              "finding by the analysis's own rule. 'Candidate': the rule is met only in part, in one labelling, or "
              "not robustly (B3: a 'matters' in one labelling or lost when one donor is left out). 'Not separable': the flag "
              "splits along study lines. 'Not assessable': too few donors of a condition in a half, or not testable. "
              "Dashed: analysis (or, for an interim analysis, that pool) still running; i: interim result. †: a caveat "
              "from the independent statistical review or from the analysis itself qualifies the cell (table "
              "below and section 9). Verdicts, no intervals; donors and intervals are in each section. Source: each "
              "section's verdict table (`build/verdicts/`), from the analyses' own tables.",
              [build_root() / "verdicts" / f"{k}.tsv" for k, _ in FINDINGS if (build_root() / "verdicts" /
                                                                                f"{k}.tsv").exists()]
              + [NOTES])
    # table
    t = m.copy()
    t["Verdict"] = t["category"] + t["detail"].map(lambda s: f" ({s})" if s else "") + \
        t["review_note"].map(lambda s: f" † {s}" if s else "") + \
        [(" [interim]" if interim(a) and c != "awaiting result" else "") for a, c in zip(t["analysis"], t["category"])]
    wide = t.pivot_table(index=["pool", "flag"], columns="finding", values="Verdict", aggfunc="first").reset_index()
    wide["_p"] = wide["pool"].map({p: i for i, p in enumerate(POOLS)})
    wide["_f"] = wide["flag"].map({f: i for i, f in enumerate(S.FLAG_ORDER)})
    wide = wide.sort_values(["_p", "_f"]).drop(columns=["_p", "_f"])
    wide["flag"] = wide["flag"].map(S.FLAG_LABELS)
    wide = wide.rename(columns={"pool": "Pool", "flag": "Flag"})
    wide = wide[["Pool", "Flag"] + [n for _, n in FINDINGS]]
    table_block("summary-matrix", wide, "Flag by finding type, with what lies behind each verdict.",
                [build_root() / "verdicts" / f"{k}.tsv" for k, _ in FINDINGS if (build_root() / "verdicts" /
                                                                                 f"{k}.tsv").exists()] + [NOTES],
                landscape=True, small=True, tsv=m,
                notes="Each cell: the verdict, then in brackets what it rests on (classes, clusters or claims "
                      "tested; why a flag could not be tested), then any qualification by the independent review or "
                      "by the analysis itself (†, with its source in `scripts/review_notes.tsv`). 'Awaiting result (running)': the analysis "
                      "has not handed back.", widths=[12, 12, 30, 30, 34, 30, 34])
    if included("B1"):
        b1_values(V)
    if included("B2") and not interim("B2"):
        b2_values(V, m)
    n_int = [k for k in ANALYSES_META if included(k) and interim(k)]
    V["interim_phrase"] = (f"{_words(n_int)} on interim results" if len(n_int) == 1 else
                           f"{len(n_int)} of them on interim results" if n_int else "all of them final")
    # the synthesis's lead, only as far as the matrix bears it out
    from rcommon import frag as _frag, words_list as _wl
    sens = m[m["analysis"].isin(["B2", "B3", "B4", "B5"])]
    robust = sens[(sens["category"] == "matters") & (sens["review_note"] == "")]
    qualified = sens[(sens["category"] == "matters") & (sens["review_note"] != "")]
    struct = m[(m["analysis"] == "B1") & (m["category"] == "matters")]
    waiting = sorted(set(m[m["category"] == "awaiting result"]["analysis"]) |
                     set(m[m["detail"].fillna("").str.contains("awaiting")]["analysis"]))
    withdrawn = sens[(sens["category"] != "matters") & (sens["review_note"] != "") &
                     sens["detail"].fillna("").str.contains("rule: matters|interim 'changes'", regex=True)]
    if len(robust) == 0:
        lead = ("- **Across the analyses in, no metadata flag robustly changes a finding.** No flag-by-analysis cell of "
                "the four sensitivity analyses (cell populations, composition, differential expression, published "
                "claims) is 'matters' without a qualification")
        word = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
        one = lambda n, a, b: a if n == 1 else b
        if len(qualified):
            lead += (f"; the {word.get(len(qualified), len(qualified))} 'matters' "
                     f"{one(len(qualified), 'verdict that remains carries', 'verdicts that remain each carry')} one "
                     f"(†), tracing to study, technology or cell-type differences, or to instability on rerun")
        if len(withdrawn):
            why = sorted({"instability on rerun" if "interim 'changes'" in d else "a cell-type mismatch or an "
                          "uncalibrated test" for d in withdrawn["detail"].fillna("")})
            n = len(withdrawn)
            lead += (f"; {word.get(n, n)} {one(n, 'cell', 'cells')} that had been 'matters' by "
                     f"{one(n, 'its', 'an')} analysis's own rule {one(n, 'was', 'were')} withdrawn on review "
                     f"({_wl(why)}; marked †)")
        chance = sens[(sens["category"] != "matters") & sens["detail"].fillna("").str.contains("at chance level")]
        if len(chance):
            who = _wl(sorted({f"{r.analysis}'s " + ("study leave-outs" if r.flag == "study" else
                                                    S.FLAG_LABELS[r.flag].lower()) for r in chance.itertuples()}))
            n = len(chance)
            lead += (f"; in {word.get(n, n)} {'more ' if len(withdrawn) else ''}{one(n, 'cell', 'cells')} ({who}, "
                     f"{_wl(sorted(set(chance['pool']), reverse=True))}) the single 'matters' call among many tests "
                     f"is at the rate chance gives (marked †)")
        lead += (". Each analysis could detect only large effects, so this means that no flag changes a finding "
                 "by much, not that none changes it at all.")
        if len(struct):
            lead += (" For the embedding itself (B1), " + _wl(sorted({S.FLAG_LABELS[f].lower() for f in struct['flag']})) +
                     " structure nuclei of the same donors inside GSE263468 in ALL: a property of the library "
                     "design, not a change in a finding.")
        if waiting:
            lead += " Still to come: " + _wl([f"{k}'s unfinished pool or cell types" for k in waiting]) + "."
    else:
        lead = ("- **Some flags change a finding without qualification:** " + "; ".join(
            f"{S.FLAG_LABELS[r.flag]} in {r.pool} ({r.finding}: {r.detail})" for r in robust.itertuples()) + ".")
    _frag("synthesis_lead", lead)
    V["n_robust_matters"] = str(len(robust))
    V["n_qualified_matters"] = str(len(qualified))
    # generated summary bullets for the analyses whose prose is written by section agents (B4, B2)
    from rcommon import frag, words_list
    names = {"B4": "Cell populations (embedding and clustering)", "B2": "Differential expression"}
    for key, name in names.items():
        if not included(key):
            frag(f"summary_{key}", "")
            continue
        g = m[m["analysis"] == key]
        parts = []
        for pool in POOLS:
            x = g[g["pool"] == pool]
            if (x["category"] == "awaiting result").all():
                parts.append(f"{pool}: still running")
                continue
            mt = x[x["category"] == "matters"]
            nd = x[x["category"] == "no detectable effect"]
            txt = f"{pool}: " + (f"no detectable effect of {words_list([S.FLAG_LABELS[f] for f in nd['flag']])}"
                                 if len(nd) else "no flag testable")
            if len(mt):
                txt += "; " + "; ".join(f"{S.FLAG_LABELS[r.flag]} matters by the analysis's rule "
                                        f"({r.review_note or r.detail})" for r in mt.itertuples())
            if x["detail"].fillna("").str.contains("awaiting").any():
                txt += " (some cell types still running)"
            parts.append(txt)
        status = "interim" if interim(key) else "final"
        sec = ANALYSES_META[key]["section"]
        sn = SCRIPTS / "summary_notes.tsv"
        extra = ""
        if sn.exists():
            snt = read_tsv(sn, dtype=str)
            extra = " ".join(snt[snt["analysis"] == key]["note"].tolist())
            extra = (" " + extra.rstrip(".") + ".") if extra else ""
        frag(f"summary_{key}", f"- **{name} ({key}, {status}).** " + "; ".join(parts) +
             f". Flags that split along study lines are not separable (section {sec})." + extra)
    # values
    for key, _ in FINDINGS:
        V[f"included_{key}"] = "yes" if included(key) else "no"
        V[f"interim_{key}"] = "yes" if interim(key) else "no"
    mt = m[(m["category"] == "matters")]
    V["n_matters_cells"] = str(len(mt))
    V["matters_cells"] = "; ".join(f"{S.FLAG_LABELS[r.flag]} in {r.pool} for {r.finding.lower()} ({r.detail})"
                                   for r in mt.itertuples()) or "none"
    V.write()


if __name__ == "__main__":
    main()
