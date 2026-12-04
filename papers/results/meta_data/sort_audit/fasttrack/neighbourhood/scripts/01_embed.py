"""F8 step 1: select the analysis neurons and build the embeddings (RULES.md rules 1 to 14).

Inputs : --cells  harvest/cells.tsv.gz (F1): metadata, QC fields and the broad class only (no subclass is read)
         --units  positive/tables/cus/g300/paired/units_subclass_10x.tsv (F5's paired 10x units)
         --prep   custom team's GSE263468 prepared h5ad (raw counts in X, CSR)
         --final  custom team's annotated h5ad (obs index and obsm/X_pca_harmony only, via h5py)
Outputs: --out/cells.tsv.gz        one row per analysis neuron, in embedding order
         --out/embeddings.npz      E0 (PCA), E1 (Harmony on donor), E2 (custom X_pca_harmony), E3 (Harmony on unit)
         --out/genes_excluded.tsv  genes left out of the variable-gene selection, with the reason
         --out/hvg.tsv             the 3,000 variable genes
         --out/unit_check.tsv      neurons per unit and fraction, against F5's table
         --out/params.json         every parameter and package version
"""
import argparse
import json
import os
import re
import sys
import time
from importlib.metadata import version

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

SEED = 20261113
NEURON = ("excitatory_neuron", "inhibitory_neuron")
NONNEURONAL = ("astrocyte", "oligodendrocyte", "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
               "endothelial", "mural", "fibroblast", "ependymal")
Y_GENES = ["RPS4Y1", "DDX3Y", "UTY", "KDM5D", "USP9Y", "ZFY", "EIF1AY", "NLGN4Y", "TXLNGY", "PRKY", "TBL1Y",
           "PCDH11Y", "TMSB4Y"]


def log(msg):
    print(f"[{time.strftime('%H:%M:%S', time.gmtime())}] {msg}", flush=True)


def as_str(vals):
    s = pd.Series(np.asarray(vals, dtype=object))
    return s.where(s.notna(), "").map(lambda x: x.decode() if isinstance(x, bytes) else str(x)).values


def read_index(group):
    from anndata.io import read_elem
    return as_str(read_elem(group[group.attrs["_index"]]))


def read_column(group, name):
    from anndata.io import read_elem
    return as_str(read_elem(group[name]))


def read_rows_csr(path, rows):
    """Rows of X (CSR in the h5ad) as a CSR matrix, in the order given."""
    with h5py.File(path, "r") as f:
        g = f["X"]
        assert g.attrs["encoding-type"] == "csr_matrix", g.attrs["encoding-type"]
        shape = tuple(int(x) for x in g.attrs["shape"])
        log(f"reading X {shape}, nnz {g['data'].shape[0]:,}")
        indptr = g["indptr"][:].astype(np.int64)
        data = g["data"][:]
        indices = g["indices"][:]
    X = sp.csr_matrix((data, indices, indptr), shape=shape)
    del data, indices
    return X[rows]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--units", required=True)
    ap.add_argument("--prep", required=True)
    ap.add_argument("--final", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=int(os.environ.get("NT", "4")))
    ap.add_argument("--n-hvg", type=int, default=3000)
    ap.add_argument("--n-pcs", type=int, default=30)
    ap.add_argument("--hvg-flavor", default="seurat")
    ap.add_argument("--cap", type=int, default=0, help="addendum 3b: thin each analysis nucleus to at most this many counts")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    import scanpy as sc
    import anndata as ad
    import harmonypy

    params = dict(seed=SEED, n_hvg=a.n_hvg, n_pcs=a.n_pcs, hvg_flavor=a.hvg_flavor, hvg_batch_key="donor",
                  target_sum=1e4, scale_max_value=10, pca_solver="arpack", harmony_E1="donor", harmony_E3="unit",
                  harmony_args="defaults of harmonypy 2.1.0 run_harmony, random_state=20261113",
                  offtarget_rule="(max non-neuronal class mean CP10k + 0.01) >= 4 x (max neuronal class mean + 0.01); "
                                 "classes with >= 100 unsorted nuclei",
                  inputs=vars(a),
                  versions={p: version(p) for p in ["scanpy", "anndata", "harmonypy", "scikit-misc", "scikit-learn",
                                                    "numpy", "scipy", "pandas", "h5py"]})

    # ---- cells (rules 1 to 4) ----
    cols = ["cell_key", "study", "library", "donor", "region", "chemistry", "chemistry_family", "fraction",
            "n_genes", "pct_mito", "cus_in_final", "cus_mmc_broad"]
    df = pd.read_csv(a.cells, sep="\t", usecols=cols, dtype=str, keep_default_na=False)
    df = df[(df["study"] == "GSE263468") & (df["chemistry_family"] == "10x")].copy()
    log(f"GSE263468 10x cells in F1's table: {len(df):,}")
    units = pd.read_csv(a.units, sep="\t", dtype=str, keep_default_na=False)
    units = units[units["paired_and_kept"] == "True"].copy()
    units["unit"] = units["donor"] + "|" + units["region"] + "|" + units["chemistry"]
    log(f"paired units from F5: {len(units)} ({units['donor'].nunique()} donors)")
    df["unit"] = df["donor"] + "|" + df["region"] + "|" + df["chemistry"]
    df = df[df["unit"].isin(set(units["unit"]))].copy()
    ng = pd.to_numeric(df["n_genes"], errors="coerce")
    mito = pd.to_numeric(df["pct_mito"], errors="coerce")
    mito_cap = 0.05 if np.nanmax(mito.values) <= 1.0 else 5.0
    qc = (ng >= 300) & (mito.fillna(0) <= mito_cap) & (df["cus_in_final"] == "true")
    neuron = df["cus_mmc_broad"].isin(NEURON)
    params["mito_cap_applied"] = mito_cap
    ana = df[qc & neuron].copy()
    exc = df[qc & (df["fraction"] == "unsorted") & ~df["cus_mmc_broad"].isin(["", "outside_vocabulary"])].copy()
    log(f"analysis neurons: {len(ana):,}; unsorted nuclei for the off-target gene rule: {len(exc):,}")

    # check against F5's unit table
    chk = ana.groupby(["unit", "fraction"]).size().unstack(fill_value=0)
    units = units.set_index("unit")
    chk = chk.join(units[["neun_sorted", "unsorted"]].astype(float).rename(
        columns={"neun_sorted": "f5_sorted", "unsorted": "f5_unsorted"}))
    chk["match"] = (chk["neun_sorted"] == chk["f5_sorted"]) & (chk["unsorted"] == chk["f5_unsorted"])
    chk.to_csv(f"{a.out}/unit_check.tsv", sep="\t")
    if not chk["match"].all():
        print(chk[~chk["match"]])
        sys.exit("neuron counts per unit differ from F5's: stopping (rule 3)")
    log(f"neuron counts per unit and fraction equal F5's in all {len(chk)} units")

    # ---- prepared object: map cells to rows ----
    with h5py.File(a.prep, "r") as f:
        obs_names = read_index(f["obs"])
        var_ids = read_index(f["var"])
        symbols = read_column(f["var"], "symbol")
    pos = pd.Series(np.arange(len(obs_names)), index=obs_names)
    to_obs = lambda keys: keys.str.replace(":", "_", n=1, regex=False)
    ana_rows = pos.reindex(to_obs(ana["cell_key"])).values
    exc_rows = pos.reindex(to_obs(exc["cell_key"])).values
    if np.isnan(ana_rows.astype(float)).any() or np.isnan(exc_rows.astype(float)).any():
        sys.exit("some cells are not in the prepared object")
    ana_rows, exc_rows = ana_rows.astype(np.int64), exc_rows.astype(np.int64)
    # keep a stable order: by unit, fraction, cell_key
    ana = ana.assign(row=ana_rows).sort_values(["unit", "fraction", "cell_key"]).reset_index(drop=True)
    exc = exc.assign(row=exc_rows)
    allrows = np.unique(np.concatenate([ana["row"].values, exc["row"].values]))
    Xall = read_rows_csr(a.prep, allrows)
    rpos = pd.Series(np.arange(len(allrows)), index=allrows)
    Xa = Xall[rpos.loc[ana["row"].values].values]
    Xe = Xall[rpos.loc[exc["row"].values].values]
    del Xall
    log(f"counts read: analysis {Xa.shape}, off-target rule {Xe.shape}")
    sym = pd.Series(symbols, index=var_ids)

    # ---- genes left out (rule 7) ----
    reasons = {}
    def add(mask, why):
        for g in var_ids[mask]:
            reasons.setdefault(g, why)
    s = pd.Series(symbols)
    add(s.str.startswith("MT-").values, "mitochondrial")
    ribo = s.str.match(r"^RP[SL][0-9]+[A-Z]?[0-9]*$") | s.str.match(r"^RPLP[0-2]$") | (s == "RPSA") | \
        s.str.match(r"^MRP[SL][0-9]+")
    add(ribo.values, "ribosomal")
    add(s.str.match(r"^HB[ABDEGMQZ][0-9]?$").values, "haemoglobin")
    add((s.isin(["XIST", "TSIX"] + Y_GENES) | s.str.startswith("TTTY")).values, "sex-linked")
    add((s == "RBFOX3").values, "gate marker")
    lib = np.asarray(Xe.sum(1)).ravel()
    Xn = sp.diags(1e4 / np.maximum(lib, 1)) @ Xe
    cls = exc["cus_mmc_broad"].values
    means, ncls = {}, {}
    for c in np.unique(cls):
        m = cls == c
        ncls[c] = int(m.sum())
        if m.sum() >= 100:
            means[c] = np.asarray(Xn[m].mean(0)).ravel()
    neur = np.maximum(means.get(NEURON[0], 0), means.get(NEURON[1], 0))
    nonn = np.max(np.vstack([means[c] for c in NONNEURONAL if c in means]), axis=0)
    off = (nonn + 0.01) >= 4 * (neur + 0.01)
    add(off, "off-target class marker")
    params["offtarget_classes"] = {c: ncls[c] for c in ncls}
    ex = pd.DataFrame({"gene_id": list(reasons.keys()), "reason": list(reasons.values())})
    ex["symbol"] = sym.reindex(ex["gene_id"]).values
    i_of = pd.Series(np.arange(len(var_ids)), index=var_ids)
    ex["nonneuronal_max_cp10k"] = nonn[i_of.loc[ex["gene_id"]].values]
    ex["neuronal_max_cp10k"] = neur[i_of.loc[ex["gene_id"]].values]
    ex.to_csv(f"{a.out}/genes_excluded.tsv", sep="\t", index=False)
    log("genes left out: " + ", ".join(f"{k} {v}" for k, v in ex["reason"].value_counts().items()))
    del Xe, Xn

    if a.cap > 0:  # addendum 3b: counts thinned without replacement to at most a.cap per nucleus
        rng = np.random.default_rng(SEED)
        Xa = Xa.tocsr().astype(np.int64)
        Xa.sort_indices()
        tot = np.asarray(Xa.sum(1)).ravel()
        for i in np.where(tot > a.cap)[0]:
            s, e = Xa.indptr[i], Xa.indptr[i + 1]
            Xa.data[s:e] = rng.multivariate_hypergeometric(Xa.data[s:e], a.cap)
        Xa.eliminate_zeros()
        params["cap"] = a.cap
        params["cap_share_thinned"] = float((tot > a.cap).mean())
        log(f"capped at {a.cap} counts: {(tot > a.cap).mean():.3f} of nuclei thinned")

    # ---- E1 (rules 8 to 10) ----
    obs = ana[["cell_key", "unit", "donor", "region", "chemistry", "library", "fraction"]].copy()
    obs.index = obs["cell_key"].values
    A = ad.AnnData(X=Xa.astype(np.float32), obs=obs, var=pd.DataFrame({"symbol": symbols}, index=var_ids))
    keep_genes = ~A.var_names.isin(list(reasons.keys()))
    sc.pp.normalize_total(A, target_sum=1e4)
    sc.pp.log1p(A)
    # Amendment 1 (RULES.md): flavour "seurat" on log-normalised values; seurat_v3's loess failed (job 63973406)
    H = A[:, keep_genes].copy()
    sc.pp.highly_variable_genes(H, flavor=a.hvg_flavor, n_top_genes=a.n_hvg, batch_key="donor")
    hvg = H.var_names[H.var["highly_variable"]]
    cols = [c for c in ["symbol", "highly_variable_nbatches", "dispersions_norm", "means"] if c in H.var.columns]
    H.var.loc[hvg, cols].to_csv(f"{a.out}/hvg.tsv", sep="\t")
    del H
    log(f"variable genes: {len(hvg)} (flavour {a.hvg_flavor})")
    A = A[:, hvg].copy()
    sc.pp.scale(A, max_value=10)
    sc.tl.pca(A, n_comps=a.n_pcs, svd_solver="arpack", random_state=SEED)
    E0 = A.obsm["X_pca"].astype(np.float32)
    params["pca_variance_ratio"] = [float(x) for x in A.uns["pca"]["variance_ratio"]]
    log("PCA done")
    meta = obs[["donor", "unit"]].reset_index(drop=True)
    ho = harmonypy.run_harmony(E0.astype(np.float64), meta, ["donor"], random_state=SEED, ncores=a.threads)
    E1 = np.asarray(ho.Z_corr)
    E1 = (E1.T if E1.shape[0] != E0.shape[0] else E1).astype(np.float32)
    log("Harmony on donor done")
    ho3 = harmonypy.run_harmony(E0.astype(np.float64), meta, ["unit"], random_state=SEED, ncores=a.threads)
    E3 = np.asarray(ho3.Z_corr)
    E3 = (E3.T if E3.shape[0] != E0.shape[0] else E3).astype(np.float32)
    log("Harmony on unit done")

    # ---- E2 (rule 11) ----
    with h5py.File(a.final, "r") as f:
        fin_names = read_index(f["obs"])
        Z = f["obsm/X_pca_harmony"][:]
    fpos = pd.Series(np.arange(len(fin_names)), index=fin_names)
    frows = fpos.reindex(to_obs(obs["cell_key"])).values
    if np.isnan(frows.astype(float)).any():
        sys.exit("some analysis cells are not in the custom team's final object")
    E2 = Z[frows.astype(np.int64)].astype(np.float32)
    log(f"E2 read: {E2.shape}")

    np.savez(f"{a.out}/embeddings.npz", E0=E0, E1=E1, E2=E2, E3=E3)
    obs.to_csv(f"{a.out}/cells.tsv.gz", sep="\t", index=False)
    params["n_cells"] = int(len(obs))
    params["n_by_fraction"] = obs["fraction"].value_counts().to_dict()
    params["n_units"] = int(obs["unit"].nunique())
    params["n_donors"] = int(obs["donor"].nunique())
    params["n_genes_excluded"] = int(len(ex))
    with open(f"{a.out}/params.json", "w") as fh:
        json.dump(params, fh, indent=1, default=str)
    log("done")


if __name__ == "__main__":
    main()
