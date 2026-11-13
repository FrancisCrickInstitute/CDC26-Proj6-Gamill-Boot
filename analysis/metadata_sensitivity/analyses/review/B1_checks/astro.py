"""Reviewer's check of B1's astrocyte finding (report section 2, last paragraph).
Reads B1's extracted obs (local copies, md5-identical to NEMO) and B1's flag tables. Read-only."""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

W = "/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/b1/work"
T = "/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables"
src = open("/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/scripts/02_structure_metrics.py").read()
ns = {}
exec(src[src.index("BROAD = {"):src.index("}\n", src.index("BROAD = {")) + 1], ns)
BROAD = ns["BROAD"]
from rv_common import harmonised_sample_id  # noqa: E402

libf = pd.read_csv(f"{T}/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
donf = pd.read_csv(f"{T}/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
rng = np.random.default_rng(1)

SPEC = {"EXC_custom": ("study", "sample_id", "cell_type", "leiden_r1", "8", "7"),
        "EXC_fable": ("study", "sample", "cell_type_coarse", "leiden_int_r1.0", "11", "10")}
per_donor = {}
cellsets = {}
for tag, (sc, lc, lab, cl, hi, lo) in SPEC.items():
    extra = ["orig_barcode"] if False else []
    cols = [sc, lc, lab, cl, "obs_name"] + (["score_Reactive astrocyte", "score_Astrocyte", "cell_state"] if tag == "EXC_custom" else [])
    o = pd.read_parquet(f"{W}/{tag}/obs.parquet", columns=cols)
    lib = np.array([harmonised_sample_id(tag, a, b) for a, b in zip(o[sc].astype(str), o[lc].astype(str))], dtype=object)
    o["donor"] = libf.loc[lib, "donor_id"].to_numpy()
    o["cls"] = o[lab].astype(str).map(BROAD)
    a = o[o.cls == "Astro"]
    g = a.groupby("donor").agg(n_astro=("cls", "size"), n_hi=(cl, lambda s: (s.astype(str) == hi).sum()))
    g["prop_hi"] = g.n_hi / g.n_astro
    nall = o.groupby("donor").size()
    g["oligo_frac"] = o[o.cls == "Oligo"].groupby("donor").size().reindex(g.index).fillna(0) / nall.reindex(g.index)
    g["neuron_frac"] = o[o.cls.isin(["Exc", "Inh", "Neuron_unresolved"])].groupby("donor").size().reindex(g.index).fillna(0) / nall.reindex(g.index)
    per_donor[tag] = g
    if tag == "EXC_custom":
        print("custom: reactive-astrocyte score and cell_state by astro cluster")
        aa = a[a[cl].astype(str).isin([hi, lo])]
        print(aa.groupby(aa[cl].astype(str))[["score_Reactive astrocyte", "score_Astrocyte"]].median().round(3))
        print(pd.crosstab(aa[cl].astype(str), aa["cell_state"].astype(str), normalize="index").round(3).T.head(12))
    print(tag, "cluster sizes", (a[cl].astype(str) == hi).sum(), (a[cl].astype(str) == lo).sum(), "astro total", len(a))


def stat(prop, lab, study, ga="AD", gb="Control"):
    num = den = 0.0
    used = []
    for s in np.unique(study):
        m = study == s
        x, y = prop[m & (lab == ga)], prop[m & (lab == gb)]
        if len(x) >= 2 and len(y) >= 2:
            w = len(x) * len(y) / (len(x) + len(y))
            num += w * (x.mean() - y.mean())
            den += w
            used.append(s)
    return num / den, used


def perm_p(prop, lab, blocks, study, B=4999):
    t0, _ = stat(prop, lab, study)
    nul = []
    for _ in range(B):
        pl = lab.copy()
        for b in np.unique(blocks):
            ii = np.flatnonzero(blocks == b)
            pl[ii] = lab[rng.permutation(ii)]
        nul.append(stat(prop, pl, study)[0])
    nul = np.abs(np.array(nul))
    return t0, (1 + (nul >= abs(t0)).sum()) / (B + 1)


rows = []
for tag, g in per_donor.items():
    d = g[g.n_astro >= 20].copy()
    d["study"] = donf.loc[d.index, "study"].to_numpy()
    d["cond"] = donf.loc[d.index, "condition"].to_numpy()
    lb = libf.reset_index().groupby("donor_id").batch.first()
    d["batch"] = lb.reindex(d.index).to_numpy()
    d = d[d.cond.isin(["AD", "Control"])]
    prop, lab, study = d.prop_hi.to_numpy(), d.cond.to_numpy(), d.study.to_numpy()
    t, p = perm_p(prop, lab, study, study)
    rows.append(dict(object=tag, analysis="B1 statistic, donors permuted within study", diff=t, p=p,
                     n_AD=(lab == "AD").sum(), n_Control=(lab == "Control").sum()))
    blocks = np.where(study == "GSE327289", study + "#" + d.batch.to_numpy(), study)
    t2, p2 = perm_p(prop, lab, blocks, blocks)
    rows.append(dict(object=tag, analysis="study x batch as stratum and block (GSE327289 split by batch)", diff=t2, p=p2))
    for s in sorted(set(study)):
        m = study == s
        x, y = prop[m & (lab == "AD")], prop[m & (lab == "Control")]
        rows.append(dict(object=tag, analysis=f"per study {s}", diff=(x.mean() - y.mean()) if len(x) and len(y) else np.nan,
                         n_AD=len(x), n_Control=len(y)))
    for s in sorted(set(study)):
        m = study != s
        t3, p3 = perm_p(prop[m], lab[m], study[m], study[m], B=1999)
        rows.append(dict(object=tag, analysis=f"leave out {s}", diff=t3, p=p3))
    # white-matter proxy: oligodendrocyte share of the donor's nuclei
    d["AD"] = (d.cond == "AD").astype(int)
    f1 = smf.ols("prop_hi ~ C(study) + AD", data=d).fit()
    f2 = smf.ols("prop_hi ~ C(study) + AD + oligo_frac", data=d).fit()
    rows.append(dict(object=tag, analysis="OLS prop ~ study + AD", diff=f1.params["AD"], p=f1.pvalues["AD"]))
    rows.append(dict(object=tag, analysis="OLS prop ~ study + AD + oligo_frac", diff=f2.params["AD"], p=f2.pvalues["AD"],
                     note=f"oligo_frac coef {f2.params['oligo_frac']:.3f} p {f2.pvalues['oligo_frac']:.3g}"))
    f3 = smf.ols("oligo_frac ~ C(study) + AD", data=d).fit()
    rows.append(dict(object=tag, analysis="OLS oligo_frac ~ study + AD", diff=f3.params["AD"], p=f3.pvalues["AD"]))
    per_donor[tag] = d

res = pd.DataFrame(rows)
pd.set_option("display.width", 250)
print(res.round(4).to_string())
a, b = per_donor["EXC_custom"], per_donor["EXC_fable"]
j = a[["prop_hi", "study", "cond"]].join(b[["prop_hi"]], lsuffix="_custom", rsuffix="_fable", how="inner")
print("donors in both:", len(j), "Pearson r of per-donor GFAP-high share:", round(j.prop_hi_custom.corr(j.prop_hi_fable), 3),
      "Spearman:", round(j.prop_hi_custom.corr(j.prop_hi_fable, method="spearman"), 3))
# within-study correlation (remove study means)
jc = j.copy()
for c in ["prop_hi_custom", "prop_hi_fable"]:
    jc[c] = jc[c] - jc.groupby("study")[c].transform("mean")
print("within-study r:", round(jc.prop_hi_custom.corr(jc.prop_hi_fable), 3))
res.to_csv("out_local/astro_checks.tsv", sep="\t", index=False)
j.to_csv("out_local/astro_per_donor_both_teams.tsv", sep="\t")
