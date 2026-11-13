"""B3 step 6: verdicts by the rules fixed in actions_reasons_log.txt (13:10Z), the headline tables, and the
comparison across the three teams' labellings.

Inputs: tables/limma_results.tsv, tables/limma_fits.tsv (step 4); tables/effects.tsv, tables/calibration.tsv,
        tables/flag_design.tsv (step 5); work/units.tsv.gz (step 3)
Outputs: tables/verdicts.tsv            one row per labelling x pool x flag x class
         tables/verdicts_consensus.tsv  one row per pool x flag x class, the three labellings side by side
         tables/headline_<pool>.md      the report's lead tables
         tables/labelling_comparison.tsv  paired-bootstrap differences between labellings, on shared donors
         tables/labelling_summary.tsv   per pool x variant x pair: correlation and sign agreement of effects
"""
import sys

import numpy as np
import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
LN2 = np.log(2)
ALPHA = 0.05
B = 1000
SEED = 20261114
CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
CLASS_NAME = dict(zip(CLASS_IDS, ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
                                  "oligodendrocyte precursor cell", "microglial cell (incl. PVM)", "endothelial cell",
                                  "brain vascular cell (mural/fibroblast)", "T cell (incl. NK)", "ependymal cell"]))
TEAM = {"cus": "custom", "fab": "fable5.1", "cla": "ClawBio"}
FLAG_ORDER = ["sex", "chemistry", "region", "apoe4", "age", "pmi", "sort"]
LEVELS = {"sex": ["female", "male"], "apoe4": ["e4_carrier", "no_e4"], "age": ["ge_median", "lt_median"],
          "pmi": ["ge_median", "lt_median"], "chemistry": ["10x_v3", "other"], "region": ["frontal", "other"],
          "sort": ["unsorted", "sorted"]}


def fmt(x, lo=None, hi=None, nd=2):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    s = f"{x:+.{nd}f}".replace("-", "−")
    if lo is not None and not np.isnan(lo):
        s += f" [{lo:+.{nd}f}, {hi:+.{nd}f}]".replace("-", "−")
    return s


def fp(p):
    if p is None or np.isnan(p):
        return "–"
    return f"{p:.3f}" if p >= 0.001 else f"{p:.0e}"


def verdicts():
    lr = pd.read_csv(f"{OUT}/tables/limma_results.tsv", sep="\t")
    lr = lr[lr["model"] == "clr"]
    eff = pd.read_csv(f"{OUT}/tables/effects.tsv", sep="\t", keep_default_na=False, na_values=[""])
    cal = pd.read_csv(f"{OUT}/tables/calibration.tsv", sep="\t", keep_default_na=False, na_values=[""])
    fd = pd.read_csv(f"{OUT}/tables/flag_design.tsv", sep="\t", keep_default_na=False)
    fd["assessable"] = fd["assessable"].astype(str) == "True"
    fd["separable"] = fd["separable"].astype(str) == "True"
    for c in ("effect", "ci_lo", "ci_hi"):
        eff[c] = eff[c] / LN2
    rows = []
    for _, f in fd.iterrows():
        src, pool, var, flag = f["source"], f["pool"], f["variant"], f["flag"]
        is_study = flag.startswith("study:")
        levels = ["without", "only"] if is_study else LEVELS[flag]
        mode = "cond" if is_study else "strat"
        e = eff[(eff.source == src) & (eff.pool == pool) & (eff.variant == var)]
        it = lr[(lr.source == src) & (lr.pool == pool) & (lr.variant == var) & (lr.analysis == "inter") & (lr.flag == flag)]
        for c in CLASS_IDS:
            r = dict(source=src, team=TEAM[src[:3]], pool=pool, variant=var, flag=flag, cls=c, class_name=CLASS_NAME[c],
                     halves=f["halves"], assessable=f["assessable"], separable=f["separable"],
                     studies_with_both_levels=f["studies_with_both_levels"],
                     within_study_units=f["within_study_units"])
            ef = e[(e.flag == "none") & (e.cls == c)].iloc[0]
            r.update(full=ef.effect, full_lo=ef.ci_lo, full_hi=ef.ci_hi, full_n=f"{ef.n_ad}/{ef.n_ctrl}")
            for i, lv in enumerate(levels, start=1):
                eh = e[(e.flag == flag) & (e.level == lv) & (e.cls == c)]
                ch = cal[(cal.source == src) & (cal.pool == pool) & (cal.variant == var) & (cal.flag == flag) &
                         (cal.level == lv) & (cal.cls == c) & (cal.matching == mode)]
                r[f"level{i}"] = lv
                if len(eh):
                    eh = eh.iloc[0]
                    r.update({f"h{i}": eh.effect, f"h{i}_lo": eh.ci_lo, f"h{i}_hi": eh.ci_hi, f"h{i}_n": f"{eh.n_ad}/{eh.n_ctrl}"})
                else:
                    r.update({f"h{i}": np.nan, f"h{i}_lo": np.nan, f"h{i}_hi": np.nan, f"h{i}_n": "0/0"})
                if len(ch):
                    ch = ch.iloc[0]
                    r.update({f"h{i}_pcal": ch.p_cal, f"h{i}_same_sign": ch.same_sign,
                              f"h{i}_random_same_sign": ch.random_same_sign_share})
                else:
                    r.update({f"h{i}_pcal": np.nan, f"h{i}_same_sign": "", f"h{i}_random_same_sign": np.nan})
            ic = it[it["class"] == c]
            if len(ic):
                ic = ic.iloc[0]
                r.update(inter=ic.estimate / LN2, inter_se=ic.se / LN2, inter_p=ic.p, inter_q=ic.q_bh)
            else:
                r.update(inter=np.nan, inter_se=np.nan, inter_p=np.nan, inter_q=np.nan)
            # verdict, by the rules fixed at 13:10Z
            pcal = [r["h1_pcal"]] if is_study else [r["h1_pcal"], r["h2_pcal"]]
            cal_hit = any((not np.isnan(p)) and p < ALPHA for p in pcal)
            int_hit = (not np.isnan(r["inter_q"])) and r["inter_q"] < ALPHA
            if not f["assessable"]:
                v = "not assessable"
            elif not f["separable"]:
                v = "not separable"
            elif np.isnan(r["inter_q"]):
                v = "not assessable"
            elif int_hit and cal_hit:
                v = "matters"
            else:
                v = "does not matter detectably"
            note = ""
            if v == "does not matter detectably":
                if int_hit:
                    note = "interaction q<0.05, but within the range of random subsets"
                elif cal_hit:
                    note = "outside the random-subset range, but interaction q>=0.05"
            r["verdict"] = v
            r["note"] = note
            rows.append(r)
    v = pd.DataFrame(rows)
    v.to_csv(f"{OUT}/tables/verdicts.tsv", sep="\t", index=False)
    return v


def consensus(v):
    rows = []
    for (pool, var, flag, c), g in v.groupby(["pool", "variant", "flag", "cls"]):
        d = {t: g[g.team == t].iloc[0] if (g.team == t).any() else None for t in TEAM.values()}
        vs = [d[t]["verdict"] if d[t] is not None else "missing" for t in TEAM.values()]
        cons = vs[0] if len(set(vs)) == 1 else "; ".join(f"{t}: {x}" for t, x in zip(TEAM.values(), vs))
        rows.append(dict(pool=pool, variant=var, flag=flag, cls=c, verdict_consensus=cons,
                         **{f"verdict_{t}": x for t, x in zip(TEAM.values(), vs)}))
    cv = pd.DataFrame(rows)
    cv.to_csv(f"{OUT}/tables/verdicts_consensus.tsv", sep="\t", index=False)
    return cv


def short(verdict):
    return {"matters": "**matters**", "does not matter detectably": "no detectable effect",
            "not separable": "not separable", "not assessable": "not assessable"}.get(verdict, verdict)


def headline(v, pool):
    ref = "custom"
    vv = v[(v.pool == pool)]
    flags = [f for f in FLAG_ORDER if f in set(vv.flag)] + sorted(f for f in set(vv.flag) if f.startswith("study:"))
    out = []
    out.append("| Flag (data) | Halves: AD/control units | Cell type | Full data | Half 1 | Half 2 | Agreement vs matched random subsets: p (half 1; half 2) | Interaction flag × condition: log2, q | Verdict (custom; fable5.1; ClawBio) |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for flag in flags:
        g = vv[vv.flag == flag]
        r0 = g[g.team == ref]
        if r0.empty:
            continue
        verds = {t: g[g.team == t].set_index("cls")["verdict"] for t in TEAM.values()}
        per_cls = {c: [verds[t].get(c, "missing") for t in TEAM.values()] for c in CLASS_IDS}
        all_same = len({tuple(x) for x in per_cls.values()}) == 1 and len(set(per_cls[CLASS_IDS[0]])) == 1
        first = r0.iloc[0]
        lv = f"{first.level1}: {first.h1_n}; {first.level2}: {first.h2_n}"
        data = "sorted included" if first.variant == "with_sorted" else "sorted excluded"
        label = flag.replace("study:", "study left out: ") if flag.startswith("study:") else flag
        if all_same and per_cls[CLASS_IDS[0]][0] in ("not separable", "not assessable"):
            vv0 = per_cls[CLASS_IDS[0]][0]
            if vv0 == "not separable":
                st = first.studies_with_both_levels
                why = (f"only {st} holds both levels with both conditions; units there: "
                       f"{first.within_study_units.replace(';', ', ')}" if st else
                       "no study holds both levels with both conditions: the flag splits along study lines")
            elif flag.startswith("study:"):
                why = "the study has fewer than 3 AD or 3 control donors, so its own effect cannot be estimated"
            else:
                why = "a half has fewer than 3 AD or 3 control units"
            out.append(f"| {label} ({data}) | {lv} | all ten | | | | | | {short(vv0)} in all three: {why} |")
            continue
        for c in CLASS_IDS:
            r = r0[r0.cls == c].iloc[0]
            vtxt = "; ".join(short(x) for x in per_cls[c])
            if len(set(per_cls[c])) == 1:
                vtxt = short(per_cls[c][0]) + " (all three)"
            if r.note:
                vtxt += f" — custom: {r.note}"
            pc = f"{fp(r.h1_pcal)}; {fp(r.h2_pcal)}" if not flag.startswith("study:") else f"{fp(r.h1_pcal)} (leave-out half)"
            out.append(f"| {label} ({data}) | {lv} | {CLASS_NAME[c]} | {fmt(r.full, r.full_lo, r.full_hi)} | "
                       f"{fmt(r.h1, r.h1_lo, r.h1_hi)} | {fmt(r.h2, r.h2_lo, r.h2_hi)} | {pc} | "
                       f"{fmt(r.inter)}, q={fp(r.inter_q)} | {vtxt} |")
    md = "\n".join(out) + "\n"
    open(f"{OUT}/tables/headline_{pool}.md", "w").write(md)
    return md


def clr(counts):
    lg = np.log(counts + 0.5)
    return lg - lg.mean(axis=1, keepdims=True)


def ols(Y, study, ad):
    levels = sorted(set(study))
    X = np.column_stack([np.ones(len(study))] + [(study == s).astype(float) for s in levels[1:]] + [ad.astype(float)])
    return np.linalg.lstsq(X, Y, rcond=None)[0][-1]


def labelling_comparison():
    rng = np.random.default_rng(SEED)
    u = pd.read_csv(f"{OUT}/work/units.tsv.gz", sep="\t", keep_default_na=False)
    u = u[u.analysis == "full"]
    rows, summ = [], []
    for (pool, var), g in u.groupby(["pool", "variant"]):
        srcs = sorted(g.source.unique())
        common = set.intersection(*[set(g[g.source == s].donor_id) for s in srcs])
        mats = {}
        for s in srcs:
            d = g[(g.source == s) & g.donor_id.isin(common)].set_index("donor_id").sort_index()
            mats[s] = clr(d[CLASS_IDS].to_numpy(float))
            study = d["study"].to_numpy()
            ad = (d["condition"] == "AD").to_numpy()
        est = {s: ols(mats[s], study, ad) / LN2 for s in srcs}
        strata = pd.Series(list(zip(study, ad)))
        idx_by = [np.flatnonzero((strata == k).to_numpy()) for k in set(strata)]
        boot = {s: np.empty((B, len(CLASS_IDS))) for s in srcs}
        for b in range(B):
            idx = np.concatenate([rng.choice(v, len(v), replace=True) for v in idx_by])
            for s in srcs:
                boot[s][b] = ols(mats[s][idx], study[idx], ad[idx]) / LN2
        for i, a in enumerate(srcs):
            for bsrc in srcs[i + 1:]:
                diff = boot[a] - boot[bsrc]
                lo, hi = np.percentile(diff, 2.5, axis=0), np.percentile(diff, 97.5, axis=0)
                for k, c in enumerate(CLASS_IDS):
                    rows.append(dict(pool=pool, variant=var, a=TEAM[a[:3]], b=TEAM[bsrc[:3]], cls=c, n_common_donors=len(common),
                                     effect_a=est[a][k], effect_b=est[bsrc][k], diff=est[a][k] - est[bsrc][k],
                                     diff_lo=lo[k], diff_hi=hi[k], ci_excludes_0=bool(lo[k] > 0 or hi[k] < 0),
                                     same_sign=bool(np.sign(est[a][k]) == np.sign(est[bsrc][k]))))
                summ.append(dict(pool=pool, variant=var, a=TEAM[a[:3]], b=TEAM[bsrc[:3]], n_common_donors=len(common),
                                 pearson_r=float(np.corrcoef(est[a], est[bsrc])[0, 1]),
                                 same_sign=int((np.sign(est[a]) == np.sign(est[bsrc])).sum()),
                                 max_abs_diff=float(np.max(np.abs(est[a] - est[bsrc]))),
                                 classes_diff_ci_excludes_0=int(sum(r["ci_excludes_0"] for r in rows[-len(CLASS_IDS):]))))
    pd.DataFrame(rows).to_csv(f"{OUT}/tables/labelling_comparison.tsv", sep="\t", index=False)
    pd.DataFrame(summ).to_csv(f"{OUT}/tables/labelling_summary.tsv", sep="\t", index=False)


def sort_contrast():
    """What including the sorted libraries does to the full-data effect: paired bootstrap over donors.
    Each resample draws donors (within study x condition of the with_sorted data); the with_sorted effect uses
    their whole units, the primary effect the unsorted part of the same donors (donors with no unsorted unit,
    i.e. GSE327289 and NeuN-only GSE263468 donors, drop out of the primary side, as in the analysis itself)."""
    rng = np.random.default_rng(SEED + 1)
    u = pd.read_csv(f"{OUT}/work/units.tsv.gz", sep="\t", keep_default_na=False)
    u = u[u.analysis == "full"]
    rows = []
    for (src, pool), g in u.groupby(["source", "pool"]):
        ws = g[g.variant == "with_sorted"].set_index("donor_id")
        pr = g[g.variant == "primary"].set_index("donor_id")
        Yw, Yp = clr(ws[CLASS_IDS].to_numpy(float)), clr(pr[CLASS_IDS].to_numpy(float))
        sw, aw = ws["study"].to_numpy(), (ws["condition"] == "AD").to_numpy()
        sp, ap = pr["study"].to_numpy(), (pr["condition"] == "AD").to_numpy()
        pos = {d: i for i, d in enumerate(pr.index)}
        ew, ep = ols(Yw, sw, aw) / LN2, ols(Yp, sp, ap) / LN2
        strata = pd.Series(list(zip(sw, aw)))
        idx_by = [np.flatnonzero((strata == k).to_numpy()) for k in set(strata)]
        diffs = np.empty((B, len(CLASS_IDS)))
        for b in range(B):
            idx = np.concatenate([rng.choice(v, len(v), replace=True) for v in idx_by])
            pidx = np.array([pos[d] for d in ws.index[idx] if d in pos])
            diffs[b] = ols(Yw[idx], sw[idx], aw[idx]) / LN2 - ols(Yp[pidx], sp[pidx], ap[pidx]) / LN2
        lo, hi = np.percentile(diffs, 2.5, axis=0), np.percentile(diffs, 97.5, axis=0)
        for k, c in enumerate(CLASS_IDS):
            rows.append(dict(source=src, team=TEAM[src[:3]], pool=pool, cls=c, effect_sorted_excluded=ep[k],
                             effect_sorted_included=ew[k], shift=ew[k] - ep[k], shift_lo=lo[k], shift_hi=hi[k],
                             ci_excludes_0=bool(lo[k] > 0 or hi[k] < 0), sign_flips=bool(np.sign(ew[k]) != np.sign(ep[k])),
                             n_units_sorted_excluded=len(pr), n_units_sorted_included=len(ws)))
    pd.DataFrame(rows).to_csv(f"{OUT}/tables/sort_contrast.tsv", sep="\t", index=False)


def meta_analysis():
    """Cross-check of 'study as a covariate': DerSimonian-Laird random-effects meta-analysis of the per-study
    effects (limma CLR fits on each study alone, moderated SE), primary data."""
    lr = pd.read_csv(f"{OUT}/tables/limma_results.tsv", sep="\t")
    lr = lr[(lr.model == "clr") & (lr.variant == "primary")]
    per = lr[(lr.analysis == "half") & lr.flag.str.startswith("study:") & (lr.level == "only")].copy()
    full = lr[lr.analysis == "full"]
    rows = []
    for (src, pool, c), g in per.groupby(["source", "pool", "class"]):
        y, s = g.estimate.to_numpy() / LN2, g.se.to_numpy() / LN2
        w = 1 / s ** 2
        mu_f = np.sum(w * y) / np.sum(w)
        Q = float(np.sum(w * (y - mu_f) ** 2))
        k = len(y)
        tau2 = max(0.0, (Q - (k - 1)) / (np.sum(w) - np.sum(w ** 2) / np.sum(w)))
        wr = 1 / (s ** 2 + tau2)
        mu = np.sum(wr * y) / np.sum(wr)
        se = np.sqrt(1 / np.sum(wr))
        from scipy import stats as _st
        p_q = float(1 - _st.chi2.cdf(Q, k - 1)) if k > 1 else np.nan
        fr = full[(full.source == src) & (full.pool == pool) & (full["class"] == c)]
        rows.append(dict(source=src, team=TEAM[src[:3]], pool=pool, cls=c, k_studies=k,
                         studies=",".join(g.flag.str.replace("study:", "")), re_effect=mu, re_lo=mu - 1.96 * se,
                         re_hi=mu + 1.96 * se, tau2=tau2, I2=max(0.0, (Q - (k - 1)) / Q) if Q > 0 else 0.0, Q=Q, Q_p=p_q,
                         covariate_effect=float(fr.estimate.iloc[0] / LN2) if len(fr) else np.nan,
                         covariate_q=float(fr.q_bh.iloc[0]) if len(fr) else np.nan))
    pd.DataFrame(rows).to_csv(f"{OUT}/tables/meta_analysis.tsv", sep="\t", index=False)


def global_checks(v):
    """How often the calibration and interaction criteria fire across every assessable, separable test, against
    the 5% expected if no flag mattered anywhere."""
    t = v[v.verdict.isin(["matters", "does not matter detectably"])]
    rows = []
    for (pool, team, kind), g in t.assign(kind=np.where(t.flag.str.startswith("study:"), "study", "flag")).groupby(["pool", "team", "kind"]):
        pc = pd.concat([g.h1_pcal] + ([] if kind == "study" else [g.h2_pcal])).dropna()
        rows.append(dict(pool=pool, team=team, kind=kind, n_tests_calibration=len(pc),
                         share_pcal_lt_005=float((pc < ALPHA).mean()), n_tests_interaction=int(g.inter_p.notna().sum()),
                         share_inter_p_lt_005=float((g.inter_p < ALPHA).mean()),
                         n_inter_q_lt_005=int((g.inter_q < ALPHA).sum())))
    pd.DataFrame(rows).to_csv(f"{OUT}/tables/global_checks.tsv", sep="\t", index=False)


def main():
    v = verdicts()
    consensus(v)
    for pool in ("exc", "all"):
        headline(v, pool)
    labelling_comparison()
    sort_contrast()
    meta_analysis()
    global_checks(v)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
