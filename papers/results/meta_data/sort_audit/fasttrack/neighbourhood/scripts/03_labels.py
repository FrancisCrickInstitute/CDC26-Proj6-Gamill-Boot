"""F8 step 3: the labels, read only after step 2's diagnostics (RULES.md rules 33 to 39).

Inputs : --emb       step 1 folder (cells.tsv.gz: analysis cells in embedding order)
         --milo      step 2 folder (diagnostics.json, <analysis>/state.npz, <analysis>/nhoods.tsv.gz)
         --cells     harvest/cells.tsv.gz (F1): cus_mmc_subclass, cus_mmc_supertype
         --f2        mmc_gse263468/labels.tsv.gz (F2): mmc_subclass, mmc_supertype
         --f5        positive/headline_paired_subclass.tsv (F5's estimates and verdicts)
Outputs: --out/subclass_summary.tsv        rule 34 and 37, every analysis, both labellings
         --out/chandelier_verdict.tsv      rule 35
         --out/loss_groups.tsv             rule 36 (E1 at the primary k), with replication
         --out/loss_group_labels.tsv       supertype make-up of each group
         --out/mixed_depleted.tsv          depleted 'Mixed' neighbourhoods and their two main labels
         --out/agreement.tsv               rule 38
         --out/shuffle_labels.tsv          rule 39
         --out/<analysis>_nhoods_labelled.tsv.gz
         --out/labels_summary.json
"""
import argparse
import json
import os

import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy import stats

import f8_lib as L

DOM = 0.7


def load_state(path):
    z = np.load(path)
    M = sp.csr_matrix((np.ones(len(z["M_indices"]), dtype=np.int8), z["M_indices"], z["M_indptr"]),
                      shape=tuple(z["M_shape"]))
    return M, z


def label_shares(M, labels):
    cats, code = np.unique(labels, return_inverse=True)
    n = M.shape[1]
    O = sp.csr_matrix((np.ones(n, dtype=np.float32), (np.arange(n), code)), shape=(n, len(cats)))
    cnt = np.asarray((M.astype(np.float32) @ O).todense())
    size = cnt.sum(1, keepdims=True)
    return cats, cnt / size


def dominant(cats, shares):
    j = shares.argmax(1)
    top = cats[j]
    s = shares[np.arange(len(j)), j]
    o = np.argsort(-shares, axis=1)
    second = cats[o[:, 1]] if shares.shape[1] > 1 else np.array([""] * len(j))
    s2 = shares[np.arange(len(j)), o[:, 1]] if shares.shape[1] > 1 else np.zeros(len(j))
    return top, s, np.where(s >= DOM, top, "Mixed"), second, s2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--emb", required=True)
    ap.add_argument("--milo", required=True)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--f2", required=True)
    ap.add_argument("--f5", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    diag = json.load(open(f"{a.milo}/diagnostics.json"))
    kp, ks = diag["k_primary"], diag["k_second"]
    analyses = list(diag["analyses"].keys())
    prim = f"E1_k{kp}"

    cells = pd.read_csv(f"{a.emb}/cells.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    lab = pd.read_csv(a.cells, sep="\t", usecols=["cell_key", "cus_mmc_subclass", "cus_mmc_supertype"], dtype=str,
                      keep_default_na=False)
    f2 = pd.read_csv(a.f2, sep="\t", usecols=["cell_key", "mmc_subclass", "mmc_supertype"], dtype=str,
                     keep_default_na=False)
    cells = cells.merge(lab, on="cell_key", how="left").merge(f2, on="cell_key", how="left")
    cells = cells.fillna("")
    assert (cells["cus_mmc_subclass"] != "").all(), "an analysis cell has no custom subclass"
    print(f"F2 labels missing for {(cells['mmc_subclass'] == '').sum()} analysis cells")
    is_sorted = (cells["fraction"] == "neun_sorted").values
    f5 = pd.read_csv(a.f5, sep="\t")
    f5 = f5[(f5["source"] == "cus") & (f5["qc"] == "g300") & (f5["stratum"] == "10x")].set_index("label")
    captured = set(f5.index[f5["verdict"] == "captured"])
    f5_f2 = pd.read_csv(a.f5, sep="\t")
    f5_f2 = f5_f2[(f5_f2["source"] == "f2") & (f5_f2["qc"] == "g300") & (f5_f2["stratum"] == "10x")].set_index("label")

    labelsets = {"cus": cells["cus_mmc_subclass"].values, "f2": cells["mmc_subclass"].values}
    sup_cus = cells["cus_mmc_supertype"].values
    sup_f2 = cells["mmc_supertype"].values

    states, summ_rows, verdict_rows, shuffle_rows = {}, [], [], []
    for name in analyses:
        M, z = load_state(f"{a.milo}/{name}/state.npz")
        states[name] = (M, z)
        tab = pd.read_csv(f"{a.milo}/{name}/nhoods.tsv.gz", sep="\t")
        theta, tj, testable = z["theta"], z["tj"], z["testable"].astype(bool)
        dep, enr, est = z["depleted"].astype(bool), z["enriched"].astype(bool), z["est"]
        cellavg = z["cellavg"]
        for src, labels in labelsets.items():
            cats, sh = label_shares(M, labels)
            top, s, dom, second, s2 = dominant(cats, sh)
            tab[f"{src}_top"], tab[f"{src}_top_share"], tab[f"{src}_dominant"] = top, s, dom
            tab[f"{src}_second"], tab[f"{src}_second_share"] = second, s2
            ref = f5 if src == "cus" else f5_f2
            for S in sorted(set(labels) - {""}):
                g = testable & (dom == S)
                gs = L.group_summary(theta, tj, testable, g)
                cell_med = float(np.nanmedian(cellavg[labels == S])) if (labels == S).any() else np.nan
                row = dict(analysis=name, labels=src, subclass=S, n_cells=int((labels == S).sum()),
                           n_dominated=int(g.sum()), n_depleted=int((g & dep).sum()), n_enriched=int((g & enr).sum()),
                           n_depleted_within_margin=int((g & dep & (est >= -1)).sum()),
                           n_depleted_beyond=int((g & dep & (est < -1)).sum()),
                           cellavg_median_log2=cell_med)
                if gs["n"] > 0:
                    row.update(log2_rc=gs["est"], lo=gs["lo"], hi=gs["hi"], rc=2 ** gs["est"], rc_lo=2 ** gs["lo"],
                               rc_hi=2 ** gs["hi"], log2_rc_plain=gs["plain"], loo_min=gs["loo_min"],
                               loo_max=gs["loo_max"])
                if S in ref.index:
                    row.update(f5_rc=float(ref.loc[S, "rc"]), f5_t_lo=float(ref.loc[S, "t_lo"]),
                               f5_t_hi=float(ref.loc[S, "t_hi"]), f5_verdict=ref.loc[S, "verdict"])
                    if gs["n"] > 0:
                        row["consistent_with_f5"] = bool(gs["lo"] <= np.log2(row["f5_rc"]) <= gs["hi"])
                summ_rows.append(row)
            # Chandelier verdict (rule 35)
            g = testable & (dom == "Chandelier")
            gs = L.group_summary(theta, tj, testable, g)
            nd = int(g.sum())
            half = nd > 0 and (g & dep).sum() >= nd / 2
            if nd < 3:
                v = "cannot resolve"
            elif half and gs["hi"] < -1:
                v = "agrees, beyond the margin"
            elif half and gs["hi"] < 0:
                v = "agrees in direction"
            else:
                v = "does not agree"
            g50 = testable & (top == "Chandelier") & (s >= 0.5)
            gs50 = L.group_summary(theta, tj, testable, g50)
            verdict_rows.append(dict(analysis=name, labels=src, n_dominated=nd, n_depleted=int((g & dep).sum()),
                                     rc=2 ** gs.get("est", np.nan), rc_lo=2 ** gs.get("lo", np.nan),
                                     rc_hi=2 ** gs.get("hi", np.nan), verdict=v,
                                     n_share50=int(g50.sum()), rc_share50=2 ** gs50.get("est", np.nan),
                                     rc_share50_lo=2 ** gs50.get("lo", np.nan), rc_share50_hi=2 ** gs50.get("hi", np.nan),
                                     cellavg_median_rc=2 ** float(np.nanmedian(cellavg[labels == "Chandelier"]))))
            # shuffle, with labels (rule 39)
            if src == "cus":
                for key in z.files:
                    if key.endswith("_theta") and key.startswith("sh"):
                        sd = key[2:-6]
                        gs_s = L.group_summary(z[f"sh{sd}_theta"], z[f"sh{sd}_tj"], testable, g)
                        shuffle_rows.append(dict(analysis=name, seed=sd, n_dominated=nd,
                                                 rc=2 ** gs_s.get("est", np.nan), rc_lo=2 ** gs_s.get("lo", np.nan),
                                                 rc_hi=2 ** gs_s.get("hi", np.nan),
                                                 n_depleted=int((g & z[f"sh{sd}_dep"].astype(bool)).sum()),
                                                 n_depleted_all=int((z[f"sh{sd}_dep"].astype(bool)).sum())))
        # supertype make-up of the neighbourhoods
        cats, sh = label_shares(M, sup_cus)
        top, s, _, second, s2 = dominant(cats, sh)
        tab["cus_supertype_top"], tab["cus_supertype_top_share"] = top, s
        tab["cus_supertype_second"], tab["cus_supertype_second_share"] = second, s2
        tab.to_csv(f"{a.out}/{name}_nhoods_labelled.tsv.gz", sep="\t", index=False)
        states[name] = (M, z, tab)

    summ = pd.DataFrame(summ_rows)
    summ.to_csv(f"{a.out}/subclass_summary.tsv", sep="\t", index=False)
    verd = pd.DataFrame(verdict_rows)
    verd.to_csv(f"{a.out}/chandelier_verdict.tsv", sep="\t", index=False)
    pd.DataFrame(shuffle_rows).to_csv(f"{a.out}/shuffle_labels.tsv", sep="\t", index=False)

    # overall verdict for spec 7.11 (rule 35)
    def vfor(name, src="cus"):
        r = verd[(verd["analysis"] == name) & (verd["labels"] == src)]
        return r["verdict"].iloc[0] if len(r) else "not run"
    v1, v2, v3 = vfor(prim), vfor(f"E1_k{ks}"), vfor(f"E2_k{kp}")
    agrees = v1.startswith("agrees") and v2.startswith("agrees") and v3.startswith("agrees")
    overall = dict(E1_primary=v1, E1_second=v2, E2_primary=v3, E3_primary=vfor(f"E3_k{kp}"),
                   label_free_check_agrees=bool(agrees),
                   beyond_margin_in_E1_primary=v1 == "agrees, beyond the margin")

    # losses inside captured subclasses (rule 36), E1 at the primary k
    M, z, tab = states[prim]
    testable = z["testable"].astype(bool)
    cand = testable & z["depleted"].astype(bool) & (z["est"] < -1) & tab["cus_dominant"].isin(captured).values
    ids, comp = L.groups_of(M, cand)
    grp_rows, grp_lab_rows = [], []
    for gi in (np.unique(comp) if len(ids) else []):
        nh = ids[comp == gi]
        cell_mask = np.asarray(M[nh].sum(0)).ravel() > 0
        row = dict(group=int(gi), n_nhoods=len(nh), n_cells=int(cell_mask.sum()),
                   n_sorted=int((cell_mask & is_sorted).sum()), n_unsorted=int((cell_mask & ~is_sorted).sum()),
                   donors=int(cells.loc[cell_mask, "donor"].nunique()),
                   log2_rc_min=float(z["est"][nh].min()), log2_rc_max=float(z["est"][nh].max()),
                   dominant_subclasses=";".join(sorted(set(tab.loc[nh, "cus_dominant"]))))
        for other in [f"E1_k{ks}", f"E2_k{kp}", f"E3_k{kp}"]:
            if other in states:
                Mo, zo, _ = states[other]
                dep_o = zo["depleted"].astype(bool)
                covered = np.asarray(Mo[np.where(dep_o)[0]].sum(0)).ravel() > 0 if dep_o.any() else np.zeros(M.shape[1], bool)
                row[f"share_in_depleted_{other}"] = float(covered[cell_mask].mean())
        row["replicated"] = bool(row.get(f"share_in_depleted_E1_k{ks}", 0) >= 0.5 and
                                 row.get(f"share_in_depleted_E2_k{kp}", 0) >= 0.5)
        grp_rows.append(row)
        for col, labels in [("cus_subclass", labelsets["cus"]), ("f2_subclass", labelsets["f2"]),
                            ("cus_supertype", sup_cus), ("f2_supertype", sup_f2)]:
            vc = pd.Series(labels[cell_mask]).value_counts()
            for lbl, n in vc.head(6).items():
                grp_lab_rows.append(dict(group=int(gi), level=col, label=lbl, n=int(n), share=n / cell_mask.sum()))
    pd.DataFrame(grp_rows).to_csv(f"{a.out}/loss_groups.tsv", sep="\t", index=False)
    pd.DataFrame(grp_lab_rows).to_csv(f"{a.out}/loss_group_labels.tsv", sep="\t", index=False)
    # candidates in every analysis, descriptive
    cand_counts = {}
    for name, (Mx, zx, tx) in states.items():
        c = zx["testable"].astype(bool) & zx["depleted"].astype(bool) & (zx["est"] < -1) & \
            tx["cus_dominant"].isin(captured).values
        cand_counts[name] = int(c.sum())

    # depleted Mixed neighbourhoods
    mixed_rows = []
    for name, (Mx, zx, tx) in states.items():
        m = zx["depleted"].astype(bool) & (tx["cus_dominant"] == "Mixed").values
        for i in np.where(m)[0]:
            mixed_rows.append(dict(analysis=name, nhood=int(i), size=int(tx.loc[i, "size"]),
                                   log2_rc=float(zx["est"][i]), top=tx.loc[i, "cus_top"],
                                   top_share=float(tx.loc[i, "cus_top_share"]), second=tx.loc[i, "cus_second"],
                                   second_share=float(tx.loc[i, "cus_second_share"])))
    pd.DataFrame(mixed_rows).to_csv(f"{a.out}/mixed_depleted.tsv", sep="\t", index=False)

    # agreement between analyses (rule 38)
    agr = []
    c1 = states[prim][1]["cellavg"]
    dep1 = states[prim][1]["depleted"].astype(bool)
    cov1 = np.asarray(states[prim][0][np.where(dep1)[0]].sum(0)).ravel() > 0
    for name, (Mx, zx, tx) in states.items():
        if name == prim:
            continue
        c2 = zx["cellavg"]
        ok = ~np.isnan(c1) & ~np.isnan(c2)
        rho = stats.spearmanr(c1[ok], c2[ok]).statistic
        depx = zx["depleted"].astype(bool)
        covx = np.asarray(Mx[np.where(depx)[0]].sum(0)).ravel() > 0 if depx.any() else np.zeros(len(c1), bool)
        inter, union = (cov1 & covx).sum(), (cov1 | covx).sum()
        agr.append(dict(analysis=name, spearman_cellavg=float(rho), n_cells_both=int(ok.sum()),
                        cells_in_depleted_E1=int(cov1.sum()), cells_in_depleted_other=int(covx.sum()),
                        jaccard_depleted_cells=float(inter / union) if union else np.nan))
    pd.DataFrame(agr).to_csv(f"{a.out}/agreement.tsv", sep="\t", index=False)

    out = dict(k_primary=kp, k_second=ks, captured_in_f5=sorted(captured), chandelier=overall,
               loss_candidates_per_analysis=cand_counts, n_loss_groups_E1_primary=len(grp_rows),
               n_loss_groups_replicated=int(sum(r["replicated"] for r in grp_rows)))
    with open(f"{a.out}/labels_summary.json", "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
