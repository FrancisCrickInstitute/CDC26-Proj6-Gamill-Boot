"""B4 shared library: the fixed embedding/clustering protocols, the comparison measures, and data access.

The protocols were fixed from the teams' own logs, configs and scripts before any subset was run
(see methods.md, "Protocol"). Nothing here is tuned per subset. The only adaptation is a fixed rule for
tiny HVG batches (pooled; a no-op on the full data), recorded per run.
"""
from __future__ import annotations

import json
import os
import re
import time
import warnings

import numpy as np
import pandas as pd
import scipy.sparse as sp

# scanpy 1.11.5 calls getnnz() on sparse *arrays*, which recent scipy no longer provides. Restore it with its original
# meaning (stored entries, overall or per axis), as the custom team's compat_run.py did.
for _cls in (sp.csr_array, sp.csc_array, sp.coo_array):
    if not hasattr(_cls, "getnnz"):
        _cls.getnnz = lambda self, axis=None: self._getnnz(axis=axis)

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
RES = f"{PROJ}/results"
OUT = f"{RES}/sort_audit/analyses/metadata_sensitivity_clustering"

OBJECTS = {
    # tag: (pool, team, path, study col, donor col, library col, protocol)
    "EXC_custom": ("excGSE263468", "custom",
                   f"{RES}/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad",
                   "study", "donor_id", "sample_id", "custom"),
    "ALL_custom": ("ALL", "custom", f"{RES}/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad",
                   "study", "donor_id", "sample_id", "custom"),
    "EXC_fable": ("excGSE263468", "fable5.1",
                  f"{RES}/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad",
                  "study", "donor_id", "sample", "fable"),
}

# ----------------------------------------------------------------------------- fixed protocols
PROTOCOLS = {
    # custom team (skills_custom), config.yaml + scripts/skill/scripts/03-06 + actions_reasons_log.txt (EXC and ALL runs)
    "custom": dict(target_sum=1e4, hvg_flavor="seurat_v3_paper", n_top_genes=3000, hvg_batch="batch", span=0.3,
                   exclude_cols=("mt", "ribo", "hb", "sex"), regress=("pct_counts_mt", "cc_diff"), scale_max=10,
                   n_pcs=50, harmony_key="batch", harmony_dims=50, harmony_max_iter=20, k=20, resolution=1.0,
                   leiden_iter=2),
    # fable5.1 team, TIER1_TIER2_nobig scripts 03_04, 05, 05b + actions_reasons_log.txt
    "fable": dict(target_sum=None, hvg_flavor="seurat_v3", n_top_genes=3000, hvg_batch="sample", span=0.3,
                  exclude_regex=r"^(MT-|RP[SL][0-9]|HB[AB]|MALAT1$|NEAT1$|XIST$|TSIX$|UTY$|RPS4Y1$|DDX3Y$|KDM5D$|EIF1AY$|USP9Y$|ZFY$)",
                  regress=(), scale_max=10, n_pcs=50, use_pcs=30, harmony_key="sample", harmony_dims=30,
                  harmony_max_iter=None, k=15, resolution=1.0, leiden_iter=2),
}
MIN_HVG_BATCH = 300      # fixed rule: HVG batch levels with fewer cells in a subset are pooled (per study) for HVG only
K_MEASURE = None         # neighbourhood size for the preservation measure = the protocol's k


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ----------------------------------------------------------------------------- data access
def work_dir(tag):
    return f"{OUT}/work/{tag}"


def load_store(d, mmap=True):
    mode = "r" if mmap else None
    data = np.load(f"{d}/counts_data.npy", mmap_mode=mode)
    indices = np.load(f"{d}/counts_indices.npy", mmap_mode=mode)
    indptr = np.load(f"{d}/counts_indptr.npy")
    shape = tuple(json.load(open(f"{d}/counts_shape.json")))
    return data, indices, indptr, shape


def take_rows(store, rows):
    """CSR float32 counts for the given (sorted) row indices, read from the (memory-mapped) store."""
    data, indices, indptr, shape = store
    rows = np.asarray(rows, dtype=np.int64)
    starts = indptr[rows].astype(np.int64)
    lens = (indptr[rows + 1] - indptr[rows]).astype(np.int64)
    new_indptr = np.zeros(len(rows) + 1, dtype=np.int64)
    np.cumsum(lens, out=new_indptr[1:])
    nnz = int(new_indptr[-1])
    pos = np.repeat(starts - new_indptr[:-1], lens) + np.arange(nnz, dtype=np.int64)
    d = np.asarray(data[pos], dtype=np.float32)
    ix = np.asarray(indices[pos], dtype=np.int32)
    return sp.csr_matrix((d, ix, new_indptr), shape=(len(rows), shape[1]))


def all_rows(store):
    data, indices, indptr, shape = store
    return sp.csr_matrix((np.asarray(data, dtype=np.float32), np.asarray(indices, dtype=np.int32),
                          np.asarray(indptr, dtype=np.int64)), shape=shape)


# ----------------------------------------------------------------------------- protocol
def candidate_genes(genes: pd.DataFrame, P: dict, studies_present) -> np.ndarray:
    """HVG universe: genes measured in every study present in the subset, minus the protocol's excluded families."""
    pres = genes[[f"present_{s}" for s in studies_present]].to_numpy(bool).all(1)
    excl = np.zeros(len(genes), bool)
    for c in P.get("exclude_cols", ()):
        excl |= genes[c].to_numpy(bool)
    if P.get("exclude_regex"):
        excl |= genes["symbol"].astype(str).str.match(P["exclude_regex"]).to_numpy(bool)
    return pres & ~excl


def hvg_batches(obs: pd.DataFrame, P: dict) -> np.ndarray:
    b = obs[P["hvg_batch"]].astype(str).to_numpy()
    vc = pd.Series(b).value_counts()
    small = pd.Series(b).map(vc).to_numpy() < MIN_HVG_BATCH
    out = b.copy().astype(object)
    out[small] = obs["study"].astype(str).to_numpy()[small] + "_small"
    return out


def run_protocol(counts: sp.csr_matrix, obs: pd.DataFrame, genes: pd.DataFrame, P: dict, seed: int,
                 arms=("H", "U"), umap_arms=(), threads=4):
    """Run the fixed protocol on one set of cells. Returns dict with per-arm embedding, clusters, umap, and info."""
    import anndata as ad
    import scanpy as sc
    import harmonypy as hm

    sc.settings.n_jobs = threads
    t0 = time.time()
    info = {"n_cells": int(counts.shape[0])}
    total = np.asarray(counts.sum(1)).ravel().astype(np.float64)
    studies = sorted(obs["study"].astype(str).unique())
    cand = candidate_genes(genes, P, studies)
    info["n_candidate_genes"] = int(cand.sum())
    hb = hvg_batches(obs, P)
    info["n_hvg_batches"] = int(len(set(hb)))
    info["hvg_small_pooled"] = int(len(set(hb)) != obs[P["hvg_batch"]].astype(str).nunique())
    sub = counts[:, np.flatnonzero(cand)]
    tmp = ad.AnnData(X=sub, obs=pd.DataFrame({"b": pd.Categorical(hb)}, index=np.arange(sub.shape[0]).astype(str)),
                     var=pd.DataFrame(index=genes.index[cand].astype(str)))
    info["hvg_fallback"] = ""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            sc.pp.highly_variable_genes(tmp, flavor=P["hvg_flavor"], n_top_genes=P["n_top_genes"], batch_key="b",
                                        span=P["span"])
        except Exception as exc:  # noqa: BLE001  loess singularity in a small batch
            info["hvg_fallback"] = f"batch_key=study ({type(exc).__name__})"
            tmp.obs["b"] = pd.Categorical(obs["study"].astype(str).to_numpy())
            try:
                sc.pp.highly_variable_genes(tmp, flavor=P["hvg_flavor"], n_top_genes=P["n_top_genes"], batch_key="b",
                                            span=P["span"])
            except Exception as exc2:  # noqa: BLE001
                info["hvg_fallback"] = f"no batch ({type(exc2).__name__})"
                sc.pp.highly_variable_genes(tmp, flavor=P["hvg_flavor"], n_top_genes=P["n_top_genes"], span=P["span"])
    hv_mask = tmp.var["highly_variable"].to_numpy(bool)
    hv_idx = np.flatnonzero(cand)[hv_mask]
    info["hvg_genes"] = list(genes.index[hv_idx].astype(str))
    del tmp, sub
    target = P["target_sum"] if P["target_sum"] else float(np.median(total[total > 0]))
    Xh = counts[:, hv_idx].toarray().astype(np.float32)
    Xh *= (target / np.maximum(total, 1.0)).astype(np.float32)[:, None]
    np.log1p(Xh, out=Xh)
    if P["regress"]:
        # ordinary least squares with an intercept, gene by gene (as scanpy regress_out), via the normal equations.
        # pinv: a regressor can be constant in a subset (pct_counts_mt is 0 for every GSE327289 nucleus), and then the
        # least-squares fit with that column dropped is the right one.
        R = np.column_stack([np.ones(len(obs))] + [obs[c].astype(float).to_numpy() for c in P["regress"]])
        RtX = np.zeros((R.shape[1], Xh.shape[1]))
        for s in range(0, Xh.shape[0], 100000):
            RtX += R[s:s + 100000].T @ Xh[s:s + 100000].astype(np.float64)
        beta = np.linalg.pinv(R.T @ R) @ RtX
        for s in range(0, Xh.shape[0], 100000):
            Xh[s:s + 100000] -= (R[s:s + 100000] @ beta).astype(np.float32)
    hvad = ad.AnnData(X=Xh)
    del Xh
    sc.pp.scale(hvad, max_value=P["scale_max"])
    sc.pp.pca(hvad, n_comps=P["n_pcs"], svd_solver="arpack", random_state=seed)
    pcs = np.asarray(hvad.obsm["X_pca"], dtype=np.float32)
    del hvad
    info["t_pca"] = round(time.time() - t0, 1)
    use = P.get("use_pcs", P["n_pcs"])
    out = {"info": info}
    for arm in arms:
        if arm == "U":
            emb = pcs[:, :use]
        else:
            meta = pd.DataFrame({"k": obs[P["harmony_key"]].astype(str).to_numpy()})
            kw = dict(random_state=seed, ncores=threads, verbose=False)
            if P["harmony_max_iter"]:
                kw["max_iter_harmony"] = P["harmony_max_iter"]
            ho = hm.run_harmony(pcs[:, :P["harmony_dims"]], meta, "k", **kw)
            Z = np.asarray(ho.Z_corr)
            emb = (Z.T if Z.shape[0] != len(obs) else Z).astype(np.float32)
        g = ad.AnnData(obs=pd.DataFrame(index=np.arange(len(obs)).astype(str)), obsm={"X_emb": emb})
        sc.pp.neighbors(g, n_neighbors=P["k"], use_rep="X_emb", metric="euclidean", random_state=seed)
        _trim_obsp(g)
        sc.tl.leiden(g, resolution=P["resolution"], flavor="igraph", n_iterations=P["leiden_iter"], directed=False,
                     random_state=seed, key_added="cl")
        cl = g.obs["cl"].astype(int).to_numpy()
        um = None
        if arm in umap_arms:
            sc.tl.umap(g, random_state=seed)
            um = np.asarray(g.obsm["X_umap"], dtype=np.float32)
        out[arm] = {"emb": emb, "clusters": cl, "umap": um}
        info[f"t_{arm}"] = round(time.time() - t0, 1)
        info[f"n_clusters_{arm}"] = int(len(np.unique(cl)))
    return out


def _trim_obsp(g):
    for k in list(g.obsp.keys()):
        m = g.obsp[k]
        if sp.issparse(m) and m.format == "csr":
            n = int(m.indptr[-1])
            if len(m.data) != n:
                g.obsp[k] = sp.csr_matrix((m.data[:n], m.indices[:n], m.indptr), shape=m.shape)


# ----------------------------------------------------------------------------- measures
def exact_knn(X: np.ndarray, k: int, threads=4) -> np.ndarray:
    """Exact Euclidean k nearest neighbours within X (self excluded)."""
    X = np.ascontiguousarray(X, dtype=np.float32)
    try:
        import faiss
        faiss.omp_set_num_threads(threads)
        index = faiss.IndexFlatL2(X.shape[1])
        index.add(X)
        _, I = index.search(X, k + 1)
    except ImportError:
        n = X.shape[0]
        sq = (X.astype(np.float64) ** 2).sum(1)
        I = np.empty((n, k + 1), dtype=np.int64)
        for s in range(0, n, 2048):
            e = min(n, s + 2048)
            D = sq[s:e, None] + sq[None, :] - 2.0 * (X[s:e].astype(np.float64) @ X.T.astype(np.float64))
            part = np.argpartition(D, k + 1, axis=1)[:, :k + 1]
            order = np.take_along_axis(D, part, 1).argsort(1)
            I[s:e] = np.take_along_axis(part, order, 1)
    # drop self (normally column 0; handle exact duplicates)
    n = X.shape[0]
    res = np.empty((n, k), dtype=np.int64)
    for i0 in range(0, n, 100000):
        blk = I[i0:i0 + 100000]
        selfmask = blk == np.arange(i0, i0 + len(blk))[:, None]
        noself = ~selfmask
        # if self not found among k+1, drop the last column
        miss = ~selfmask.any(1)
        noself[miss, -1] = False
        res[i0:i0 + len(blk)] = blk[noself].reshape(len(blk), k)
    return res


def knn_overlap(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Per-row share of neighbours in a that are also in b (both n x k, rows of distinct indices)."""
    c = np.sort(np.hstack([a, b]), axis=1)
    return (c[:, 1:] == c[:, :-1]).sum(1) / a.shape[1]


def compare(ref_cl: np.ndarray, sub_cl: np.ndarray, ref_emb: np.ndarray | None, sub_emb: np.ndarray | None,
            k: int, threads=4, min_cells=30):
    """Measures of one subset run against the full-data reference restricted to the subset's cells."""
    from sklearn.metrics import adjusted_mutual_info_score, adjusted_rand_score

    summ = {"ami": float(adjusted_mutual_info_score(ref_cl, sub_cl)),
            "ari": float(adjusted_rand_score(ref_cl, sub_cl))}
    rc, ri = np.unique(ref_cl, return_inverse=True)
    sc_, si = np.unique(sub_cl, return_inverse=True)
    ct = sp.coo_matrix((np.ones(len(ri)), (ri, si)), shape=(len(rc), len(sc_))).toarray()
    rs, ss = ct.sum(1), ct.sum(0)
    union = rs[:, None] + ss[None, :] - ct
    J = np.where(union > 0, ct / np.maximum(union, 1), 0.0)
    best = J.argmax(1)
    bestJ = J[np.arange(len(rc)), best]
    best_ref_of_sub = J.argmax(0)
    recip = best_ref_of_sub[best] == np.arange(len(rc))
    contain = ct[np.arange(len(rc)), best] / np.maximum(rs, 1)
    prec = ct[np.arange(len(rc)), best] / np.maximum(ss[best], 1)
    rows = pd.DataFrame({"ref_cluster": rc, "n_in_subset": rs.astype(int), "best_jaccard": bestJ,
                         "best_sub_cluster": sc_[best], "reciprocal": recip, "containment": contain,
                         "precision": prec})
    if ref_emb is not None:
        nr = exact_knn(ref_emb, k, threads)
        ns = exact_knn(sub_emb, k, threads)
        ov = knn_overlap(nr, ns)
        summ["knn_pres"] = float(ov.mean())
        rows["knn_pres"] = pd.Series(ov).groupby(ri).mean().reindex(np.arange(len(rc))).to_numpy()
    ass = rows["n_in_subset"] >= min_cells
    rows["assessable"] = ass.to_numpy()
    summ["n_ref_assessable"] = int(ass.sum())
    summ["mean_best_jaccard"] = float(rows.loc[ass, "best_jaccard"].mean()) if ass.any() else np.nan
    summ["n_dissolved"] = int((rows.loc[ass, "best_jaccard"] <= 0.5).sum())
    summ["n_sub_clusters"] = int(len(sc_))
    return summ, rows


def compare_within(ref_cl, sub_cl, ref_emb, sub_emb, mask, M, k, seed, threads=4):
    """The measures of compare() restricted to the run's cells in `mask` (e.g. neurons), on a random sample of exactly
    M of them (all if fewer), so that halves and draws are evaluated on the same number of cells (methods 1.8)."""
    idx = np.flatnonzero(mask)
    n_av = int(len(idx))
    if n_av > M:
        idx = np.sort(np.random.default_rng([int(seed), 11]).choice(idx, M, replace=False))
    out = {"n_neu_available": n_av, "n_neu_used": int(len(idx))}
    if len(idx) < max(k + 1, 50):
        return out
    s, _ = compare(ref_cl[idx], sub_cl[idx], ref_emb[idx], sub_emb[idx], k, threads)
    for key in ("ami", "ari", "knn_pres", "mean_best_jaccard", "n_dissolved", "n_ref_assessable"):
        out[key] = s.get(key)
    return out


def recovery_class(bestJ, contain, prec):
    """Descriptive class of a reference cluster's fate in a subset run (Hennig 2007 cut-offs on the Jaccard)."""
    if bestJ > 0.75:
        return "recovered"
    if bestJ > 0.5:
        return "partly recovered"
    if contain >= 0.75 and prec < 0.5:
        return "merged"
    if contain < 0.5:
        return "split/scattered"
    return "dissolved"
