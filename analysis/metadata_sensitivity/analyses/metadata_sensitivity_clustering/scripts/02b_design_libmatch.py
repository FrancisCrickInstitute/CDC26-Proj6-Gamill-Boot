"""Step 02b (ALL pool, methods 1.8): library-type-matched draws for the library-level flag halves.

For each half of chemistry, region and sort: 5 seeded reruns of the half (kind `halflib`, rep 0 is judged) and R
library draws (kind `matchlib`) within study x condition x the raw values of the two other library attributes.
Every task measures within neurons as well (`within`: true). Writes work/<tag>/design/{tasks_libmatch.json,
halves_libmatch.tsv}.
Usage: python scripts/02b_design_libmatch.py --tag ALL_custom --r 50
"""
import argparse
import json
import math
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OUT, log  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
ap.add_argument("--r", type=int, default=50)
ap.add_argument("--seeds", type=int, default=5)
a = ap.parse_args()
W = f"{OUT}/work/{a.tag}"
cells = pd.read_parquet(f"{W}/cells.parquet", columns=["study", "lib", "condition"])
lib = pd.read_csv(f"{OUT}/ref/b1_tables/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
halves = pd.read_csv(f"{W}/design/halves.tsv", sep="\t", keep_default_na=False)
old = {t["half_id"]: t for t in json.load(open(f"{W}/design/tasks.json")) if t["kind"] == "half"}
g = cells.groupby("lib", observed=True)
U = pd.DataFrame({"study": g["study"].first(), "condition": g["condition"].first(), "n_cells": g.size()})
for c in ("chemistry", "region", "sort_fraction"):
    U[c] = lib.loc[U.index, c].to_numpy()
OTHER = {"chemistry": ("region", "sort_fraction"), "region": ("chemistry", "sort_fraction"),
         "sort": ("chemistry", "region")}
LABEL = {"sort=sorted": "sorted: GSE263468 NeuN+ libraries + all of GSE327289 (NeuN-/OLIG2-)",
         "sort=unsorted": "unsorted: GSE263468 All-nuclei libraries + the five other studies"}
tasks, rows = [], []
for hidx, (_, h) in enumerate(halves.iterrows(), start=1):
    if h["flag"] not in OTHER:
        continue
    hid = h["half_id"]
    ht = old[h["duplicate_of"] or hid]
    us = ht["units"]
    st = U["study"] + "|" + U["condition"] + "|" + U[OTHER[h["flag"]][0]] + "|" + U[OTHER[h["flag"]][1]]
    k = st.loc[us].value_counts()
    sizes = st.value_counts()
    l10 = float(sum(math.log10(math.comb(int(sizes[s]), int(n))) for s, n in k.items()))
    rows.append(dict(half_id=hid, label=LABEL.get(hid, hid), n_units=len(us), n_cells=int(U.loc[us, "n_cells"].sum()),
                     n_target=ht["n_target"], strata=json.dumps(k.to_dict()), log10_distinct_draws=round(l10, 2)))
    for rep in range(a.seeds):
        tasks.append(dict(task_id=f"halflib__{hid}__r{rep:03d}", kind="halflib", half_id=hid, rep=rep, unit="library",
                          units=list(us), n_target=ht["n_target"], seed=int(1000 * hidx + 500 + rep), priority=0,
                          within=True))
    for r in range(1, a.r + 1):
        rng = np.random.default_rng([hidx, r, 777])
        draw = []
        for s, n in sorted(k.items()):
            pool = sorted(st.index[st == s])
            draw += list(rng.choice(pool, size=int(n), replace=False))
        tasks.append(dict(task_id=f"matchlib__{hid}__r{r:03d}", kind="matchlib", half_id=hid, rep=r, unit="library",
                          units=sorted(draw), n_target=ht["n_target"], seed=int(1000 * hidx + 600 + r), priority=1,
                          within=True))
tasks.sort(key=lambda t: (t["priority"], t["rep"], t["half_id"]))
json.dump(tasks, open(f"{W}/design/tasks_libmatch.json", "w"))
HL = pd.DataFrame(rows)
HL.to_csv(f"{W}/design/halves_libmatch.tsv", sep="\t", index=False)
log(HL.to_string())
log("tasks", len(tasks))
