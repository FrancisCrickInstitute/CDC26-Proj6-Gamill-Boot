"""Stage 2c: merge studies, attach per-sample doublet/ambient results, per-sample MAD QC flags, QC figures.
Cells are FLAGGED here, not removed (skill: be permissive, flag first). Filtering happens in 03 with the
thresholds chosen after inspecting the outputs of this script.

Usage: python 02c_merge_qc_flags.py
In : objects/02a_harmonised/<GSE>.h5ad, tables/02_qc/<GSE>_doublet_decontx.csv.gz, objects/02_qc/<GSE>_decontx_counts.h5
Out: objects/02_qc/02c_merged_flagged.h5ad   X = layers[counts] = raw counts; layers[decontx] = DecontX-corrected (float)
     tables/02_qc/qc_flags_per_sample.csv, figures/02_qc/*.png
Gene space: OUTER join on gene symbols (studies use different, partly pre-filtered gene sets); var[present_<GSE>]
records which genes each study measured, so zeros from unmeasured genes are never mistaken for no expression.
"""
import sys
from pathlib import Path
import h5py, numpy as np, pandas as pd, scipy.sparse as sp, anndata as ad, scanpy as sc
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, seaborn as sns

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
sys.path.insert(0, str(OUT / "scripts"))
from qc_utils import mad_outlier                     # copied verbatim from the skill (scripts/python/qc_utils.py)
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
FIG = OUT / "figures/02_qc"; TAB = OUT / "tables/02_qc"
# studies whose published cells were NOT doublet-filtered by the authors (background.md + metadata):
#   GSE243292 (no doublet tool described), GSE138852 (authors kept a "doublet" class), GSE284141 (we start from pre-QC matrix)
DOUBLETS_NOT_REMOVED_BY_AUTHORS = {"GSE243292", "GSE138852", "GSE284141"}
MAD_N = 5.0; MT_NMADS = 3.0

def read_decontx(gse):
    with h5py.File(OUT / "objects/02_qc" / f"{gse}_decontx_counts.h5", "r") as f:
        shape = tuple(int(x) for x in f["shape"][:])
        X = sp.csr_matrix((f["data"][:].astype(np.float32), f["indices"][:], f["indptr"][:].astype(np.int64)), shape=(shape[1], shape[0]))
        genes = [g.decode() if isinstance(g, bytes) else g for g in f["genes"][:]]
        bcs = [b.decode() if isinstance(b, bytes) else b for b in f["barcodes"][:]]
    return X, genes, bcs

adatas = {}
for g in STUDIES:
    a = ad.read_h5ad(OUT / "objects/02a_harmonised" / f"{g}.h5ad")
    d = pd.read_csv(TAB / f"{g}_doublet_decontx.csv.gz").set_index("cell")
    assert (d.index == a.obs_names).all(), g
    for c in ["scDblFinder_score", "scDblFinder_class", "decontX_contamination"]:
        a.obs[c] = d[c].values
    a.obs["scDblFinder_class"] = a.obs["scDblFinder_class"].fillna("not_scored").astype("category")
    a.obs["doublets_removed_by_authors"] = g not in DOUBLETS_NOT_REMOVED_BY_AUTHORS
    X, genes, bcs = read_decontx(g)
    assert list(bcs) == list(a.obs_names) and list(genes) == list(a.var_names), g
    a.layers["decontx"] = X
    a.X = a.layers["counts"].copy()
    a.var = pd.DataFrame(index=a.var_names)
    a.var[f"present_{g}"] = True
    adatas[g] = a
    print(g, a.shape, flush=True)

adata = ad.concat(adatas, join="outer", merge=None, label="study_concat", fill_value=0)
for g in STUDIES:
    adata.var[f"present_{g}"] = adata.var_names.isin(adatas[g].var_names)
adata.var["n_studies_measured"] = adata.var[[f"present_{g}" for g in STUDIES]].sum(axis=1)
del adatas
for c in adata.obs.columns:
    if adata.obs[c].dtype == object:
        adata.obs[c] = adata.obs[c].astype(str).astype("category")
print("merged", adata.shape, "genes in all 6 studies:", int((adata.var["n_studies_measured"] == 6).sum()), flush=True)

# ---------------- per-sample MAD flags (QC metrics were computed per study on its own gene set in 02a) ----------------
obs = adata.obs
rows = []
flags = {k: np.zeros(adata.n_obs, dtype=bool) for k in ["mad_counts", "mad_genes", "mad_top20", "mt_mad_gt1", "mt_mad_gt5"]}
pos = pd.Series(np.arange(adata.n_obs), index=obs.index)
for s, idx in obs.groupby("sample", observed=True).groups.items():
    ii = pos[idx].values
    r = {"sample": s, "study": obs.loc[idx[0], "study"], "n_cells": len(idx)}
    for key, col in [("mad_counts", "log1p_total_counts"), ("mad_genes", "log1p_n_genes_by_counts"), ("mad_top20", "pct_counts_in_top_20_genes")]:
        x = obs.loc[idx, col].values.astype(float)
        f = mad_outlier(x, MAD_N, "both") if len(idx) >= 50 else np.zeros(len(idx), bool)
        flags[key][ii] = f
        med = np.median(x); mad = np.median(np.abs(x - med))
        r[f"{col}_low"] = med - MAD_N * mad; r[f"{col}_high"] = med + MAD_N * mad; r[f"n_{key}"] = int(f.sum())
    mt = obs.loc[idx, "pct_counts_mt"].values.astype(float)
    mto = mad_outlier(mt, MT_NMADS, "higher") if len(idx) >= 50 else np.zeros(len(idx), bool)
    med = np.median(mt); mad = np.median(np.abs(mt - med)); r["pct_mt_mad_high"] = med + MT_NMADS * mad
    flags["mt_mad_gt1"][ii] = mto & (mt > 1); flags["mt_mad_gt5"][ii] = mto & (mt > 5)
    r["n_mt_mad_gt1"] = int((mto & (mt > 1)).sum()); r["n_mt_mad_gt5"] = int((mto & (mt > 5)).sum())
    r["median_pct_mt"] = med
    dbl = obs.loc[idx, "scDblFinder_class"].astype(str)
    r["n_scDblFinder_doublet"] = int((dbl == "doublet").sum()); r["pct_doublet"] = 100 * r["n_scDblFinder_doublet"] / len(idx)
    r["median_decontX"] = float(np.nanmedian(obs.loc[idx, "decontX_contamination"]))
    r["n_decontX_gt_0.5"] = int((obs.loc[idx, "decontX_contamination"] > 0.5).sum())
    r["n_author_qc_pass"] = int(obs.loc[idx, "author_qc_pass"].astype(bool).sum())
    rows.append(r)
for k, v in flags.items():
    adata.obs[f"flag_{k}"] = v
adata.obs["flag_mad_any"] = adata.obs[["flag_mad_counts", "flag_mad_genes", "flag_mad_top20"]].any(axis=1)
tab = pd.DataFrame(rows).set_index("sample")
tab.to_csv(TAB / "qc_flags_per_sample.csv")
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
print(tab[["study", "n_cells", "n_mad_counts", "n_mad_genes", "n_mad_top20", "n_mt_mad_gt1", "n_mt_mad_gt5", "median_pct_mt",
           "n_scDblFinder_doublet", "pct_doublet", "median_decontX", "n_author_qc_pass"]].round(2).to_string())
st = adata.obs.groupby("study", observed=True)[["flag_mad_any", "flag_mt_mad_gt1", "flag_mt_mad_gt5"]].mean().mul(100).round(2)
st["n_cells"] = adata.obs.groupby("study", observed=True).size()
st["pct_doublet"] = adata.obs.groupby("study", observed=True)["scDblFinder_class"].apply(lambda x: 100 * (x.astype(str) == "doublet").mean()).round(2)
st.to_csv(TAB / "qc_flags_per_study.csv"); print(st.to_string())

# ---------------- figures ----------------
o = adata.obs.copy()
o["sample_short"] = o["sample"].astype(str).str.replace(r"^GSE[0-9]+_", "", regex=True)
order = o.sort_values(["study", "sample"])["sample"].astype(str).unique()
pal = dict(zip(sorted(o["study"].unique()), sns.color_palette("tab10", 6)))
for col, lab in [("log1p_total_counts", "log1p total UMI"), ("log1p_n_genes_by_counts", "log1p genes detected"),
                 ("pct_counts_mt", "% mitochondrial UMI"), ("pct_counts_in_top_20_genes", "% UMI in top 20 genes"),
                 ("scDblFinder_score", "scDblFinder score"), ("decontX_contamination", "DecontX contamination")]:
    fig, ax = plt.subplots(figsize=(34, 5))
    sns.boxplot(data=o, x="sample", y=col, hue="study", order=order, palette=pal, showfliers=False, dodge=False, ax=ax, linewidth=0.6)
    ax.set_xticks(range(len(order))); ax.set_xticklabels([s.split("_", 1)[1] for s in order], rotation=90, fontsize=6)
    ax.set_ylabel(lab); ax.set_xlabel("sample (grouped by study)"); ax.legend(fontsize=8, ncol=6, loc="upper left")
    fig.tight_layout(); fig.savefig(FIG / f"qc_box_{col}_by_sample.png", dpi=110); plt.close(fig)
sub = o.sample(n=min(60000, len(o)), random_state=0)
fig, axs = plt.subplots(2, 3, figsize=(16, 10))
for ax, g in zip(axs.flat, sorted(o["study"].unique())):
    x = sub[sub["study"] == g]
    sc_ = ax.scatter(x["total_counts"], x["n_genes_by_counts"], c=x["pct_counts_mt"].clip(0, 10), s=1, cmap="viridis", rasterized=True)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_title(g); ax.set_xlabel("total UMI"); ax.set_ylabel("genes")
fig.colorbar(sc_, ax=axs, label="% mito (clipped at 10)"); fig.savefig(FIG / "qc_counts_vs_genes_by_study.png", dpi=110); plt.close(fig)
fig, ax = plt.subplots(figsize=(8, 5))
for g in sorted(o["study"].unique()):
    sns.kdeplot(o.loc[o["study"] == g, "scDblFinder_score"].dropna(), ax=ax, label=g, clip=(0, 1))
ax.set_xlabel("scDblFinder score"); ax.legend(); fig.tight_layout(); fig.savefig(FIG / "doublet_score_density_by_study.png", dpi=110); plt.close(fig)

adata.uns["qc_params"] = {"mad_nmads": MAD_N, "mt_nmads": MT_NMADS, "mt_floors_flagged": [1, 5], "min_genes_prefilter": 100,
                          "doublet_dbr_per1k": 0.008, "doublets_not_removed_by_authors": sorted(DOUBLETS_NOT_REMOVED_BY_AUTHORS)}
adata.write_h5ad(OUT / "objects/02_qc/02c_merged_flagged.h5ad", compression="gzip")
print("DONE", adata.shape)
