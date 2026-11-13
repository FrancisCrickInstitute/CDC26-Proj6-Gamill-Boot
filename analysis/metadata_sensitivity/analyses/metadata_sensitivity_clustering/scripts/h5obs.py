# Copied unchanged from B1 (analyses/metadata_structure/scripts/h5obs.py), 2026-11-13.
"""Read the obs table of an .h5ad file with h5py only, never touching the matrix.

Handles the anndata on-disk encodings seen on NEMO:
- categorical group (encoding-type 'categorical': 'categories' + 'codes', code -1 = missing)
- nullable-integer / nullable-boolean / nullable-string-array groups ('values' + 'mask')
- string-array datasets (variable-length strings)
- plain numeric / boolean datasets
- the pre-0.7 layout where a categorical is a codes dataset with a 'categories' attribute that
  references obs/__categories/<col>
"""
import h5py
import numpy as np
import pandas as pd


def _decode(arr):
    if arr.dtype.kind in ("S", "O"):
        return np.array([x.decode("utf-8") if isinstance(x, bytes) else x for x in arr], dtype=object)
    return arr


def _read_dataset(ds):
    if h5py.check_string_dtype(ds.dtype) is not None:
        return np.asarray(ds.asstr()[...], dtype=object)
    return _decode(ds[...])


def read_column(obs, name, as_str=True):
    """Return one obs column as a numpy array (object dtype of str when as_str, '' for missing)."""
    node = obs[name]
    if isinstance(node, h5py.Group):
        enc = node.attrs.get("encoding-type", "")
        if isinstance(enc, bytes):
            enc = enc.decode()
        if enc == "categorical":
            cats = _read_dataset(node["categories"])
            codes = node["codes"][...]
            if as_str:
                cats = np.array([str(c) for c in cats], dtype=object)
                out = np.empty(codes.shape[0], dtype=object)
                ok = codes >= 0
                out[ok] = cats[codes[ok]]
                out[~ok] = ""
                return out
            return pd.Categorical.from_codes(codes, categories=cats)
        if enc.startswith("nullable"):
            vals = _read_dataset(node["values"])
            mask = node["mask"][...] if "mask" in node else np.zeros(vals.shape[0], bool)
            if as_str:
                out = np.array([_fmt(v) for v in vals], dtype=object)
                out[mask] = ""
                return out
            vals = vals.astype(object)
            vals[mask] = None
            return vals
        raise ValueError(f"unknown group encoding {enc!r} for obs/{name}")
    # dataset
    if "categories" in node.attrs:  # old anndata layout
        ref = node.attrs["categories"]
        cats = _read_dataset(obs.file[ref])
        codes = node[...]
        out = np.empty(codes.shape[0], dtype=object)
        ok = codes >= 0
        out[ok] = np.array([str(c) for c in cats], dtype=object)[codes[ok]]
        out[~ok] = ""
        return out
    vals = _read_dataset(node)
    if as_str:
        return np.array([_fmt(v) for v in vals], dtype=object)
    return vals


def _fmt(v):
    if v is None:
        return ""
    if isinstance(v, (bool, np.bool_)):
        return "true" if v else "false"
    if isinstance(v, (float, np.floating)):
        if np.isnan(v):
            return ""
        return repr(float(v))
    return str(v)


def index_name(obs):
    n = obs.attrs.get("_index", "_index")
    return n.decode() if isinstance(n, bytes) else n


def read_index(obs):
    return read_column(obs, index_name(obs))


def column_names(obs):
    order = obs.attrs.get("column-order", None)
    if order is not None:
        return [c.decode() if isinstance(c, bytes) else str(c) for c in order]
    idx = index_name(obs)
    return [k for k in obs.keys() if k not in (idx, "__categories")]


def read_obs(path, columns=None):
    """obs as a DataFrame of strings ('' for missing); index = obs names."""
    with h5py.File(path, "r") as f:
        obs = f["obs"]
        cols = column_names(obs) if columns is None else columns
        data = {c: read_column(obs, c) for c in cols}
        idx = read_index(obs)
    df = pd.DataFrame(data, index=pd.Index(idx, name="obs_name"))
    return df
