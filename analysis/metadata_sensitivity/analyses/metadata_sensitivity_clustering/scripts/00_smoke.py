"""Smoke test of the protocol and the measures on 20,000 random cells of one object (code test, not a result)."""
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OBJECTS, OUT, PROTOCOLS, compare, load_store, log, run_protocol, take_rows  # noqa: E402

tag = sys.argv[1]
W = f"{OUT}/work/{tag}"
P = PROTOCOLS[OBJECTS[tag][6]]
cells = pd.read_parquet(f"{W}/cells.parquet")
genes = pd.read_parquet(f"{W}/genes.parquet")
store = load_store(W)
rows = np.sort(np.random.default_rng(1).choice(len(cells), 20000, replace=False))
c = take_rows(store, rows)
obs = cells.iloc[rows]
t0 = time.time()
a = run_protocol(c, obs, genes, P, seed=1, umap_arms=("H",), threads=int(os.environ.get("B4_THREADS", 4)))
log("run a", {k: v for k, v in a["info"].items() if k != "hvg_genes"}, round(time.time() - t0, 1))
t0 = time.time()
b = run_protocol(c, obs, genes, P, seed=2, threads=int(os.environ.get("B4_THREADS", 4)))
log("run b", {k: v for k, v in b["info"].items() if k != "hvg_genes"}, round(time.time() - t0, 1))
for arm in ("H", "U"):
    t0 = time.time()
    s, r = compare(a[arm]["clusters"], b[arm]["clusters"], a[arm]["emb"], b[arm]["emb"], k=P["k"])
    log("compare", arm, s, round(time.time() - t0, 1))
    print(r.head(5).to_string())
