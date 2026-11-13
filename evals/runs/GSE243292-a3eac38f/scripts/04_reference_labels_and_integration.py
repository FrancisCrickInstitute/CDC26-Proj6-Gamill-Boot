"""Stage 5 (+ first-pass reference labels from stage 6): CellTypist per-nucleus labels (independent of any embedding),
Harmony on PCA with sample as batch key, scib-metrics comparison of X_pca vs X_pca_harmony, then graph / Leiden / UMAP
on both embeddings. Skill refs 05 (look, integrate only if needed, score both batch removal and bio conservation) and 06.
Args: [1] input tag (03_unintegrated_<tag>.h5ad)."""
import sys, json, time
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.neighbors import NearestNeighbors

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
TAG = sys.argv[1] if len(sys.argv) > 1 else "pass2"
SEED = 0; N_PCS_USE = 30; K = 15; RES = (0.2, 0.5, 1.0, 2.0); SCIB_N = 40000
OBJ, TAB = OUT / "objects", OUT / "tables"
FIG = OUT / "figures" / ("04_integration_" + TAG); FIG.mkdir(parents=True, exist_ok=True)
sc.settings.figdir = FIG; sc.settings.n_jobs = 8
np.random.seed(SEED)
a = ad.read_h5ad(OBJ / ("03_unintegrated_" + TAG + ".h5ad"))
print(a)

# ---------------- CellTypist (input: log1p of counts normalised to 1e4, all genes) ----------------
import celltypist
from celltypist import models
ct_in = ad.AnnData(a.layers["counts"].copy(), obs=a.obs[[]].copy(), var=a.var[[]].copy())
sc.pp.normalize_total(ct_in, target_sum=1e4); sc.pp.log1p(ct_in)
for mname, key in [("Adult_Human_PrefrontalCortex.pkl", "ct_pfc"), ("Adult_Human_MTG.pkl", "ct_mtg")]:
    models.download_models(model=[mname], force_update=False)
    mdl = models.Model.load(mname)
    print(mname, "n labels:", len(mdl.cell_types), "| description:", json.dumps(mdl.description)[:400])
    pred = celltypist.annotate(ct_in, model=mdl, majority_voting=False)
    a.obs[key + "_label"] = pred.predicted_labels["predicted_labels"].astype(str).values
    a.obs[key + "_conf"] = pred.probability_matrix.max(axis=1).values
    print(a.obs[key + "_label"].value_counts().to_string())
    pd.DataFrame({"label": mdl.cell_types}).to_csv(TAB / ("04_celltypist_" + key + "_model_labels.csv"), index=False)
del ct_in
a.obs[["ct_pfc_label", "ct_pfc_conf", "ct_mtg_label", "ct_mtg_conf"]].to_csv(TAB / ("04_celltypist_per_nucleus_" + TAG + ".csv"))

# ---------------- Harmony on PCA (batch = sample) ----------------
import harmonypy as hm
t0 = time.time()
try:
    ho = hm.run_harmony(a.obsm["X_pca"], a.obs, ["sample"], random_state=SEED, max_iter_harmony=20)
except TypeError:
    ho = hm.run_harmony(a.obsm["X_pca"], a.obs, ["sample"], max_iter_harmony=20)
Z = np.asarray(ho.Z_corr)
a.obsm["X_pca_harmony"] = Z if Z.shape[0] == a.n_obs else Z.T
print("harmony done in", round(time.time() - t0), "s; shape", a.obsm["X_pca_harmony"].shape)

# ---------------- simple kNN sample diversity (inverse Simpson) on both embeddings ----------------
def inv_simpson_knn(emb, labels, k=30, n_sub=20000):
    rng = np.random.default_rng(SEED); idx = rng.choice(emb.shape[0], min(n_sub, emb.shape[0]), replace=False)
    _, ind = NearestNeighbors(n_neighbors=k).fit(emb).kneighbors(emb[idx])
    lab = pd.Categorical(labels).codes
    return np.array([1.0 / np.sum((np.bincount(lab[r], minlength=lab.max() + 1) / k) ** 2) for r in ind])
div = {}
for e in ["X_pca", "X_pca_harmony"]:
    div[e + "_sample"] = inv_simpson_knn(a.obsm[e][:, :N_PCS_USE], a.obs["sample"].values)
    div[e + "_ctlabel"] = inv_simpson_knn(a.obsm[e][:, :N_PCS_USE], a.obs["ct_pfc_label"].values)
divdf = pd.DataFrame({k: [np.median(v), np.mean(v)] for k, v in div.items()}, index=["median", "mean"]).T
divdf.to_csv(TAB / ("04_knn_inverse_simpson_" + TAG + ".csv")); print(divdf)

# ---------------- scib-metrics (subsample, stratified by sample) ----------------
try:
    from scib_metrics.benchmark import Benchmarker
    rng = np.random.default_rng(SEED)
    idx = np.sort(rng.choice(a.n_obs, min(SCIB_N, a.n_obs), replace=False))
    b = ad.AnnData(obs=a.obs.iloc[idx][["sample", "ct_pfc_label"]].copy())
    b.obsm["X_pca"] = a.obsm["X_pca"][idx, :N_PCS_USE].copy(); b.obsm["X_pca_harmony"] = a.obsm["X_pca_harmony"][idx, :N_PCS_USE].copy()
    b.obs["ct_pfc_label"] = b.obs["ct_pfc_label"].astype("category"); b.obs["sample"] = b.obs["sample"].astype("category")
    bm = Benchmarker(b, batch_key="sample", label_key="ct_pfc_label", embedding_obsm_keys=["X_pca", "X_pca_harmony"],
                     pre_integrated_embedding_obsm_key="X_pca", n_jobs=8)
    bm.benchmark()
    res_raw = bm.get_results(min_max_scale=False); res_raw.to_csv(TAB / ("04_scib_metrics_unscaled_" + TAG + ".csv"))
    print(res_raw.to_string())
    try:
        bm.plot_results_table(min_max_scale=False, save_dir=str(FIG))
    except Exception as e:
        print("scib plot failed:", e)
except Exception as e:
    print("[FAILURE] scib-metrics failed:", repr(e))

# ---------------- downstream on both embeddings ----------------
for e, suf in [("X_pca", "unint"), ("X_pca_harmony", "harmony")]:
    sc.pp.neighbors(a, n_neighbors=K, n_pcs=N_PCS_USE, use_rep=e, random_state=SEED, key_added="nn_" + suf)
    for r in RES:
        sc.tl.leiden(a, resolution=r, flavor="igraph", n_iterations=2, directed=False, neighbors_key="nn_" + suf,
                     key_added="leiden_" + suf + "_r" + str(r), random_state=SEED)
    print(suf, {r: a.obs["leiden_" + suf + "_r" + str(r)].nunique() for r in RES})
    sc.tl.umap(a, min_dist=0.5, random_state=SEED, neighbors_key="nn_" + suf)
    a.obsm["X_umap_" + suf] = a.obsm["X_umap"].copy()
    sc.pl.embedding(a, basis="X_umap_" + suf, color=["sample", "condition", "ct_pfc_label", "ct_mtg_label"], ncols=2, frameon=False, size=1,
                    legend_fontsize=6, save="_" + suf + "_meta_labels.png", show=False)
    sc.pl.embedding(a, basis="X_umap_" + suf, color=["leiden_" + suf + "_r" + str(r) for r in RES], ncols=2, frameon=False, size=1,
                    legend_loc="on data", legend_fontsize=6, save="_" + suf + "_leiden.png", show=False)
    ct = pd.crosstab(a.obs["leiden_" + suf + "_r1.0"], a.obs["sample"]); fr = ct.div(ct.sum(1), axis=0)
    pd.DataFrame({"n": ct.sum(1), "max_sample_frac": fr.max(1), "top_sample": fr.idxmax(1)}).to_csv(TAB / ("04_cluster_sample_dominance_" + suf + "_" + TAG + ".csv"))
    pd.crosstab(a.obs["leiden_" + suf + "_r1.0"], a.obs["condition"]).to_csv(TAB / ("04_cluster_by_condition_" + suf + "_" + TAG + ".csv"))
    pd.crosstab(a.obs["leiden_" + suf + "_r1.0"], a.obs["ct_pfc_label"]).to_csv(TAB / ("04_cluster_by_celltypist_pfc_" + suf + "_" + TAG + ".csv"))
    fig, ax = plt.subplots(figsize=(14, 5)); fr.plot.bar(stacked=True, ax=ax, legend=False, colormap="tab20")
    ax.set_title("Sample composition per cluster (" + suf + ", r1.0)"); fig.tight_layout(); fig.savefig(FIG / ("cluster_sample_composition_" + suf + ".png"), dpi=120); plt.close(fig)
a.obsm["X_umap"] = a.obsm["X_umap_harmony"].copy()
a.uns["params_stage5"] = {"harmony": "harmonypy run_harmony(X_pca 50 PCs, vars_use=[sample], max_iter_harmony=20)", "n_pcs_used": N_PCS_USE,
                          "k": K, "res": list(RES), "scib_subsample": SCIB_N, "celltypist_models": ["Adult_Human_PrefrontalCortex", "Adult_Human_MTG"], "seed": SEED}
a.write_h5ad(OBJ / ("04_integrated_" + TAG + ".h5ad"), compression="gzip")
print("WROTE", a.shape)
