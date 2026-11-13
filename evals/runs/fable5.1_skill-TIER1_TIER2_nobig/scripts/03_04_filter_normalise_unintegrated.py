"""Stages 2 (apply filters), 3 (normalise, HVG, scale) and 4 (PCA, graph, Leiden, UMAP) WITHOUT integration.
Usage: python 03_04_filter_normalise_unintegrated.py --mt-floor 5
In : objects/02_qc/02c_merged_flagged.h5ad
Out: objects/03_04/03_04_unintegrated.h5ad, tables/03_04/*, figures/03_04_unintegrated/*
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

p = argparse.ArgumentParser(); p.add_argument("--mt-floor", type=float, default=5.0); p.add_argument("--n-hvg", type=int, default=3000)
p.add_argument("--smoketest", type=int, default=0, help="subsample N cells and write to logs/smoketest (code test only)")
args = p.parse_args()
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
FIG = OUT / "figures/03_04_unintegrated"; TAB = OUT / "tables/03_04"
OBJF = OUT / "objects/03_04/03_04_unintegrated.h5ad"
if args.smoketest:
    FIG = TAB = OUT / "logs/smoketest"; FIG.mkdir(exist_ok=True); OBJF = FIG / "smoketest_03_04.h5ad"
import os
NCPU = len(os.sched_getaffinity(0))   # CPUs actually allocated (SLURM env vars are not visible in the container)
sc.settings.figdir = FIG; sc.settings.n_jobs = NCPU; print("CPUs:", NCPU, flush=True)
SEED = 0; MIN_HVG_BATCH = 300; MIN_CELLS_PER_GENE = 20; N_PCS = 50; N_PCS_USE = 30; K = 15
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]

adata = ad.read_h5ad(OUT / "objects/02_qc/02c_merged_flagged.h5ad")
if args.smoketest:
    sc.pp.subsample(adata, n_obs=args.smoketest, random_state=0)
o = adata.obs
# ---------------- filtering (stage 2 decisions) ----------------
mtcol = "flag_mt_mad_gt1" if args.mt_floor == 1 else "flag_mt_mad_gt5"
# DECISION (see log): counts/genes flagged on the LOW side only (5 MADs) - the upper tail in mixed nuclei is neurons
# (high RNA content); doublets are handled by scDblFinder instead (skill 02: prefer a dedicated doublet method to upper
# count filters). top-20-gene fraction: HIGH side only (low complexity); its low side = high-complexity neurons, kept. Mito: 3 MADs above median AND above the floor.
import sys; sys.path.insert(0, str(OUT / "scripts")); from qc_utils import mad_outlier
# GSE327289 matrix has no MT- genes (removed by the authors); use the authors per-cell percent.mt (computed on their full gene set)
o["pct_mt_for_qc"] = o["pct_counts_mt"].astype(float)
is327 = (o["study"] == "GSE327289").values
o.loc[is327, "pct_mt_for_qc"] = pd.to_numeric(o.loc[is327, "orig_percent.mt"], errors="coerce").values
mt_flag = np.zeros(len(o), bool)
low_cnt = np.zeros(len(o), bool); low_gen = np.zeros(len(o), bool); top20 = np.zeros(len(o), bool); hi_cnt = np.zeros(len(o), bool); lo_top20 = np.zeros(len(o), bool)
pos = pd.Series(np.arange(len(o)), index=o.index)
for s_, idx in o.groupby("sample", observed=True).groups.items():
    if len(idx) < 50:
        continue
    ii = pos[idx].values
    low_cnt[ii] = mad_outlier(o.loc[idx, "log1p_total_counts"].values, 5, "lower")
    hi_cnt[ii] = mad_outlier(o.loc[idx, "log1p_total_counts"].values, 5, "higher")
    low_gen[ii] = mad_outlier(o.loc[idx, "log1p_n_genes_by_counts"].values, 5, "lower")
    top20[ii] = mad_outlier(o.loc[idx, "pct_counts_in_top_20_genes"].values, 5, "higher")   # low complexity only
    lo_top20[ii] = mad_outlier(o.loc[idx, "pct_counts_in_top_20_genes"].values, 5, "lower")  # high complexity (neurons): recorded, kept
    mtv = o.loc[idx, "pct_mt_for_qc"].values
    mt_flag[ii] = mad_outlier(mtv, 3, "higher") & (mtv > args.mt_floor)
o["flag_low_counts"] = low_cnt; o["flag_low_genes"] = low_gen; o["flag_top20"] = top20; o["flag_high_counts_not_removed"] = hi_cnt; o["flag_low_top20_not_removed"] = lo_top20
o["flag_mito"] = mt_flag
remove_qc = pd.Series(low_cnt | low_gen | top20 | mt_flag, index=o.index)
pd.DataFrame({"low_counts": o.groupby("sample", observed=True)["flag_low_counts"].sum(), "low_genes": o.groupby("sample", observed=True)["flag_low_genes"].sum(),
              "top20": o.groupby("sample", observed=True)["flag_top20"].sum(), "mito": o.groupby("sample", observed=True)["flag_mito"].sum(),
              "high_counts_NOT_removed": o.groupby("sample", observed=True)["flag_high_counts_not_removed"].sum(), "low_top20_NOT_removed": o.groupby("sample", observed=True)["flag_low_top20_not_removed"].sum()}).to_csv(TAB / "qc_flag_components_per_sample.csv")
remove_dbl = (o["scDblFinder_class"].astype(str) == "doublet") & (~o["doublets_removed_by_authors"].astype(bool))
steps = pd.DataFrame({"loaded_min100genes": o.groupby("sample", observed=True).size()})
steps["removed_MAD_or_mito"] = remove_qc.groupby(o["sample"], observed=True).sum()
steps["removed_doublet_call"] = (remove_dbl & ~remove_qc).groupby(o["sample"], observed=True).sum()
keep = ~(remove_qc | remove_dbl)
steps["kept"] = keep.groupby(o["sample"], observed=True).sum()
steps["pct_removed"] = (100 * (1 - steps["kept"] / steps["loaded_min100genes"])).round(1)
steps.insert(0, "study", o.groupby("sample", observed=True)["study"].first())
steps.to_csv(TAB / "cells_per_sample_filtering_steps.csv")
sst = steps.groupby("study")[["loaded_min100genes", "removed_MAD_or_mito", "removed_doublet_call", "kept"]].sum(); sst["pct_removed"] = (100 * (1 - sst["kept"] / sst["loaded_min100genes"])).round(1); sst.to_csv(TAB / "cells_per_study_filtering_steps.csv"); print(sst.to_string())
adata = adata[keep.values].copy()
# genes: detected in >= 20 cells of the merged set (skill 02 section 5)
ncell = np.asarray((adata.layers["counts"] > 0).sum(axis=0)).ravel()
adata = adata[:, ncell >= MIN_CELLS_PER_GENE].copy()
print("after filtering", adata.shape, flush=True)

# ---------------- normalisation (stage 3) ----------------
adata.X = adata.layers["counts"].copy()
sc.pp.normalize_total(adata, target_sum=None)                 # median library size (shifted log; Ahlmann-Eltze & Huber 2023)
sc.pp.log1p(adata)
adata.layers["lognorm"] = adata.X.copy()
adata.uns["normalisation"] = {"method": "normalize_total(target_sum=None) + log1p", "median_total_counts": float(np.median(adata.obs["total_counts"]))}

# ---------------- HVGs: per sample, on raw counts, ONLY genes measured in all 6 studies ----------------
shared = (adata.var["n_studies_measured"] == 6).values
technical = adata.var_names.str.match(r"^(MT-|RP[SL][0-9]|HB[AB]|MALAT1$|NEAT1$|XIST$|TSIX$|UTY$|RPS4Y1$|DDX3Y$|KDM5D$|EIF1AY$|USP9Y$|ZFY$)")
hv_in = adata[:, shared & ~technical].copy()
# samples with < 50 cells give unstable per-batch loess fits; pool them per study for HVG batch purposes only
nps = hv_in.obs["sample"].astype(str).value_counts()
hv_in.obs["hvg_batch"] = np.where(hv_in.obs["sample"].astype(str).map(nps).values >= MIN_HVG_BATCH, hv_in.obs["sample"].astype(str), hv_in.obs["study"].astype(str) + "_small")
HVG_BATCH_USED = "hvg_batch"
try:
    sc.pp.highly_variable_genes(hv_in, flavor="seurat_v3", n_top_genes=args.n_hvg, layer="counts", batch_key="hvg_batch", span=0.3)
except ValueError as e:   # loess near-singularity in a small batch
    print("[HVG] per-sample loess failed:", e, "-> falling back to batch_key=study", flush=True)
    HVG_BATCH_USED = "study"
    sc.pp.highly_variable_genes(hv_in, flavor="seurat_v3", n_top_genes=args.n_hvg, layer="counts", batch_key="study", span=0.3)
print("[HVG] batch key used:", HVG_BATCH_USED, "; n batches:", hv_in.obs[HVG_BATCH_USED].nunique(), flush=True)
adata.var["highly_variable"] = False
adata.var.loc[hv_in.var_names[hv_in.var["highly_variable"]], "highly_variable"] = True
for c in ["highly_variable_rank", "highly_variable_nbatches", "variances_norm"]:
    adata.var[c] = np.nan; adata.var.loc[hv_in.var_names, c] = hv_in.var[c].values
del hv_in
print("HVGs:", int(adata.var["highly_variable"].sum()), "of", int(shared.sum()), "shared genes; technical excluded:", int((shared & technical).sum()))
adata.var.loc[adata.var["highly_variable"]].sort_values("highly_variable_rank").to_csv(TAB / "hvg_list.csv")

# ---------------- cell cycle (score only) ----------------
cc = pd.read_csv(OUT / "scripts/cell_cycle_genes_tirosh2016.csv")
s_genes = [g for g in cc.loc[cc.phase == "S", "gene"] if g in adata.var_names]
g2m = [g for g in cc.loc[cc.phase == "G2M", "gene"] if g in adata.var_names]
sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m, random_state=SEED)

# ---------------- PCA on scaled HVGs (clip 10), stage 4 ----------------
hv = adata[:, adata.var["highly_variable"]].copy()
hv.X = hv.layers["lognorm"]
sc.pp.scale(hv, max_value=10)
sc.tl.pca(hv, n_comps=N_PCS, svd_solver="arpack", random_state=SEED)
adata.obsm["X_pca"] = hv.obsm["X_pca"]; adata.uns["pca"] = hv.uns["pca"]; adata.varm["PCs"] = np.zeros((adata.n_vars, N_PCS))
adata.varm["PCs"][adata.var["highly_variable"].values] = hv.varm["PCs"]
del hv
fig, ax = plt.subplots(figsize=(6, 4)); ax.plot(np.arange(1, N_PCS + 1), adata.uns["pca"]["variance_ratio"], "o-", ms=3)
ax.set_yscale("log"); ax.set_xlabel("PC"); ax.set_ylabel("variance ratio"); fig.tight_layout(); fig.savefig(FIG / "pca_variance_ratio.png", dpi=120); plt.close(fig)
pcs = pd.DataFrame(adata.obsm["X_pca"][:, :10], index=adata.obs_names, columns=[f"PC{i+1}" for i in range(10)])
cov = adata.obs[["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "pct_counts_in_top_20_genes", "S_score", "G2M_score", "decontX_contamination", "scDblFinder_score"]].astype(float)
pcs.join(cov).corr(method="spearman").loc[pcs.columns, cov.columns].round(2).to_csv(TAB / "pc_vs_qc_spearman.csv")
# R2 of study / sample on each PC (batch diagnostics)
r2 = {}
for key in ["study", "sample", "region_group", "chemistry", "ad_pathology_stage"]:
    g = adata.obs[key].astype(str).values
    r2[key] = [pd.Series(pcs[c].values).groupby(g).transform("mean").var() / pcs[c].var() for c in pcs.columns]
pd.DataFrame(r2, index=pcs.columns).round(3).to_csv(TAB / "pc_variance_explained_by_covariates.csv")

sc.pp.neighbors(adata, n_neighbors=K, n_pcs=N_PCS_USE, use_rep="X_pca", random_state=SEED, key_added="unint")
for r in (0.2, 0.5, 1.0):
    sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2, directed=False, key_added=f"leiden_unint_r{r}",
                 random_state=SEED, neighbors_key="unint")
sc.tl.umap(adata, min_dist=0.5, random_state=SEED, neighbors_key="unint")
adata.obsm["X_umap_unint"] = adata.obsm.pop("X_umap")

# ---------------- diagnostics: is there a batch effect? ----------------
o = adata.obs
idx = np.random.default_rng(SEED).permutation(adata.n_obs)          # random plotting order (no study drawn on top)
plot = adata[idx]
for keys, name in [(["study", "region_group", "chemistry", "enrichment"], "batch_covariates"),
                   (["ad_pathology_stage", "diagnosis", "sex", "author_cell_type"], "biology_covariates"),
                   (["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "decontX_contamination", "scDblFinder_score", "S_score"], "qc_covariates"),
                   (["leiden_unint_r0.2", "leiden_unint_r0.5", "leiden_unint_r1.0"], "leiden")]:
    sc.pl.embedding(plot, basis="X_umap_unint", color=keys, ncols=2, size=1, frameon=False, show=False,
                    legend_fontsize=6, save=f"_unint_{name}.png")
# canonical lineage markers [PRIOR-KNOWLEDGE] for a first look
MK = {"Exc": ["SLC17A7", "SATB2"], "Inh": ["GAD1", "GAD2"], "Ast": ["AQP4", "GFAP", "SLC1A2"], "Oli": ["MBP", "PLP1", "MOBP"],
      "OPC": ["PDGFRA", "VCAN"], "Mic": ["CX3CR1", "P2RY12", "CSF1R"], "End": ["CLDN5", "FLT1"], "Mural": ["PDGFRB", "RGS5", "ACTA2"],
      "Fib": ["DCN", "COL1A2"], "T": ["CD3E", "CD2"], "PVM": ["MRC1", "F13A1"]}
MK = {k: [g for g in v if g in adata.var_names] for k, v in MK.items()}
sc.pl.dotplot(adata, MK, groupby="leiden_unint_r0.5", layer="lognorm", standard_scale="var", show=False, save="unint_r0.5_lineage_markers.png")
for r in ("0.2", "0.5", "1.0"):
    ct = pd.crosstab(o[f"leiden_unint_r{r}"], o["study"])
    ct.to_csv(TAB / f"crosstab_leiden_unint_r{r}_x_study.csv")
    (ct.div(ct.sum(1), axis=0) * 100).round(1).to_csv(TAB / f"crosstab_leiden_unint_r{r}_x_study_rowpct.csv")
ct = pd.crosstab(o["leiden_unint_r0.5"], o["study"]); frac = ct.div(ct.sum(1), axis=0)
# expected share of each study if clusters were study-agnostic, given that study cell numbers differ
expected = ct.sum(0) / ct.sum().sum()
dom = pd.DataFrame({"n_cells": ct.sum(1), "top_study": frac.idxmax(1), "top_study_frac": frac.max(1).round(3),
                    "n_studies_ge5pct": (frac >= 0.05).sum(1)})
dom.to_csv(TAB / "unint_r0.5_cluster_study_dominance.csv"); print(dom.to_string()); print("expected study shares:\n", expected.round(3).to_string())
# local batch mixing: fraction of each cell kNN (unint graph) from the same study, vs expectation
conn = adata.obsp["unint_distances"].tocsr(); st = o["study"].astype(str).values
same = np.array([np.mean(st[conn.indices[conn.indptr[i]:conn.indptr[i + 1]]] == st[i]) for i in range(adata.n_obs)])
adata.obs["knn_same_study_frac_unint"] = same
mix = pd.DataFrame({"mean_same_study_neighbours": pd.Series(same).groupby(st).mean(), "expected_if_mixed": expected})
mix.to_csv(TAB / "unint_knn_same_study_fraction.csv"); print(mix.round(3).to_string())

for c in adata.obs.columns:
    if adata.obs[c].dtype == object:
        adata.obs[c] = adata.obs[c].astype(str).astype("category")
adata.uns["stage34_params"] = {"mt_floor": args.mt_floor, "n_hvg": args.n_hvg, "hvg_flavor": "seurat_v3", "hvg_batch_key": HVG_BATCH_USED + " (samples < 300 cells pooled per study for HVG only)",
                               "hvg_gene_universe": "genes measured in all 6 studies, minus MT/RP/HB/MALAT1/NEAT1/sex-chromosome genes",
                               "scale_max_value": 10, "n_pcs": N_PCS, "n_pcs_used": N_PCS_USE, "k": K, "seed": SEED, "min_cells_per_gene": MIN_CELLS_PER_GENE}
adata.X = adata.layers["counts"].copy()       # X = raw counts in the saved object; lognorm in layers
adata.write_h5ad(OBJF, compression="gzip")
print("DONE", adata.shape)
