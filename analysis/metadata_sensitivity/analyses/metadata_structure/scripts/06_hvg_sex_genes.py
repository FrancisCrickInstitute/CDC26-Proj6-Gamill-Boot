"""Step 06: which sex-chromosome genes each team's highly variable gene set (the input to its embedding) contains.

A sex-split cluster inside one cell type is expected when XIST / chrY genes drive the embedding. Reads var only.
Writes tables/hvg_sex_genes.tsv. Usage: python 06_hvg_sex_genes.py <tables_dir>
"""
import os
import sys

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5obs  # noqa: E402
from common import OBJECTS  # noqa: E402

# well-known sex-linked expression markers (XIST/TSIX on chrX; the rest on chrY)
SEX_GENES = ["XIST", "TSIX", "RPS4Y1", "DDX3Y", "UTY", "KDM5D", "USP9Y", "EIF1AY", "ZFY", "NLGN4Y", "TXLNGY", "PRKY",
             "TTTY14", "TTTY10", "LINC00278"]
rows = []
for tag, (pool, team, path, *_r) in OBJECTS.items():
    with h5py.File(path, "r") as f:
        var = f["var"]
        idx = h5obs.read_index(var)
        cols = h5obs.column_names(var)
        sym = None
        for c in ("symbol", "gene_symbol"):
            if c in cols:
                sym = h5obs.read_column(var, c)
        if sym is None:
            sym = idx
        hv = h5obs.read_column(var, "highly_variable") if "highly_variable" in cols else np.array([""] * len(idx))
        hv = np.array([str(x).lower() in ("true", "1", "1.0") for x in hv])
        sexcol = h5obs.read_column(var, "sex") if "sex" in cols else None
        hvg_list = None
        if "uns" in f and "hvg_scaled_genes" in f["uns"]:
            hvg_list = set(np.asarray(f["uns"]["hvg_scaled_genes"].asstr()[...]))
    sym = np.asarray(sym, dtype=object)
    present = [g for g in SEX_GENES if g in set(sym)]
    in_hvg = sorted(set(sym[hv]) & set(SEX_GENES))
    in_list = sorted(hvg_list & (set(SEX_GENES) | set(idx[np.isin(sym, SEX_GENES)]))) if hvg_list else []
    rows.append(dict(object=tag, team=team, n_genes=len(sym), n_highly_variable=int(hv.sum()),
                     sex_genes_measured=",".join(present), sex_genes_in_highly_variable=",".join(in_hvg),
                     n_var_flagged_sex=int(np.sum([str(x).lower() in ("true", "1") for x in sexcol])) if sexcol is not None else "",
                     sex_genes_in_uns_hvg_scaled_genes=",".join(in_list) if hvg_list is not None else "no such list"))
    print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(os.path.join(sys.argv[1], "hvg_sex_genes.tsv"), sep="\t", index=False)
