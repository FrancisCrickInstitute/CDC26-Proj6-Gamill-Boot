"""Step 00: read, without loading any expression matrix, what B1 needs from each pooled object.

For each object writes under work/<tag>/:
  obs.parquet          every obs column (categoricals as strings, '' = missing; numerics kept numeric)
  structure.json       X / layers / raw encodings and shapes, var size, obsm / obsp keys and shapes, uns tree
  obsm_<key>.npy       every obsm array (float32)
  obsp_<key>.npz       every obsp sparse graph (CSR parts)
Reads with h5py only (h5obs.py, copied from the F1 harvest). Usage: python 00_dump_objects.py <tag>=<path> ...
"""
import json
import os
import sys
import time

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5obs  # noqa: E402

OUT = os.environ.get("OUT", ".")


def enc_of(node):
    e = node.attrs.get("encoding-type", "")
    return e.decode() if isinstance(e, bytes) else str(e)


def describe(node):
    if isinstance(node, h5py.Group):
        d = {"kind": "group", "encoding": enc_of(node)}
        if "shape" in node.attrs:
            d["shape"] = [int(x) for x in node.attrs["shape"]]
        d["children"] = {k: (str(node[k].dtype) + " " + str(node[k].shape)) if isinstance(node[k], h5py.Dataset) else "group"
                         for k in node.keys()}
        return d
    return {"kind": "dataset", "dtype": str(node.dtype), "shape": list(node.shape)}


def uns_tree(node, depth=0, maxdepth=4):
    out = {}
    for k in node.keys():
        ch = node[k]
        if isinstance(ch, h5py.Group):
            out[k] = uns_tree(ch, depth + 1, maxdepth) if depth < maxdepth else "group"
        else:
            try:
                if ch.size <= 30:
                    v = ch[()]
                    if isinstance(v, bytes):
                        v = v.decode()
                    elif isinstance(v, np.ndarray):
                        v = [x.decode() if isinstance(x, bytes) else (x.item() if hasattr(x, "item") else x) for x in v.ravel()]
                    elif hasattr(v, "item"):
                        v = v.item()
                    out[k] = v
                else:
                    out[k] = f"{ch.dtype} {ch.shape}"
            except Exception as e:  # noqa: BLE001
                out[k] = f"unreadable: {e}"
    return out


def read_obs_typed(obs):
    cols = h5obs.column_names(obs)
    data = {}
    for c in cols:
        node = obs[c]
        if isinstance(node, h5py.Dataset) and "categories" not in node.attrs and node.dtype.kind in "biuf":
            data[c] = node[...]
        elif isinstance(node, h5py.Group) and enc_of(node).startswith("nullable") and node["values"].dtype.kind in "biuf":
            vals = node["values"][...].astype("float64")
            if "mask" in node:
                vals[node["mask"][...]] = np.nan
            data[c] = vals
        else:
            data[c] = h5obs.read_column(obs, c)
    idx = h5obs.read_index(obs)
    return pd.DataFrame(data, index=pd.Index(idx, name="obs_name")), cols


def main(specs):
    for spec in specs:
        tag, path = spec.split("=", 1)
        t0 = time.time()
        wd = os.path.join(OUT, "work", tag)
        os.makedirs(wd, exist_ok=True)
        print("=" * 80, "\n", tag, path, flush=True)
        st = {"tag": tag, "path": path, "size_bytes": os.path.getsize(path)}
        with h5py.File(path, "r") as f:
            st["top_level"] = list(f.keys())
            if "X" in f:
                st["X"] = describe(f["X"])
            if "layers" in f:
                st["layers"] = {k: describe(f["layers"][k]) for k in f["layers"].keys()}
            if "raw" in f:
                st["raw"] = list(f["raw"].keys())
            st["n_var"] = len(h5obs.read_index(f["var"]))
            st["var_columns"] = h5obs.column_names(f["var"])
            obs, cols = read_obs_typed(f["obs"])
            st["n_obs"] = int(obs.shape[0])
            st["obs_columns"] = cols
            st["obs_index_unique"] = bool(obs.index.is_unique)
            obs.to_parquet(os.path.join(wd, "obs.parquet"))
            print(f"obs {obs.shape} written ({time.time()-t0:.0f}s)", flush=True)
            st["obsm"] = {}
            if "obsm" in f:
                for k in f["obsm"].keys():
                    node = f["obsm"][k]
                    st["obsm"][k] = describe(node)
                    if isinstance(node, h5py.Dataset) and node.ndim == 2:
                        arr = node[...].astype(np.float32)
                        np.save(os.path.join(wd, f"obsm_{k}.npy"), arr)
                        print(f"  obsm {k} {arr.shape}", flush=True)
            st["obsp"] = {}
            if "obsp" in f:
                for k in f["obsp"].keys():
                    node = f["obsp"][k]
                    st["obsp"][k] = describe(node)
                    if isinstance(node, h5py.Group) and "data" in node:
                        np.savez(os.path.join(wd, f"obsp_{k}.npz"), data=node["data"][...].astype(np.float32),
                                 indices=node["indices"][...], indptr=node["indptr"][...],
                                 shape=np.array(node.attrs["shape"]), fmt=enc_of(node))
                        print(f"  obsp {k} nnz={node['data'].shape}", flush=True)
            if "uns" in f:
                st["uns"] = uns_tree(f["uns"])
        with open(os.path.join(wd, "structure.json"), "w") as fh:
            json.dump(st, fh, indent=1, default=str)
        print(f"{tag} done in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
