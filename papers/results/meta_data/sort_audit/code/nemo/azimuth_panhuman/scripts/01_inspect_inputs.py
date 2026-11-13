#!/usr/bin/env python
"""STEP 01 - structural inspection of the four prepared objects.

Reads structure only: matrix encodings, shapes and dtypes, a probe of the first and last 2,000 rows
of every count-like matrix, var in full, the obs index, and obs column NAMES. Values are read only
for the whitelisted sample-level obs columns (h5ad_blind.SAFE_OBS_COLS). No author annotation value
is read or printed, and the author_labels_sidecar files are not opened.
"""
import importlib.util
import json
import os
import sys
import time
from collections import Counter

import h5py
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

PREP = os.environ["PREP"]
OUT = os.environ["OUT"]
STUDIES = ["GSE303823", "GSE243292", "GSE284141", "GSE263468"]
EXPECTED = {"GSE263468": 424528, "GSE284141": 178406, "GSE243292": 122606, "GSE303823": 87470}

# feature panel straight from the installed package files, without importing tensorflow
pkg_dir = importlib.util.find_spec("panhumanpy").submodule_search_locations[0]
with open(os.path.join(pkg_dir, "_tools", "v1", "inference_feature_panel", "inference_feature_panel.txt")) as fh:
    PANEL = [g for g in fh.read().splitlines() if g]
PANEL_SET = set(PANEL)
print(f"feature panel v1: {len(PANEL)} genes, {len(PANEL_SET)} unique")


def probe(node, info, rows=2000):
    """Integer-ness and range of the first and last `rows` rows of a matrix."""
    out = {}
    if info["encoding"] == "csr_matrix":
        indptr = node["indptr"]
        n = info["shape"][0]
        for tag, (a, b) in {"first": (0, min(rows, n)), "last": (max(0, n - rows), n)}.items():
            lo, hi = int(indptr[a]), int(indptr[b])
            d = node["data"][lo:hi]
            out[tag] = {
                "rows": b - a,
                "nnz": int(hi - lo),
                "all_integer": bool(np.all(np.mod(d, 1) == 0)) if len(d) else None,
                "min": float(d.min()) if len(d) else None,
                "max": float(d.max()) if len(d) else None,
                "mean_nnz_per_row": float((hi - lo) / max(1, b - a)),
                "mean_row_sum": float(d.sum() / max(1, b - a)),
            }
    elif info["encoding"] == "csc_matrix":
        out["note"] = "csc on disk: not probed row-wise"
    else:
        d = node[: min(200, info["shape"][0])]
        out["first"] = {"rows": int(d.shape[0]), "all_integer": bool(np.all(np.mod(d, 1) == 0)),
                        "min": float(d.min()), "max": float(d.max())}
    return out


report = {}
for study in STUDIES:
    path = os.path.join(PREP, study, f"{study}_prepared.h5ad")
    st = os.stat(path)
    print("\n" + "=" * 100)
    print(study, path)
    print(f"  size {st.st_size:,} bytes | mtime {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(st.st_mtime))}")
    rep = {"path": path, "bytes": st.st_size, "mtime_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(st.st_mtime))}
    with open(os.path.join(PREP, study, "prepare_summary.json")) as fh:
        summ = json.load(fh)
    rep["prepare_summary_counts_source"] = summ.get("counts_source")
    print("  prepare_summary counts_source:", summ.get("counts_source"))

    with h5py.File(path, "r") as f:
        print("  top-level keys:", list(f.keys()))
        mats = {}
        if "X" in f:
            mats["X"] = f["X"]
        if "layers" in f:
            for k in f["layers"].keys():
                mats[f"layers/{k}"] = f["layers"][k]
        if "raw" in f:
            print("  raw group keys:", list(f["raw"].keys()))
            if "X" in f["raw"]:
                mats["raw/X"] = f["raw"]["X"]
        rep["matrices"] = {}
        for name, node in mats.items():
            info = hb.matrix_info(node)
            info["probe"] = probe(node, info)
            rep["matrices"][name] = info
            print(f"  matrix {name}: {json.dumps(info)}")

        # ---- obs: index + column names only -------------------------------------------------
        obs = f["obs"]
        ids = hb.read_index(obs)
        cols = hb.column_names(obs)
        n_unique = len(set(ids.tolist()))
        prefix_ok = int(sum(1 for x in ids if x.startswith(study + ":")))
        rep["obs"] = {
            "index_name": hb.index_name(obs), "n": int(len(ids)), "n_unique": n_unique,
            "expected_n": EXPECTED[study], "n_with_study_prefix": prefix_ok,
            "first_ids": ids[:3].tolist(), "last_ids": ids[-2:].tolist(),
            "column_names": cols,
            "column_encodings": {c: hb.column_encoding(obs, c) for c in cols},
        }
        print(f"  obs: n={len(ids):,} (expected {EXPECTED[study]:,}) unique={n_unique:,} "
              f"with '{study}:' prefix={prefix_ok:,}")
        print("  obs first ids:", ids[:3].tolist(), "| last:", ids[-2:].tolist())
        print("  obs column NAMES (values not read):", cols)
        rep["obs"]["safe_columns"] = {}
        for c in hb.SAFE_OBS_COLS:
            if c in cols:
                vals = hb.read_column(obs, c)
                cnt = Counter(["NA" if v is None else str(v) for v in vals])
                rep["obs"]["safe_columns"][c] = dict(cnt.most_common(30))
                print(f"  obs[{c}] (sample-level, whitelisted): {dict(cnt.most_common(30))}")
                # is the file ordered by this column? (matters for where the 100-cell norm check lands)
                changes = int(np.sum(vals[1:] != vals[:-1]))
                print(f"     value changes along file order: {changes}")

        # ---- var -----------------------------------------------------------------------------
        var = f["var"]
        vidx = hb.read_index(var)
        vcols = hb.column_names(var)
        print(f"  var: n={len(vidx):,} index_name={hb.index_name(var)!r} columns={vcols}")
        rep["var"] = {"n": int(len(vidx)), "index_name": hb.index_name(var), "columns": {}}
        candidates = {"<index>": vidx}
        for c in vcols:
            try:
                candidates[c] = hb.read_column(var, c)
            except Exception as exc:  # report and move on
                print(f"    var[{c}] unreadable: {exc}")
        for c, vals in candidates.items():
            enc = "index" if c == "<index>" else hb.column_encoding(var, c)
            entry = {"encoding": enc, "head": [None if v is None else str(v) for v in vals[:5]]}
            if vals.dtype.kind == "O":
                s = ["" if v is None else str(v) for v in vals]
                cnt = Counter(s)
                dup_names = {k for k, v in cnt.items() if v > 1 and k != ""}
                entry.update({
                    "n_unique": len(cnt),
                    "n_missing": int(sum(1 for v in vals if v is None or v == "")),
                    "n_names_duplicated": len(dup_names),
                    "n_rows_with_duplicated_name": int(sum(cnt[k] for k in dup_names)),
                    "n_ensg_like": int(sum(1 for x in s if x.startswith("ENSG"))),
                    "panel_genes_found": len(PANEL_SET & set(s)),
                    "panel_genes_found_case_insensitive": len({g.upper() for g in PANEL_SET} & {x.upper() for x in s}),
                    "panel_genes_with_duplicated_name": sorted(PANEL_SET & dup_names),
                })
            rep["var"]["columns"][c] = entry
            print(f"    var[{c}]: {json.dumps(entry)}")
    report[study] = rep

os.makedirs(os.path.join(OUT, "inspect"), exist_ok=True)
with open(os.path.join(OUT, "inspect", "inputs_inspection.json"), "w") as fh:
    json.dump(report, fh, indent=2)
print("\nwrote", os.path.join(OUT, "inspect", "inputs_inspection.json"))
