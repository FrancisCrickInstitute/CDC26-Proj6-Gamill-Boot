"""B3 review corrections, step 13: analyses that need library-level counts (rules fixed in the log at 13:50Z).

(a) work/g63_libgroups.tsv.gz      GSE263468 All-nuclei units per donor x region x chemistry (core classes, >= 200),
                                   for the region/chemistry sensitivity fit in step 12 (review finding 6)
(b) tables/neun_paired.tsv         NeuN+ against All-nuclei, paired within donor x region (and x chemistry), per donor
                                   mean of the paired difference, AD against control (findings 1b, 1c). Primary
                                   quantity log2(glutamatergic/GABAergic); secondary CLR over the core classes
(c) tables/sort_decomposition_all.tsv  the ALL sorted-material shift taken apart step by step, core basis (1b)
(d) tables/gse327289_descriptive.tsv   GSE327289 against the unsorted studies: shares and zero units per class (1a)
(e) tables/rare_classes_descriptive.tsv  the four classes outside the log-ratio basis, descriptively (5)
(f) tables/gse303823_neuron_check.tsv    where GSE303823's striatal-marker / unresolved neurons sit (fact check, 5)
Inputs: work/counts_sample.tsv.gz, work/units.tsv.gz, work/core_units.tsv.gz, work/b1/*.tsv, work/obs/cus_exc and fab_exc
"""
import sys

import numpy as np
import pandas as pd
from scipy import stats

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
LN2 = np.log(2)
ALLC = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
CORE = ["glut", "gaba", "astro", "oligo", "opc", "micro"]
RARE = ["endo", "vasc", "tcell", "epend"]
NAME = {"glutamatergic neuron": "glut", "GABAergic interneuron": "gaba", "astrocyte": "astro", "oligodendrocyte": "oligo",
        "oligodendrocyte precursor cell": "opc", "microglial cell": "micro", "endothelial cell": "endo",
        "brain vascular cell (mural/fibroblast)": "vasc", "T cell": "tcell", "ependymal cell": "epend"}


def clr(m):
    lg = np.log(np.asarray(m, float) + 0.5)
    return lg - lg.mean(axis=1, keepdims=True)


def ols(Y, study, ad):
    lv = sorted(set(study))
    X = np.column_stack([np.ones(len(study))] + [(study == s).astype(float) for s in lv[1:]] + [ad.astype(float)])
    return np.linalg.lstsq(X, Y, rcond=None)[0][-1] / LN2


def welch(a, b):
    """difference of means a - b, Welch SE, df, p, 95% CI"""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = a.mean() - b.mean()
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    p = 2 * stats.t.sf(abs(d / se), df)
    q = stats.t.ppf(0.975, df)
    return d, se, df, p, d - q * se, d + q * se


def main():
    cs = pd.read_csv(f"{OUT}/work/counts_sample.tsv.gz", sep="\t", keep_default_na=False)
    cs = cs[cs["class"] != "EXCLUDED"].copy()
    cs["cid"] = cs["class"].map(NAME)
    lf = pd.read_csv(f"{OUT}/work/b1/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False)
    cs = cs.merge(lf[["sample_id", "region", "chemistry", "sort_flag", "condition"]], on="sample_id")
    cs = cs[cs.condition.isin(["AD", "Control"])]

    # (a) GSE263468 library groups, All-nuclei only
    g = cs[(cs.study == "GSE263468") & (cs.sort_flag == "unsorted") & cs.source.str.endswith("_all") & cs.cid.isin(CORE)]
    w = g.pivot_table(index=["source", "donor_id", "region", "chemistry", "condition"], columns="cid", values="n",
                      aggfunc="sum", fill_value=0).reindex(columns=CORE, fill_value=0).reset_index()
    w["n_classed"] = w[CORE].sum(axis=1)
    w = w[w.n_classed >= 200]
    w.insert(1, "unit_id", w.donor_id + "|" + w.region + "|" + w.chemistry)
    w.to_csv(f"{OUT}/work/g63_libgroups.tsv.gz", sep="\t", index=False, compression="gzip")

    # (b) NeuN+ against All nuclei, paired
    rows = []
    for src in ["cus_all", "fab_all", "cla_all"]:
        c = cs[(cs.source == src) & (cs.study == "GSE263468")]
        for pairing in (["donor_id", "region"], ["donor_id", "region", "chemistry"]):
            pv = c.pivot_table(index=pairing + ["condition", "sort_flag"], columns="cid", values="n", aggfunc="sum",
                               fill_value=0).reindex(columns=ALLC, fill_value=0)
            pv = pv[pv[CORE].sum(axis=1) >= 200]
            q = {"log2(glut/GABA)": (np.log(pv["glut"] + 0.5) - np.log(pv["gaba"] + 0.5)).to_numpy() / LN2}
            cc = clr(pv[CORE]) / LN2
            for k, name in enumerate(CORE):
                q[f"CLR {name}"] = cc[:, k]
            z = pd.DataFrame(q, index=pv.index).reset_index()
            s = z[z.sort_flag == "sorted"].drop(columns="sort_flag").set_index(pairing + ["condition"])
            a = z[z.sort_flag == "unsorted"].drop(columns="sort_flag").set_index(pairing + ["condition"])
            common = s.index.intersection(a.index)
            for qty in q:
                dif = (s.loc[common, qty] - a.loc[common, qty]).rename("d").reset_index()
                per = dif.groupby(["donor_id", "condition"]).d.mean().reset_index()
                ps = s.loc[common, qty].rename("v").reset_index().groupby(["donor_id", "condition"]).v.mean().reset_index()
                pa = a.loc[common, qty].rename("v").reset_index().groupby(["donor_id", "condition"]).v.mean().reset_index()
                eff_s = ps.v[ps.condition == "AD"].mean() - ps.v[ps.condition == "Control"].mean()
                eff_a = pa.v[pa.condition == "AD"].mean() - pa.v[pa.condition == "Control"].mean()
                d, se, df, p, lo, hi = welch(per.d[per.condition == "AD"], per.d[per.condition == "Control"])
                rows.append(dict(source=src, pairing="+".join(pairing), quantity=qty, n_pairs=len(common),
                                 n_ad=int((per.condition == "AD").sum()), n_ctrl=int((per.condition == "Control").sum()),
                                 ad_effect_neun=eff_s, ad_effect_allnuclei=eff_a, difference=d, se=se, df=df, p=p,
                                 ci_lo=lo, ci_hi=hi))
    nb = pd.DataFrame(rows)
    nb["q_bh_core"] = np.nan
    for key, gg in nb[nb.quantity.str.startswith("CLR")].groupby(["source", "pairing"]):
        p = gg.p.to_numpy(); o = np.argsort(p)
        adj = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
        r = np.empty_like(p); r[o] = np.minimum(adj, 1)
        nb.loc[gg.index, "q_bh_core"] = r
    nb.to_csv(f"{OUT}/tables/neun_paired.tsv", sep="\t", index=False)

    # (c) ALL sorted-material shift, decomposed, core basis
    u = pd.read_csv(f"{OUT}/work/units.tsv.gz", sep="\t")
    u = u[(u.pool == "all") & (u.analysis == "full")]
    rows = []
    for src, gsrc in u.groupby("source"):
        P = gsrc[gsrc.variant == "primary"].set_index("donor_id")
        W = gsrc[gsrc.variant == "with_sorted"].set_index("donor_id")
        steps = {}
        steps["1 primary (sorted excluded)"] = P
        s1 = P.copy()
        both = [d for d in P.index if d in W.index and P.loc[d, "study"] == "GSE263468"]
        s1.loc[both, ALLC] = W.loc[both, ALLC].values
        steps["2 + NeuN+ libraries summed into the same donors"] = s1
        extra = [d for d in W.index if d not in P.index and W.loc[d, "study"] == "GSE263468"]
        s2 = pd.concat([s1, W.loc[extra]])
        steps[f"3 + {len(extra)} donors with NeuN+ libraries only ({int((W.loc[extra, 'condition'] == 'AD').sum())} AD)"] = s2
        for name, d in steps.items():
            e = ols(clr(d[CORE]), d.study.to_numpy(), (d.condition == "AD").to_numpy())
            for k, c in enumerate(CORE):
                rows.append(dict(source=src, step=name, n_ad=int((d.condition == "AD").sum()),
                                 n_ctrl=int((d.condition == "Control").sum()), cls=c, effect_log2=e[k]))
    pd.DataFrame(rows).to_csv(f"{OUT}/tables/sort_decomposition_all.tsv", sep="\t", index=False)

    # (d) GSE327289 descriptively; (e) rare classes descriptively
    ub = pd.read_csv(f"{OUT}/work/units.tsv.gz", sep="\t")
    ub = ub[ub.analysis == "full"]
    rows = []
    for (src, pool, var), gg in ub.groupby(["source", "pool", "variant"]):
        sh = gg[ALLC].div(gg[ALLC].sum(axis=1), axis=0)
        grp = np.where(gg.study == "GSE327289", "GSE327289", "unsorted studies")
        for k in ALLC:
            for gname in np.unique(grp):
                m = grp == gname
                for cond in ("AD", "Control"):
                    mm = m & (gg.condition == cond).to_numpy()
                    if mm.sum() == 0:
                        continue
                    rows.append(dict(source=src, pool=pool, variant=var, group=gname, condition=cond, cls=k,
                                     n_units=int(mm.sum()), median_share_pct=100 * float(np.median(sh[k][mm])),
                                     share_units_zero=float((gg[k][mm] == 0).mean()),
                                     median_classed_nuclei=float(np.median(gg.n_classed[mm]))))
    d = pd.DataFrame(rows)
    d[d.variant == "with_sorted"].to_csv(f"{OUT}/tables/gse327289_descriptive.tsv", sep="\t", index=False)
    d[(d.variant == "primary") & d.cls.isin(RARE)].to_csv(f"{OUT}/tables/rare_classes_descriptive.tsv", sep="\t", index=False)

    # (f) GSE303823 neurons: custom "MSN-like striatal" state and fable5.1 "Neuron (unresolved)", per donor
    don = pd.read_csv(f"{OUT}/work/b1/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
    rows = []
    for fname, col, pat in [("cus_exc", "cell_state", "MSN-like"), ("fab_exc", "cell_type_coarse", "Neuron (unresolved)")]:
        o = pd.read_csv(f"{OUT}/work/obs/{fname}.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                        usecols=["obs_name", col])
        o = o[o.obs_name.str.startswith("GSE303823")]
        hit = o[col].str.contains(pat, regex=False)
        o["lib"] = o.obs_name.str.extract(r"--(.+)$")[0]
        t = o.assign(hit=hit).groupby("lib").agg(n=("hit", "size"), n_hit=("hit", "sum")).reset_index()
        t["donor_id"] = "GSE303823_" + t["lib"]
        t["condition"] = t.donor_id.map(don["condition"])
        t.insert(0, "source", fname)
        t["label"] = pat
        rows.append(t)
    pd.concat(rows).to_csv(f"{OUT}/tables/gse303823_neuron_check.tsv", sep="\t", index=False)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
