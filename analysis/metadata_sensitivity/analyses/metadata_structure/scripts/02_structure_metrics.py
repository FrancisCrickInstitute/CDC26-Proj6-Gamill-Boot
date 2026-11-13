"""Step 02: how strongly each metadata covariate structures one team's embedding and clustering.

For one pooled object (tag), using the embedding the team built its neighbour graph on, the team's own kNN graph
and the team's resolution-1 Leiden clustering:

  A. Variance explained (principal component regression, scIB definition). With every PC of an embedding kept,
     scIB's PCR  sum_i w_i R^2(PC_i ~ V)  equals the share of the embedding's total variance (trace) explained by V,
     so it is computed exactly from per-library x cell-class sums (checked against an explicit PCR on a subsample).
       r2_global       V alone, all cells (the scIB number)
       r2_within_class V fitted inside each broad cell class, pooled: removes "V changes composition"
       r2_beyond_study V fitted inside each class x study stratum: what V explains that study cannot
     Categorical V: one mean per level; numeric V (age, PMI): a linear slope.
  B. Neighbourhood mixing on the team's kNN graph, within-class edges only (cell-type-adjusted, as CiLISI):
       mixing = observed fraction of neighbours with a different value / fraction expected if values were spread at
       random within the cell class (1 = mixed as chance, 0 = never a neighbour with another value);
       mixing_within_study = the same on edges that stay inside one study.
  C. Clustering: NMI and ARI (cluster x V); cNMI_class = I(cluster; V | class) / H(V | class);
     cNMI_beyond_study = I(cluster; V | class, study) / H(V | class, study).
  D. Null: restricted permutation (Winkler et al. 2015). Donor-level V: values shuffled across donors within study.
     Library-level V (chemistry, region, sort, which vary inside GSE263468 donors): shuffled across libraries within
     donor. Study-level V: no permutation exists; reported as not separable from study. 999 permutations.
     Statistics tested: r2_beyond_study (A), mixing_within_study (B, one-sided: more segregated than null),
     cNMI_beyond_study (C).
  E. Per cluster: share and normalised entropy of every covariate, the share expected from the cluster's cell-class
     make-up, donors and studies contributing, QC medians.
  F. Per cluster, donor-level test of AD vs Control and female vs male: per-donor proportion of the donor's
     class-matched nuclei that fall in the cluster, difference stratified by study, within-study permutation.
  G. Cross-check with ClawBio PR #542's scIB re-implementation (CiLISI, BRAS) on a stratified subsample.
  H. A stratified subsample of 2-D layout coordinates and covariates for figures.

Usage: python 02_structure_metrics.py <tag> [--perm 999] [--workdir work] [--tables tables] [--out results/<tag>]
"""
import argparse
import importlib.util
import json
import os
import sys
import time

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.metrics import adjusted_rand_score  # noqa: F401  (ARI computed from contingency below)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import OBJECTS, harmonised_sample_id  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("tag")
ap.add_argument("--perm", type=int, default=999)
ap.add_argument("--workdir", default="work")
ap.add_argument("--tables", default="tables")
ap.add_argument("--out", default=None)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--lisi-cells", type=int, default=30000)
args = ap.parse_args()
TAG = args.tag
POOL, TEAM, PATH, SC, DC, LC = OBJECTS[TAG]
WD = os.path.join(args.workdir, TAG)
OUT = args.out or os.path.join("results", TAG)
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(args.seed)
T0 = time.time()


def log(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


# ------------------------------------------------------------------ per-object choices (from object_keys.tsv / uns)
CHOICE = {
    "EXC_custom": dict(primary="X_pca_harmony", others=["X_pca_unintegrated", "X_scVI"], cluster="leiden_r1", label="cell_type",
                       layout="X_umap", qc=dict(n_genes="n_genes_by_counts", total_counts="total_counts", pct_mt="pct_counts_mt",
                                                doublet="doublet_score", s_score="S_score", g2m_score="G2M_score")),
    "EXC_fable": dict(primary="X_pca_harmony", others=["X_pca", "X_scVI"], cluster="leiden_int_r1.0", label="cell_type_coarse",
                      layout="X_umap", qc=dict(n_genes="n_genes_by_counts", total_counts="total_counts", pct_mt="pct_counts_mt",
                                               doublet="scDblFinder_score", s_score="S_score", g2m_score="G2M_score")),
    "EXC_clawbio": dict(primary="X_scvi", others=["X_pca_unintegrated"], cluster="atlas_leiden", label="cell_type",
                        layout="X_umap", qc=dict(n_genes="n_genes_by_counts", total_counts="total_counts", pct_mt="pct_counts_mt",
                                                 doublet="doublet_score")),
    "ALL_custom": dict(primary="X_pca_harmony", others=["X_pca_unintegrated"], cluster="leiden_r1", label="cell_type",
                       layout="X_phate", qc=dict(n_genes="n_genes_by_counts", total_counts="total_counts", pct_mt="pct_counts_mt",
                                                 doublet="doublet_score", s_score="S_score", g2m_score="G2M_score")),
    "ALL_fable": dict(primary="X_pca_harmony", others=["X_pca", "X_scVI"], cluster="leiden_r1.0", label="cell_type_coarse",
                      layout="X_umap", qc=dict(n_genes="n_genes_by_counts", total_counts="total_counts", pct_mt="pct_counts_mt",
                                               doublet="doublet_score", s_score="S_score", g2m_score="G2M_score")),
}[TAG]

# team label -> broad class used for cell-type adjustment (13 groups; spellings from technical_evals/cell_type_names.json
# where they exist, the rest by hand)
BROAD = {
    "Excitatory neuron": "Exc", "Exc": "Exc", "L2/3 IT": "Exc", "L4 IT": "Exc", "L5 IT": "Exc", "L6 IT": "Exc", "L6 CT": "Exc",
    "L6b": "Exc", "L5/6 NP": "Exc", "L6 IT Car3": "Exc",
    "Inhibitory neuron": "Inh", "Inh": "Inh", "Vip": "Inh", "Pvalb": "Inh", "Sst": "Inh", "Lamp5": "Inh", "Chandelier": "Inh",
    "Neuron (unresolved)": "Neuron_unresolved", "Neuron, unresolved (study-specific)": "Neuron_unresolved",
    "Astrocyte": "Astro", "Astro": "Astro", "Oligodendrocyte": "Oligo", "Oligo": "Oligo", "OPC": "OPC",
    "Microglia/PVM": "Micro_PVM", "Microglia-PVM": "Micro_PVM", "Microglia": "Micro_PVM", "Micro": "Micro_PVM",
    "Perivascular macrophage": "Micro_PVM", "PVM": "Micro_PVM",
    "Endothelial": "Endo", "Endothelial cell": "Endo", "Endo": "Endo",
    "Pericyte/SMC": "Mural", "Pericyte": "Mural", "SMC": "Mural", "Mural cell": "Mural", "Smooth muscle cell": "Mural",
    "VLMC/Fibroblast": "Fibro_VLMC", "VLMC": "Fibro_VLMC", "Fibroblast": "Fibro_VLMC", "Fibroblast/VLMC": "Fibro_VLMC", "Fibro": "Fibro_VLMC",
    "T/NK lymphocyte": "T_NK", "Lymphocyte (T/NK)": "T_NK", "T/NK cell": "T_NK", "T cell": "T_NK", "T_NK": "T_NK",
    "Ependymal": "Ependymal", "Ependymal-like": "Ependymal", "Ependymal cell": "Ependymal",
    "Doublet/ambient": "QC_unresolved", "Low quality/stress": "QC_unresolved", "Low-quality / mixed": "QC_unresolved",
    "Doublet (neuron-glia)": "QC_unresolved", "Doublet (astro-oligo)": "QC_unresolved", "Low quality": "QC_unresolved",
    "Unresolved": "QC_unresolved",
}

# ------------------------------------------------------------------ load obs, keys, covariates
obs = pd.read_parquet(os.path.join(WD, "obs.parquet"))
n = obs.shape[0]
study_cell = obs[SC].astype(str).to_numpy()
lib_cell = np.array([harmonised_sample_id(TAG, a, b) for a, b in zip(study_cell, obs[LC].astype(str))], dtype=object)
libf = pd.read_csv(os.path.join(args.tables, "library_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
donf = pd.read_csv(os.path.join(args.tables, "donor_flags.tsv"), sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
libs = np.array(sorted(set(lib_cell)), dtype=object)
L = len(libs)
lib_idx = pd.Index(libs).get_indexer(lib_cell)
assert (lib_idx >= 0).all()
lib_donor = libf.loc[libs, "donor_id"].to_numpy()
lib_study = libf.loc[libs, "study"].to_numpy()
donors = np.array(sorted(set(lib_donor)), dtype=object)
lib_donor_idx = pd.Index(donors).get_indexer(lib_donor)
donor_study = pd.Series(lib_study, index=lib_donor).groupby(level=0).first().loc[donors].to_numpy()

label = obs[CHOICE["label"]].astype(str).to_numpy()
unknown = sorted(set(label) - set(BROAD))
if unknown:
    raise SystemExit(f"labels without a broad class: {unknown}")
cls_cell = np.array([BROAD[x] for x in label], dtype=object)
classes = np.array(sorted(set(cls_cell)), dtype=object)
C = len(classes)
cls_idx = pd.Index(classes).get_indexer(cls_cell)
clus_cell = obs[CHOICE["cluster"]].astype(str).to_numpy()
clusters = np.array(sorted(set(clus_cell), key=lambda x: (len(x), x)), dtype=object)
K = len(clusters)
clus_idx = pd.Index(clusters).get_indexer(clus_cell)
log(TAG, "cells", n, "libraries", L, "donors", len(donors), "classes", C, "clusters", K)


def chem3(row):
    c = row["chemistry_from_barcodes"] if row["chemistry_from_barcodes"].startswith("10x") else row["chemistry"]
    if row["chemistry"] == "dropseq":
        return "dropseq"
    return {"10x_3p_v3": "10x_v3", "10x_3p_v2": "10x_v2"}.get(c, "")


lf = libf.loc[libs]
dfl = donf.loc[lib_donor]
COV = {}  # name -> (values per library as object array, level, kind)
COV["study"] = (lib_study.astype(object), "study", "cat")
COV["donor"] = (lib_donor.astype(object), "donor", "cat")
COV["library"] = (libs.copy(), "library", "cat")
COV["chemistry"] = (np.array([chem3(r) for _, r in lf.iterrows()], dtype=object), "library", "cat")
COV["region"] = (lf["region_flag"].to_numpy(dtype=object), "library", "cat")
COV["region_detail"] = (lf["region"].to_numpy(dtype=object), "library", "cat")
COV["sort"] = (lf["sort_flag"].to_numpy(dtype=object), "library", "cat")
COV["batch_within_study"] = (lf["batch"].to_numpy(dtype=object), "library", "cat")
COV["condition"] = (dfl["condition"].to_numpy(dtype=object), "donor", "cat")
COV["AD_vs_Control"] = (np.where(np.isin(dfl["condition"], ["AD", "Control"]), dfl["condition"], "").astype(object), "donor", "cat")
COV["sex"] = (dfl["sex_flag"].to_numpy(dtype=object), "donor", "cat")
COV["apoe4"] = (dfl["apoe4_flag"].to_numpy(dtype=object), "donor", "cat")
pool_sfx = "ALL" if POOL == "ALL" else "excGSE263468"
COV["age_flag"] = (dfl[f"age_flag_{pool_sfx}"].to_numpy(dtype=object), "donor", "cat")
COV["pmi_flag"] = (dfl[f"pmi_flag_{pool_sfx}"].to_numpy(dtype=object), "donor", "cat")
COV["age"] = (pd.to_numeric(dfl["age"], errors="coerce").to_numpy(), "donor", "num")
COV["pmi"] = (pd.to_numeric(dfl["pmi_h"], errors="coerce").to_numpy(), "donor", "num")
for k_, (v, lvl, kind) in list(COV.items()):
    if kind == "cat":
        v = np.array(["" if (x is None or str(x) in ("nan", "None")) else str(x) for x in v], dtype=object)
        COV[k_] = (v, lvl, kind)
    else:
        v = np.where(dfl["donor_pooled"].to_numpy() == "True", np.nan, v.astype(float))
        COV[k_] = (v, lvl, kind)


def effective_level(name):
    """study if the covariate is constant within every study (in this object), else its own level."""
    v, lvl, kind = COV[name]
    if name == "study":
        return "study"
    s = pd.DataFrame({"s": lib_study, "v": pd.Series(v).astype(str)})
    s = s[s["v"].isin(["", "nan"]) == False]  # noqa: E712
    if len(s) == 0:
        return "empty"
    return "study" if (s.groupby("s")["v"].nunique() <= 1).all() else lvl


# ------------------------------------------------------------------ permutations (restricted)
def perm_values(name, r):
    """One restricted permutation of the library-level values of covariate `name`."""
    v, lvl, kind = COV[name]
    eff = effective_level(name)
    if eff == "donor":
        # donor values (constant within donor) shuffled across donors within study; missing stay missing in place
        dv = pd.Series(v).groupby(lib_donor_idx).first().reindex(range(len(donors))).to_numpy()
        newd = dv.copy()
        for s in np.unique(donor_study):
            idx = np.flatnonzero(donor_study == s)
            if kind == "cat":
                ok = idx[np.array([dv[i] != "" for i in idx], dtype=bool)]
            else:
                ok = idx[~np.isnan(dv[idx].astype(float))]
            newd[ok] = dv[r.permutation(ok)]
        return newd[lib_donor_idx]
    if eff == "library":
        out = v.copy()
        for d in np.unique(lib_donor_idx):
            idx = np.flatnonzero(lib_donor_idx == d)
            if len(idx) > 1:
                out[idx] = v[r.permutation(idx)]
        return out
    return None


# ------------------------------------------------------------------ A. variance explained from per-library x class sums
def load_emb(key):
    x = np.load(os.path.join(WD, f"obsm_{key}.npy")).astype(np.float64)
    return x - x.mean(axis=0)


def aggregates(x):
    gi = lib_idx * C + cls_idx
    A_n = np.bincount(gi, minlength=L * C).reshape(L, C).astype(float)
    A_sum = np.zeros((L * C, x.shape[1]))
    np.add.at(A_sum, gi, x)
    A_ss = np.bincount(gi, weights=(x * x).sum(axis=1), minlength=L * C).reshape(L, C)
    return A_n, A_sum.reshape(L, C, -1), A_ss


def _group_ss(n_, s_, gid, G):
    """sum over groups of ||sum_g||^2 / n_g for aggregates (rows = units) grouped by gid."""
    gn = np.bincount(gid, weights=n_, minlength=G)
    gs = np.zeros((G, s_.shape[1]))
    np.add.at(gs, gid, s_)
    ok = gn > 0
    return float(((gs[ok] ** 2).sum(axis=1) / gn[ok]).sum())


def r2_stats(agg, v, kind, strata=None, by_class=True):
    """Variance share explained by v. strata: per-library stratum codes (e.g. study) or None.
    Returns (SSB, SST) pooled over classes (or over all cells when by_class=False)."""
    A_n, A_sum, A_ss = agg
    if kind == "cat":
        valid = np.array([x != "" for x in v])
        codes = pd.factorize(pd.Series(v).where(valid, None))[0]
    else:
        valid = ~np.isnan(v)
    if strata is None:
        strata = np.zeros(L, dtype=int)
    S = int(strata.max()) + 1
    if not by_class:
        A_n, A_sum, A_ss = A_n.sum(1, keepdims=True), A_sum.sum(1, keepdims=True), A_ss.sum(1, keepdims=True)
    ssb = sst = 0.0
    for c in range(A_n.shape[1]):
        m = valid & (A_n[:, c] > 0)
        if m.sum() < 2:
            continue
        n_, s_, q_ = A_n[m, c], A_sum[m, c], A_ss[m, c]
        st = strata[m]
        base = _group_ss(n_, s_, st, S)
        sst += q_.sum() - base
        if kind == "cat":
            g = codes[m]
            G = int(g.max()) + 1
            ssb += _group_ss(n_, s_, st * G + g, S * G) - base
        else:
            vv = v[m]
            for s in np.unique(st):
                mm = st == s
                if mm.sum() < 2:
                    continue
                w = n_[mm]
                vbar = (w * vv[mm]).sum() / w.sum()
                dv = vv[mm] - vbar
                svv = (w * dv * dv).sum()
                if svv <= 0:
                    continue
                sxv = (dv[:, None] * s_[mm]).sum(axis=0)
                ssb += float((sxv ** 2).sum() / svv)
    return ssb, sst


def r2(agg, v, kind, strata=None, by_class=True):
    b, t = r2_stats(agg, v, kind, strata, by_class)
    return b / t if t > 0 else np.nan


study_codes = pd.factorize(pd.Series(lib_study))[0]
donor_codes = lib_donor_idx

# ------------------------------------------------------------------ B. graph mixing (team kNN graph, within-class edges)
g = np.load(os.path.join(WD, "obsp_distances.npz"))
G_ = sparse.csr_matrix((g["data"], g["indices"], g["indptr"]), shape=tuple(g["shape"]))
rows = np.repeat(np.arange(n), np.diff(G_.indptr))
cols = G_.indices
keep = (cls_idx[rows] == cls_idx[cols]) & (rows != cols)
er, ec = rows[keep], cols[keep]
log("graph edges", len(rows), "within-class", len(er), f"({len(er) / len(rows):.1%})", "k per cell ~", np.diff(G_.indptr).mean().round(1))
EM = np.bincount((cls_idx[er] * L + lib_idx[er]) * L + lib_idx[ec], minlength=C * L * L).reshape(C, L, L).astype(float)
del rows, cols, keep, er, ec
A_n_cells = np.bincount(lib_idx * C + cls_idx, minlength=L * C).reshape(L, C).astype(float)
same_study = lib_study[:, None] == lib_study[None, :]


def mixing(v, within=None):
    """Cell-type-adjusted neighbour mixing on within-class edges. within: None, 'study' or 'donor' (edges kept only
    when both ends share that unit; expectation computed inside the unit)."""
    valid = np.array([x != "" for x in v])
    codes = pd.factorize(pd.Series(v).where(valid, None))[0]
    V = int(codes.max()) + 1
    if V < 1:
        return np.nan, np.nan, np.nan
    eq = (codes[:, None] == codes[None, :]) & valid[:, None] & valid[None, :]
    vm = valid[:, None] & valid[None, :]
    if within is None:
        unit = np.zeros(L, dtype=int)
    else:
        unit = study_codes if within == "study" else donor_codes
        same = unit[:, None] == unit[None, :]
        eq = eq & same
        vm = vm & same
    U = int(unit.max()) + 1
    cv = np.where(valid, codes, 0)
    o_num = (EM * eq[None]).sum()
    out = (EM * vm[None]).sum(axis=2)  # C x L
    tot = out.sum()
    if tot == 0:
        return np.nan, np.nan, np.nan
    nc = A_n_cells.T * valid[None, :]  # C x L
    num = np.zeros((C, U * V))
    den = np.zeros((C, U))
    for c in range(C):
        num[c] = np.bincount(unit * V + cv, weights=nc[c], minlength=U * V)
        den[c] = np.bincount(unit, weights=nc[c], minlength=U)
    p = np.divide(num[:, unit * V + cv], den[:, unit], out=np.zeros((C, L)), where=den[:, unit] > 0)
    e = float((out * p).sum() / tot)
    o = float(o_num / tot)
    return ((1 - o) / (1 - e) if e < 1 else np.nan), o, e


# ------------------------------------------------------------------ C. clustering agreement from cluster x library x class counts
TC = np.bincount((clus_idx * L + lib_idx) * C + cls_idx, minlength=K * L * C).reshape(K, L, C).astype(float)


def _mi(tab):
    """mutual information (nats) and entropies of a 2-D count table."""
    N = tab.sum()
    if N == 0:
        return 0.0, 0.0, 0.0
    p = tab / N
    pr, pc = p.sum(1), p.sum(0)
    nz = p > 0
    mi = float((p[nz] * np.log(p[nz] / (pr[:, None] * pc[None, :])[nz])).sum())
    hr = float(-(pr[pr > 0] * np.log(pr[pr > 0])).sum())
    hc = float(-(pc[pc > 0] * np.log(pc[pc > 0])).sum())
    return mi, hr, hc


def _ari(tab):
    N = tab.sum()
    comb = lambda x: x * (x - 1) / 2  # noqa: E731
    sij = comb(tab).sum()
    a, b = comb(tab.sum(1)).sum(), comb(tab.sum(0)).sum()
    e = a * b / comb(N)
    mx = (a + b) / 2
    return float((sij - e) / (mx - e)) if mx != e else np.nan


def _onehot(v):
    valid = np.array([x != "" for x in v])
    codes = pd.factorize(pd.Series(v).where(valid, None))[0]
    V = int(codes.max()) + 1
    oh = np.zeros((L, max(V, 1)))
    oh[np.flatnonzero(valid), codes[valid]] = 1.0
    return oh, valid, V


def cluster_stats(v, strata=None):
    """NMI, ARI of cluster x v; cNMI = I(cluster; v | class [, stratum]) / H(v | class [, stratum])."""
    oh, valid, V = _onehot(v)
    if V < 1:
        return dict(nmi=np.nan, ari=np.nan, cnmi=np.nan)
    kv = np.einsum("klc,lv->kvc", TC, oh)
    tab = kv.sum(2)
    mi, hk, hv = _mi(tab)
    res = dict(nmi=2 * mi / (hk + hv) if hk + hv > 0 else np.nan, ari=_ari(tab))
    if strata is None:
        blocks = [kv[:, :, c] for c in range(C)]
    else:
        S = int(strata.max()) + 1
        sh = np.zeros((L, S))
        sh[np.arange(L), strata] = 1.0
        kvcs = np.einsum("klc,lv,ls->kvcs", TC, oh, sh)
        blocks = [kvcs[:, :, c, s_] for c in range(C) for s_ in range(S)]
    num = den = 0.0
    for t in blocks:
        w = t.sum()
        if w == 0:
            continue
        m_, _, h_ = _mi(t)
        num += w * m_
        den += w * h_
    res["cnmi"] = num / den if den > 0 else np.nan
    return res


# ------------------------------------------------------------------ run A-D
cat_covs = ["study", "donor", "library", "chemistry", "region", "region_detail", "sort", "batch_within_study", "condition",
            "AD_vs_Control", "sex", "apoe4", "age_flag", "pmi_flag"]
num_covs = ["age", "pmi"]
emb_keys = [CHOICE["primary"]] + [e for e in CHOICE["others"] if os.path.exists(os.path.join(WD, f"obsm_{e}.npy"))]
rows_out = []
AGG = {}
for ek in emb_keys:
    x = load_emb(ek)
    AGG[ek] = aggregates(x)
    log("embedding", ek, x.shape)
    if ek == CHOICE["primary"]:
        # check: scIB PCR (all PCs of the embedding) == trace R^2, on a subsample
        sub = rng.choice(n, size=min(20000, n), replace=False)
        xs = x[sub] - x[sub].mean(0)
        u, sv, vt = np.linalg.svd(xs, full_matrices=False)
        pcs = u * sv
        var = sv ** 2
        st_codes = pd.factorize(pd.Series(lib_study[lib_idx[sub]]))[0]
        r2s = []
        for j in range(pcs.shape[1]):
            yj = pcs[:, j]
            mu = pd.Series(yj).groupby(st_codes).transform("mean").to_numpy()
            r2s.append(((mu - yj.mean()) ** 2).sum() / ((yj - yj.mean()) ** 2).sum())
        pcr_scib = float((np.array(r2s) * var / var.sum()).sum())
        mu = pd.DataFrame(xs).groupby(st_codes).transform("mean").to_numpy()
        trace_r2 = float((mu ** 2).sum() / (xs ** 2).sum())
        log(f"PCR check (study, 20k cells): scIB PCR {pcr_scib:.6f} vs trace R2 {trace_r2:.6f}")
        json.dump({"pcr_scib": pcr_scib, "trace_r2": trace_r2}, open(os.path.join(OUT, "pcr_check.json"), "w"))
    del x
    for name in cat_covs + num_covs:
        v, lvl, kind = COV[name]
        eff = effective_level(name)
        if eff == "empty":
            continue
        row = dict(object=TAG, pool=POOL, team=TEAM, embedding=ek, is_graph_embedding=(ek == CHOICE["primary"]),
                   covariate=name, kind=kind, varies_at=lvl, effective_level=eff,
                   n_cells=int(A_n_cells[np.array([x != "" for x in v]) if kind == "cat" else ~np.isnan(v)].sum()),
                   n_levels=int(len(set(v) - {""})) if kind == "cat" else np.nan,
                   r2_global=r2(AGG[ek], v, kind, by_class=False),
                   r2_within_class=r2(AGG[ek], v, kind),
                   r2_beyond_study=(r2(AGG[ek], v, kind, strata=study_codes) if name != "study" else np.nan))
        if eff == "library":
            row["r2_beyond_donor"] = r2(AGG[ek], v, kind, strata=donor_codes)
        rows_out.append(row)
    log("A done for", ek)

res = pd.DataFrame(rows_out)

# graph mixing and clustering on the primary embedding's graph / the team's clustering
def test_unit(name):
    """Unit inside which a covariate is judged, and how its null is drawn.
    donor-level -> inside study, donors shuffled within study; library-level (varies inside a donor) -> inside donor,
    libraries shuffled within donor; batch_within_study -> inside study, libraries shuffled within study."""
    eff = effective_level(name)
    if name == "batch_within_study" and eff != "study":
        return "study", "libraries within study"
    if eff == "donor":
        return "study", "donors within study"
    if eff == "library":
        return "donor", "libraries within donor"
    return None, None


def strata_for(unit):
    return study_codes if unit == "study" else donor_codes


def perm_for(name, r):
    if name == "batch_within_study":
        v = COV[name][0]
        out = v.copy()
        for s_ in np.unique(study_codes):
            idx = np.flatnonzero(study_codes == s_)
            out[idx] = v[r.permutation(idx)]
        return out
    return perm_values(name, r)


mix_rows = []
for name in cat_covs:
    v, lvl, kind = COV[name]
    eff = effective_level(name)
    if eff == "empty":
        continue
    unit, _ = test_unit(name)
    m_all, o_all, e_all = mixing(v)
    m_ws, o_ws, e_ws = mixing(v, within=unit) if unit else (np.nan, np.nan, np.nan)
    cs = cluster_stats(v)
    cs_b = cluster_stats(v, strata=strata_for(unit)) if unit else dict(cnmi=np.nan)
    mix_rows.append(dict(covariate=name, test_unit=unit or "", mixing=m_all, obs_same=o_all, exp_same=e_all,
                         mixing_within_unit=m_ws, obs_same_within_unit=o_ws, exp_same_within_unit=e_ws,
                         nmi=cs["nmi"], ari=cs["ari"], cnmi_class=cs["cnmi"], cnmi_within_unit=cs_b["cnmi"]))
mix = pd.DataFrame(mix_rows)
log("B, C done")

# ------------------------------------------------------------------ D. permutation nulls
B = args.perm
prim = AGG[CHOICE["primary"]]
null_rows = []
for name in cat_covs + num_covs:
    v, lvl, kind = COV[name]
    unit, scheme = test_unit(name)
    if unit is None or name in ("donor", "library"):
        continue
    st = strata_for(unit)
    obs_r2 = r2(prim, v, kind, strata=st)
    mi_ = mix.set_index("covariate")
    obs_mix = mi_.loc[name, "mixing_within_unit"] if kind == "cat" else np.nan
    obs_cn = mi_.loc[name, "cnmi_within_unit"] if kind == "cat" else np.nan
    nr2, nmix, ncn = [], [], []
    r_ = np.random.default_rng(args.seed + 17)
    for b in range(B):
        pv = perm_for(name, r_)
        nr2.append(r2(prim, pv, kind, strata=st))
        if kind == "cat":
            nmix.append(mixing(pv, within=unit)[0])
            if b < min(B, 199):  # cluster statistic is slower; 199 permutations
                ncn.append(cluster_stats(pv, strata=st)["cnmi"])
    nr2, nmix, ncn = np.array(nr2), np.array(nmix), np.array(ncn)
    d = dict(covariate=name, permutation=scheme, n_perm=B, r2_within_unit=obs_r2, r2_null_mean=np.nanmean(nr2),
             r2_null_q95=np.nanquantile(nr2, 0.95), p_r2=(1 + np.sum(nr2 >= obs_r2)) / (1 + np.sum(~np.isnan(nr2))))
    if kind == "cat":
        d.update(mixing_null_mean=np.nanmean(nmix), mixing_null_q05=np.nanquantile(nmix, 0.05),
                 p_mixing=(1 + np.sum(nmix <= obs_mix)) / (1 + np.sum(~np.isnan(nmix))),
                 cnmi_null_mean=np.nanmean(ncn), cnmi_null_q95=np.nanquantile(ncn, 0.95),
                 n_perm_cnmi=len(ncn), p_cnmi=(1 + np.sum(ncn >= obs_cn)) / (1 + np.sum(~np.isnan(ncn))))
    else:
        d["test_unit"] = unit
    null_rows.append(d)
    log("null", name, f"r2 {obs_r2:.4f} null {np.nanmean(nr2):.4f} p {d['p_r2']:.3g}")
nulls = pd.DataFrame(null_rows)

res = res.merge(mix.assign(embedding=CHOICE["primary"]), on=["covariate", "embedding"], how="left")
res = res.merge(nulls.drop(columns=[c for c in ["test_unit"] if c in nulls.columns]).assign(embedding=CHOICE["primary"]),
                on=["covariate", "embedding"], how="left")

# ------------------------------------------------------------------ per-cell QC covariates (descriptive: no valid permutation unit)
x = load_emb(CHOICE["primary"])
qc_rows = []
for qn, col in CHOICE["qc"].items():
    if col not in obs.columns:
        continue
    q = pd.to_numeric(obs[col], errors="coerce").to_numpy(dtype=float)
    if qn in ("n_genes", "total_counts"):
        q = np.log1p(q)
    ok = np.isfinite(q)
    if ok.sum() < 10 or np.nanstd(q[ok]) == 0:
        qc_rows.append(dict(object=TAG, pool=POOL, team=TEAM, embedding=CHOICE["primary"], is_graph_embedding=True,
                            covariate=f"qc_{qn}", kind="num (per cell)", varies_at="cell", effective_level="constant in object"))
        continue
    num_g = den_g = num_c = den_c = 0.0
    for c in range(C):
        m = ok & (cls_idx == c)
        if m.sum() < 10:
            continue
        xc = x[m] - x[m].mean(0)
        qc_ = q[m] - q[m].mean()
        sxv = qc_ @ xc
        svv = (qc_ * qc_).sum()
        if svv > 0:
            num_c += (sxv ** 2).sum() / svv
        den_c += (xc * xc).sum()
    xg = x[ok] - x[ok].mean(0)
    qg = q[ok] - q[ok].mean()
    num_g = ((qg @ xg) ** 2).sum() / (qg * qg).sum()
    den_g = (xg * xg).sum()
    qc_rows.append(dict(object=TAG, pool=POOL, team=TEAM, embedding=CHOICE["primary"], is_graph_embedding=True,
                        covariate=f"qc_{qn}", kind="num (per cell)", varies_at="cell", effective_level="cell",
                        n_cells=int(ok.sum()), r2_global=num_g / den_g, r2_within_class=num_c / den_c))
res = pd.concat([res, pd.DataFrame(qc_rows)], ignore_index=True)
# reference: cell class itself (biology the embedding should keep)
cv = cls_cell
xg_mu = pd.DataFrame(x).groupby(cls_idx).transform("mean").to_numpy()
res = pd.concat([res, pd.DataFrame([dict(object=TAG, pool=POOL, team=TEAM, embedding=CHOICE["primary"], is_graph_embedding=True,
                                         covariate="cell_class (reference)", kind="cat", varies_at="cell", effective_level="cell",
                                         n_cells=n, n_levels=C, r2_global=float((xg_mu ** 2).sum() / (x ** 2).sum()))])],
                ignore_index=True)
res.to_csv(os.path.join(OUT, "covariate_structure.tsv"), sep="\t", index=False)
log("written covariate_structure.tsv")

# ------------------------------------------------------------------ E. per-cluster composition and dominance
cell_cov = {}
for name in ["study", "donor", "library", "chemistry", "region", "sort", "batch_within_study", "condition", "sex", "apoe4", "age_flag", "pmi_flag"]:
    cell_cov[name] = COV[name][0][lib_idx]
qcv = {qn: pd.to_numeric(obs[col], errors="coerce").to_numpy(dtype=float) for qn, col in CHOICE["qc"].items() if col in obs.columns}
PV = {}
for name, vals in cell_cov.items():
    ok = vals != ""
    PV[name] = pd.crosstab(cls_cell[ok], vals[ok], normalize="index")
comp_rows, long_rows = [], []
for k in range(K):
    m = clus_idx == k
    nk = int(m.sum())
    cls_k = pd.Series(cls_cell[m]).value_counts(normalize=True)
    lab_k = pd.Series(label[m]).value_counts(normalize=True)
    row = dict(object=TAG, pool=POOL, team=TEAM, cluster=clusters[k], n_cells=nk, majority_class=cls_k.index[0],
               majority_class_share=round(float(cls_k.iloc[0]), 4), team_label=lab_k.index[0], team_label_share=round(float(lab_k.iloc[0]), 4))
    for name, vals in cell_cov.items():
        vk = pd.Series(vals[m])
        vk = vk[vk != ""]
        if len(vk) == 0:
            continue
        sh = vk.value_counts(normalize=True)
        top, ts = sh.index[0], float(sh.iloc[0])
        ent = float(-(sh * np.log(sh)).sum() / np.log(len(set(vals) - {""}))) if len(set(vals) - {""}) > 1 else 0.0
        # expected share of `top` given the cluster's class make-up: sum_c p(c|k) p(top|c) over the whole object
        pvc = PV[name]
        exp = float(sum(pc * (pvc.loc[c, top] if (c in pvc.index and top in pvc.columns) else 0.0) for c, pc in cls_k.items()))
        row[f"{name}_top"] = top
        row[f"{name}_top_share"] = round(ts, 4)
        row[f"{name}_expected_share"] = round(exp, 4)
        row[f"{name}_norm_entropy"] = round(ent, 4)
        row[f"{name}_n_values"] = int(len(sh))
        if name in ("study", "donor", "library"):
            row[f"{name}_n_ge5pct"] = int((sh >= 0.05).sum())
            row[f"{name}_n_for_90pct"] = int(np.searchsorted(np.cumsum(sh.to_numpy()), 0.90) + 1)
        for val, s_ in sh.items():
            long_rows.append(dict(object=TAG, cluster=clusters[k], covariate=name, value=val, share=float(s_),
                                  n_cells=int(round(s_ * len(vk)))))
    for qn, q in qcv.items():
        row[f"median_{qn}"] = float(np.nanmedian(q[m]))
        # class-matched reference: median over all cells of the cluster's majority class
        row[f"class_median_{qn}"] = float(np.nanmedian(q[cls_cell == cls_k.index[0]]))
    comp_rows.append(row)
comp = pd.DataFrame(comp_rows)
comp.to_csv(os.path.join(OUT, "cluster_composition.tsv"), sep="\t", index=False)
pd.DataFrame(long_rows).to_csv(os.path.join(OUT, "cluster_covariate_shares_long.tsv.gz"), sep="\t", index=False)
log("E done")

# ------------------------------------------------------------------ F. donor-level cluster enrichment tests (condition, sex)
DK = np.bincount(lib_donor_idx[lib_idx] * K + clus_idx, minlength=len(donors) * K).reshape(len(donors), K).astype(float)
DC = np.bincount(lib_donor_idx[lib_idx] * C + cls_idx, minlength=len(donors) * C).reshape(len(donors), C).astype(float)
maj_c = np.array([pd.Index(classes).get_loc(cl) for cl in comp["majority_class"]])
don_cov = {nm: pd.Series(COV[nm][0]).groupby(lib_donor_idx).first().reindex(range(len(donors))).to_numpy()
           for nm in ["AD_vs_Control", "sex"]}
test_rows = []
for nm, (ga, gb) in [("AD_vs_Control", ("AD", "Control")), ("sex", ("female", "male"))]:
    dv = don_cov[nm]
    r_ = np.random.default_rng(args.seed + 99)
    for k in range(K):
        denom = DC[:, maj_c[k]]
        okd = (denom >= 20) & np.isin(dv, [ga, gb])
        prop = np.divide(DK[:, k], denom, out=np.zeros(len(donors)), where=denom > 0)
        strata_ok = [s for s in np.unique(donor_study[okd])
                     if ((dv[okd & (donor_study == s)] == ga).sum() >= 2) and ((dv[okd & (donor_study == s)] == gb).sum() >= 2)]
        if not strata_ok:
            continue
        idx_s = {s: np.flatnonzero(okd & (donor_study == s)) for s in strata_ok}

        def stat(lbl):
            num = den = 0.0
            for s, ii in idx_s.items():
                a = prop[ii][lbl[ii] == ga]
                b = prop[ii][lbl[ii] == gb]
                w = len(a) * len(b) / (len(a) + len(b))
                num += w * (a.mean() - b.mean())
                den += w
            return num / den

        t_obs = stat(dv)
        nulls_ = []
        for b in range(B):
            pl = dv.copy()
            for s, ii in idx_s.items():
                pl[ii] = dv[r_.permutation(ii)]
            nulls_.append(stat(pl))
        nulls_ = np.abs(np.array(nulls_))
        test_rows.append(dict(object=TAG, cluster=clusters[k], majority_class=classes[maj_c[k]], covariate=nm,
                              group_a=ga, group_b=gb, studies_used=",".join(strata_ok),
                              n_donors_a=int(sum((dv[ii] == ga).sum() for ii in idx_s.values())),
                              n_donors_b=int(sum((dv[ii] == gb).sum() for ii in idx_s.values())),
                              diff_prop_a_minus_b=t_obs, p_perm=(1 + np.sum(nulls_ >= abs(t_obs))) / (1 + B)))
tests = pd.DataFrame(test_rows)
if len(tests):
    for nm in tests["covariate"].unique():
        mm = tests["covariate"] == nm
        p = tests.loc[mm, "p_perm"].to_numpy()
        o = np.argsort(p)
        q = np.empty_like(p)
        q[o] = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
        tests.loc[mm, "q_bh"] = np.minimum(q, 1)
tests.to_csv(os.path.join(OUT, "cluster_donor_level_tests.tsv"), sep="\t", index=False)
log("F done")

# ------------------------------------------------------------------ G. cross-check with PR #542 (CiLISI, BRAS) on a subsample
try:
    spec = importlib.util.spec_from_file_location("eam", os.path.join(HERE, "embedding_audit_metrics_pr542.py"))
    eam = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(eam)
    sub = []
    for c in range(C):
        ii = np.flatnonzero(cls_idx == c)
        take = int(round(args.lisi_cells * len(ii) / n))
        if take >= 100:
            sub.append(rng.choice(ii, size=take, replace=False))
    sub = np.sort(np.concatenate(sub))
    xs = x[sub]
    lis_rows = []
    for name in ["study", "donor", "chemistry", "region", "sort", "condition", "sex", "apoe4"]:
        vals = COV[name][0][lib_idx[sub]]
        per_class = []
        for c in np.unique(cls_idx[sub]):
            m = (cls_idx[sub] == c) & (vals != "")
            if m.sum() < 200 or len(set(vals[m])) < 2:
                continue
            k_ = min(90, int(m.sum()))
            d_, i_ = eam.exact_knn(xs[m], k_)
            lis = eam.lisi_per_cell(d_, i_, vals[m])
            nb = len(set(vals[m]))
            per_class.append((m.sum(), float((np.nanmedian(lis) - 1) / (nb - 1))))
        cilisi = float(np.average([p for _, p in per_class], weights=[w for w, _ in per_class])) if per_class else np.nan
        m = vals != ""
        try:
            br = eam.bras(xs[m], cls_cell[sub][m], vals[m]) if len(set(vals[m])) > 1 else np.nan
        except Exception as e:  # noqa: BLE001
            br = np.nan
            log("bras failed", name, e)
        lis_rows.append(dict(object=TAG, embedding=CHOICE["primary"], covariate=name, n_cells_subsample=int(m.sum()),
                             cilisi_scaled=cilisi, bras=br))
        log("G", name, cilisi, br)
    pd.DataFrame(lis_rows).to_csv(os.path.join(OUT, "pr542_cilisi_bras_subsample.tsv"), sep="\t", index=False)
except Exception as e:  # noqa: BLE001
    log("G failed:", repr(e))

# ------------------------------------------------------------------ H. layout subsample for figures
lay_key = CHOICE["layout"]
if os.path.exists(os.path.join(WD, f"obsm_{lay_key}.npy")):
    lay = np.load(os.path.join(WD, f"obsm_{lay_key}.npy"), mmap_mode="r")
    take = rng.choice(n, size=min(60000, n), replace=False)
    df = pd.DataFrame({"x": lay[take, 0], "y": lay[take, 1], "cluster": clus_cell[take], "class": cls_cell[take]})
    for name in ["study", "donor", "chemistry", "region", "sort", "condition", "sex", "apoe4", "age_flag", "batch_within_study"]:
        df[name] = COV[name][0][lib_idx[take]]
    for qn, q in qcv.items():
        df[qn] = q[take]
    df["layout"] = lay_key
    df.to_parquet(os.path.join(OUT, "layout_subsample.parquet"))
json.dump({"tag": TAG, "choice": CHOICE, "classes": list(classes), "n_clusters": K, "n_perm": B, "seed": args.seed,
           "seconds": time.time() - T0}, open(os.path.join(OUT, "run_info.json"), "w"), indent=1, default=str)
log("ALL DONE")
