"""Minimal, read-only h5ad access through h5py.

The prepared objects are opened with h5py so that nothing but the pieces named here is ever read:
the obs index, a short whitelist of sample-level obs columns, var, and the count matrix. obs as a
whole is never loaded, so any author label or cluster column that survives in obs stays unread.
"""
import h5py
import numpy as np
import scipy.sparse as sp

# Sample-level design columns that may be read from obs. Anything else in obs is left untouched.
SAFE_OBS_COLS = ("technology", "batch", "sort_fraction", "region", "region_detail", "sample_id")


def _strings(ds):
    arr = ds[:]
    if arr.dtype.kind in ("O", "S"):
        return np.array([x.decode("utf-8") if isinstance(x, bytes) else x for x in arr], dtype=object)
    return arr


def read_column(group, name):
    """One column of an on-disk AnnData dataframe as a numpy array (object dtype for strings)."""
    node = group[name]
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        if enc == "categorical":
            cats = _strings(node["categories"])
            codes = node["codes"][:]
            out = np.empty(len(codes), dtype=object)
            ok = codes >= 0
            out[ok] = cats[codes[ok]]
            out[~ok] = None
            return out
        if enc in ("nullable-string-array", "nullable-integer", "nullable-boolean"):
            vals = _strings(node["values"])
            mask = node["mask"][:].astype(bool)
            if vals.dtype.kind == "O":
                vals[mask] = None
            return vals
        raise ValueError(f"unsupported column encoding {enc!r} for {name!r}")
    return _strings(node)


def column_encoding(group, name):
    node = group[name]
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        return f"{enc}"
    return f"{enc or 'array'}:{node.dtype}"


def index_name(group):
    return group.attrs["_index"]


def read_index(group):
    return _strings(group[index_name(group)])


def column_names(group):
    order = [c.decode() if isinstance(c, bytes) else c for c in group.attrs.get("column-order", [])]
    return order


def matrix_node(h5, location):
    """location is 'X' or 'layers/<name>'."""
    return h5[location]


def matrix_info(node):
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        shape = tuple(int(x) for x in node.attrs["shape"])
        return {
            "encoding": enc,
            "shape": shape,
            "nnz": int(node["data"].shape[0]),
            "data_dtype": str(node["data"].dtype),
            "indices_dtype": str(node["indices"].dtype),
            "indptr_dtype": str(node["indptr"].dtype),
        }
    return {"encoding": enc or "array", "shape": tuple(int(x) for x in node.shape), "data_dtype": str(node.dtype)}


class CSRReader:
    """Row-chunk reader for an on-disk csr_matrix group."""

    def __init__(self, node):
        enc = node.attrs.get("encoding-type", "")
        if enc != "csr_matrix":
            raise ValueError(f"expected csr_matrix on disk, found {enc!r}")
        self.node = node
        self.shape = tuple(int(x) for x in node.attrs["shape"])
        self.indptr = node["indptr"][:].astype(np.int64)
        assert len(self.indptr) == self.shape[0] + 1

    def rows(self, start, end):
        lo, hi = int(self.indptr[start]), int(self.indptr[end])
        data = self.node["data"][lo:hi]
        indices = self.node["indices"][lo:hi]
        indptr = self.indptr[start:end + 1] - lo
        return sp.csr_matrix((data, indices, indptr), shape=(end - start, self.shape[1]))
