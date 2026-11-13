"""Stage 6a: evidence for cluster annotation (skill ref 06).
 - canonical marker dot plot [PRIOR-KNOWLEDGE marker lists, literature]
 - per-cluster marker ranking (Wilcoxon on lognorm; p-values used for RANKING ONLY, double dipping)
 - per-cluster mean module scores for canonical sets
 - CellTypist (PFC, MTG) per-nucleus label distribution per cluster (majority vote at cluster level)
 - QC overlays per cluster (doublet score, counts, mito) to find artefact clusters
Args: [1] input h5ad name in objects/, [2] cluster key, [3] output tag."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib.pyplot as plt, seaborn as sns

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
INP, CK, TAG = sys.argv[1], sys.argv[2], sys.argv[3]
OBJ, TAB = OUT / "objects", OUT / "tables"
FIG = OUT / "figures" / ("05_annotation_" + TAG); FIG.mkdir(parents=True, exist_ok=True)
sc.settings.figdir = FIG; SEED = 0
a = ad.read_h5ad(OBJ / INP)
a.X = a.layers["lognorm"]

# [PRIOR-KNOWLEDGE] canonical human cortex markers (literature; not derived from this dataset)
MARKERS = {
    "Neuron": ["SNAP25", "RBFOX3", "SYT1"],
    "Exc": ["SLC17A7", "SATB2", "CAMK2A"],
    "Exc_L2-3": ["CUX2", "LAMP5"], "Exc_L4": ["RORB"], "Exc_L5-6": ["FEZF2", "BCL11B", "THEMIS", "TLE4", "FOXP2"],
    "Inh": ["GAD1", "GAD2", "SLC32A1"],
    "Inh_sub": ["PVALB", "SST", "VIP", "LAMP5", "ADARB2", "LHX6", "SNCG"],
    "Ast": ["AQP4", "GFAP", "SLC1A2", "GJA1", "ALDH1L1"],
    "Oli": ["MBP", "PLP1", "MOBP", "MOG", "ST18"],
    "OPC": ["PDGFRA", "VCAN", "CSPG4", "OLIG2"],
    "Mic": ["CSF1R", "P2RY12", "CX3CR1", "APBB1IP", "DOCK8"],
    "BAM_Mac": ["MRC1", "LYVE1", "F13A1"],
    "T": ["CD247", "PTPRC", "SKAP1"],
    "Endo": ["CLDN5", "FLT1", "VWF"],
    "Mural": ["PDGFRB", "RGS5", "ACTA2"],
    "Fib_VLMC": ["COL1A2", "DCN", "CEMIP"],
}
MK = {k: [g for g in v if g in a.var_names] for k, v in MARKERS.items()}
print("missing markers:", {k: sorted(set(v) - set(MK[k])) for k, v in MARKERS.items() if set(v) - set(MK[k])})
sc.pl.dotplot(a, MK, groupby=CK, standard_scale="var", save="_canonical_markers.png", show=False)

# module scores (summarised per cluster)
for k, v in MK.items():
    if len(v) >= 1:
        sc.tl.score_genes(a, v, score_name="score_" + k, random_state=SEED)
sc_cols = [c for c in a.obs.columns if c.startswith("score_")]
cl_scores = a.obs.groupby(CK, observed=True)[sc_cols].mean()
cl_scores.to_csv(TAB / ("05a_cluster_mean_module_scores_" + TAG + ".csv"))
fig, ax = plt.subplots(figsize=(10, max(6, 0.3 * len(cl_scores))))
sns.heatmap((cl_scores - cl_scores.mean()) / cl_scores.std(), cmap="RdBu_r", center=0, ax=ax)
ax.set_title("Cluster mean module scores (z across clusters)"); fig.tight_layout(); fig.savefig(FIG / "cluster_module_scores.png", dpi=120); plt.close(fig)

# CellTypist label distributions per cluster
rows = []
for cl, df in a.obs.groupby(CK, observed=True):
    r = {"cluster": cl, "n": len(df)}
    for key in ["ct_pfc", "ct_mtg"]:
        vc = df[key + "_label"].value_counts(normalize=True)
        r[key + "_top"] = vc.index[0]; r[key + "_top_frac"] = round(vc.iloc[0], 3)
        r[key + "_2nd"] = vc.index[1] if len(vc) > 1 else ""; r[key + "_2nd_frac"] = round(vc.iloc[1], 3) if len(vc) > 1 else 0
        r[key + "_median_conf"] = round(df[key + "_conf"].median(), 3)
    r.update({"med_counts": df.total_counts.median(), "med_genes": df.n_genes_by_counts.median(), "med_mt": round(df.pct_counts_mt.median(), 3),
              "mean_dbl_score": round(df.doublet_score.mean(), 3), "frac_mt_flag": round(df.qcflag_pct_counts_mt.mean(), 3), "frac_scrublet": round(df.scrublet_doublet.mean(), 3),
              "n_samples_ge_10cells": int((df["sample"].value_counts() >= 10).sum()), "max_sample_frac": round(df["sample"].value_counts(normalize=True).iloc[0], 3)})
    rows.append(r)
summ = pd.DataFrame(rows).set_index("cluster"); summ.to_csv(TAB / ("05a_cluster_summary_celltypist_qc_" + TAG + ".csv"))
pd.set_option("display.width", 250); print(summ.to_string())

# marker ranking (ranking only)
sc.tl.rank_genes_groups(a, CK, method="wilcoxon", layer="lognorm", use_raw=False, pts=True, key_added="rgg")
sc.tl.filter_rank_genes_groups(a, key="rgg", key_added="rgg_f", min_in_group_fraction=0.25, max_out_group_fraction=0.5, min_fold_change=1)
res = []
for cl in a.obs[CK].cat.categories:
    df = sc.get.rank_genes_groups_df(a, group=cl, key="rgg").head(100)
    pts = a.uns["rgg"]["pts"][cl].reindex(df["names"]).values if "pts" in a.uns["rgg"] else np.nan
    df["pct_in"] = pts; df["cluster"] = cl; res.append(df.head(50))
mk = pd.concat(res); mk.to_csv(TAB / ("05a_cluster_markers_top50_" + TAG + ".csv"), index=False)
top = mk.groupby("cluster", observed=True).head(12).groupby("cluster", observed=True)["names"].apply(lambda s: ",".join(s))
print(top.to_string())
sc.pl.rank_genes_groups_dotplot(a, key="rgg", n_genes=4, standard_scale="var",
                                save="_top_markers_filtered.png", show=False)
basis = "X_umap" if "X_umap" in a.obsm else None
if basis:
    sc.pl.umap(a, color=[CK, "ct_pfc_label", "ct_mtg_label"], ncols=1, frameon=False, size=1, legend_loc="on data", legend_fontsize=5,
               save="_clusters_and_celltypist.png", show=False)
print("DONE")
