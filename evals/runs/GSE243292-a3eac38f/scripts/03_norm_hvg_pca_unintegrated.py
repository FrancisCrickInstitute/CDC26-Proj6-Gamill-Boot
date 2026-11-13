"""Stage 3+4 (unintegrated): filter flagged nuclei, gene filter, per-sample HVGs on counts, shifted-log
normalisation, cell-cycle scoring, scaling (clip 10) on HVGs, PCA, kNN, Leiden sweep, UMAP, batch diagnostics.
Skill refs 03, 04, 05 sec 1 (look at unintegrated data before deciding to integrate).
Args: [1] tag for this pass (default "pass1"); [2] optional csv of barcodes to additionally exclude."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad, scipy.sparse as sp
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.neighbors import NearestNeighbors

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
TAG = sys.argv[1] if len(sys.argv) > 1 else "pass1"
EXCL = sys.argv[2] if len(sys.argv) > 2 else None
SEED = 0; MIN_CELLS_PER_GENE = 20; N_HVG = 2000; N_PCS = 50; N_PCS_USE = 30; K = 15
RES = (0.2, 0.5, 1.0, 2.0)
OBJ, TAB = OUT / "objects", OUT / "tables"
FIG = OUT / "figures" / ("03_unintegrated_" + TAG); FIG.mkdir(parents=True, exist_ok=True)
sc.settings.figdir = FIG; sc.settings.n_jobs = 8
np.random.seed(SEED)

a = ad.read_h5ad(OBJ / "02_qc_flagged.h5ad")
n0 = a.n_obs
a.obs["qc_outlier_nonmt"] = a.obs[["qcflag_log1p_total_counts", "qcflag_log1p_n_genes_by_counts", "qcflag_pct_counts_in_top_20_genes"]].any(axis=1)
# DECISION: mito-only MAD flags are kept (flagged, not removed) and re-assessed per cluster after annotation
remove = a.obs["qc_outlier_nonmt"].values | (a.obs["doublet_class"] == "doublet").values
if EXCL:
    ex = set(pd.read_csv(EXCL).iloc[:, 0].astype(str))
    a.obs["excluded_post_clustering"] = a.obs_names.isin(ex)
    remove = remove | a.obs["excluded_post_clustering"].values
    print("additional exclusions from", EXCL, ":", int(a.obs["excluded_post_clustering"].sum()))
a = a[~remove].copy()
print("nuclei kept", a.n_obs, "of", n0)
a.obs.groupby("sample", observed=True).size().rename("n_after_filter").to_csv(TAB / ("03_cells_per_sample_after_filter_" + TAG + ".csv"))

# gene filter on the concatenated dataset
ng0 = a.n_vars
sc.pp.filter_genes(a, min_cells=MIN_CELLS_PER_GENE)
print("genes kept", a.n_vars, "of", ng0)
a.X = a.layers["counts"].copy()

# HVGs per sample on raw counts (seurat_v3), then exclude technical families from the HVG set only
sc.pp.highly_variable_genes(a, flavor="seurat_v3", n_top_genes=N_HVG + 200, layer="counts", batch_key="sample", subset=False)
tech = a.var_names.str.match(r"^(MT-|RP[SL]\d|HB[^P]|MALAT1$)")
print("technical genes among candidate HVGs:", list(a.var_names[a.var["highly_variable"] & tech]))
rank = a.var["highly_variable_rank"].where(~tech)
keep = rank.sort_values().dropna().index[:N_HVG]
a.var["highly_variable"] = a.var_names.isin(keep)
print("HVGs:", int(a.var["highly_variable"].sum()))
a.var.loc[a.var["highly_variable"]].sort_values("highly_variable_rank").to_csv(TAB / ("03_hvg_" + TAG + ".csv"))

# shifted log at median depth
sc.pp.normalize_total(a, target_sum=None)
sc.pp.log1p(a)
a.layers["lognorm"] = a.X.copy()
med = float(np.median(a.obs["total_counts"])); a.uns["normalize_target_sum_median"] = med
print("median total counts (target_sum):", med)

# cell-cycle scoring (Tirosh 2016 lists from the skill assets)
cc = pd.read_csv(OUT / "scripts" / "cell_cycle_genes_tirosh2016.csv")
s_genes = [g for g in cc.loc[cc.phase == "S", "gene"] if g in a.var_names]
g2m_genes = [g for g in cc.loc[cc.phase == "G2M", "gene"] if g in a.var_names]
sc.tl.score_genes_cell_cycle(a, s_genes=s_genes, g2m_genes=g2m_genes, random_state=SEED)
print("cell-cycle phase counts:", a.obs["phase"].value_counts().to_dict())

# scale HVGs only (avoid densifying the full matrix), PCA
h = a[:, a.var["highly_variable"]].copy()
sc.pp.scale(h, max_value=10)
sc.tl.pca(h, n_comps=N_PCS, svd_solver="arpack", random_state=SEED)
a.obsm["X_pca"] = h.obsm["X_pca"]; a.uns["pca"] = h.uns["pca"]
a.varm["PCs"] = np.zeros((a.n_vars, N_PCS)); a.varm["PCs"][a.var["highly_variable"].values] = h.varm["PCs"]
del h
vr = a.uns["pca"]["variance_ratio"]
fig, ax = plt.subplots(figsize=(6, 4)); ax.plot(np.arange(1, N_PCS + 1), vr, "o-", ms=3); ax.set_yscale("log")
ax.axvline(N_PCS_USE, color="red", ls="--"); ax.set_xlabel("PC"); ax.set_ylabel("variance ratio"); ax.set_title("PCA variance ratio (red: PCs used)")
fig.tight_layout(); fig.savefig(FIG / "pca_variance_ratio.png", dpi=120); plt.close(fig)

# PCs vs technical covariates
cov = a.obs[["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "pct_counts_ribo", "doublet_score", "S_score", "G2M_score"]].astype(float)
pcs = pd.DataFrame(a.obsm["X_pca"][:, :20], index=a.obs_names, columns=["PC" + str(i + 1) for i in range(20)])
corr = pd.DataFrame({c: [np.corrcoef(pcs[p], cov[c])[0, 1] for p in pcs] for c in cov}, index=pcs.columns)
r2s = {}
for p in pcs.columns:   # variance of each PC explained by sample (one-way R2)
    g = pd.Series(pcs[p].values).groupby(a.obs["sample"].values, observed=True)
    r2s[p] = float((g.transform("mean").var()) / pcs[p].var())
corr["R2_sample"] = pd.Series(r2s)
corr.to_csv(TAB / ("03_pc_covariate_correlation_" + TAG + ".csv"))
fig, ax = plt.subplots(figsize=(8, 7)); sns.heatmap(corr, cmap="RdBu_r", center=0, vmin=-1, vmax=1, annot=True, fmt=".2f", annot_kws={"size": 6}, ax=ax)
ax.set_title("PC vs covariate (Pearson r; R2_sample = variance explained by sample)"); fig.tight_layout(); fig.savefig(FIG / "pc_covariate_correlation.png", dpi=120); plt.close(fig)

# graph, clusters, UMAP (unintegrated)
sc.pp.neighbors(a, n_neighbors=K, n_pcs=N_PCS_USE, use_rep="X_pca", random_state=SEED)
for r in RES:
    sc.tl.leiden(a, resolution=r, flavor="igraph", n_iterations=2, directed=False, key_added="leiden_r" + str(r), random_state=SEED)
    print("res", r, "clusters:", a.obs["leiden_r" + str(r)].nunique())
sc.tl.umap(a, min_dist=0.5, random_state=SEED)

# batch diagnostics: neighbourhood sample diversity (simple iLISI-like: inverse Simpson of sample labels among k=30 PCA neighbours)
def inv_simpson_knn(emb, labels, k=30, n_sub=20000):
    rng = np.random.default_rng(SEED); idx = rng.choice(emb.shape[0], min(n_sub, emb.shape[0]), replace=False)
    nn = NearestNeighbors(n_neighbors=k).fit(emb); _, ind = nn.kneighbors(emb[idx])
    lab = pd.Categorical(labels).codes; out = []
    for row in ind:
        p = np.bincount(lab[row], minlength=lab.max() + 1) / k; out.append(1.0 / np.sum(p ** 2))
    return np.array(out)
lisi = inv_simpson_knn(a.obsm["X_pca"][:, :N_PCS_USE], a.obs["sample"].values)
print("unintegrated kNN sample inverse-Simpson (1 = single sample, 15 = perfect mixing): median", np.median(lisi), "mean", lisi.mean())
pd.Series(lisi).describe().to_csv(TAB / ("03_knn_sample_diversity_unintegrated_" + TAG + ".csv"))

ct = pd.crosstab(a.obs["leiden_r1.0"], a.obs["sample"])
ct.to_csv(TAB / ("03_cluster_by_sample_r1.0_" + TAG + ".csv"))
frac = ct.div(ct.sum(1), axis=0)
dom = pd.DataFrame({"n": ct.sum(1), "max_sample_frac": frac.max(1), "top_sample": frac.idxmax(1), "n_samples_ge_1pct": (frac >= 0.01).sum(1)})
dom.to_csv(TAB / ("03_cluster_sample_dominance_r1.0_" + TAG + ".csv")); print(dom.sort_values("max_sample_frac", ascending=False).head(15).to_string())

# per-cluster QC overview
qcc = a.obs.groupby("leiden_r1.0", observed=True).agg(n=("sample", "size"), med_counts=("total_counts", "median"), med_genes=("n_genes_by_counts", "median"),
        med_mt=("pct_counts_mt", "median"), mean_dbl_score=("doublet_score", "mean"), frac_scrublet=("scrublet_doublet", "mean"))
qcc.to_csv(TAB / ("03_cluster_qc_r1.0_" + TAG + ".csv")); print(qcc.round(3).to_string())

# figures
sc.pl.umap(a, color=["sample", "condition", "apoe", "trem2"], ncols=2, frameon=False, size=1, save="_metadata.png", show=False)
sc.pl.umap(a, color=["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "doublet_score", "scrublet_score", "phase"],
           ncols=3, frameon=False, size=1, save="_qc.png", show=False)
sc.pl.umap(a, color=["leiden_r" + str(r) for r in RES], ncols=2, frameon=False, size=1, legend_loc="on data", legend_fontsize=6, save="_leiden.png", show=False)
mk = ["SNAP25", "RBFOX3", "SLC17A7", "GAD1", "GAD2", "MBP", "PLP1", "MOBP", "AQP4", "GFAP", "SLC1A2", "PDGFRA", "VCAN", "CSF1R", "P2RY12", "CLDN5", "FLT1", "PDGFRB"]
mk = [g for g in mk if g in a.var_names]
sc.pl.umap(a, color=mk, ncols=6, frameon=False, size=1, layer="lognorm", save="_canonical_markers.png", show=False)
fig, ax = plt.subplots(figsize=(14, 5)); frac.plot.bar(stacked=True, ax=ax, legend=False, colormap="tab20"); ax.set_ylabel("fraction of cluster")
ax.set_title("Sample composition of unintegrated clusters (leiden r1.0)"); fig.tight_layout(); fig.savefig(FIG / "cluster_sample_composition.png", dpi=120); plt.close(fig)

a.uns["params_stage3"] = {"tag": TAG, "min_cells_per_gene": MIN_CELLS_PER_GENE, "n_hvg": N_HVG, "hvg_flavor": "seurat_v3", "hvg_batch_key": "sample",
                          "hvg_excluded_regex": "^(MT-|RP[SL]\\d|HB[^P]|MALAT1$)", "normalize": "shifted log, target_sum=median", "scale_max": 10,
                          "n_pcs": N_PCS, "n_pcs_used": N_PCS_USE, "k": K, "leiden_res": list(RES), "umap_min_dist": 0.5, "seed": SEED}
a.write_h5ad(OBJ / ("03_unintegrated_" + TAG + ".h5ad"), compression="gzip")
print("WROTE", a.shape)
