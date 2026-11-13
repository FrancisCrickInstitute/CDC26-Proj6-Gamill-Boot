"""Stage 5b/4: neighbours, Leiden sweep and UMAP on the chosen integrated embedding; per-cluster QC overlays.
Usage: python 05b_graph_clusters.py --rep X_scVI [--exclude-clusters-file path] [--tag pass1]
In : objects/03_04/03_04_unintegrated.h5ad + objects/05_integration/05_embeddings_only.h5ad
Out: objects/05_integration/05b_<tag>.h5ad, tables/05_integration/<tag>_*, figures/05_integration/<tag>_*
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib; matplotlib.use("Agg")

p = argparse.ArgumentParser(); p.add_argument("--rep", default="X_scVI"); p.add_argument("--tag", default="pass1")
p.add_argument("--remove-cells-file", default=None, help="csv with column cell: cells to drop (doublet / low-quality clusters)")
p.add_argument("--smoketest", action="store_true")
args = p.parse_args()
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
FIG = OUT / "figures/05_integration"; TAB = OUT / "tables/05_integration"; OBJ = OUT / "objects/05_integration"
INP = OUT / "objects/03_04/03_04_unintegrated.h5ad"; EMB = OBJ / "05_embeddings_only.h5ad"
if args.smoketest:
    FIG = TAB = OBJ = OUT / "logs/smoketest/05b"; OBJ.mkdir(parents=True, exist_ok=True)
    INP = OUT / "logs/smoketest/smoketest_03_04.h5ad"; EMB = OUT / "logs/smoketest/05/05_embeddings_only.h5ad"
import os; sc.settings.n_jobs = len(os.sched_getaffinity(0))
sc.settings.figdir = FIG; SEED = 0; K = 15; RES = (0.2, 0.5, 1.0, 1.5, 2.0)
adata = ad.read_h5ad(INP)
emb = ad.read_h5ad(EMB)
assert (emb.obs_names == adata.obs_names).all()
for k in emb.obsm: adata.obsm[k] = emb.obsm[k]
adata.obs["coarse_firstpass"] = emb.obs["coarse_firstpass"].values
adata.uns["integration_scib"] = emb.uns.get("integration_scib", {})
if args.remove_cells_file:
    rm = set(pd.read_csv(args.remove_cells_file)["cell"])
    print("removing", len(rm), "cells listed in", args.remove_cells_file)
    adata = adata[~adata.obs_names.isin(rm)].copy()
sc.pp.neighbors(adata, n_neighbors=K, use_rep=args.rep, random_state=SEED)
for r in RES:
    sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2, directed=False, key_added=f"leiden_int_r{r}", random_state=SEED)
sc.tl.umap(adata, min_dist=0.5, random_state=SEED)
o = adata.obs
idx = np.random.default_rng(SEED).permutation(adata.n_obs); plot = adata[idx]
for keys, name in [(["study", "region_group", "chemistry", "enrichment"], "batch"),
                   (["ad_pathology_stage", "diagnosis", "sex", "coarse_firstpass"], "biology"),
                   (["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "decontX_contamination", "scDblFinder_score", "S_score"], "qc"),
                   ([f"leiden_int_r{r}" for r in RES[:3]], "leiden")]:
    sc.pl.umap(plot, color=keys, ncols=2, size=1, frameon=False, show=False, legend_fontsize=6, save=f"_{args.tag}_{name}.png")
sc.pl.umap(plot, color="author_cell_type", size=1, frameon=False, show=False, legend_fontsize=5, save=f"_{args.tag}_author_labels_traceability.png")
# per-study panels to show each study maps onto the shared manifold
for g in sorted(o["study"].unique()):
    plot.obs[f"is_{g}"] = pd.Categorical(np.where(plot.obs["study"] == g, g, "other"), categories=["other", g])
sc.pl.umap(plot, color=[f"is_{g}" for g in sorted(o["study"].unique())], ncols=3, size=1, frameon=False, show=False,
           palette=["#dddddd", "#c0392b"], save=f"_{args.tag}_per_study.png")
# mixing after integration
conn = adata.obsp["distances"].tocsr(); st = o["study"].astype(str).values
same = np.array([np.mean(st[conn.indices[conn.indptr[i]:conn.indptr[i + 1]]] == st[i]) for i in range(adata.n_obs)])
adata.obs["knn_same_study_frac_int"] = same
exp = o["study"].value_counts(normalize=True)
pd.DataFrame({"same_study_neighbours_int": pd.Series(same).groupby(st).mean(),
              "same_study_neighbours_unint": o.groupby("study", observed=True)["knn_same_study_frac_unint"].mean(),
              "expected_if_fully_mixed": exp}).round(3).to_csv(TAB / f"{args.tag}_knn_same_study_fraction.csv")
# per-cluster QC summary (find doublet / low-quality clusters)
for r in RES:
    key = f"leiden_int_r{r}"
    g = o.groupby(key, observed=True)
    q = pd.DataFrame({"n_cells": g.size(), "median_genes": g["n_genes_by_counts"].median(), "median_counts": g["total_counts"].median(),
                      "median_pct_mt": g["pct_counts_mt"].median().round(2), "mean_doublet_score": g["scDblFinder_score"].mean().round(3),
                      "pct_called_doublet": g["scDblFinder_class"].apply(lambda x: 100 * (x.astype(str) == "doublet").mean()).round(1),
                      "median_decontX": g["decontX_contamination"].median().round(3), "n_studies_ge20cells": g["study"].apply(lambda x: (x.value_counts() >= 20).sum()),
                      "n_samples_ge10cells": g["sample"].apply(lambda x: (x.value_counts() >= 10).sum()),
                      "top_study_frac": g["study"].apply(lambda x: x.value_counts(normalize=True).iloc[0]).round(3),
                      "firstpass_majority": g["coarse_firstpass"].agg(lambda x: x.value_counts().index[0])})
    q.to_csv(TAB / f"{args.tag}_cluster_qc_{key}.csv")
    pd.crosstab(o[key], o["study"]).to_csv(TAB / f"{args.tag}_crosstab_{key}_x_study.csv")
    pd.crosstab(o[key], o["author_cell_type"].astype(str) + " [" + o["study"].astype(str) + "]").to_csv(TAB / f"{args.tag}_crosstab_{key}_x_author_label.csv")
print(pd.read_csv(TAB / f"{args.tag}_cluster_qc_leiden_int_r1.0.csv").to_string())
for c in adata.obs.columns:
    if adata.obs[c].dtype == object: adata.obs[c] = adata.obs[c].astype(str).astype("category")
adata.uns["graph_params"] = {"rep": args.rep, "k": K, "resolutions": list(RES), "umap_min_dist": 0.5, "seed": SEED}
adata.write_h5ad(OBJ / f"05b_{args.tag}.h5ad", compression="gzip")
print("DONE", adata.shape)
