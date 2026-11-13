"""Step 02: the design. Halves of each flag, matched random subsets, size-only nulls, cell-subsample baseline.

Fixed before any subset was run (methods.md). Writes work/<tag>/design/{halves.tsv, tasks.json, design_summary.json}.
Usage: python scripts/02_design.py --tag EXC_custom --r-match 50 --r-size 20 --r-cellsub 10 [--flags sex]
"""
import argparse
import hashlib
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
ap.add_argument("--r-match", type=int, required=True)
ap.add_argument("--r-size", type=int, required=True)
ap.add_argument("--r-cellsub", type=int, required=True)
ap.add_argument("--cap", type=int, default=50000)
ap.add_argument("--flags", default="sex,apoe4,age,pmi,chemistry,region,sort,study")
args = ap.parse_args()
W = f"{OUT}/work/{args.tag}"
D = f"{W}/design"
os.makedirs(D, exist_ok=True)
cells = pd.read_parquet(f"{W}/cells.parquet")
log("cells", cells.shape)

DONOR_FLAGS = {"sex", "apoe4", "age", "pmi"}
LIB_FLAGS = {"chemistry", "region", "sort"}
MIN_UNITS, MIN_CELLS, MIN_LOG10_DRAWS = 3, 2000, math.log10(20)

# unit tables: one row per unit with study, condition, number of cells
units = {}
for ut, col in (("donor", "donor"), ("library", "lib")):
    g = cells.groupby(col, observed=True)
    u = pd.DataFrame({"study": g["study"].first(), "condition": g["condition"].first(), "n_cells": g.size()})
    u["stratum"] = u["study"] + "|" + u["condition"]
    units[ut] = u


def log10_draws(counts_in_half, stratum_sizes):
    return float(sum(math.log10(math.comb(int(stratum_sizes[s]), int(k))) for s, k in counts_in_half.items()))


def halves_for(flag):
    out = []
    if flag == "study":
        u = units["donor"]
        for s in sorted(u["study"].unique()):
            out.append(("study", f"leave out {s}", "donor", sorted(u.index[u["study"] != s])))
        return out
    ut = "donor" if flag in DONOR_FLAGS else "library"
    col = "donor" if ut == "donor" else "lib"
    vals = cells.groupby(col, observed=True)[f"flag_{flag}"].first()
    for v in sorted(set(vals) - {"", "nan"}):
        if v.startswith("mixed"):
            continue
        out.append((flag, v, ut, sorted(vals.index[vals == v])))
    return out


halves, seen = [], {}
for flag in args.flags.split(","):
    for fl, grp, ut, us in halves_for(flag):
        key = hashlib.md5(("|".join([ut] + us)).encode()).hexdigest()[:10]
        u = units[ut].loc[us]
        n_cells = int(u["n_cells"].sum())
        strata_all = units[ut]["stratum"].value_counts()
        k = u["stratum"].value_counts()
        l10 = log10_draws(k, strata_all)
        # within-study variation: does the flag split any study (some units in, some out)?
        st_in = u["study"].value_counts()
        st_all = units[ut]["study"].value_counts()
        split_studies = sorted(s for s in st_in.index if st_in[s] < st_all[s])
        whole_studies = sorted(s for s in st_in.index if st_in[s] == st_all[s])
        if fl == "study" or (l10 < 1e-9 and not split_studies):
            status = "not separable from study"
        elif l10 < 1e-9:
            status = "not separable from study x condition"
        elif len(us) < MIN_UNITS or n_cells < MIN_CELLS or l10 < MIN_LOG10_DRAWS:
            status = "not assessable"
        else:
            status = "testable"
        rec = dict(half_id=f"{fl}={grp}", flag=fl, group=grp, unit=ut, n_units=len(us), n_cells=n_cells,
                   n_target=min(args.cap, n_cells), studies=",".join(sorted(st_in.index)),
                   studies_split=",".join(split_studies), studies_whole=",".join(whole_studies),
                   cells_in_split_studies=int(u.loc[u["study"].isin(split_studies), "n_cells"].sum()),
                   n_by_condition=json.dumps(u["condition"].value_counts().to_dict()),
                   log10_distinct_matched_draws=round(l10, 2), status=status, unitset=key,
                   duplicate_of=seen.get(key, ""))
        seen.setdefault(key, rec["half_id"])
        halves.append((rec, us))
H = pd.DataFrame([h[0] for h in halves])
H.to_csv(f"{D}/halves.tsv", sep="\t", index=False)
log(H[["half_id", "unit", "n_units", "n_cells", "status", "log10_distinct_matched_draws", "duplicate_of"]].to_string())

# ---------------------------------------------------------------- tasks
tasks = []


def add(kind, hid, rep, ut, us, n_target, prio, hidx):
    tasks.append(dict(task_id=f"{kind}__{hid}__r{rep:03d}".replace(" ", "_").replace("/", "-"), kind=kind,
                      half_id=hid, rep=rep, unit=ut, units=list(us), n_target=int(n_target),
                      seed=int(1000 * hidx + rep), priority=prio))


for hidx, (rec, us) in enumerate(halves, start=1):
    if rec["duplicate_of"]:
        continue
    ut, hid, nt = rec["unit"], rec["half_id"], rec["n_target"]
    U = units[ut]
    add("half", hid, 0, ut, us, nt, 0 if rec["status"] == "testable" else 2, hidx)
    if rec["status"] == "testable":
        k = U.loc[us, "stratum"].value_counts()
        for r in range(1, args.r_match + 1):
            rng = np.random.default_rng([hidx, r, 12345])
            draw = []
            for s, n in sorted(k.items()):
                pool = sorted(U.index[U["stratum"] == s])
                draw += list(rng.choice(pool, size=int(n), replace=False))
            add("match", hid, r, ut, sorted(draw), nt, 1, hidx)
    elif rec["status"] == "not separable from study" and args.r_size > 0:
        kc = U.loc[us, "condition"].value_counts()
        for r in range(1, args.r_size + 1):
            rng = np.random.default_rng([hidx, r, 54321])
            draw = []
            for c, n in sorted(kc.items()):
                pool = sorted(U.index[U["condition"] == c])
                draw += list(rng.choice(pool, size=int(n), replace=False))
            add("size", hid, r, ut, sorted(draw), nt, 3, hidx)
for r in range(1, args.r_cellsub + 1):
    add("cellsub", "all", r, "donor", sorted(units["donor"].index), min(args.cap, len(cells)), 2, 999)
tasks.sort(key=lambda t: (t["priority"], t["rep"], t["half_id"]))
json.dump(tasks, open(f"{D}/tasks.json", "w"))
summ = {"tag": args.tag, "cap": args.cap, "r_match": args.r_match, "r_size": args.r_size, "r_cellsub": args.r_cellsub,
        "n_tasks": len(tasks), "by_kind": pd.Series([t["kind"] for t in tasks]).value_counts().to_dict(),
        "n_halves": len(H), "by_status": H["status"].value_counts().to_dict()}
json.dump(summ, open(f"{D}/design_summary.json", "w"), indent=1)
log(json.dumps(summ))
