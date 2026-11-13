"""Step 03: the full-data reference. Runs the fixed protocol on every cell of one object with one seed.

Seed 0 is the reference every subset is compared with (and gets UMAPs for display). Other seeds measure how much
the full-data clustering varies with itself (the ceiling).
Writes work/<tag>/reference/seed<s>/{clusters_H.npy, clusters_U.npy, emb_H.npy, emb_U.npy, [umap_H.npy, umap_U.npy],
hvg.txt, info.json}
Usage: python scripts/03_reference.py --tag EXC_custom --seeds 0 [1 2 ...]
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OBJECTS, OUT, PROTOCOLS, all_rows, load_store, log, run_protocol  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
ap.add_argument("--seeds", type=int, nargs="+", required=True)
args = ap.parse_args()
threads = int(os.environ.get("B4_THREADS", "4"))
W = f"{OUT}/work/{args.tag}"
P = PROTOCOLS[OBJECTS[args.tag][6]]
cells = pd.read_parquet(f"{W}/cells.parquet")
genes = pd.read_parquet(f"{W}/genes.parquet")
counts = all_rows(load_store(W, mmap=True))
log("counts", counts.shape, counts.nnz)
for seed in args.seeds:
    od = f"{W}/reference/seed{seed}"
    if os.path.exists(f"{od}/info.json"):
        log("exists, skipped", od)
        continue
    os.makedirs(od, exist_ok=True)
    t0 = time.time()
    res = run_protocol(counts, cells, genes, P, seed=seed, arms=("H", "U"),
                       umap_arms=("H", "U") if seed == 0 else (), threads=threads)
    for arm in ("H", "U"):
        np.save(f"{od}/clusters_{arm}.npy", res[arm]["clusters"].astype(np.int32))
        np.save(f"{od}/emb_{arm}.npy", res[arm]["emb"].astype(np.float32))
        if res[arm]["umap"] is not None:
            np.save(f"{od}/umap_{arm}.npy", res[arm]["umap"])
    info = res["info"]
    open(f"{od}/hvg.txt", "w").write("\n".join(info.pop("hvg_genes")) + "\n")
    info["seconds"] = round(time.time() - t0, 1)
    info["seed"] = seed
    # reproduction check against the team's own clustering at the same resolution
    from sklearn.metrics import adjusted_mutual_info_score
    for c in ("team_cluster", "team_leiden_int_r1.0"):
        if c in cells.columns:
            info[f"ami_H_vs_{c}"] = float(adjusted_mutual_info_score(cells[c].astype(str), res["H"]["clusters"]))
            info[f"ami_U_vs_{c}"] = float(adjusted_mutual_info_score(cells[c].astype(str), res["U"]["clusters"]))
    json.dump(info, open(f"{od}/info.json", "w"), indent=1)
    log("seed", seed, json.dumps(info))
