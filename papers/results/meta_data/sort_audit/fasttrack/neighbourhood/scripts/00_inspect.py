"""F8 step 0: structure of the inputs (no labels tabulated, no result computed).

Inputs : --prep   custom team's GSE263468 prepared object (raw counts in X)
         --final  custom team's seven-study annotated object (obsm read only)
         --cells  F1's harvest table (header only)
         --f2     F2's label table (header only)
Output : --out    JSON with keys, shapes, dtypes and encodings
"""
import argparse
import gzip
import json

import h5py


def describe(f, path, depth=0, maxdepth=2):
    out = {}
    obj = f[path]
    if isinstance(obj, h5py.Dataset):
        return {"shape": list(obj.shape), "dtype": str(obj.dtype), "attrs": {k: str(v) for k, v in obj.attrs.items()}}
    out["attrs"] = {k: str(v) for k, v in obj.attrs.items()}
    if depth < maxdepth:
        out["children"] = {k: describe(f, f"{path}/{k}", depth + 1, maxdepth) for k in obj.keys()}
    else:
        out["children"] = list(obj.keys())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prep", required=True)
    ap.add_argument("--final", required=True)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--f2", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    res = {}
    with h5py.File(a.prep, "r") as f:
        res["prep"] = {k: describe(f, k, 0, 1) for k in f.keys()}
        res["prep_var_head"] = [x.decode() if isinstance(x, bytes) else str(x) for x in f["var"][f["var"].attrs["_index"]][:10]]
        res["prep_obs_head"] = [x.decode() if isinstance(x, bytes) else str(x) for x in f["obs"][f["obs"].attrs["_index"]][:3]]
    with h5py.File(a.final, "r") as f:
        res["final_top"] = list(f.keys())
        res["final_obsm"] = {k: describe(f, f"obsm/{k}", 0, 0) for k in f["obsm"].keys()}
        res["final_obs_index"] = describe(f, f"obs/{f['obs'].attrs['_index']}", 0, 0)
        res["final_obs_cols"] = list(f["obs"].keys())
        res["final_uns_keys"] = list(f["uns"].keys()) if "uns" in f else []
    with gzip.open(a.cells, "rt") as fh:
        res["cells_header"] = fh.readline().rstrip("\n").split("\t")
    with gzip.open(a.f2, "rt") as fh:
        res["f2_header"] = fh.readline().rstrip("\n").split("\t")
    with open(a.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1)[:20000])


if __name__ == "__main__":
    main()
