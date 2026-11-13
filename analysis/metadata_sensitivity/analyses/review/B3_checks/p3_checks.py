"""Review of B3, part 3: sorted material (paired by donor and region), the ALL sort shift decomposed, structural zeros
in GSE327289, bootstrap interval width, calibration vs interaction, region and chemistry mix in GSE263468."""
import numpy as np
import pandas as pd
from scipy import stats

pd.set_option("display.width", 250); pd.set_option("display.max_rows", 400); pd.set_option("display.max_columns", 40)
C = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
NAME = {"glutamatergic neuron": "glut", "GABAergic interneuron": "gaba", "astrocyte": "astro", "oligodendrocyte": "oligo",
        "oligodendrocyte precursor cell": "opc", "microglial cell": "micro", "endothelial cell": "endo",
        "brain vascular cell (mural/fibroblast)": "vasc", "T cell": "tcell", "ependymal cell": "epend"}
LN2 = np.log(2)
u = pd.read_csv("in/units.tsv.gz", sep="\t")
cs = pd.read_csv("in/counts_sample.tsv.gz", sep="\t", keep_default_na=False)
lf = pd.read_csv("in/b1/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False)


def clr(m):
    lg = np.log(np.asarray(m, float) + 0.5)
    return lg - lg.mean(axis=1, keepdims=True)


def ols(Y, study, ad):
    lv = sorted(set(study))
    X = np.column_stack([np.ones(len(study))] + [(study == s).astype(float) for s in lv[1:]] + [ad.astype(float)])
    return np.linalg.lstsq(X, Y, rcond=None)[0][-1] / LN2


def eff(d):
    return ols(clr(d[C]), d.study.to_numpy(), (d.condition == "AD").to_numpy())


def bh(p):
    p = np.asarray(p); o = np.argsort(p); r = np.empty_like(p)
    r[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    return np.minimum(r, 1)


# ---------------------------------------------------------------- 1. NeuN+ vs All nuclei in GSE263468, paired
print("== 1. GSE263468: AD effect in NeuN+ minus AD effect in All-nuclei, paired within donor x region (log2)")
cc = cs[(cs.study == "GSE263468") & (cs["class"] != "EXCLUDED") & cs.source.str.endswith("_all")].copy()
cc["cid"] = cc["class"].map(NAME)
cc = cc.merge(lf[["sample_id", "region", "chemistry", "sort_flag", "condition"]], on="sample_id")
cc = cc[cc.condition.isin(["AD", "Control"])]
for src in ["cus_all", "fab_all", "cla_all"]:
    c = cc[cc.source == src]
    for pairing in (["donor_id", "region"], ["donor_id", "region", "chemistry"]):
        w = c.pivot_table(index=pairing + ["condition", "sort_flag"], columns="cid", values="n", aggfunc="sum", fill_value=0)
        w = w.reindex(columns=C, fill_value=0)
        w = w[w.sum(axis=1) >= 200]
        z = pd.DataFrame(clr(w), index=w.index, columns=C).reset_index()
        s = z[z.sort_flag == "sorted"].set_index(pairing + ["condition"])[C]
        a = z[z.sort_flag == "unsorted"].set_index(pairing + ["condition"])[C]
        common = s.index.intersection(a.index)
        dif = (s.loc[common] - a.loc[common]).reset_index()
        per_donor = dif.groupby(["donor_id", "condition"])[C].mean().reset_index()   # one value per donor
        ad, ct = per_donor[per_donor.condition == "AD"], per_donor[per_donor.condition == "Control"]
        est = (ad[C].mean() - ct[C].mean()) / LN2
        p = np.array([stats.ttest_ind(ad[k], ct[k], equal_var=False).pvalue for k in C])
        # neurons only: log(glut/gaba) in each fraction
        r = (np.log(w["glut"] + 0.5) - np.log(w["gaba"] + 0.5)).rename("lr").reset_index()
        rs = r[r.sort_flag == "sorted"].set_index(pairing + ["condition"]).lr
        ru = r[r.sort_flag == "unsorted"].set_index(pairing + ["condition"]).lr
        rd = (rs.loc[common] - ru.loc[common]).reset_index().groupby(["donor_id", "condition"]).lr.mean().reset_index()
        tn = stats.ttest_ind(rd.lr[rd.condition == "AD"], rd.lr[rd.condition == "Control"], equal_var=False)
        # AD effect on glut/gaba within each fraction (same donors), for interpretation
        def ad_eff(x):
            x = x.loc[common].reset_index().groupby(["donor_id", "condition"]).lr.mean().reset_index()
            return (x.lr[x.condition == "AD"].mean() - x.lr[x.condition == "Control"].mean()) / LN2
        print(f"{src} paired on {'+'.join(pairing)}: {len(common)} pairs, donors AD {len(ad)} / control {len(ct)}")
        print("   " + "  ".join(f"{k} {e:+.2f} (q {q:.2f})" for k, e, q in zip(C, est, bh(p))))
        print(f"   neurons only, log2(glut/GABA): AD effect NeuN+ {ad_eff(rs):+.2f}, All nuclei {ad_eff(ru):+.2f}, "
              f"difference {(rd.lr[rd.condition=='AD'].mean()-rd.lr[rd.condition=='Control'].mean())/LN2:+.2f}, p {tn.pvalue:.3f}")
# how many GSE263468 donors' NeuN+ and All-nuclei libraries come from different regions
reg = lf[(lf.study == "GSE263468") & lf.condition.isin(["AD", "Control"])].groupby(["donor_id", "condition", "sort_flag"]).region.agg(lambda s: frozenset(s)).unstack()
reg = reg.dropna()
print("donors with both fractions whose region sets differ, by condition:",
      reg[reg.sorted != reg.unsorted].reset_index().condition.value_counts().to_dict(), "of", reg.reset_index().condition.value_counts().to_dict())

# ---------------------------------------------------------------- 2. the ALL sort shift, decomposed
print("\n== 2. ALL: what each part of the sorted material does to the full-data effect (log2)")
for src in ["cus_all", "fab_all", "cla_all"]:
    g = u[u.source == src]
    P = g[(g.variant == "primary") & (g.analysis == "full")].set_index("donor_id")
    W = g[(g.variant == "with_sorted") & (g.analysis == "full")].set_index("donor_id")
    rows = {"primary (B3)": eff(P.reset_index())}
    s1 = P.copy()
    both = [d for d in P.index if d in W.index and P.loc[d, "study"] == "GSE263468"]
    s1.loc[both, C] = W.loc[both, C].values           # GSE263468 donors: All nuclei + NeuN+ summed
    rows["+ NeuN+ summed into donors already in"] = eff(s1.reset_index())
    extra = [d for d in W.index if d not in P.index and W.loc[d, "study"] == "GSE263468"]
    s2 = pd.concat([s1, W.loc[extra]])
    rows[f"+ {len(extra)} NeuN+-only GSE263468 donors ({(W.loc[extra,'condition']=='AD').sum()} AD)"] = eff(s2.reset_index())
    rows["+ GSE327289 (= with_sorted, B3)"] = eff(W.reset_index())
    s3 = pd.concat([P, W[W.study == "GSE327289"]])
    rows["primary + GSE327289 only"] = eff(s3.reset_index())
    print(src); print(pd.DataFrame(rows, index=C).T.round(2).to_string())

# ---------------------------------------------------------------- 3. structural zeros: GSE327289
print("\n== 3. GSE327289 (vascular/immune-selected): classes absent by design, and depth")
for src in ["cus_exc", "fab_exc", "cla_exc"]:
    d = u[(u.source == src) & (u.variant == "with_sorted") & (u.analysis == "full") & (u.study == "GSE327289")]
    Y = clr(d[C]); ad = (d.condition == "AD").to_numpy()
    e = (Y[ad].mean(0) - Y[~ad].mean(0)) / LN2
    zero = (d[C] == 0).mean()
    present = [k for k in C if zero[k] < 0.5]
    dl = np.log(d[present] + 0.5).to_numpy()
    dgm = (dl[ad].mean() - dl[~ad].mean()) * len(present) / len(C) / LN2   # change in the geometric mean from present classes
    print(f"{src}: median classed nuclei AD {d.n_classed[ad].median():.0f} / control {d.n_classed[~ad].median():.0f}; "
          f"share of units with zero: " + ", ".join(f"{k} {zero[k]:.2f}" for k in C))
    print("   GSE327289-only AD effect: " + "  ".join(f"{k} {x:+.2f}" for k, x in zip(C, e)) +
          f"   | minus the change in the geometric mean (what any absent class must show): {-dgm:+.2f}")
cl = u[(u.source == "cla_all") & (u.analysis == "full")]
print("ClawBio: ependymal count is zero in", f"{(cl.epend == 0).mean():.0%}", "of its units (it never labels ependymal cells)")

# ---------------------------------------------------------------- 4. bootstrap percentile interval vs t interval
print("\n== 4. width of B3's within-stratum bootstrap interval / width of limma's t interval (full data, primary)")
lr = pd.read_csv("in/limma_results.tsv", sep="\t")
ef = pd.read_csv("in/effects.tsv", sep="\t")
f = lr[(lr.analysis == "full") & (lr.model == "clr") & (lr.variant == "primary")]
e = ef[(ef.flag == "none") & (ef.variant == "primary")]
m = f.merge(e, left_on=["source", "pool", "variant", "class"], right_on=["source", "pool", "variant", "cls"])
m["t_w"] = 2 * stats.t.ppf(0.975, m.df_total) * m.se
m["b_w"] = m.ci_hi - m.ci_lo
m["ratio"] = m.b_w / m.t_w
print(m.groupby(["pool"]).ratio.describe().round(2).to_string())
h = lr[(lr.analysis == "half") & (lr.model == "clr") & (lr.flag.str.startswith("study:")) & (lr.level == "only")]
eh = ef[ef.flag.str.startswith("study:") & (ef.level == "only")]
mh = h.merge(eh, left_on=["source", "pool", "variant", "flag", "level", "class"], right_on=["source", "pool", "variant", "flag", "level", "cls"])
mh["ratio"] = (mh.ci_hi - mh.ci_lo) / (2 * stats.t.ppf(0.975, mh.df_total) * mh.se)
print("single-study halves:"); print(mh.groupby("flag").ratio.median().round(2).to_string())

# ---------------------------------------------------------------- 5. calibration vs interaction
print("\n== 5. do the two verdict criteria measure the same thing? (assessable, separable, donor-level flags)")
v = pd.read_csv("in/verdicts.tsv", sep="\t")
t = v[v.verdict.isin(["matters", "does not matter detectably"])].copy()
t["pmin"] = t[["h1_pcal", "h2_pcal"]].min(axis=1)
for kind, sel in [("donor-level flags", t.flag.isin(["sex", "apoe4", "pmi", "age"])),
                  ("library-level flags", t.flag.isin(["chemistry", "region", "sort"])),
                  ("study left out", t.flag.str.startswith("study:"))]:
    x = t[sel]
    pc = x.h1_pcal if kind == "study left out" else x.pmin
    rho = stats.spearmanr(pc, x.inter_p).correlation
    print(f"{kind}: n={len(x)}, Spearman(cal p, interaction p) = {rho:.2f}; cal p<0.05: {(pc<0.05).mean():.0%}; "
          f"interaction p<0.05: {(x.inter_p<0.05).mean():.0%}")

# ---------------------------------------------------------------- 6. region and chemistry mix of GSE263468 units, by condition
print("\n== 6. GSE263468 All-nuclei (primary) units: where the nuclei come from, AD vs control (custom labels)")
c = cs[(cs.source == "cus_all") & (cs.study == "GSE263468") & (cs["class"] != "EXCLUDED")].merge(
    lf[["sample_id", "region", "chemistry", "sort_flag", "condition"]], on="sample_id")
c = c[(c.sort_flag == "unsorted") & c.condition.isin(["AD", "Control"])]
for col in ["region", "chemistry"]:
    sh = c.groupby(["donor_id", "condition", col]).n.sum().unstack(fill_value=0)
    sh = sh.div(sh.sum(axis=1), axis=0)
    print(sh.groupby("condition").mean().round(2).to_string())
