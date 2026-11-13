"""Reviewer's follow-up check (BS4, addendum): rerun B4's two ALL library-level "changes" halves with each study's
share of the 50,000 sampled nuclei set to the median share in that half's library-type-matched draws.

B4's library-type-matched null holds library type but not library size, so every library-level half sits outside its
draws on each study's nuclei share. This removes that one difference: the half keeps its own libraries (the flag), but
its 50,000 nuclei are drawn per study in the draws' proportions (uniformly within study). Everything else is B4's code
(a copy of its current b4lib.py, md5 67c66f2f...): the protocol, compare() and compare_within() (5,000 neurons).
Reads B4's work folder read-only; writes only to the reviewer's folder.
"""
import argparse
import json
import multiprocessing as mp
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
B4 = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering"
G = {}


def init_worker(tag, local_dir, threads):
    for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
        os.environ[v] = str(threads)
    import numpy as np
    import pandas as pd
    from threadpoolctl import threadpool_limits
    from b4lib import load_store
    threadpool_limits(threads)
    W = f"{B4}/work/{tag}"
    G["threads"] = threads
    G["store"] = load_store(local_dir, mmap=True)
    G["cells"] = pd.read_parquet(f"{W}/cells.parquet")
    G["genes"] = pd.read_parquet(f"{W}/genes.parquet")
    R = f"{W}/reference/seed0"
    G["ref"] = {a: (np.load(f"{R}/clusters_{a}.npy"), np.load(f"{R}/emb_{a}.npy", mmap_mode="r")) for a in ("H", "U")}
    G["unit_rows"] = {"donor": G["cells"].groupby("donor", observed=True).indices,
                      "library": G["cells"].groupby("lib", observed=True).indices}
    G["tag"] = tag


def run_one(t, out_dir):
    import numpy as np
    import pandas as pd
    from b4lib import OBJECTS, PROTOCOLS, compare, compare_within, run_protocol, take_rows
    out = f"{out_dir}/{t['task_id']}"
    if os.path.exists(out + ".json"):
        return t["task_id"], "skipped"
    t0 = time.time()
    P = PROTOCOLS[OBJECTS[G["tag"]][6]]
    ur = G["unit_rows"][t["unit"]]
    rows = np.sort(np.concatenate([ur[u] for u in t["units"]]))
    study = G["cells"]["study"].to_numpy()[rows]
    rng = np.random.default_rng([t["seed"], 7])
    N = t["n_target"]
    tg = t["share_targets"]
    ks = sorted(tg)
    want = {s: int(round(N * tg[s])) for s in ks}
    want[ks[-1]] += N - sum(want.values())
    pick = []
    for s in ks:
        pool = rows[study == s]
        assert len(pool) >= want[s], (s, len(pool), want[s])
        pick.append(rng.choice(pool, size=want[s], replace=False))
    assert set(np.unique(study)) == set(ks), (set(np.unique(study)), ks)
    rows = np.sort(np.concatenate(pick))
    counts = take_rows(G["store"], rows)
    obs = G["cells"].iloc[rows]
    res = run_protocol(counts, obs, G["genes"], P, seed=t["seed"], arms=("H", "U"), threads=G["threads"])
    info = res["info"]
    info.pop("hvg_genes")
    info.pop("n_cells", None)
    rec = {k: t[k] for k in ("task_id", "half_id", "seed", "n_target")}
    rec.update(n_cells=int(len(rows)), shares={s: want[s] / N for s in ks}, **info)
    neu = G["cells"]["team_cell_class"].astype(str).str.startswith("Neuron").to_numpy()[rows]
    allrows = []
    for arm in ("H", "U"):
        ref_cl, ref_emb = G["ref"][arm]
        summ, cl = compare(ref_cl[rows], res[arm]["clusters"], np.asarray(ref_emb[rows]), res[arm]["emb"], k=P["k"],
                           threads=G["threads"])
        for k, v in summ.items():
            rec[f"{k}_{arm}"] = v
        w = compare_within(ref_cl[rows], res[arm]["clusters"], np.asarray(ref_emb[rows]), res[arm]["emb"], neu, 5000,
                           P["k"], t["seed"], G["threads"])
        rec["n_neu_used"] = w.pop("n_neu_used")
        w.pop("n_neu_available")
        for k, v in w.items():
            rec[f"{k}_{arm}_neu"] = v
        cl.insert(0, "arm", arm)
        allrows.append(cl)
    pd.concat(allrows).assign(task_id=t["task_id"]).to_parquet(out + "_clusters.parquet")
    rec["seconds"] = round(time.time() - t0, 1)
    json.dump(rec, open(out + ".json", "w"), default=float)
    return t["task_id"], rec["seconds"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="ALL_custom")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out_dir = os.path.join(HERE, "out", a.tag)
    os.makedirs(out_dir, exist_ok=True)
    targets = json.load(open(os.path.join(HERE, "share_targets.json")))
    tasks_all = json.load(open(f"{B4}/work/{a.tag}/design/tasks_libmatch.json"))
    todo = []
    for t in tasks_all:
        if t["kind"] == "halflib" and t["rep"] == 0 and t["half_id"] in targets:
            for j in range(1, a.k + 1):
                u = dict(t)
                u["seed"] = int(t["seed"]) + 300 + j  # B4: halflib seeds are 1000*hidx+500+0..4, matchlib 1000*hidx+600+1..50
                u["share_targets"] = targets[t["half_id"]]
                u["task_id"] = f"sharematch__{t['half_id']}__s{u['seed']}"
                todo.append(u)
    print("tasks", len(todo), [t["task_id"] for t in todo], flush=True)
    total = int(os.environ.get("OMP_NUM_THREADS", "16"))
    threads = max(1, total // a.workers)
    local = f"/tmp/rv_b4s_{os.getpid()}"
    os.makedirs(local, exist_ok=True)
    try:
        for f in ("counts_data.npy", "counts_indices.npy", "counts_indptr.npy", "counts_shape.json"):
            shutil.copy(f"{B4}/work/{a.tag}/{f}", f"{local}/{f}")
        print("copied counts", time.strftime("%H:%M:%S"), flush=True)
        ctx = mp.get_context("spawn")
        with ctx.Pool(a.workers, initializer=init_worker, initargs=(a.tag, local, threads)) as pool:
            for r in pool.imap_unordered(_star, [(t, out_dir) for t in todo]):
                print(r, time.strftime("%H:%M:%S"), flush=True)
    finally:
        shutil.rmtree(local, ignore_errors=True)


def _star(args):
    return run_one(*args)


if __name__ == "__main__":
    main()
