"""F8 step 2: neighbourhoods, the test, the shuffle control and the diagnostics (RULES.md rules 15 to 32).
No cell-type label is read here.

Inputs : --emb    step 1 output folder (cells.tsv.gz, embeddings.npz)
Outputs: --out/diagnostics.json          D1 to D4, k choice, shuffle summary
         --out/mixing_units.tsv          D1 per unit and embedding
         --out/donor_mixing.tsv          D2 per donor and embedding
         --out/<analysis>/nhoods.tsv.gz  one row per neighbourhood
         --out/<analysis>/state.npz      membership matrix, theta, theta without each donor, contributions,
                                         per-cell averages, and the same for each shuffle
"""
import argparse
import json
import os
import time

import numpy as np
import pandas as pd
import scipy.sparse as sp

import f8_lib as L

SEED = 20261113
SHUFFLE_SEEDS = [20261114, 20261115, 20261116, 20261117, 20261118]
K_CAND = [30, 50, 100, 150]
PROP = 0.05
MIN_DONORS = 5


def log(msg):
    print(f"[{time.strftime('%H:%M:%S', time.gmtime())}] {msg}", flush=True)


def shuffle_within_units(is_sorted, unit_code, seed):
    rng = np.random.default_rng(seed)
    out = is_sorted.copy()
    for u in np.unique(unit_code):
        ii = np.where(unit_code == u)[0]
        out[ii] = is_sorted[ii][rng.permutation(len(ii))]
    return out


def summarise(res):
    t = res["testable"]
    n_t = int(t.sum())
    return dict(n_nhoods=int(len(t)), n_testable=n_t, centre=float(res["centre"]),
                n_da=int((res["depleted"] | res["enriched"]).sum()), n_depleted=int(res["depleted"].sum()),
                n_enriched=int(res["enriched"].sum()),
                share_da=float((res["depleted"] | res["enriched"]).sum() / max(n_t, 1)),
                share_abs_gt1=float((np.abs(res["est"][t]) > 1).mean()) if n_t else np.nan,
                share_p05=float((res["p"][t] < 0.05).mean()) if n_t else np.nan,
                n_da_kdist=int(((res.get("fdr_kdist", np.full(len(t), np.nan)) < 0.1) & t).sum()),
                n_beyond_margin=int(res["beyond_margin"].sum()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--emb", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=int(os.environ.get("NT", "4")))
    ap.add_argument("--embeddings", default="E1,E2,E3")
    ap.add_argument("--k-cand", default=",".join(map(str, K_CAND)))
    ap.add_argument("--prop", type=float, default=PROP)
    ap.add_argument("--k-fixed", default="", help="primary,second k (skips the size rule)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    k_cand = [int(x) for x in a.k_cand.split(",")]
    kmax = max(k_cand)

    cells = pd.read_csv(f"{a.emb}/cells.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    emb = np.load(f"{a.emb}/embeddings.npz")
    unit_names = sorted(cells["unit"].unique())
    unit_code = pd.Categorical(cells["unit"], categories=unit_names).codes.astype(np.int64)
    donor_names = sorted(cells["donor"].unique())
    donor_code = pd.Categorical(cells["donor"], categories=donor_names).codes.astype(np.int64)
    u2d = pd.DataFrame({"u": unit_code, "d": donor_code}).drop_duplicates().sort_values("u")
    assert len(u2d) == len(unit_names)
    is_sorted = (cells["fraction"] == "neun_sorted").values
    design = L.UnitDesign(unit_code, u2d["d"].values, is_sorted)
    log(f"{len(cells):,} cells, {len(unit_names)} units, {len(donor_names)} donors, "
        f"{is_sorted.sum():,} sorted / {(~is_sorted).sum():,} unsorted")
    shuffled = {s: shuffle_within_units(is_sorted, unit_code, s) for s in SHUFFLE_SEEDS}

    diag = dict(n_cells=int(len(cells)), n_units=len(unit_names), n_donors=len(donor_names),
                n_samples=2 * len(unit_names), size_rule=5 * 2 * len(unit_names), prop=a.prop,
                min_donors=MIN_DONORS, k_candidates=k_cand, analyses={}, mixing={}, donor_mixing={})
    mix_rows, dmix_rows = [], []

    # ---- D1, D2 for every embedding including E0 ----
    knn = {}
    for E in ["E0"] + a.embeddings.split(","):
        X = emb[E].astype(np.float32)
        kk = 30 if E == "E0" else kmax
        t0 = time.time()
        idx, dist = L.knn_exact(X, kk, a.threads)
        log(f"{E}: exact kNN k={kk} on {X.shape} in {time.time() - t0:.0f} s")
        if E != "E0":
            knn[E] = (idx, dist)
        dm = L.donor_mixing(idx, donor_code, 30)
        for d, v in zip(donor_names, dm):
            dmix_rows.append(dict(embedding=E, donor=d, donor_mixing=v))
        rows, _ = L.mixing_within_units(X, unit_code, is_sorted, 30, a.threads)
        for r in rows:
            r.update(embedding=E, unit_name=unit_names[r["unit"]])
            mix_rows.append(r)
        mixv = np.array([r["mix"] for r in rows])
        verdict = "mixes" if np.median(mixv) >= 0.75 else ("partly separated" if np.median(mixv) >= 0.5 else "separated")
        diag["mixing"][E] = dict(median=float(np.median(mixv)), min=float(mixv.min()), max=float(mixv.max()),
                                 median_sorted=float(np.median([r["mix_sorted"] for r in rows])),
                                 median_unsorted=float(np.median([r["mix_unsorted"] for r in rows])),
                                 verdict=verdict if E != "E0" else "(diagnostic only)")
        diag["donor_mixing"][E] = dict(median=float(np.median(dm)), min=float(dm.min()), max=float(dm.max()))
        log(f"{E}: D1 fraction mixing median {np.median(mixv):.3f} ({verdict}); D2 donor mixing median "
            f"{np.median(dm):.2f}")
        if E == "E1":
            rows_s, _ = L.mixing_within_units(X, unit_code, shuffled[SHUFFLE_SEEDS[0]], 30, a.threads)
            diag["mixing"]["E1_shuffled_labels"] = dict(median=float(np.median([r["mix"] for r in rows_s])))
    pd.DataFrame(mix_rows).to_csv(f"{a.out}/mixing_units.tsv", sep="\t", index=False)
    pd.DataFrame(dmix_rows).to_csv(f"{a.out}/donor_mixing.tsv", sep="\t", index=False)

    # ---- k choice from E1 neighbourhood sizes (rule 19) ----
    X1 = emb["E1"].astype(np.float32)
    idx1, _ = knn["E1"]
    sizes = {}
    for k in k_cand:
        A = L.knn_graph(idx1, k)
        ic = L.refined_sampling(X1, idx1, k, a.prop, SEED, a.threads)
        M = L.make_nhoods(A, ic)
        sz = np.asarray(M.sum(1)).ravel()
        sizes[k] = dict(n_nhoods=int(len(ic)), mean_size=float(sz.mean()), median_size=float(np.median(sz)),
                        q05=float(np.quantile(sz, 0.05)), q95=float(np.quantile(sz, 0.95)))
        log(f"E1 k={k}: {len(ic)} neighbourhoods, mean size {sz.mean():.0f}")
    ok = [k for k in k_cand if sizes[k]["mean_size"] >= diag["size_rule"]]
    kp = ok[0] if ok else max(k_cand)
    i = k_cand.index(kp)
    ks = k_cand[i - 1] if i > 0 else k_cand[1]
    if a.k_fixed:  # addendum 3b: the k values of the primary run, unchanged
        kp, ks = [int(x) for x in a.k_fixed.split(",")]
    diag["k_sizes_E1"] = sizes
    diag["k_primary"], diag["k_second"] = kp, ks
    log(f"k primary {kp}, second {ks}")

    # ---- neighbourhoods and tests ----
    for E in a.embeddings.split(","):
        X = emb[E].astype(np.float32)
        idx, dist = knn[E]
        for k in (kp, ks):
            name = f"{E}_k{k}"
            A = L.knn_graph(idx, k)
            ic = L.refined_sampling(X, idx, k, a.prop, SEED, a.threads)
            M = L.make_nhoods(A, ic)
            _, kd = L.kdist_weights(dist, ic, k)
            design.set_fraction(is_sorted)
            res = L.run_test(M, design, min_donors=MIN_DONORS, kdist=kd)
            summ = summarise(res)
            sz = np.asarray(M.sum(1)).ravel()
            summ.update(k=k, embedding=E, mean_size=float(sz.mean()), median_size=float(np.median(sz)),
                        mean_donors=float(res["n_donors"].mean()),
                        mean_donors_testable=float(res["n_donors"][res["testable"]].mean()))
            # D3
            summ["d3_separates_everywhere"] = bool(summ["share_da"] > 0.5 or summ["share_abs_gt1"] > 0.25)
            cellavg = L.cell_average(M, res["est"], res["testable"])
            # shuffles
            sh = []
            sh_state = {}
            for s in SHUFFLE_SEEDS:
                design.set_fraction(shuffled[s])
                r2 = L.run_test(M, design, testable=res["testable"], kdist=kd)
                ss = summarise(r2)
                ss["seed"] = s
                sh.append(ss)
                sh_state[f"sh{s}_theta"] = r2["theta"]
                sh_state[f"sh{s}_tj"] = r2["tj"]
                sh_state[f"sh{s}_est"] = r2["est"]
                sh_state[f"sh{s}_p"] = r2["p"]
                sh_state[f"sh{s}_dep"] = r2["depleted"]
            design.set_fraction(is_sorted)
            n_clean = sum(1 for x in sh if x["n_da"] == 0)
            summ["shuffle"] = sh
            summ["shuffle_pass"] = bool(n_clean >= 4 and all(x["share_p05"] <= 0.10 for x in sh))
            diag["analyses"][name] = summ
            log(f"{name}: {summ['n_nhoods']} nhoods ({summ['n_testable']} testable), mean size {summ['mean_size']:.0f}; "
                f"shuffles with no DA {n_clean}/5, p<0.05 shares {[round(x['share_p05'], 3) for x in sh]}")
            os.makedirs(f"{a.out}/{name}", exist_ok=True)
            C = res["C"]
            tab = pd.DataFrame({
                "nhood": np.arange(len(ic)), "index_cell": cells["cell_key"].values[ic], "index_row": ic,
                "size": sz, "n_sorted": C[:, 0::2].sum(1), "n_unsorted": C[:, 1::2].sum(1),
                "n_donors": res["n_donors"], "testable": res["testable"],
                "log2_vs_all_neurons": res["theta"], "log2_rc_plain": res["theta"] - res["centre"],
                "log2_rc": res["est"], "se": res["se"], "lo": res["lo"], "hi": res["hi"], "df": res["df"],
                "t": res["t"], "p": res["p"], "spatial_fdr": res["fdr"], "spatial_fdr_kdist": res["fdr_kdist"],
                "connectivity_overlap": res["conn"], "kdist": kd,
                "depleted": res["depleted"], "enriched": res["enriched"], "beyond_margin": res["beyond_margin"]})
            tab.to_csv(f"{a.out}/{name}/nhoods.tsv.gz", sep="\t", index=False)
            np.savez_compressed(f"{a.out}/{name}/state.npz", M_indptr=M.indptr, M_indices=M.indices,
                                M_shape=np.array(M.shape), index_cells=ic, theta=res["theta"], tj=res["tj"],
                                contrib=res["contrib"], testable=res["testable"], est=res["est"], p=res["p"],
                                fdr=res["fdr"], depleted=res["depleted"], enriched=res["enriched"],
                                cellavg=cellavg, centre=res["centre"], **sh_state)
    with open(f"{a.out}/diagnostics.json", "w") as fh:
        json.dump(diag, fh, indent=1, default=float)
    log("done")


if __name__ == "__main__":
    main()
