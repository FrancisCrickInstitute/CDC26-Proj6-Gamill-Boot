"""F6 step 06: RBFOX3 (NeuN transcript) against capture, across classes, and sorted against unsorted.

Inputs: work/rbfox3_cells/<GSE>.tsv.gz (05), work/libraries.tsv (00c), rbfox3_by_subtype.tsv (03, the
prespecified ranking), F5's paired tables (read-only).
Outputs (top level of the F6 folder):
  rbfox3_vs_capture.tsv               (A) correlation of the RBFOX3 prediction with F5's relative capture
  rbfox3_vs_capture_by_subclass.tsv   (A) the per-subclass values behind it
  rbfox3_by_class.tsv                 (B) RBFOX3 in the twelve broad classes, unsorted material, per study
  rbfox3_sorted_vs_unsorted.tsv       (C) GSE263468 paired 10x units, sorted against unsorted, per class
                                          and per neuronal subclass
Cells everywhere: in the custom team's object, >= 300 genes, not curated 'Exclude (QC)' (as in
rbfox3_by_subtype.tsv). CPM denominator: total_counts_U0. Detection at 1,000 counts: each nucleus thinned
to 1,000 counts over all genes (total_counts_all >= 1,000), expected share with >= 1 RBFOX3 count.
"""
import argparse
import json
import math

import numpy as np
import pandas as pd
from scipy import stats

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
F5 = f"{PROJ}/results/sort_audit/fasttrack/positive"
NEURONAL = ("excitatory_neuron", "inhibitory_neuron")
TWELVE = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
          "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
DEPTH = 1000
MIN_CELLS = 30
MIN_CELLS_DONOR = 10
LN2 = math.log(2)


# ------------------------------------------------------------------------------------------ cells
def load_cells(cells_dir, studies, lib):
    out = []
    for s in studies:
        c = pd.read_csv(f"{cells_dir}/{s}.tsv.gz", sep="\t", keep_default_na=False, dtype=str,
                        usecols=["cell_key", "study", "library", "donor", "rbfox3_count", "total_counts_U0",
                                 "total_counts_all", "n_genes", "cus_in_final", "cus_cell_class", "cus_mmc_subclass",
                                 "cus_mmc_broad", "class_custom", "class_seaad"])
        out.append(c)
    c = pd.concat(out, ignore_index=True)
    for k in ("rbfox3_count", "total_counts_U0", "total_counts_all", "n_genes"):
        c[k] = c[k].astype(np.int64)
    c = c[(c.cus_in_final == "true") & (c.n_genes >= 300) & (c.cus_cell_class != "Exclude (QC)")].copy()
    L = lib.set_index("sample_id")
    for k in ("fraction", "chem_family", "region_group", "chemistry"):
        c[k] = c.library.map(L[k])
    assert c.fraction.notna().all()
    n = c.total_counts_all.values.astype(float)
    k = c.rbfox3_count.values.astype(float)
    deep = n >= DEPTH
    p = np.full(len(c), np.nan)
    p[deep] = 1 - (1 - DEPTH / n[deep]) ** k[deep]
    c["p_det_1000"] = p
    c["deep"] = deep
    c["subclass"] = np.where(c.cus_mmc_broad.isin(NEURONAL), c.cus_mmc_subclass, "")
    return c


def summarise(c, group_col):
    """Per group: pooled CPM, detection, donor mean and SD of CPM."""
    g = c.groupby(group_col)
    out = pd.DataFrame({"n_cells": g.size(), "n_donors": g.donor.nunique(), "rbfox3_counts": g.rbfox3_count.sum(),
                        "total_counts_U0": g.total_counts_U0.sum(),
                        "detect_raw": g.rbfox3_count.apply(lambda x: float((x > 0).mean())),
                        "detect_raw_ge2": g.rbfox3_count.apply(lambda x: float((x > 1).mean())),
                        "n_cells_ge_1000_counts": g.deep.sum(),
                        "detect_at_1000": g.p_det_1000.mean()})
    out["cpm_pooled"] = out.rbfox3_counts / out.total_counts_U0.clip(lower=1) * 1e6
    out["zero_share_at_1000"] = 1 - out.detect_at_1000
    d = c.groupby([group_col, "donor"]).agg(n=("rbfox3_count", "size"), rb=("rbfox3_count", "sum"),
                                            tot=("total_counts_U0", "sum")).reset_index()
    d = d[d.n >= MIN_CELLS_DONOR]
    d["cpm"] = d.rb / d.tot.clip(lower=1) * 1e6
    dd = d.groupby(group_col).cpm.agg(["size", "mean", "std"])
    out["n_donors_ge10"] = dd["size"].reindex(out.index).fillna(0).astype(int)
    out["cpm_donor_mean"] = dd["mean"]
    out["cpm_donor_sd"] = dd["std"]
    return out


def neuronal_reference(c):
    """Mean over assessable neuronal subclasses of log2(CPM + 1): the centring of rbfox3_by_subtype.tsv."""
    s = summarise(c[c.subclass != ""], "subclass")
    s = s[s.n_cells >= MIN_CELLS]
    return float(np.log2(s.cpm_pooled + 1).mean()), len(s)


# ------------------------------------------------------------------------------------------ sources
def paired_libraries(lib, study, chem):
    L = lib[(lib.study == study) & (lib.chem_family == chem)]
    u = L.groupby(["donor", "region_group", "chemistry"])["fraction"].agg(lambda x: set(x))
    paired = u[u.apply(lambda s: {"neun_sorted", "unsorted"} <= s)].index
    key = pd.MultiIndex.from_frame(L[["donor", "region_group", "chemistry"]])
    return set(L[key.isin(paired)].sample_id)


# ------------------------------------------------------------------------------------------ F5 capture
def wmedian(values, weights):
    v, w = np.asarray(values, float), np.asarray(weights, float)
    o = np.argsort(v, kind="mergesort")
    v, w = v[o], w[o]
    cw = np.cumsum(w) / w.sum()
    return float(v[int(np.searchsorted(cw, 0.5 - 1e-12, side="left"))])


class Capture:
    """F5's paired estimator (scripts/f5_lib.py, class Paired, reference 'wmedian'), re-implemented to be
    re-run on resampled donors. Verified against F5's headline table before use."""

    def __init__(self, wide, units, labels, pc=0.5):
        w = wide.set_index(["donor", "region", "chemistry", "fraction"])
        kept = units[units.paired_and_kept.astype(str) == "True"]
        S = np.vstack([w.loc[(r.donor, r.region, r.chemistry, "neun_sorted"), labels].values for r in kept.itertuples()])
        U = np.vstack([w.loc[(r.donor, r.region, r.chemistry, "unsorted"), labels].values for r in kept.itertuples()])
        Ut = np.array([w.loc[(r.donor, r.region, r.chemistry, "unsorted"), "target_total"] for r in kept.itertuples()])
        clr = lambda X: np.log(X + pc) - np.log(X + pc).mean(axis=1, keepdims=True)
        dl = pd.DataFrame(clr(S.astype(float)) - clr(U.astype(float))).groupby(kept.donor.values, sort=True).mean()
        us = pd.DataFrame(U / Ut[:, None]).groupby(kept.donor.values, sort=True).mean()
        self.donors = list(dl.index)
        self.delta, self.ushare = dl.values, us.values
        self.labels = labels

    def theta(self, idx=None):
        idx = np.arange(len(self.donors)) if idx is None else np.asarray(idx)
        m = self.delta[idx].mean(0)
        return (m - wmedian(m, self.ushare[idx].mean(0))) / LN2


# ------------------------------------------------------------------------------------------ A
def rbfox3_score(donor_tab, sources, assess, idx_by_source, subclasses):
    """Median over sources of centred log2(CPM + 1), and median zero share at 1,000 counts."""
    sc, zs = [], []
    for s in sources:
        t = donor_tab[s]
        sel = idx_by_source[s]
        rb = t["rb"][sel].sum(0)
        tot = t["tot"][sel].sum(0)
        pdet = t["pdet"][sel].sum(0)
        ndeep = t["ndeep"][sel].sum(0)
        with np.errstate(invalid="ignore", divide="ignore"):
            l2 = np.log2(rb / np.maximum(tot, 1) * 1e6 + 1)
            z = 1 - pdet / ndeep
        a = assess[s]
        l2c = np.where(a, l2 - np.nanmean(np.where(a, l2, np.nan)), np.nan)
        sc.append(l2c)
        zs.append(np.where(a, z, np.nan))
    return np.nanmedian(np.array(sc), axis=0), np.nanmedian(np.array(zs), axis=0)


def corr(x, y, kind):
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 4:
        return np.nan
    return (stats.spearmanr(x[ok], y[ok])[0] if kind == "spearman" else stats.pearsonr(x[ok], y[ok])[0])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells-dir", default="work/rbfox3_cells")
    ap.add_argument("--libraries", default="work/libraries.tsv")
    ap.add_argument("--subtype-table", default="rbfox3_by_subtype.tsv")
    ap.add_argument("--f5-headline", default=f"{F5}/headline_paired_subclass.tsv")
    ap.add_argument("--f5-wide", default=f"{F5}/tables/cus/g300/paired/wide_subclass_10x.tsv")
    ap.add_argument("--f5-units", default=f"{F5}/tables/cus/g300/paired/units_subclass_10x.tsv")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--perm", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=20261113)
    ap.add_argument("--outdir", default=".")
    args = ap.parse_args()
    rng = np.random.default_rng(args.seed)
    lib = pd.read_csv(args.libraries, sep="\t", keep_default_na=False, dtype=str)
    studies = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE138852", "GSE287652"]
    c = load_cells(args.cells_dir, studies, lib)
    print("cells", len(c), flush=True)
    o = args.outdir

    # ---------------- B: classes in unsorted material ----------------
    srcs = {"GSE263468_unsorted_10x": (c.study == "GSE263468") & (c.fraction == "unsorted") & (c.chem_family == "10x"),
            "GSE263468_unsorted_dropseq": (c.study == "GSE263468") & (c.fraction == "unsorted") & (c.chem_family == "dropseq")}
    for s in studies[1:]:
        srcs[s] = (c.study == s) & (c.fraction == "unsorted")
    rows = []
    for sname, m in srcs.items():
        cs = c[m]
        ref, nref = neuronal_reference(cs)
        for lab in ("class_custom", "class_seaad"):
            t = summarise(cs[cs[lab] != ""], lab)
            neu = summarise(cs[cs[lab].isin(NEURONAL)].assign(all="neurons"), "all").iloc[0]
            for cl in TWELVE + ["outside_vocabulary"]:
                if cl not in t.index:
                    rows.append({"source": sname, "study": cs.study.iloc[0], "labelling": lab, "class": cl, "n_cells": 0})
                    continue
                r = t.loc[cl]
                rows.append({"source": sname, "study": cs.study.iloc[0], "labelling": lab, "class": cl,
                             "n_cells": int(r.n_cells), "n_donors": int(r.n_donors), "n_donors_ge10": int(r.n_donors_ge10),
                             "rbfox3_counts": int(r.rbfox3_counts), "cpm_pooled": r.cpm_pooled,
                             "log2cpm": math.log2(r.cpm_pooled + 1),
                             "centred_log2cpm_vs_neuronal_subclass_mean": math.log2(r.cpm_pooled + 1) - ref,
                             "log2_ratio_to_all_neurons": math.log2(r.cpm_pooled + 1) - math.log2(neu.cpm_pooled + 1),
                             "fold_below_all_neurons": (neu.cpm_pooled + 1) / (r.cpm_pooled + 1),
                             "detect_raw": r.detect_raw, "detect_raw_ge2": r.detect_raw_ge2,
                             "detect_at_1000": r.detect_at_1000, "zero_share_at_1000": r.zero_share_at_1000,
                             "n_cells_ge_1000_counts": int(r.n_cells_ge_1000_counts),
                             "cpm_donor_mean": r.cpm_donor_mean, "cpm_donor_sd": r.cpm_donor_sd,
                             "neurons_cpm_pooled_same_labelling": neu.cpm_pooled,
                             "neurons_detect_at_1000_same_labelling": neu.detect_at_1000,
                             "n_neuronal_subclasses_in_centring": nref, "assessable": bool(r.n_cells >= MIN_CELLS)})
    B = pd.DataFrame(rows)
    B.to_csv(f"{o}/rbfox3_by_class.tsv", sep="\t", index=False, float_format="%.5g")
    print("B written", flush=True)

    # ---------------- C: GSE263468 paired 10x units, sorted vs unsorted ----------------
    pl = paired_libraries(lib, "GSE263468", "10x")
    cp = c[c.library.isin(pl)]
    rows = []
    for lab, col in (("class_custom", "class_custom"), ("class_seaad", "class_seaad"), ("seaad_subclass", "subclass")):
        for g in sorted(set(cp[col]) - {""}):
            r = {"labelling": lab, "group": g}
            per = {}
            for f in ("neun_sorted", "unsorted"):
                x = cp[(cp[col] == g) & (cp.fraction == f)]
                if len(x) == 0:
                    r[f"n_cells_{f}"] = 0
                    continue
                t = summarise(x.assign(all=g), "all").iloc[0]
                r.update({f"n_cells_{f}": int(t.n_cells), f"n_donors_{f}": int(t.n_donors), f"cpm_pooled_{f}": t.cpm_pooled,
                          f"detect_raw_{f}": t.detect_raw, f"detect_at_1000_{f}": t.detect_at_1000,
                          f"cpm_donor_mean_{f}": t.cpm_donor_mean, f"cpm_donor_sd_{f}": t.cpm_donor_sd})
                d = x.groupby("donor").agg(n=("rbfox3_count", "size"), rb=("rbfox3_count", "sum"), tot=("total_counts_U0", "sum"),
                                           pd_=("p_det_1000", "mean"))
                per[f] = d[d.n >= MIN_CELLS_DONOR]
            if "cpm_pooled_neun_sorted" in r and "cpm_pooled_unsorted" in r:
                r["log2_ratio_pooled_sorted_vs_unsorted"] = math.log2(r["cpm_pooled_neun_sorted"] + 1) - math.log2(r["cpm_pooled_unsorted"] + 1)
                both = per["neun_sorted"].join(per["unsorted"], lsuffix="_s", rsuffix="_u", how="inner")
                r["n_paired_donors_ge10_both"] = len(both)
                if len(both) >= 3:
                    lr = np.log2(both.rb_s / both.tot_s * 1e6 + 1) - np.log2(both.rb_u / both.tot_u * 1e6 + 1)
                    m, se = lr.mean(), lr.std(ddof=1) / math.sqrt(len(lr))
                    q = stats.t.ppf(0.975, len(lr) - 1)
                    r.update({"paired_donor_mean_log2_ratio": m, "paired_t_lo": m - q * se, "paired_t_hi": m + q * se,
                              "paired_donors_sorted_higher": int((lr > 0).sum()),
                              "paired_mean_detect_at_1000_diff": float((both.pd__s - both.pd__u).mean())})
            rows.append(r)
    C = pd.DataFrame(rows)
    C.to_csv(f"{o}/rbfox3_sorted_vs_unsorted.tsv", sep="\t", index=False, float_format="%.5g")
    print("C written", flush=True)

    # ---------------- A: RBFOX3 prediction against F5's relative capture ----------------
    H = pd.read_csv(args.f5_headline, sep="\t")
    H = H[(H.source == "cus") & (H.qc == "g300") & (H.stratum == "10x") & H.log2_rc.notna()].set_index("label")
    subcl = list(H.index)
    wide = pd.read_csv(args.f5_wide, sep="\t")
    units = pd.read_csv(args.f5_units, sep="\t")
    cap = Capture(wide, units, subcl)
    th = cap.theta()
    maxdiff = float(np.max(np.abs(th - H.loc[subcl, "log2_rc"].values)))
    print("capture re-implementation, max |difference| from F5:", maxdiff, flush=True)
    assert maxdiff < 1e-9
    pre = pd.read_csv(args.subtype_table, sep="\t").set_index("subtype")
    allsub = list(pre.index)                       # all 18 subclasses: the centring set of the table
    pos = np.array([allsub.index(x) for x in subcl])
    score = pre.loc[subcl, "score_median_centred_log2cpm"].values
    score_no263 = pre.loc[subcl, "score_median_without_GSE263468"].values
    # donor-level RBFOX3 tables for the four frontal unsorted sources (the prespecified score's inputs)
    fr = {"U263_frontal10x": (c.study == "GSE263468") & (c.fraction == "unsorted") & (c.chem_family == "10x") & (c.region_group == "frontal"),
          "U243292": (c.study == "GSE243292") & (c.fraction == "unsorted"),
          "U303823": (c.study == "GSE303823") & (c.fraction == "unsorted"),
          "U284141": (c.study == "GSE284141") & (c.fraction == "unsorted")}
    donor_tab, assess, donors_of = {}, {}, {}
    for s, m in fr.items():
        x = c[m & (c.subclass != "")]
        ds = sorted(x.donor.unique())
        donors_of[s] = ds
        di = {d: i for i, d in enumerate(ds)}
        tabs = {}
        for key, col, fn in (("rb", "rbfox3_count", "sum"), ("tot", "total_counts_U0", "sum"),
                             ("pdet", "p_det_1000", "sum"), ("ndeep", "deep", "sum"), ("n", "rbfox3_count", "size")):
            pv = x.pivot_table(index="donor", columns="subclass", values=col, aggfunc=fn, fill_value=0)
            tabs[key] = pv.reindex(index=ds, columns=allsub, fill_value=0).values.astype(float)
        donor_tab[s] = tabs
        assess[s] = tabs["n"].sum(0) >= MIN_CELLS
    full_idx = {s: np.arange(len(donors_of[s])) for s in fr}
    sc_full, z_full = rbfox3_score(donor_tab, list(fr), assess, full_idx, allsub)
    sc_full, z_full = sc_full[pos], z_full[pos]
    chk = float(np.nanmax(np.abs(sc_full - score)))
    print("score re-computed from cells, max |difference| from rbfox3_by_subtype.tsv:", chk, flush=True)
    broad = pre.loc[subcl, "broad"].values
    subsets = {"all_assessable": np.ones(len(subcl), bool),
               "without_Chandelier": np.array([s != "Chandelier" for s in subcl]),
               "interneurons": broad == "inhibitory_neuron",
               "interneurons_without_Chandelier": (broad == "inhibitory_neuron") & np.array([s != "Chandelier" for s in subcl]),
               "excitatory": broad == "excitatory_neuron"}
    preds = {"prespecified_score": (score, +1), "zero_share_at_1000": (z_full, -1), "score_without_GSE263468": (score_no263, +1)}
    # joint donor bootstrap: GSE263468 donors are shared by the capture estimate and U263_frontal10x
    g263 = sorted(set(cap.donors) | set(donors_of["U263_frontal10x"]))
    cap_pos = {d: i for i, d in enumerate(cap.donors)}
    u263_pos = {d: i for i, d in enumerate(donors_of["U263_frontal10x"])}
    boots = {(p, k, sub): [] for p in preds for k in ("spearman", "pearson") for sub in subsets}
    for b in range(args.boot):
        draw = rng.choice(g263, size=len(g263), replace=True)
        ci = np.array([cap_pos[d] for d in draw if d in cap_pos])
        ui = np.array([u263_pos[d] for d in draw if d in u263_pos])
        idx = {"U263_frontal10x": ui}
        for s in ("U243292", "U303823", "U284141"):
            idx[s] = rng.integers(0, len(donors_of[s]), len(donors_of[s]))
        if len(ci) < 3 or len(ui) < 3:
            continue
        thb = cap.theta(ci)
        scb, zb = rbfox3_score(donor_tab, list(fr), assess, idx, allsub)
        scb, zb = scb[pos], zb[pos]
        # the no-GSE263468 score from the three other sources
        sc3 = rbfox3_score(donor_tab, ["U243292", "U303823", "U284141"], assess, idx, allsub)[0][pos]
        pv = {"prespecified_score": scb, "zero_share_at_1000": zb, "score_without_GSE263468": sc3}
        for p in preds:
            for k in ("spearman", "pearson"):
                for sub, msk in subsets.items():
                    boots[(p, k, sub)].append(corr(pv[p][msk], thb[msk], k))
    # delete-one-donor jackknife over GSE263468 donors (removed from both the capture and U263_frontal10x)
    rows = []
    for p, (x, sign) in preds.items():
        for k in ("spearman", "pearson"):
            for sub, msk in subsets.items():
                est = corr(x[msk], th[msk], k)
                loo = []
                for d in g263:
                    ci = np.array([cap_pos[e] for e in cap.donors if e != d])
                    ui = np.array([u263_pos[e] for e in donors_of["U263_frontal10x"] if e != d])
                    idx = dict(full_idx)
                    idx["U263_frontal10x"] = ui
                    thd = cap.theta(ci)
                    if p == "prespecified_score":
                        xd = rbfox3_score(donor_tab, list(fr), assess, idx, allsub)[0][pos]
                    elif p == "zero_share_at_1000":
                        xd = rbfox3_score(donor_tab, list(fr), assess, idx, allsub)[1][pos]
                    else:
                        xd = x
                    loo.append(corr(xd[msk], thd[msk], k))
                loo = np.array(loo)
                D = len(loo)
                pseudo = D * est - (D - 1) * loo
                se = pseudo.std(ddof=1) / math.sqrt(D)
                q = stats.t.ppf(0.975, D - 1)
                # permutation over subclasses, one-sided in the predicted direction
                xs, ys = x[msk], th[msk]
                ok = np.isfinite(xs) & np.isfinite(ys)
                xs, ys = xs[ok], ys[ok]
                f = (lambda a, b_: stats.spearmanr(a, b_)[0]) if k == "spearman" else (lambda a, b_: stats.pearsonr(a, b_)[0])
                if k == "spearman":
                    rx = stats.rankdata(xs)
                    ry = stats.rankdata(ys)
                    perms = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(args.perm)])
                else:
                    perms = np.array([np.corrcoef(xs, rng.permutation(ys))[0, 1] for _ in range(args.perm)])
                p_one = float((np.sum(sign * perms >= sign * est - 1e-12) + 1) / (args.perm + 1))
                loso = [f(np.delete(xs, i), np.delete(ys, i)) for i in range(len(xs))]
                bv = np.array([v for v in boots[(p, k, sub)] if np.isfinite(v)])
                rows.append({"predictor": p, "predicted_sign": "+" if sign > 0 else "-", "subset": sub, "statistic": k,
                             "n_subclasses": int(ok.sum()), "estimate": est,
                             "perm_p_one_sided": p_one,
                             "boot_lo": np.quantile(bv, 0.025) if len(bv) else np.nan,
                             "boot_hi": np.quantile(bv, 0.975) if len(bv) else np.nan,
                             "boot_share_wrong_sign_or_zero": float(np.mean(sign * bv <= 0)) if len(bv) else np.nan,
                             "n_boot": len(bv),
                             "jk_lo": est - q * se, "jk_hi": est + q * se, "jk_donors": D,
                             "loo_donor_min": float(np.nanmin(loo)), "loo_donor_max": float(np.nanmax(loo)),
                             "loo_subclass_min": float(np.min(loso)), "loo_subclass_max": float(np.max(loso))})
    A = pd.DataFrame(rows)
    A.to_csv(f"{o}/rbfox3_vs_capture.tsv", sep="\t", index=False, float_format="%.4g")
    per = pd.DataFrame({"subclass": subcl, "broad": broad, "rbfox3_rank_prespecified": pre.loc[subcl, "rank"].values,
                        "rbfox3_score_prespecified": score, "rbfox3_score_without_GSE263468": score_no263,
                        "zero_share_at_1000_median": z_full,
                        "f5_log2_rc": H.loc[subcl, "log2_rc"].values, "f5_rc": H.loc[subcl, "rc"].values,
                        "f5_t_lo": 2 ** H.loc[subcl, "t_lo"].values, "f5_t_hi": 2 ** H.loc[subcl, "t_hi"].values,
                        "f5_jk_lo": 2 ** H.loc[subcl, "jk_lo"].values, "f5_jk_hi": 2 ** H.loc[subcl, "jk_hi"].values,
                        "f5_verdict": H.loc[subcl, "verdict"].values})
    per.to_csv(f"{o}/rbfox3_vs_capture_by_subclass.tsv", sep="\t", index=False, float_format="%.4g")
    json.dump({"capture_reimplementation_max_abs_diff": maxdiff, "score_recompute_max_abs_diff": chk,
               "boot": args.boot, "perm": args.perm, "seed": args.seed, "g263_donors_resampled": len(g263)},
              open(f"{o}/work/06_checks.json", "w"), indent=1)
    print("A written", flush=True)


if __name__ == "__main__":
    main()
