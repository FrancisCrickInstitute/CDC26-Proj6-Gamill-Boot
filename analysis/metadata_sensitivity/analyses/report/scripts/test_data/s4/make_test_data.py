"""Synthetic stand-ins for B4's tables, for testing s4_clustering.py only (REPORT_TEST_MODE=1).

The halves are B4's design (work/<object>/design/halves.tsv, copied to design/); every measure, cluster and run is
random. The tables are aggregated with the logic of B4's scripts/05_aggregate.py (copied below), so that their
columns and values have the shape B4 will write: tables/<object>/{headline, all_runs, cluster_recovery, ceiling,
ceiling_per_cluster, reference_clusters}.tsv. Also writes a UMAP layout table per object
(report_inputs/b4_layouts/<object>.parquet) and B4-style UMAP figures (figures/<object>/umap_<flag>.png).
Planted on purpose: one half whose structure changes (EXC_custom apoe4=e4_carrier, arm H), one that changes
without integration only (ALL_custom sort=sorted, arm U), one cluster lost with a flag, unstable clusters lost with
size, study-specific clusters absent from halves without their study, and one ALL half not run.
Usage: python make_test_data.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE / "metadata_sensitivity_clustering"
LAY = HERE / "report_inputs" / "b4_layouts"
rng = np.random.default_rng(42)

OBJ = {"EXC_custom": dict(ncl=40, nclU=45, seeds=5, cellsub=20, ncells=401767, team_ami=(0.891, 0.776)),
       "ALL_custom": dict(ncl=42, nclU=47, seeds=3, cellsub=20, ncells=831505, team_ami=(0.874, 0.751)),
       "EXC_fable": dict(ncl=37, nclU=47, seeds=2, cellsub=10, ncells=396375, team_ami=(0.861, 0.716))}
STATES = ["Exc L2/3 IT", "Exc L4 IT", "Exc L5 IT", "Exc L6 IT", "Exc L6 CT", "Exc L5/6 NP", "Exc L6b", "Inh PVALB",
          "Inh SST", "Inh VIP", "Inh LAMP5", "Inh SNCG", "Inh CHANDELIER", "Oligodendrocyte", "Oligodendrocyte",
          "Oligodendrocyte", "OPC", "Astrocyte", "Astrocyte", "Microglia", "Microglia", "Endothelial", "Pericyte",
          "SMC", "VLMC", "T cell", "PVM", "Ependymal"]
STUDIES = ["GSE138852", "GSE243292", "GSE263468", "GSE284141", "GSE287652", "GSE303823", "GSE327289"]
R_MATCH, R_SIZE, N_CAP = 100, 20, 50000
CHANGE = {("EXC_custom", "apoe4=e4_carrier", "H")}
CHANGE_U = {("ALL_custom", "sort=sorted", "U")}
LOST_FLAG = {("EXC_custom", "age=ge_median", 7), ("ALL_custom", "region=other", 12)}
NOT_RUN = {("ALL_custom", "pmi=lt_median")}


def recovery_class(bestJ, contain, prec):
    if bestJ > 0.75:
        return "recovered"
    if bestJ > 0.5:
        return "partly recovered"
    if contain >= 0.75 and prec < 0.5:
        return "merged"
    if contain < 0.5:
        return "split/scattered"
    return "dissolved"


def pct_p(x, null):
    null = np.asarray(null, float)
    null = null[~np.isnan(null)]
    if len(null) == 0 or x is None or np.isnan(x):
        return np.nan, np.nan, 0
    below, ties = (null < x).sum(), (null == x).sum()
    return 100.0 * (below + 0.5 * ties) / len(null), (1 + (null <= x).sum()) / (len(null) + 1), len(null)


for tag, o in OBJ.items():
    T = OUT / "tables" / tag
    T.mkdir(parents=True, exist_ok=True)
    halves = pd.read_csv(HERE / "design" / f"halves_{tag}.tsv", sep="\t", keep_default_na=False)
    studies = sorted({s for x in halves["studies"] for s in x.split(",") if s})
    # ---------------------------------------------------------------- reference clusters
    rc_rows, cl_meta = [], {}
    for arm, n in (("H", o["ncl"]), ("U", o["nclU"])):
        frac = rng.dirichlet(np.full(n, 1.2))
        for c in range(n):
            st = STATES[c % len(STATES)]
            one_study = c in (n - 3, n - 1)
            top = studies[c % len(studies)]
            tsf = round(float(rng.uniform(0.92, 0.99) if one_study else rng.uniform(0.2, 0.6)), 3)
            stab = 0.38 if c in (n - 2, 5) else float(rng.uniform(0.62, 0.95))
            cl_meta[(arm, c)] = dict(frac=frac[c], top=top, one=one_study, stab=stab)
            rc_rows.append({"arm": arm, "ref_cluster": c, "n_cells": int(frac[c] * o["ncells"]),
                            "n_donors": int(rng.integers(3, 130)), "team_cell_type_majority": st.split()[0],
                            "team_cell_type_frac": round(float(rng.uniform(0.6, 1)), 3),
                            "team_cell_state_majority": st, "team_cell_state_frac": round(float(rng.uniform(0.5, 1)), 3),
                            "top_study": top, "top_study_frac": tsf, "n_studies_ge5pct": 1 if one_study else 5})
    RC = pd.DataFrame(rc_rows)
    lab0 = "team_cell_state"
    RC["name"] = RC.apply(lambda r: f"{r['arm']}{r['ref_cluster']} {r[lab0 + '_majority']}", axis=1)
    RC.to_csv(T / "reference_clusters.tsv", sep="\t", index=False)
    names = {(r.arm, r.ref_cluster): r["name"] for _, r in RC.iterrows()}
    # ---------------------------------------------------------------- runs (as 04_tasks.py records them)
    recs, cls = [], []
    hidx = 0
    for _, h in halves.iterrows():
        hidx += 1
        if h["duplicate_of"]:
            continue
        hid = h["half_id"]
        if (tag, hid) in NOT_RUN:
            continue
        kinds = [("half", 0)]
        if h["status"] == "testable":
            kinds += [("match", r) for r in range(1, R_MATCH + 1)]
        elif h["status"].startswith("not separable"):
            kinds += [("size", r) for r in range(1, R_SIZE + 1)]
        hst = set(h["studies"].split(","))
        for kind, rep in kinds:
            tid = f"{kind}__{hid}__r{rep:03d}".replace(" ", "_").replace("/", "-")
            nt = int(h["n_target"])
            ncell = nt if kind == "half" else int(min(nt, nt * rng.uniform(0.97, 1.0) if rng.random() < 0.05 else nt))
            rec = {"task_id": tid, "kind": kind, "half_id": hid, "rep": rep, "seed": 1000 * hidx + rep,
                   "unit": h["unit"], "n_target": nt, "n_units": int(h["n_units"]),
                   "n_cells_available": int(h["n_cells"]), "n_cells": ncell, "n_donors": int(h["n_units"]),
                   "n_studies": len(hst), "hvg_jaccard_vs_ref": float(rng.uniform(0.6, 0.85)),
                   "n_candidate_genes": 9617, "n_hvg_batches": 8, "hvg_small_pooled": 0,
                   "hvg_fallback": "batch_key=study (ValueError)" if (kind == "half" and hid == "pmi=ge_median") else "",
                   "t_pca": 10.0}
            size_pen = 0.03 * (1 - min(1, ncell / N_CAP))
            for arm in ("H", "U"):
                base = {"ami": 0.80 if arm == "H" else 0.74, "ari": 0.66 if arm == "H" else 0.60,
                        "knn_pres": 0.46 if arm == "H" else 0.52, "mean_best_jaccard": 0.74 if arm == "H" else 0.70}
                shift = 0.0
                if kind == "half" and ((tag, hid, arm) in CHANGE or (tag, hid, arm) in CHANGE_U):
                    shift = -0.07
                for m, b in base.items():
                    sd = {"ami": 0.015, "ari": 0.03, "knn_pres": 0.012, "mean_best_jaccard": 0.02}[m]
                    rec[f"{m}_{arm}"] = float(b - size_pen + shift + rng.normal(0, sd))
                rec[f"n_clusters_{arm}"] = int(rng.integers(30, 46))
                rec[f"n_sub_clusters_{arm}"] = rec[f"n_clusters_{arm}"]
                # per cluster
                ncl = o["ncl"] if arm == "H" else o["nclU"]
                rows = []
                for c in range(ncl):
                    mt = cl_meta[(arm, c)]
                    present = (mt["top"] in hst) or not mt["one"]
                    n_in = int(rng.binomial(ncell, mt["frac"] * (1 if present else 0.001)))
                    J = float(np.clip(mt["stab"] + rng.normal(0, 0.05), 0.05, 1))
                    if kind == "half" and (tag, hid, c) in LOST_FLAG and arm == "H":
                        J = 0.33
                    cont = float(np.clip(J + rng.uniform(0, 0.2), 0, 1))
                    prec = float(np.clip(J + rng.uniform(-0.1, 0.2), 0, 1))
                    rows.append({"arm": arm, "ref_cluster": c, "n_in_subset": n_in, "best_jaccard": J,
                                 "best_sub_cluster": c, "reciprocal": bool(J > 0.5), "containment": cont,
                                 "precision": prec, "knn_pres": float(rng.uniform(0.3, 0.6)),
                                 "assessable": n_in >= 30})
                df = pd.DataFrame(rows)
                rec[f"n_ref_assessable_{arm}"] = int(df["assessable"].sum())
                rec[f"n_dissolved_{arm}"] = int((df.loc[df["assessable"], "best_jaccard"] <= 0.5).sum())
                cls.append(df.assign(task_id=tid))
            rec["seconds"] = 10.0
            recs.append(rec)
    for r in range(1, o["cellsub"] + 1):
        rec = {"task_id": f"cellsub__all__r{r:03d}", "kind": "cellsub", "half_id": "all", "rep": r, "seed": 999000 + r,
               "unit": "donor", "n_target": N_CAP, "n_units": 138, "n_cells_available": o["ncells"], "n_cells": N_CAP,
               "n_donors": 138, "n_studies": len(studies), "hvg_jaccard_vs_ref": 0.8, "hvg_fallback": ""}
        for arm in ("H", "U"):
            rec[f"ami_{arm}"] = float(rng.normal(0.83 if arm == "H" else 0.77, 0.012))
            rec[f"ari_{arm}"] = float(rng.normal(0.70, 0.03))
            rec[f"knn_pres_{arm}"] = float(rng.normal(0.49 if arm == "H" else 0.55, 0.01))
            rec[f"mean_best_jaccard_{arm}"] = float(rng.normal(0.77, 0.015))
            rec[f"n_clusters_{arm}"] = int(rng.integers(34, 44))
            rec[f"n_dissolved_{arm}"] = int(rng.integers(1, 5))
            ncl = o["ncl"] if arm == "H" else o["nclU"]
            cls.append(pd.DataFrame({"arm": arm, "ref_cluster": np.arange(ncl), "n_in_subset": 500,
                                     "best_jaccard": [float(np.clip(cl_meta[(arm, c)]["stab"] + rng.normal(0, 0.04), 0, 1))
                                                      for c in range(ncl)],
                                     "best_sub_cluster": np.arange(ncl), "reciprocal": True, "containment": 0.9,
                                     "precision": 0.9, "knn_pres": 0.5, "assessable": True}).assign(task_id=rec["task_id"]))
        recs.append(rec)
    R = pd.DataFrame(recs)
    R.to_csv(T / "all_runs.tsv", sep="\t", index=False)
    CL = pd.concat(cls, ignore_index=True)

    # ---------------------------------------------------------------- headline (05_aggregate.py logic)
    MEAS = [("ami", "AMI"), ("knn_pres", "kNN preservation"), ("mean_best_jaccard", "mean best Jaccard"), ("ari", "ARI")]
    rows = []
    for _, h in halves.iterrows():
        hid = h["duplicate_of"] or h["half_id"]
        row = {k: h[k] for k in ("half_id", "flag", "group", "unit", "n_units", "n_cells", "n_target", "status",
                                 "studies", "studies_split", "studies_whole", "cells_in_split_studies",
                                 "n_by_condition", "log10_distinct_matched_draws", "duplicate_of")}
        hr = R[(R["kind"] == "half") & (R["half_id"] == hid)]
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
            if h["status"] == "testable":
                if len(nl) < 10:
                    v = "not run (null incomplete)"
                else:
                    v = "structure changes" if min(ps) <= 0.025 else "structure holds"
            else:
                v = h["status"]
            row[f"verdict_{arm}"] = v
        rows.append(row)
    HT = pd.DataFrame(rows)
    HT.to_csv(T / "headline.tsv", sep="\t", index=False)

    # ---------------------------------------------------------------- per-cluster recovery (05_aggregate.py logic)
    crow = []
    CLm = CL.merge(R[["task_id", "kind", "half_id"]], on="task_id")
    for _, h in halves.iterrows():
        hid = h["duplicate_of"] or h["half_id"]
        hc = CLm[(CLm["kind"] == "half") & (CLm["half_id"] == hid)]
        nullkind = "match" if h["status"] == "testable" else "size"
        nc = CLm[(CLm["kind"] == nullkind) & (CLm["half_id"] == hid)]
        for arm in ("H", "U"):
            refs = RC.loc[RC["arm"] == arm, "ref_cluster"]
            hca = hc[hc["arm"] == arm].set_index("ref_cluster")
            nca = nc[nc["arm"] == arm]
            for c in refs:
                r = {"half_id": h["half_id"], "flag": h["flag"], "group": h["group"], "status": h["status"],
                     "arm": arm, "ref_cluster": int(c), "name": names[(arm, int(c))]}
                n_in = int(hca.loc[c, "n_in_subset"]) if c in hca.index else 0
                r["n_in_half"] = n_in
                nn = nca[(nca["ref_cluster"] == c) & nca["assessable"]]
                r["n_null_assessable"] = int(len(nn))
                r["null_median_J"] = round(float(nn["best_jaccard"].median()), 3) if len(nn) else np.nan
                r["null_p05_J"] = round(float(nn["best_jaccard"].quantile(0.05)), 3) if len(nn) else np.nan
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
                    if h["status"] == "testable" and len(nn) >= 10:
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
                    r["fate"] = "absent (<30 cells)"
                crow.append(r)
    pd.DataFrame(crow).to_csv(T / "cluster_recovery.tsv", sep="\t", index=False)

    # ---------------------------------------------------------------- ceiling
    ceil = []
    for arm in ("H", "U"):
        for s in range(1, o["seeds"] + 1):
            ceil.append({"kind": "full data, other seed", "arm": arm, "seed": s, "n_cells": o["ncells"],
                         "n_clusters": int(rng.integers(36, 46)), "ami": float(rng.normal(0.89, 0.01)),
                         "ari": float(rng.normal(0.80, 0.03)), "knn_pres_50k_sample": float(rng.normal(0.62, 0.01)),
                         "mean_best_jaccard": float(rng.normal(0.82, 0.02)),
                         "min_best_jaccard": float(rng.uniform(0.3, 0.5)), "n_dissolved": int(rng.integers(0, 3))})
    for _, r in R[R["kind"] == "cellsub"].iterrows():
        for arm in ("H", "U"):
            ceil.append({"kind": "all donors, 50k cells", "arm": arm, "seed": int(r["seed"]), "n_cells": int(r["n_cells"]),
                         "n_clusters": int(r[f"n_clusters_{arm}"]), "ami": r[f"ami_{arm}"], "ari": r[f"ari_{arm}"],
                         "knn_pres_50k_sample": r[f"knn_pres_{arm}"], "mean_best_jaccard": r[f"mean_best_jaccard_{arm}"],
                         "n_dissolved": r[f"n_dissolved_{arm}"]})
    pd.DataFrame(ceil).to_csv(T / "ceiling.tsv", sep="\t", index=False)
    pc_rows = []
    for arm in ("H", "U"):
        ncl = o["ncl"] if arm == "H" else o["nclU"]
        for c in range(ncl):
            for kind, n in (("all donors, 50k cells", o["cellsub"]), ("full data, other seed", o["seeds"])):
                v = np.clip(cl_meta[(arm, c)]["stab"] + rng.normal(0, 0.04, n), 0, 1)
                pc_rows.append({"arm": arm, "ref_cluster": c, "kind": kind, "median": round(float(np.median(v)), 3),
                                "min": round(float(v.min()), 3), "count": n, "name": names[(arm, c)]})
    pd.DataFrame(pc_rows).to_csv(T / "ceiling_per_cluster.tsv", sep="\t", index=False)
    pd.DataFrame([{"arm": "H", "n_clusters": o["ncl"], "ami_vs_team_cluster": o["team_ami"][0]},
                  {"arm": "U", "n_clusters": o["nclU"], "ami_vs_team_cluster": o["team_ami"][1]}]) \
        .to_csv(T / "reference_info.tsv", sep="\t", index=False)

    # ---------------------------------------------------------------- UMAP layouts and B4-style figures
    LAY.mkdir(parents=True, exist_ok=True)
    centres = rng.normal(0, 6, (o["ncl"], 2))
    lay = []
    panels = ["full data"] + [h for h in halves["half_id"] if not halves.set_index("half_id").loc[h, "duplicate_of"]
                              and (tag, h) not in NOT_RUN]
    for p in panels:
        n = 4000
        c = rng.choice(o["ncl"], n, p=np.array([cl_meta[("H", k)]["frac"] for k in range(o["ncl"])]))
        rot = rng.normal(0, 0.4) if p != "full data" else 0.0
        xy = centres[c] + rng.normal(0, 0.8, (n, 2))
        xy = xy @ np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])
        lay.append(pd.DataFrame({"panel": p, "x": xy[:, 0].astype("float32"), "y": xy[:, 1].astype("float32"),
                                 "ref_cluster": c.astype("int32")}))
    pd.concat(lay).to_parquet(LAY / f"{tag}.parquet", index=False)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    F = OUT / "figures" / tag
    F.mkdir(parents=True, exist_ok=True)
    L = pd.concat(lay)
    for flag in halves["flag"].unique():
        hs = [h for h in halves[halves["flag"] == flag]["half_id"] if h in panels]
        if not hs:
            continue
        fig, axes = plt.subplots(1, len(hs) + 1, figsize=(3.2 * (len(hs) + 1), 3.4))
        for ax, p in zip(axes, ["full data"] + hs):
            d = L[L["panel"] == p]
            ax.scatter(d["x"], d["y"], c=d["ref_cluster"], cmap="tab20", s=0.3)
            ax.set_title(f"{tag} {p}", fontsize=8)
            ax.set_xticks([])
            ax.set_yticks([])
        fig.tight_layout()
        fig.savefig(F / f"umap_{flag}.png", dpi=80)
        plt.close(fig)
    print(tag, "halves", len(HT), "runs", len(R), "verdicts H", HT["verdict_H"].value_counts().to_dict())
(OUT / "report.md").write_text("# B4 (synthetic test stand-in)\n")
