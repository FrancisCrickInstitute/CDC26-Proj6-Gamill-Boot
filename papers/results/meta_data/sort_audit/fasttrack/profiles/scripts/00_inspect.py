"""F6 step 00: inspect the inputs before anything is computed.

Reads (h5py, read-only): obs/var metadata of the seven per-study prepared objects and the obs of the
custom team's seven-study annotated object. Never reads a count matrix beyond its encoding and shape.

Output: work/00_inspect.json
"""
import argparse
import json
from collections import Counter

import h5py
import numpy as np

from f6_h5 import column_encoding, column_names, matrix_info, read_column, read_index

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep"
CUSTOM = f"{PROJ}/results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad"
STUDIES = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE138852", "GSE287652", "GSE327289"]
SMALL_COLS = ["sort_fraction", "chemistry", "technology", "region", "region_detail", "batch", "donor_pooled"]


def counts(arr, top=60):
    c = Counter([str(x) for x in arr])
    return dict(c.most_common(top))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    res = {"prepared": {}, "custom": {}}
    prep_ids = {}
    for s in STUDIES:
        path = f"{PREP}/{s}/{s}_prepared.h5ad"
        with h5py.File(path, "r") as h:
            obs, var = h["obs"], h["var"]
            idx = read_index(obs)
            prep_ids[s] = idx
            cols = column_names(obs)
            d = {
                "X": matrix_info(h["X"]),
                "layers": list(h["layers"].keys()) if "layers" in h else [],
                "obs_n": int(len(idx)),
                "obs_index_head": [str(x) for x in idx[:3]],
                "obs_columns": {c: column_encoding(obs, c) for c in cols},
                "var_columns": {c: column_encoding(var, c) for c in column_names(var)},
                "var_index_head": [str(x) for x in read_index(var)[:5]],
            }
            if "symbol" in column_names(var):
                sym = read_column(var, "symbol")
                d["var_symbol_head"] = [str(x) for x in sym[:5]]
                for g in ["RBFOX3", "SNAP25", "SYT1", "XIST", "MT-CO1", "RPL13"]:
                    d.setdefault("symbol_present", {})[g] = int(np.sum(sym == g))
            for c in SMALL_COLS:
                if c in cols:
                    d.setdefault("values", {})[c] = counts(read_column(obs, c))
            for c in ["sample_id", "donor_id"]:
                if c in cols:
                    v = read_column(obs, c)
                    d.setdefault("n_unique", {})[c] = int(len(set(v)))
            res["prepared"][s] = d
            print(s, d["obs_n"], d["X"], flush=True)
    with h5py.File(CUSTOM, "r") as h:
        obs = h["obs"]
        idx = read_index(obs)
        cols = column_names(obs)
        d = {
            "obs_n": int(len(idx)),
            "obs_index_head": [str(x) for x in idx[:3]],
            "obs_columns": {c: column_encoding(obs, c) for c in cols},
        }
        study = read_column(obs, "study") if "study" in cols else None
        if study is not None:
            d["study_counts"] = counts(study)
        for c in ["mmc_class", "mmc_subclass", "cell_class", "cell_type", "sort_fraction", "chemistry"]:
            if c in cols:
                d.setdefault("values", {})[c] = counts(read_column(obs, c), top=200)
        if "mmc_subclass_prob" in cols:
            p = read_column(obs, "mmc_subclass_prob").astype(float)
            d["mmc_subclass_prob_quantiles"] = [float(x) for x in np.nanquantile(p, [0, 0.05, 0.25, 0.5, 0.75, 1])]
        cid = set(idx.tolist())
        d["prepared_ids_found"] = {s: int(sum(1 for x in prep_ids[s] if x in cid)) for s in STUDIES}
        res["custom"] = d
        print("custom", d["obs_n"], d.get("prepared_ids_found"), flush=True)
    with open(args.out, "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
