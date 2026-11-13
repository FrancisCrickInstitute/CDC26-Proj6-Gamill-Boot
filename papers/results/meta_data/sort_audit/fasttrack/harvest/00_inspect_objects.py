"""Print the structure of every source object: obs columns with their values, the matrix layout, var.

Reads obs and var with h5py only. Writes nothing but stdout.
Usage: python 00_inspect_objects.py <h5ad> [<h5ad> ...]
"""
import sys
import time
from collections import Counter

import h5py
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
import h5obs  # noqa: E402

MAX_LEVELS = 400


def describe_matrix(name, node):
    if isinstance(node, h5py.Group):
        enc = node.attrs.get("encoding-type", "")
        shape = node.attrs.get("shape", None)
        parts = {k: (node[k].dtype, node[k].shape) for k in node.keys() if isinstance(node[k], h5py.Dataset)}
        print(f"  {name}: group encoding={enc} shape={shape} parts={parts}")
    else:
        print(f"  {name}: dataset dtype={node.dtype} shape={node.shape}")


def main(paths):
    for p in paths:
        t0 = time.time()
        print("=" * 100)
        print(p)
        with h5py.File(p, "r") as f:
            print("top-level keys:", list(f.keys()))
            if "X" in f:
                describe_matrix("X", f["X"])
            if "layers" in f:
                for k in f["layers"].keys():
                    describe_matrix(f"layers/{k}", f["layers"][k])
            if "raw" in f:
                print("  raw keys:", list(f["raw"].keys()))
                if "X" in f["raw"]:
                    describe_matrix("raw/X", f["raw"]["X"])
            var = f["var"]
            vcols = h5obs.column_names(var)
            vidx = h5obs.read_index(var)
            print(f"var: n={len(vidx)} index head={list(vidx[:5])} columns={vcols}")
            for c in vcols:
                v = h5obs.read_column(var, c)
                print(f"   var.{c}: head={list(v[:5])}")
            mt = [g for g in vidx if str(g).upper().startswith("MT-")]
            print(f"   var index starting MT-: {len(mt)} {mt[:40]}")
            obs = f["obs"]
            idx = h5obs.read_index(obs)
            print(f"obs: n={len(idx)} index name={h5obs.index_name(obs)} head={list(idx[:3])} tail={list(idx[-2:])} unique={len(set(idx))}")
            for c in h5obs.column_names(obs):
                node = obs[c]
                enc = node.attrs.get("encoding-type", "dataset") if isinstance(node, h5py.Group) else f"dataset {node.dtype}"
                v = h5obs.read_column(obs, c)
                cnt = Counter(v)
                if len(cnt) <= MAX_LEVELS:
                    items = sorted(cnt.items(), key=lambda kv: -kv[1])
                    print(f"  [{c}] ({enc}) {len(cnt)} values: {items}")
                else:
                    print(f"  [{c}] ({enc}) {len(cnt)} distinct; head={list(v[:3])}")
        print(f"(read in {time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
