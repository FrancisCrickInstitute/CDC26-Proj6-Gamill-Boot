"""B5 step 01: inspect the inputs (structure only, no counts loaded) so the pseudobulk step reads the right fields.

Prints, per prepared per-study object: obs columns with a few values, var columns, where raw counts live and their
encoding; the GSE243292 deposited microglia object (decompressed to work/); the GSE284141 Azimuth label columns.
"""
import gzip
import os
import shutil

import h5py
import numpy as np
import pandas as pd

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep"
OUT = f"{PROJ}/results/sort_audit/analyses/metadata_sensitivity_claims"
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]


def decode(arr):
    return [x.decode() if isinstance(x, bytes) else x for x in arr]


def read_col(g, name, n=5):
    obj = g[name]
    if isinstance(obj, h5py.Group):
        enc = obj.attrs.get("encoding-type", "")
        if enc == "categorical":
            cats = obj["categories"]
            cats = decode(cats["values"][:]) if isinstance(cats, h5py.Group) else decode(cats[:])
            codes = obj["codes"][:]
            vc = pd.Series(codes).value_counts()
            return f"categorical[{len(cats)}] e.g. {[cats[i] for i in vc.index[:6] if i >= 0]}"
        if "values" in obj:
            return f"{enc} e.g. {decode(obj['values'][:n])}"
        return f"group {enc} keys={list(obj.keys())}"
    return f"{obj.dtype} e.g. {decode(obj[:n])}"


def describe(path):
    print(f"\n######## {path}")
    with h5py.File(path, "r") as h:
        print("top keys:", list(h.keys()))
        obs = h["obs"]
        idx = obs.attrs.get("_index", "_index")
        print("n_obs:", obs[idx].shape[0], "index e.g.", decode(obs[idx][:3]))
        for c in obs.attrs.get("column-order", list(obs.keys())):
            try:
                print(f"  obs.{c}: {read_col(obs, c)}")
            except Exception as e:  # noqa: BLE001
                print(f"  obs.{c}: <{e}>")
        var = h["var"]
        vidx = var.attrs.get("_index", "_index")
        print("n_var:", var[vidx].shape[0], "index e.g.", decode(var[vidx][:5]))
        for c in var.attrs.get("column-order", []):
            print(f"  var.{c}: {read_col(var, c)}")
        for key in ["X", "layers/counts", "raw/X"]:
            if key in h:
                o = h[key]
                enc = o.attrs.get("encoding-type", "dense")
                if isinstance(o, h5py.Group):
                    d = o["data"][:2000]
                    print(f"  {key}: {enc} shape={o.attrs.get('shape')} dtype={o['data'].dtype} "
                          f"integer_like={bool(np.all(d == np.round(d)))} max(first2000)={d.max() if d.size else None}")
                else:
                    print(f"  {key}: dense shape={o.shape} dtype={o.dtype}")
        if "layers" in h:
            print("  layers:", list(h["layers"].keys()))


for g in STUDIES:
    describe(f"{PREP}/{g}/{g}_prepared.h5ad")

# GSE243292 deposited microglia object (authors' microglial states). Decompress once into work/.
src = f"{PROJ}/data/GSE243292/GSE243292_Microglia_GEO.h5ad.gz"
dst = f"{OUT}/work/GSE243292_Microglia_GEO.h5ad"
if not os.path.exists(dst):
    with gzip.open(src, "rb") as fi, open(dst + ".tmp", "wb") as fo:
        shutil.copyfileobj(fi, fo)
    os.replace(dst + ".tmp", dst)
describe(dst)

# Azimuth labels for GSE284141 (columns only + level label counts)
az = f"{RES}/azimuth_panhuman/GSE284141/GSE284141_panhuman_azimuth_labels.csv.gz" if (RES := f"{PROJ}/results") else None
lab = pd.read_csv(az, keep_default_na=False, nrows=5)
print("\n######## Azimuth GSE284141 columns:", list(lab.columns))
print(lab.head(3).to_string())
