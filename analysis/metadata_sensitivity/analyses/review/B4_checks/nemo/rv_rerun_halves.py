"""Reviewer's check (BS4): rerun B4's halves with further seeds, to see whether a half's single run is typical of it.

B4 runs each half once (one seed for the cell subsample and the algorithm) and compares that one value with its matched
null. This reruns selected halves with K new seeds, with B4's own protocol and comparison code (an identical copy of
b4lib.py, md5 e49fb2ed...), reading B4's work folder read-only and writing only to the reviewer's folder.

Usage (inside the container): python rv_rerun_halves.py --halves sex=female,age=lt_median --k 6 --workers 4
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
    G["unit_rows"] = {ut: G["cells"].groupby(c, observed=True).indices for ut, c in (("donor", "donor"), ("library", "lib"))}
    G["tag"] = tag


def run_one(t, out_dir):
    import numpy as np
    import pandas as pd
    from b4lib import OBJECTS, PROTOCOLS, compare, run_protocol, take_rows
    out = f"{out_dir}/{t['task_id']}"
    if os.path.exists(out + ".json"):
        return t["task_id"], "skipped"
    t0 = time.time()
    P = PROTOCOLS[OBJECTS[G["tag"]][6]]
    ur = G["unit_rows"][t["unit"]]
    rows = np.sort(np.concatenate([ur[u] for u in t["units"]]))
    n_avail = len(rows)
    rng = np.random.default_rng([t["seed"], 7])  # as B4's 04_tasks.py
    if n_avail > t["n_target"]:
        rows = np.sort(rng.choice(rows, size=t["n_target"], replace=False))
    counts = take_rows(G["store"], rows)
    obs = G["cells"].iloc[rows]
    res = run_protocol(counts, obs, G["genes"], P, seed=t["seed"], arms=("H", "U"), threads=G["threads"])
    info = res["info"]
    info.pop("hvg_genes")
    info.pop("n_cells", None)
    rec = {k: t[k] for k in ("task_id", "half_id", "seed", "n_target")}
    rec.update(n_cells=int(len(rows)), **info)
    allrows = []
    for arm in ("H", "U"):
        ref_cl, ref_emb = G["ref"][arm]
        summ, cl = compare(ref_cl[rows], res[arm]["clusters"], np.asarray(ref_emb[rows]), res[arm]["emb"], k=P["k"],
                           threads=G["threads"])
        for k, v in summ.items():
            rec[f"{k}_{arm}"] = v
        cl.insert(0, "arm", arm)
        allrows.append(cl)
    pd.concat(allrows).assign(task_id=t["task_id"]).to_parquet(out + "_clusters.parquet")
    rec["seconds"] = round(time.time() - t0, 1)
    json.dump(rec, open(out + ".json", "w"), default=float)
    return t["task_id"], round(time.time() - t0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="EXC_custom")
    ap.add_argument("--halves", required=True)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out_dir = os.path.join(HERE, "out", a.tag)
    os.makedirs(out_dir, exist_ok=True)
    tasks_all = json.load(open(f"{B4}/work/{a.tag}/design/tasks.json"))
    halves = a.halves.split(",")
    todo = []
    for t in tasks_all:
        if t["kind"] == "half" and t["half_id"] in halves:
            for j in range(1, a.k + 1):
                u = dict(t)
                u["seed"] = int(t["seed"] + 500 + j)  # B4's null seeds are half seed + 1..100; these do not collide
                u["task_id"] = f"rerun__{t['half_id']}__s{u['seed']}".replace(" ", "_").replace("/", "-")
                todo.append(u)
    print("tasks", len(todo), flush=True)
    total = int(os.environ.get("OMP_NUM_THREADS", "16"))
    threads = max(1, total // a.workers)
    local = f"/tmp/rv_b4_{os.getpid()}"
    os.makedirs(local, exist_ok=True)
    try:
        for f in ("counts_data.npy", "counts_indices.npy", "counts_indptr.npy", "counts_shape.json"):
            shutil.copy(f"{B4}/work/{a.tag}/{f}", f"{local}/{f}")
        print("copied counts", flush=True)
        ctx = mp.get_context("spawn")
        with ctx.Pool(a.workers, initializer=init_worker, initargs=(a.tag, local, threads)) as pool:
            for r in pool.starmap(run_one, [(t, out_dir) for t in todo]):
                print(r, flush=True)
    finally:
        shutil.rmtree(local, ignore_errors=True)


if __name__ == "__main__":
    main()
