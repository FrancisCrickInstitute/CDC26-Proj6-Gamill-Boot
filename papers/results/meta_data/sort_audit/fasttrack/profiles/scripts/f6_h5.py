"""Read-only access to on-disk AnnData (.h5ad) through h5py.

Only the pieces named by the caller are read: single obs/var columns, an index, and the count
matrix in row chunks. Adapted from results/azimuth_panhuman/scripts/h5ad_blind.py (our own
Pan-human Azimuth run), with no change of behaviour.
"""
import h5py
import numpy as np
import scipy.sparse as sp


def _strings(arr):
    if arr.dtype.kind in ("O", "S"):
        return np.array([x.decode("utf-8") if isinstance(x, bytes) else x for x in arr], dtype=object)
    return arr


def read_column(group, name):
    """One column of an on-disk dataframe as a numpy array (object dtype for strings)."""
    node = group[name]
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        if enc == "categorical":
            cats = _strings(node["categories"][:])
            codes = node["codes"][:]
            out = np.empty(len(codes), dtype=object)
            ok = codes >= 0
            out[ok] = cats[codes[ok]]
            out[~ok] = None
            return out
        if enc in ("nullable-string-array", "nullable-integer", "nullable-boolean"):
            vals = _strings(node["values"][:])
            mask = node["mask"][:].astype(bool)
            if vals.dtype.kind == "O":
                vals[mask] = None
            return vals
        raise ValueError(f"unsupported column encoding {enc!r} for {name!r}")
    return _strings(node[:])


def column_encoding(group, name):
    node = group[name]
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        return str(enc)
    return f"{enc or 'array'}:{node.dtype}"


def read_index(group):
    return _strings(group[group.attrs["_index"]][:])


def column_names(group):
    return [c.decode() if isinstance(c, bytes) else c for c in group.attrs.get("column-order", [])]


def matrix_info(node):
    enc = node.attrs.get("encoding-type", "")
    if isinstance(node, h5py.Group):
        return {
            "encoding": str(enc),
            "shape": [int(x) for x in node.attrs["shape"]],
            "nnz": int(node["data"].shape[0]),
            "data_dtype": str(node["data"].dtype),
            "indices_dtype": str(node["indices"].dtype),
            "indptr_dtype": str(node["indptr"].dtype),
        }
    return {"encoding": str(enc) or "array", "shape": [int(x) for x in node.shape], "data_dtype": str(node.dtype)}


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

    def chunks(self, target_nnz=50_000_000):
        """Yield (start, end) row ranges holding about target_nnz non-zeros each."""
        n = self.shape[0]
        start = 0
        while start < n:
            end = int(np.searchsorted(self.indptr, self.indptr[start] + target_nnz, side="right")) - 1
            end = max(end, start + 1)
            end = min(end, n)
            yield start, end
            start = end
