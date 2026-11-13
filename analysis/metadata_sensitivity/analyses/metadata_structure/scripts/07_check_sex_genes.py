"""Step 07: are XIST and chrY genes measured in each study's deposit, and what do they say per donor?

The custom team inferred sex for GSE243292 and GSE287652 (not recorded) from expression; it called all 15 GSE243292
donors male, with marker scores unlike any recorded donor. This reads the per-study prepared raw-count objects
(results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad) and reports, per library, the fraction of
nuclei with any XIST count and with any count in five chrY genes, beside recorded sex where it exists.
Writes tables/sex_gene_detection_by_library.tsv. Usage: python 07_check_sex_genes.py <tables_dir>
"""
import os
import sys

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5obs  # noqa: E402

PREP = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1n2/data_prep"
Y = ["RPS4Y1", "DDX3Y", "UTY", "KDM5D", "EIF1AY"]
rows = []
for gse in ["GSE243292", "GSE287652", "GSE284141", "GSE303823", "GSE138852"]:
    p = os.path.join(PREP, gse, f"{gse}_prepared.h5ad")
    with h5py.File(p, "r") as f:
        var = f["var"]
        cols = h5obs.column_names(var)
        sym = h5obs.read_column(var, "symbol") if "symbol" in cols else h5obs.read_index(var)
        sym = np.asarray(sym, dtype=object)
        want = {g: np.flatnonzero(sym == g) for g in ["XIST"] + Y}
        cols_idx = {g: (int(v[0]) if len(v) else -1) for g, v in want.items()}
        obs = f["obs"]
        samp = np.asarray(h5obs.read_column(obs, "sample_id"), dtype=object)
        sex = np.asarray(h5obs.read_column(obs, "sex"), dtype=object) if "sex" in h5obs.column_names(obs) else np.array([""] * len(samp))
        X = f["X"]
        indptr = X["indptr"][...]
        indices = X["indices"][...]
        data = X["data"][...]
    n = len(indptr) - 1
    rowid = np.repeat(np.arange(n), np.diff(indptr))
    det = {}
    for g, j in cols_idx.items():
        hit = np.zeros(n, bool)
        if j >= 0:
            m = (indices == j) & (data > 0)
            hit[rowid[m]] = True
        det[g] = hit
    anyY = np.zeros(n, bool)
    for g in Y:
        anyY |= det[g]
    df = pd.DataFrame({"sample_id": samp, "sex": sex, "xist": det["XIST"], "anyY": anyY})
    g_ = df.groupby("sample_id").agg(n_nuclei=("xist", "size"), sex_recorded=("sex", "first"), frac_XIST=("xist", "mean"),
                                     frac_any_chrY=("anyY", "mean")).reset_index()
    g_["study"] = gse
    g_["XIST_measured"] = cols_idx["XIST"] >= 0
    g_["chrY_genes_measured"] = ",".join(g for g in Y if cols_idx[g] >= 0)
    rows.append(g_)
    print(gse, "XIST col", cols_idx["XIST"], {g: cols_idx[g] for g in Y}, flush=True)
    print(g_.round(3).to_string(), flush=True)
pd.concat(rows).to_csv(os.path.join(sys.argv[1], "sex_gene_detection_by_library.tsv"), sep="\t", index=False)
