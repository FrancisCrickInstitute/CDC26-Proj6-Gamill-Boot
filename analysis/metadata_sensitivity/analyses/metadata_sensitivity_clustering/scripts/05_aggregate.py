"""Step 05: compile percentiles, verdicts, per-cluster recovery, the seed ceiling, and figures for one object.

Writes tables/<tag>/*.tsv and figures/<tag>/*.png (in the NEMO folder).
Usage: python scripts/05_aggregate.py --tag EXC_custom [--no-figures]
"""
import argparse
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OBJECTS, OUT, PROTOCOLS, compare, exact_knn, knn_overlap, log, recovery_class  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
ap.add_argument("--no-figures", action="store_true")
a = ap.parse_args()
tag = a.tag
W = f"{OUT}/work/{tag}"
T = f"{OUT}/tables/{tag}"
F = f"{OUT}/figures/{tag}"
os.makedirs(T, exist_ok=True)
os.makedirs(F, exist_ok=True)
P = PROTOCOLS[OBJECTS[tag][6]]
threads = int(os.environ.get("B4_THREADS", "4"))
cells = pd.read_parquet(f"{W}/cells.parquet")
halves = pd.read_csv(f"{W}/design/halves.tsv", sep="\t", keep_default_na=False)
R0 = f"{W}/reference/seed0"
ref = {arm: np.load(f"{R0}/clusters_{arm}.npy") for arm in ("H", "U")}

# ---------------------------------------------------------------- reference clusters, named by the team's labels
lab_cols = [c for c in ("team_cell_type", "team_cell_state", "team_cell_type_coarse") if c in cells.columns]
rc_rows = []
for arm in ("H", "U"):
    cl = ref[arm]
    for c in np.unique(cl):
        m = cl == c
        sub = cells.loc[m]
        row = {"arm": arm, "ref_cluster": int(c), "n_cells": int(m.sum()), "n_donors": int(sub["donor"].nunique())}
        for lc in lab_cols:
            vc = sub[lc].value_counts(normalize=True)
            row[f"{lc}_majority"] = vc.index[0]
            row[f"{lc}_frac"] = round(float(vc.iloc[0]), 3)
        st = sub["study"].value_counts(normalize=True)
        row["top_study"] = st.index[0]
        row["top_study_frac"] = round(float(st.iloc[0]), 3)
        row["n_studies_ge5pct"] = int((st >= 0.05).sum())
        dn = sub["donor"].value_counts(normalize=True)
        row["top_donor"] = dn.index[0]
        row["top_donor_frac"] = round(float(dn.iloc[0]), 3)
        row["donors_for_90pct"] = int(np.searchsorted(np.cumsum(dn.to_numpy()), 0.9 - 1e-9) + 1)
        # B1's rule for a cluster defined by donors: one donor >= 90 %, or two donors hold 90 %
        row["one_or_two_donor_cluster"] = bool(row["donors_for_90pct"] <= 2)
        row["defining_donors"] = ",".join(dn.index[:row["donors_for_90pct"]]) if row["one_or_two_donor_cluster"] else ""
        # best-matching team cluster, and B1's reading of it if B1 listed it as defined by one metadata value
        tc = next((c for c in ("team_cluster", "team_leiden_int_r1.0") if c in cells.columns), None)
        if tc:
            inter = sub[tc].value_counts()
            tsize = cells[tc].value_counts()
            jac = (inter / (m.sum() + tsize.reindex(inter.index) - inter)).sort_values(ascending=False)
            row["team_cluster_best"] = str(jac.index[0])
            row["team_cluster_jaccard"] = round(float(jac.iloc[0]), 3)
        rc_rows.append(row)
RC = pd.DataFrame(rc_rows)
lab0 = lab_cols[1] if "team_cell_state" in lab_cols else lab_cols[0]
RC["name"] = RC.apply(lambda r: f"{r['arm']}{r['ref_cluster']} {r[lab0 + '_majority']}", axis=1)
b1f = f"{OUT}/ref/b1_tables/clusters_defined_by_metadata.tsv"
if os.path.exists(b1f) and "team_cluster_best" in RC.columns:
    b1 = pd.read_csv(b1f, sep="\t", dtype=str, keep_default_na=False)
    b1 = b1[b1["object"] == tag].set_index("cluster")
    RC["b1_defined_by"] = [f"{b1.loc[c, 'defined_by']}: {b1.loc[c, 'covariate']}={b1.loc[c, 'value']}"
                           if (c in b1.index and j >= 0.5) else "" for c, j in zip(RC["team_cluster_best"],
                                                                                 RC["team_cluster_jaccard"])]
else:
    RC["b1_defined_by"] = ""
RC.to_csv(f"{T}/reference_clusters.tsv", sep="\t", index=False)
names = {(r.arm, r.ref_cluster): r["name"] for _, r in RC.iterrows()}
log("reference clusters", RC.groupby("arm").size().to_dict())

# ---------------------------------------------------------------- results
recs = [json.load(open(f)) for f in glob.glob(f"{W}/results/*.json")]
R = pd.DataFrame(recs)
log("results", len(R), R["kind"].value_counts().to_dict() if len(R) else {})
R.to_csv(f"{T}/all_runs.tsv", sep="\t", index=False)
CL = pd.concat([pd.read_parquet(f) for f in glob.glob(f"{W}/results/*_clusters.parquet")], ignore_index=True) \
    if len(R) else pd.DataFrame()


def pct_p(x, null):
    null = np.asarray(null, float)
    null = null[~np.isnan(null)]
    if len(null) == 0 or x is None or np.isnan(x):
        return np.nan, np.nan, 0
    below, ties = (null < x).sum(), (null == x).sum()
    return 100.0 * (below + 0.5 * ties) / len(null), (1 + (null <= x).sum()) / (len(null) + 1), len(null)


def tail_ci(x, null):
    """Clopper-Pearson 95 % interval for the tail probability P(null <= x) (review, finding 4)."""
    from scipy.stats import beta
    null = np.asarray(null, float)
    null = null[~np.isnan(null)]
    R_, b = len(null), int((null <= x).sum())
    lo = 0.0 if b == 0 else float(beta.ppf(0.025, b, R_ - b + 1))
    hi = 1.0 if b == R_ else float(beta.ppf(0.975, b + 1, R_ - b))
    return lo, hi


def cp_label(cis):
    """'changes' if a decisive measure's interval lies wholly at or below 0.025, 'unresolved' if one straddles it,
    else 'holds' (methods 1.8; applied post hoc to excGSE263468)."""
    if any(hi <= 0.025 for lo, hi in cis):
        return "changes"
    if any(lo < 0.025 for lo, hi in cis):
        return "unresolved"
    return "holds"


MEAS = [("ami", "AMI"), ("knn_pres", "kNN preservation"), ("mean_best_jaccard", "mean best Jaccard"), ("ari", "ARI")]
rows = []
for _, h in halves.iterrows():
    hid = h["duplicate_of"] or h["half_id"]
    row = {k: h[k] for k in ("half_id", "flag", "group", "unit", "n_units", "n_cells", "n_target", "status",
                             "studies", "studies_split", "studies_whole", "cells_in_split_studies",
                             "n_by_condition", "log10_distinct_matched_draws", "duplicate_of")}
    hr = R[(R["kind"] == "half") & (R["half_id"] == hid)] if len(R) else pd.DataFrame()
    if hr.empty:
        row["verdict_H"] = row["verdict_U"] = "not run"
        rows.append(row)
        continue
    hr = hr.iloc[0]
    row["n_cells_run"] = int(hr["n_cells"])
    row["hvg_jaccard_vs_ref"] = round(float(hr["hvg_jaccard_vs_ref"]), 3)
    row["hvg_fallback"] = hr.get("hvg_fallback", "")
    nullkind = "match" if h["status"] == "testable" else "size"
    nl = R[(R["kind"] == nullkind) & (R["half_id"] == hid)]
    row["null_kind"] = nullkind if len(nl) else ""
    row["n_null"] = int(len(nl))
    if len(nl):
        row["null_cells_short"] = int((nl["n_cells"] < nl["n_target"]).sum())
    for arm in ("H", "U"):
        ps = []
        row[f"n_clusters_{arm}"] = int(hr[f"n_clusters_{arm}"])
        row[f"n_dissolved_{arm}"] = int(hr[f"n_dissolved_{arm}"])
        for m, _ in MEAS:
            x = float(hr[f"{m}_{arm}"])
            row[f"{m}_{arm}"] = round(x, 4)
            if len(nl):
                nv = nl[f"{m}_{arm}"].astype(float).to_numpy()
                pc, p, n = pct_p(x, nv)
                row[f"{m}_{arm}_null_median"] = round(float(np.median(nv)), 4)
                row[f"{m}_{arm}_null_p05"] = round(float(np.percentile(nv, 5)), 4)
                row[f"{m}_{arm}_null_p95"] = round(float(np.percentile(nv, 95)), 4)
                row[f"{m}_{arm}_pct"] = round(pc, 1)
                row[f"{m}_{arm}_p"] = round(p, 4)
                sd = float(np.std(nv, ddof=1)) if len(nv) > 1 else np.nan
                row[f"{m}_{arm}_z"] = round((x - float(np.mean(nv))) / sd, 2) if sd and sd > 0 else np.nan
                if m in ("ami", "knn_pres"):
                    ps.append(p)
                    lo, hi = tail_ci(x, nv)
                    row[f"{m}_{arm}_tail_ci"] = f"[{lo:.3f}, {hi:.3f}]"
        if h["status"] == "testable":
            if len(nl) < 10:
                v = "not run (null incomplete)"
            else:
                v = "structure changes" if min(ps) <= 0.025 else "structure holds"
                cis_ = [tail_ci(float(hr[f"{m}_{arm}"]), nl[f"{m}_{arm}"].astype(float).to_numpy())
                        for m in ("ami", "knn_pres")]
                row[f"cp_label_{arm}"] = cp_label(cis_)
        else:
            v = h["status"]
        row[f"verdict_{arm}"] = v
    rows.append(row)
HT = pd.DataFrame(rows)
HT.to_csv(f"{T}/headline.tsv", sep="\t", index=False)

# ---------------------------------------------------------------- ALL library flags: library-type-matched null (1.8)
if len(R) and (R["kind"] == "halflib").any():
    HLm = pd.read_csv(f"{W}/design/halves_libmatch.tsv", sep="\t", keep_default_na=False)
    lrows = []
    for _, h in HLm.iterrows():
        hid = h["half_id"]
        hs = R[(R["kind"] == "halflib") & (R["half_id"] == hid)].sort_values("rep")
        nl = R[(R["kind"] == "matchlib") & (R["half_id"] == hid)]
        row = {"half_id": hid, "label": h["label"], "n_units": h["n_units"], "n_cells": h["n_cells"],
               "log10_distinct_draws": h["log10_distinct_draws"], "n_half_reps": len(hs), "n_null": len(nl),
               "primary": "within neurons" if hid.startswith("sort=") else "whole structure"}
        if hs.empty or (hs["rep"] == 0).sum() == 0:
            row["verdict_H"] = "not run"
            lrows.append(row)
            continue
        h0 = hs[hs["rep"] == 0].iloc[0]
        row["n_neu_used_half"] = h0.get("n_neu_used")
        if len(nl):
            row["n_neu_used_null_median"] = float(nl["n_neu_used"].median())
        for arm in ("H", "U"):
            ps, cis = [], []
            for suf in ("", "_neu"):
                for m in ("ami", "knn_pres", "mean_best_jaccard"):
                    col = f"{m}_{arm}{suf}"
                    if col not in hs.columns or pd.isna(h0.get(col)):
                        continue
                    x = float(h0[col])
                    row[col] = round(x, 4)
                    row[f"{col}_half_reps"] = ", ".join(f"{v:.3f}" for v in hs[col].astype(float))
                    if len(nl):
                        nv = nl[col].astype(float).dropna().to_numpy()
                        if len(nv) == 0:
                            continue
                        pc, p, n = pct_p(x, nv)
                        row[f"{col}_null_median"] = round(float(np.median(nv)), 4)
                        row[f"{col}_pct"] = round(pc, 1)
                        row[f"{col}_p"] = round(p, 4)
                        lo, hi = tail_ci(x, nv)
                        row[f"{col}_tail_ci"] = f"[{lo:.3f}, {hi:.3f}]"
                        decisive = (suf == "_neu") == hid.startswith("sort=")
                        if decisive and m in ("ami", "knn_pres"):
                            ps.append(p)
                            cis.append((lo, hi))
            if len(nl) >= 10 and ps:
                row[f"verdict_{arm}"] = "structure changes" if min(ps) <= 0.025 else "structure holds"
                row[f"cp_label_{arm}"] = cp_label(cis)
            else:
                row[f"verdict_{arm}"] = "not run (null incomplete)"
        lrows.append(row)
    pd.DataFrame(lrows).to_csv(f"{T}/headline_libmatch.tsv", sep="\t", index=False)
    log("library-matched headline written", len(lrows))
log("headline\n" + HT[[c for c in ("half_id", "status", "n_null", "ami_H", "ami_H_pct", "knn_pres_H", "knn_pres_H_pct",
                                   "verdict_H", "verdict_U") if c in HT.columns]].to_string())

# ---------------------------------------------------------------- per-cluster recovery
crow = []
tasks = json.load(open(f"{W}/design/tasks.json"))
half_donors = {}
for t in tasks:
    if t["kind"] == "half":
        col = "donor" if t["unit"] == "donor" else "lib"
        half_donors[t["half_id"]] = set(cells.loc[cells[col].isin(t["units"]), "donor"])
RCi = RC.set_index(["arm", "ref_cluster"])
def cluster_rows(h, hid, hc, nc, testable, hdon):
    out = []
    for arm in ("H", "U"):
        refs = RC.loc[RC["arm"] == arm, "ref_cluster"]
        hca = hc[hc["arm"] == arm].set_index("ref_cluster")
        nca = nc[nc["arm"] == arm]
        for c in refs:
            ri = RCi.loc[(arm, int(c))]
            r = {"half_id": h["half_id"], "flag": h["flag"], "group": h["group"], "status": h["status"],
                 "arm": arm, "ref_cluster": int(c), "name": names[(arm, int(c))],
                 "ref_n_cells": int(ri["n_cells"]), "one_or_two_donor_cluster": bool(ri["one_or_two_donor_cluster"]),
                 "defining_donors": ri["defining_donors"], "top_study": ri["top_study"],
                 "top_study_frac": ri["top_study_frac"], "b1_defined_by": ri.get("b1_defined_by", "")}
            dd = set(str(ri["defining_donors"]).split(",")) - {""}
            n_in = int(hca.loc[c, "n_in_subset"]) if c in hca.index else 0
            r["n_in_half"] = n_in
            nn = nca[(nca["ref_cluster"] == c) & nca["assessable"]]
            r["n_null_assessable"] = int(len(nn))
            r["null_median_J"] = round(float(nn["best_jaccard"].median()), 3) if len(nn) else np.nan
            r["null_p05_J"] = round(float(nn["best_jaccard"].quantile(0.05)), 3) if len(nn) else np.nan
            r["null_median_n"] = float(nca[nca["ref_cluster"] == c]["n_in_subset"].median()) if len(nca) else np.nan
            if n_in >= 30:
                x = hca.loc[c]
                J = float(x["best_jaccard"])
                r.update(best_J=round(J, 3), reciprocal=bool(x["reciprocal"]),
                         containment=round(float(x["containment"]), 3), precision=round(float(x["precision"]), 3),
                         knn_pres=round(float(x.get("knn_pres", np.nan)), 3),
                         cls=recovery_class(J, float(x["containment"]), float(x["precision"])))
                if len(nn):
                    pc, p, n = pct_p(J, nn["best_jaccard"].to_numpy())
                    r["J_pct"] = round(pc, 1)
                if testable and len(nn) >= 10:
                    med = float(nn["best_jaccard"].median())
                    if J <= 0.5 and med > 0.5 and J < float(nn["best_jaccard"].quantile(0.05)):
                        r["fate"] = "lost with the flag"
                    elif J <= 0.5 and med <= 0.5:
                        r["fate"] = "lost with size"
                    elif J <= 0.5:
                        r["fate"] = "dissolved, within the null range"
                    else:
                        r["fate"] = "held"
                else:
                    r["fate"] = "dissolved (no matched null)" if J <= 0.5 else "held (no matched null)"
            else:
                if dd and not (dd & hdon):
                    r["fate"] = "absent: its defining donor(s) not in this half"
                elif ri["top_study_frac"] >= 0.9 and ri["top_study"] not in str(h["studies"]).split(","):
                    r["fate"] = "absent: its study not in this half"
                else:
                    r["fate"] = "absent (<30 cells)"
            if r["one_or_two_donor_cluster"] and r["fate"] in ("lost with the flag", "dissolved, within the null range"):
                r["fate"] += " (one- or two-donor cluster)"
            out.append(r)
    return out


if len(CL):
    CL = CL.merge(R[["task_id", "kind", "half_id"]], on="task_id")
    for _, h in halves.iterrows():
        hid = h["duplicate_of"] or h["half_id"]
        hc = CL[(CL["kind"] == "half") & (CL["half_id"] == hid)]
        nullkind = "match" if h["status"] == "testable" else "size"
        nc = CL[(CL["kind"] == nullkind) & (CL["half_id"] == hid)]
        crow += cluster_rows(h, hid, hc, nc, h["status"] == "testable", half_donors.get(hid, set()))
    if (CL["kind"] == "halflib").any():
        lrow = []
        for _, h in halves[halves["flag"].isin(["chemistry", "region", "sort"])].iterrows():
            hid = h["half_id"]
            hc = CL[(CL["kind"] == "halflib") & (CL["half_id"] == hid) & CL["task_id"].str.endswith("__r000")]
            nc = CL[(CL["kind"] == "matchlib") & (CL["half_id"] == hid)]
            if len(hc):
                lrow += cluster_rows(h, hid, hc, nc, True, half_donors.get(hid, set()))
        pd.DataFrame(lrow).to_csv(f"{T}/cluster_recovery_libmatch.tsv", sep="\t", index=False)
CR = pd.DataFrame(crow)
CR.to_csv(f"{T}/cluster_recovery.tsv", sep="\t", index=False)

# ---------------------------------------------------------------- ceiling: seeds and the cell-subsample baseline
from sklearn.metrics import adjusted_mutual_info_score, adjusted_rand_score  # noqa: E402
ceil = []
seeds = sorted(int(os.path.basename(d)[4:]) for d in glob.glob(f"{W}/reference/seed*") if os.path.exists(f"{d}/info.json"))
samp = np.sort(np.random.default_rng(0).choice(len(cells), min(50000, len(cells)), replace=False))
for arm in ("H", "U"):
    e0 = np.load(f"{R0}/emb_{arm}.npy", mmap_mode="r")
    nn0 = exact_knn(np.asarray(e0[samp]), P["k"], threads)
    for s in seeds:
        if s == 0:
            continue
        cs = np.load(f"{W}/reference/seed{s}/clusters_{arm}.npy")
        es = np.load(f"{W}/reference/seed{s}/emb_{arm}.npy", mmap_mode="r")
        summ, cl = compare(ref[arm], cs, None, None, k=P["k"])
        nns = exact_knn(np.asarray(es[samp]), P["k"], threads)
        ceil.append({"kind": "full data, other seed", "arm": arm, "seed": s, "n_cells": len(cells),
                     "n_clusters": int(len(np.unique(cs))), "ami": summ["ami"], "ari": summ["ari"],
                     "knn_pres_50k_sample": float(knn_overlap(nn0, nns).mean()),
                     "mean_best_jaccard": summ["mean_best_jaccard"], "min_best_jaccard": float(cl["best_jaccard"].min()),
                     "n_dissolved": summ["n_dissolved"]})
cs_runs = R[R["kind"] == "cellsub"] if len(R) else pd.DataFrame()
for _, r in cs_runs.iterrows():
    for arm in ("H", "U"):
        ceil.append({"kind": "all donors, 50k cells", "arm": arm, "seed": int(r["seed"]), "n_cells": int(r["n_cells"]),
                     "n_clusters": int(r[f"n_clusters_{arm}"]), "ami": r[f"ami_{arm}"], "ari": r[f"ari_{arm}"],
                     "knn_pres_50k_sample": r[f"knn_pres_{arm}"], "mean_best_jaccard": r[f"mean_best_jaccard_{arm}"],
                     "n_dissolved": r[f"n_dissolved_{arm}"]})
CE = pd.DataFrame(ceil)
CE.to_csv(f"{T}/ceiling.tsv", sep="\t", index=False)
if len(CE):
    log("ceiling\n" + CE.groupby(["kind", "arm"])[["ami", "ari", "knn_pres_50k_sample", "mean_best_jaccard",
                                                   "n_clusters"]].agg(["median", "min", "max"]).round(3).to_string())
# per-cluster seed stability (recovery of each reference cluster across other seeds)
srow = []
for arm in ("H", "U"):
    for s in seeds:
        if s == 0:
            continue
        cs = np.load(f"{W}/reference/seed{s}/clusters_{arm}.npy")
        _, cl = compare(ref[arm], cs, None, None, k=P["k"])
        cl["arm"], cl["seed"] = arm, s
        srow.append(cl)
    sub = cs_runs
    for _, r in sub.iterrows():
        f = f"{W}/results/{r['task_id']}_clusters.parquet"
        x = pd.read_parquet(f)
        x = x[x["arm"] == arm].copy()
        x["seed"] = f"cellsub{int(r['seed'])}"
        srow.append(x)
if srow:
    SS = pd.concat(srow, ignore_index=True)
    SS["kind"] = np.where(SS["seed"].astype(str).str.startswith("cellsub"), "all donors, 50k cells", "full data, other seed")
    agg = SS[SS["assessable"] | (SS["kind"] == "full data, other seed")].groupby(["arm", "ref_cluster", "kind"])["best_jaccard"] \
        .agg(["median", "min", "count"]).round(3).reset_index()
    agg["name"] = [names[(a_, int(c))] for a_, c in zip(agg["arm"], agg["ref_cluster"])]
    agg.to_csv(f"{T}/ceiling_per_cluster.tsv", sep="\t", index=False)

if a.no_figures:
    sys.exit(0)

# ---------------------------------------------------------------- figures
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

um0 = np.load(f"{R0}/umap_H.npy") if os.path.exists(f"{R0}/umap_H.npy") else None
cmap = plt.get_cmap("tab20")
ncl = int(ref["H"].max()) + 1
colors = np.array([cmap(i % 20) for i in range(ncl)])
if ncl > 20:
    cmap2 = plt.get_cmap("tab20b")
    colors[20:] = [cmap2(i % 20) for i in range(ncl - 20)]


def scatter(ax, xy, cl, title, n=60000):
    idx = np.random.default_rng(0).choice(len(xy), min(n, len(xy)), replace=False)
    ax.scatter(xy[idx, 0], xy[idx, 1], c=colors[cl[idx]], s=0.3, rasterized=True, linewidths=0)
    ax.set_title(title, fontsize=8)
    ax.set_xticks([]); ax.set_yticks([])


for flag in halves["flag"].unique():
    hs = halves[halves["flag"] == flag]
    panels = []
    for _, h in hs.iterrows():
        hid = h["duplicate_of"] or h["half_id"]
        f = glob.glob(f"{W}/results/half__{hid.replace(' ', '_').replace('/', '-')}__r000_umap.npz")
        if f:
            panels.append((h["half_id"], np.load(f[0])))
    if um0 is None or not panels:
        continue
    fig, axes = plt.subplots(1, len(panels) + 1, figsize=(3.2 * (len(panels) + 1), 3.4))
    scatter(axes[0], um0, ref["H"], f"{tag} full data (reference, arm H)")
    for ax, (hid, z) in zip(axes[1:], panels):
        rows_ = z["rows"]
        scatter(ax, z["umap_H"], ref["H"][rows_], f"{hid}\n(own UMAP, coloured by reference clusters)")
    fig.tight_layout()
    fig.savefig(f"{F}/umap_{flag}.png", dpi=150)
    plt.close(fig)

# legend of reference clusters
fig, ax = plt.subplots(figsize=(5, 0.18 * ncl + 0.5))
for i in range(ncl):
    ax.scatter([0], [ncl - i], color=colors[i], s=30)
    ax.text(0.1, ncl - i, names[("H", i)] + f" (n={int((ref['H'] == i).sum()):,})", va="center", fontsize=7)
ax.set_xlim(-0.1, 3); ax.axis("off")
fig.savefig(f"{F}/reference_cluster_legend.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# null distributions for testable halves
th = HT[(HT["status"] == "testable") & (HT.get("n_null", 0) > 0)] if "n_null" in HT.columns else HT.iloc[0:0]
if len(th):
    fig, axes = plt.subplots(2, 2, figsize=(11, 0.45 * len(th) + 2.5), sharey=True)
    for j, (m, lab) in enumerate([("ami", "AMI"), ("knn_pres", "kNN preservation")]):
        for i, arm in enumerate(("H", "U")):
            ax = axes[i, j]
            for y, (_, h) in enumerate(th.iterrows()):
                hid = h["duplicate_of"] or h["half_id"]
                nv = R[(R["kind"] == "match") & (R["half_id"] == hid)][f"{m}_{arm}"].astype(float)
                ax.scatter(nv, np.full(len(nv), y) + np.random.default_rng(y).uniform(-0.15, 0.15, len(nv)),
                           s=6, color="grey", alpha=0.6)
                ax.scatter([h[f"{m}_{arm}"]], [y], s=40, color="red", marker="D")
            ax.set_yticks(range(len(th)))
            ax.set_yticklabels(th["half_id"], fontsize=7)
            ax.set_title(f"{lab}, arm {arm} (red: half; grey: matched random subsets)", fontsize=8)
    fig.tight_layout()
    fig.savefig(f"{F}/null_distributions.png", dpi=150)
    plt.close(fig)

# recovery heatmap (arm H)
if len(CR):
    M = CR[CR["arm"] == "H"].pivot_table(index="half_id", columns="ref_cluster", values="best_J")
    fig, ax = plt.subplots(figsize=(0.28 * M.shape[1] + 3, 0.3 * M.shape[0] + 2))
    im = ax.imshow(M.to_numpy(), aspect="auto", vmin=0, vmax=1, cmap="viridis")
    ax.set_yticks(range(M.shape[0])); ax.set_yticklabels(M.index, fontsize=7)
    ax.set_xticks(range(M.shape[1])); ax.set_xticklabels([names[("H", int(c))] for c in M.columns], rotation=90, fontsize=6)
    fig.colorbar(im, ax=ax, label="best Jaccard of reference cluster in the half (blank: <30 cells)")
    fig.tight_layout()
    fig.savefig(f"{F}/recovery_heatmap_H.png", dpi=150)
    plt.close(fig)
log("figures written")
