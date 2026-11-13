"""Step 04: run the subset tasks (halves, matched random subsets, size-only nulls, cell-subsample baseline).

Each task: take the cells of its units, subsample to n_target cells (seeded), run the fixed protocol (arms H and U),
compare with the seed-0 full-data reference restricted to the same cells. Restartable: a task whose result exists
is skipped. Stops taking new tasks after --budget-min minutes.
Writes work/<tag>/results/<task_id>.json (+ _clusters.parquet; halves also _umap.npz).
Usage: python scripts/04_tasks.py --tag EXC_custom --chunk 0 --nchunks 4 --workers 4 --budget-min 215
"""
import argparse
import json
import multiprocessing as mp
import os
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

G = {}


def init_worker(tag, local_dir, threads):
    for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS", "B4_THREADS"):
        os.environ[v] = str(threads)
    import numpy as np
    import pandas as pd
    from threadpoolctl import threadpool_limits
    from b4lib import OUT, load_store
    threadpool_limits(threads)
    try:
        import numba
        numba.set_num_threads(threads)
    except Exception:  # noqa: BLE001
        pass
    W = f"{OUT}/work/{tag}"
    G["W"] = W
    G["threads"] = threads
    G["store"] = load_store(local_dir, mmap=True)
    G["cells"] = pd.read_parquet(f"{W}/cells.parquet")
    G["genes"] = pd.read_parquet(f"{W}/genes.parquet")
    R = f"{W}/reference/seed0"
    G["ref"] = {a: (np.load(f"{R}/clusters_{a}.npy"), np.load(f"{R}/emb_{a}.npy", mmap_mode="r")) for a in ("H", "U")}
    G["ref_hvg"] = set(open(f"{R}/hvg.txt").read().split())
    ucol = {"donor": "donor", "library": "lib"}
    G["unit_rows"] = {ut: G["cells"].groupby(c, observed=True).indices for ut, c in ucol.items()}


def run_task(t):
    import numpy as np
    import pandas as pd
    from b4lib import OBJECTS, PROTOCOLS, compare, run_protocol, take_rows
    W = G["W"]
    out = f"{W}/results/{t['task_id']}"
    if os.path.exists(out + ".json"):
        return t["task_id"], "skipped", 0.0
    try:  # a forward and a --reverse job may meet: the first to claim a task runs it
        os.close(os.open(out + ".claim", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        return t["task_id"], "claimed by another job", 0.0
    t0 = time.time()
    tag = W.rstrip("/").split("/")[-1]
    P = PROTOCOLS[OBJECTS[tag][6]]
    ur = G["unit_rows"][t["unit"]]
    rows = np.sort(np.concatenate([ur[u] for u in t["units"]]))
    n_avail = len(rows)
    rng = np.random.default_rng([t["seed"], 7])
    if n_avail > t["n_target"]:
        rows = np.sort(rng.choice(rows, size=t["n_target"], replace=False))
    counts = take_rows(G["store"], rows)
    obs = G["cells"].iloc[rows]
    res = run_protocol(counts, obs, G["genes"], P, seed=t["seed"], arms=("H", "U"),
                       umap_arms=("H",) if t["kind"] == "half" else (), threads=G["threads"])
    info = res["info"]
    hvg = info.pop("hvg_genes")
    info.pop("n_cells", None)
    rec = {k: t[k] for k in ("task_id", "kind", "half_id", "rep", "seed", "unit", "n_target")}
    rec.update(n_units=len(t["units"]), n_cells_available=int(n_avail), n_cells=int(len(rows)),
               n_donors=int(obs["donor"].nunique()), n_studies=int(obs["study"].nunique()),
               hvg_jaccard_vs_ref=len(G["ref_hvg"] & set(hvg)) / len(G["ref_hvg"] | set(hvg)), **info)
    allrows = []
    for arm in ("H", "U"):
        ref_cl, ref_emb = G["ref"][arm]
        summ, cl = compare(ref_cl[rows], res[arm]["clusters"], np.asarray(ref_emb[rows]), res[arm]["emb"],
                           k=P["k"], threads=G["threads"])
        for k, v in summ.items():
            rec[f"{k}_{arm}"] = v
        cl.insert(0, "arm", arm)
        allrows.append(cl)
    if t.get("within"):
        from b4lib import compare_within
        neu = G["cells"]["team_cell_class"].astype(str).str.startswith("Neuron").to_numpy()[rows]
        for arm in ("H", "U"):
            ref_cl, ref_emb = G["ref"][arm]
            w = compare_within(ref_cl[rows], res[arm]["clusters"], np.asarray(ref_emb[rows]), res[arm]["emb"], neu,
                               5000, P["k"], t["seed"], G["threads"])
            rec["n_neu_available"], rec["n_neu_used"] = w.pop("n_neu_available"), w.pop("n_neu_used")
            for k, v in w.items():
                rec[f"{k}_{arm}_neu"] = v
    pd.concat(allrows).assign(task_id=t["task_id"]).to_parquet(out + "_clusters.parquet")
    if t["kind"] == "half":
        np.savez_compressed(out + "_umap.npz", rows=rows.astype(np.int32), umap_H=res["H"]["umap"],
                            clusters_H=res["H"]["clusters"].astype(np.int32),
                            clusters_U=res["U"]["clusters"].astype(np.int32))
    rec["seconds"] = round(time.time() - t0, 1)
    json.dump(rec, open(out + ".json.tmp", "w"), default=float)
    os.replace(out + ".json.tmp", out + ".json")
    return t["task_id"], "done", rec["seconds"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--chunk", type=int, default=0)
    ap.add_argument("--nchunks", type=int, default=1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--budget-min", type=float, default=215)
    ap.add_argument("--kinds", default="half,match,size,cellsub")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--max-rep", type=int, default=0, help="run matched/size replicates 1..max_rep only")
    ap.add_argument("--reverse", action="store_true", help="take tasks from the end (a helper job beside a forward one)")
    ap.add_argument("--then-aggregate", default="", help="comma-separated tags to aggregate (05_aggregate.py) at the end")
    ap.add_argument("--tasks-file", default="design/tasks.json", help="relative to work/<tag>/")
    ap.add_argument("--lib-match-max-rep", type=int, default=0,
                    help="cap the study x condition draws of the library-flag halves (methods 1.8)")
    a = ap.parse_args()
    try:
        _run(a)
    finally:
        if a.then_aggregate:
            import subprocess
            for tg in a.then_aggregate.split(","):
                print("aggregating", tg, flush=True)
                for s in ("05_aggregate.py", "07_null_covariates.py"):
                    subprocess.run([sys.executable, "-u", os.path.join(os.path.dirname(os.path.abspath(__file__)), s),
                                    "--tag", tg], check=False)


def _run(a):
    from b4lib import OUT, log
    W = f"{OUT}/work/{a.tag}"
    os.makedirs(f"{W}/results", exist_ok=True)
    tasks = json.load(open(f"{W}/{a.tasks_file}"))
    kinds = set(a.kinds.split(",")) | {"halflib", "matchlib"}
    if a.max_rep:
        tasks = [t for t in tasks if t["kind"] not in ("match", "size") or t["rep"] <= a.max_rep]
    if a.lib_match_max_rep:
        tasks = [t for t in tasks if not (t["kind"] == "match" and t["half_id"].split("=")[0] in
                                          ("chemistry", "region", "sort") and t["rep"] > a.lib_match_max_rep)]
    tasks = [t for i, t in enumerate(tasks) if i % a.nchunks == a.chunk and t["kind"] in kinds]
    tasks = [t for t in tasks if not os.path.exists(f"{W}/results/{t['task_id']}.json")]
    if a.reverse:
        tasks = tasks[::-1]
    if a.limit:
        tasks = tasks[:a.limit]
    log("tasks to run in this chunk:", len(tasks))
    if not tasks:
        return
    total_threads = int(os.environ.get("B4_THREADS", "16"))
    threads = max(1, total_threads // a.workers)
    local = f"/tmp/b4_{a.tag}_{os.getpid()}_{int(time.time())}_{a.chunk}{'r' if a.reverse else ''}"
    os.makedirs(local, exist_ok=True)
    for f in ("counts_data.npy", "counts_indices.npy", "counts_indptr.npy", "counts_shape.json"):
        shutil.copy(f"{W}/{f}", f"{local}/{f}")
    log("copied counts to", local)
    t_start = time.time()
    ctx = mp.get_context("spawn")
    done = 0
    try:
        with ctx.Pool(a.workers, initializer=init_worker, initargs=(a.tag, local, threads), maxtasksperchild=25) as pool:
            pending = list(tasks)
            running = []
            while pending or running:
                while pending and len(running) < a.workers and (time.time() - t_start) / 60 < a.budget_min:
                    t = pending.pop(0)
                    running.append((t["task_id"], pool.apply_async(run_task, (t,))))
                if not running:
                    break
                time.sleep(2)
                still = []
                for tid, r in running:
                    if r.ready():
                        try:
                            res = r.get()
                            done += 1
                            log("task", res, f"[{done}/{len(tasks)}]")
                        except Exception as exc:  # noqa: BLE001
                            log("FAILED", tid, repr(exc))
                    else:
                        still.append((tid, r))
                running = still
                if (time.time() - t_start) / 60 >= a.budget_min and not running:
                    break
    finally:
        shutil.rmtree(local, ignore_errors=True)
    log("chunk finished; done", done, "of", len(tasks), "remaining", len(tasks) - done)


if __name__ == "__main__":
    main()
