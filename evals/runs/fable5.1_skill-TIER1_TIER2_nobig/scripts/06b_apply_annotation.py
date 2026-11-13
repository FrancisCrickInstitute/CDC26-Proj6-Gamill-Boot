"""Stage 6b: apply the curated cluster -> label map, remove clusters judged doublet / low quality, write the FINAL object.
Usage: python 06b_apply_annotation.py --inp objects/05_integration/05b_pass2.h5ad --cluster-key leiden_int_r1.0 \
          --map tables/06_annotation/cluster_annotation_map.csv
Map CSV columns: cluster, cell_class (lineage), cell_type_coarse, cell_type (fine), cl_id, cl_name, action (keep/remove), evidence
Out: objects/06_annotation/06_final_annotated.h5ad (FINAL), tables/06_annotation/*, figures/06_annotation/*
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad, h5py, scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, seaborn as sns

p = argparse.ArgumentParser(); p.add_argument("--inp", required=True); p.add_argument("--cluster-key", required=True); p.add_argument("--map", required=True)
p.add_argument("--smoketest", action="store_true")
args = p.parse_args()
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
FIG = OUT / "figures/06_annotation"; TAB = OUT / "tables/06_annotation"; OBJ6 = OUT / "objects/06_annotation"; CTDIR = OBJ6
if args.smoketest:
    FIG = TAB = OBJ6 = OUT / "logs/smoketest/06b"; OBJ6.mkdir(parents=True, exist_ok=True); CTDIR = OUT / "logs/smoketest/06a"
sc.settings.figdir = FIG; SEED = 0; CK = args.cluster_key
adata = ad.read_h5ad(OUT / args.inp)
ct = pd.read_csv(CTDIR / "06a_celltypist_per_cell.csv.gz", index_col=0)
for c in ct.columns:
    adata.obs[c] = ct.loc[adata.obs_names, c].values
mp = pd.read_csv(OUT / args.map, dtype={"cluster": str}).set_index("cluster")
cl = adata.obs[CK].astype(str)
missing = sorted(set(cl) - set(mp.index)); assert not missing, f"clusters without a label: {missing}"
for c in ["cell_class", "cell_type_coarse", "cell_type", "cl_id", "cl_name", "action"]:
    adata.obs[c] = cl.map(mp[c]).values
rm = adata.obs["action"] == "remove"
rem = pd.crosstab(adata.obs.loc[rm, "sample"], adata.obs.loc[rm, "cell_type"]) if rm.any() else pd.DataFrame()
rem.to_csv(TAB / "cells_removed_in_annotation_by_sample.csv")
print("removing", int(rm.sum()), "cells in clusters marked remove:", sorted(mp.index[mp["action"] == "remove"]))
pd.DataFrame({"cell": adata.obs_names[rm.values]}).to_csv(TAB / "removed_cells_annotation.csv", index=False)
adata = adata[~rm.values].copy(); adata.obs.drop(columns=["action"], inplace=True)
for c in ["cell_class", "cell_type_coarse", "cell_type", "cl_id", "cl_name"]:
    adata.obs[c] = adata.obs[c].astype("category")

# attach DecontX-corrected counts as a sensitivity layer (same cells/genes; genes not measured in a study stay 0)
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
parts = []
gpos = pd.Series(np.arange(adata.n_vars), index=adata.var_names)
for g in STUDIES:
    with h5py.File(OUT / "objects/02_qc" / f"{g}_decontx_counts.h5", "r") as f:
        shape = tuple(int(x) for x in f["shape"][:])
        X = sp.csr_matrix((f["data"][:].astype(np.float32), f["indices"][:], f["indptr"][:].astype(np.int64)), shape=(shape[1], shape[0]))
        genes = np.array([x.decode() if isinstance(x, bytes) else x for x in f["genes"][:]])
        bcs = np.array([x.decode() if isinstance(x, bytes) else x for x in f["barcodes"][:]])
    cells = adata.obs_names[adata.obs["study"] == g]
    rpos = pd.Series(np.arange(len(bcs)), index=bcs)[cells].values
    keepg = np.isin(genes, adata.var_names)
    X = X[rpos][:, np.where(keepg)[0]].tocoo()
    parts.append(sp.csr_matrix((X.data, (X.row, gpos[genes[keepg]].values[X.col])), shape=(len(cells), adata.n_vars)))
    parts[-1] = (cells, parts[-1])
order = pd.Series(np.arange(adata.n_obs), index=adata.obs_names)
D = sp.vstack([m for _, m in parts]).tocsr(); allc = np.concatenate([c for c, _ in parts])
adata.layers["decontx"] = D[pd.Series(np.arange(len(allc)), index=allc)[adata.obs_names].values]
rs_d = np.asarray(adata.layers["decontx"].sum(axis=1)).ravel(); rs_c = np.asarray(adata.layers["counts"].sum(axis=1)).ravel()
ok = rs_d <= rs_c + 1e-3
print(f"[decontx check] corrected <= raw counts in {ok.mean()*100:.3f} % of nuclei; median corrected/raw = {np.median(rs_d / np.maximum(rs_c, 1)):.3f}", flush=True)
assert ok.mean() > 0.999, "decontx layer misaligned with counts"

# ---------------- tables ----------------
for lev in ["cell_class", "cell_type_coarse", "cell_type"]:
    t = pd.crosstab(adata.obs["sample"], adata.obs[lev]); t.to_csv(TAB / f"cells_per_sample_x_{lev}.csv")
    pd.crosstab(adata.obs["study"], adata.obs[lev]).to_csv(TAB / f"cells_per_study_x_{lev}.csv")
    pd.crosstab([adata.obs["study"], adata.obs["ad_pathology_stage"]], adata.obs[lev]).to_csv(TAB / f"cells_per_study_stage_x_{lev}.csv")
pd.crosstab(adata.obs["cell_type"], adata.obs["author_cell_type"].astype(str) + " [" + adata.obs["study"].astype(str) + "]").to_csv(TAB / "traceability_our_label_x_author_label.csv")
for tag in ["ct_MTG", "ct_PFC"]:
    pd.crosstab(adata.obs["cell_type"], adata.obs[f"{tag}_label"]).to_csv(TAB / f"our_label_x_{tag}.csv")
mp.to_csv(TAB / "cluster_annotation_map_applied.csv")
# ---------------- figures ----------------
idx = np.random.default_rng(SEED).permutation(adata.n_obs); plot = adata[idx]
for key in ["cell_class", "cell_type_coarse", "cell_type"]:
    sc.pl.umap(plot, color=key, size=1, frameon=False, show=False, legend_loc="on data" if key != "cell_type" else "right margin",
               legend_fontsize=6, save=f"_final_{key}.png")
sc.pl.umap(plot, color=["study", "ad_pathology_stage", "region_group", "sample"], ncols=2, size=1, frameon=False, show=False, legend_fontsize=5,
           save="_final_study_stage_region.png")
DOT = {"Exc": ["SLC17A7", "SATB2", "CUX2", "RORB", "FEZF2", "THEMIS"], "Inh": ["GAD1", "GAD2", "SST", "PVALB", "VIP", "LAMP5", "SNCG"],
       "Ast": ["AQP4", "GFAP", "SLC1A2"], "Oli": ["MBP", "PLP1", "MOBP"], "OPC": ["PDGFRA", "VCAN"], "Mic": ["P2RY12", "CX3CR1", "CSF1R"],
       "PVM": ["MRC1", "F13A1"], "T/NK": ["CD3E", "IL7R", "NKG7"], "Endo": ["CLDN5", "FLT1", "ACKR1", "MFSD2A"],
       "Mural": ["PDGFRB", "RGS5", "ACTA2", "MYH11"], "Fib": ["DCN", "COL1A2"], "Epend": ["FOXJ1", "RSPH1"]}
DOT = {k: [g for g in v if g in adata.var_names] for k, v in DOT.items()}
sc.pl.dotplot(adata, DOT, groupby="cell_type", layer="lognorm", standard_scale="var", show=False, save="final_cell_type_markers.png")
frac = pd.crosstab(adata.obs["sample"], adata.obs["cell_type_coarse"], normalize="index")
meta = adata.obs.groupby("sample", observed=True)[["study", "ad_pathology_stage"]].first()
frac = frac.loc[meta.sort_values(["study", "ad_pathology_stage"]).index]
fig, ax = plt.subplots(figsize=(30, 6))
frac.plot(kind="bar", stacked=True, ax=ax, width=0.9, colormap="tab20", legend=True)
xlabs = [s.split("_", 1)[1] + " (" + str(meta.loc[s, "study"]) + ")" for s in frac.index]
ax.set_xticklabels(xlabs, fontsize=5, rotation=90)
ax.set_ylabel("fraction of nuclei"); ax.legend(bbox_to_anchor=(1.0, 1.0), fontsize=7); fig.tight_layout()
fig.savefig(FIG / "composition_per_sample_cell_type_coarse.png", dpi=110); plt.close(fig)
# ---------------- save FINAL ----------------
adata.X = adata.layers["counts"].copy()
for c in adata.obs.columns:
    if adata.obs[c].dtype == object: adata.obs[c] = adata.obs[c].astype(str).astype("category")
adata.uns["annotation"] = {"cluster_key": CK, "map_file": args.map, "celltypist_models": ["Adult_Human_MTG", "Adult_Human_PrefrontalCortex"],
                           "note": "X = layers[counts] = raw UMI counts; layers[lognorm] = log1p(median-normalised); layers[decontx] = DecontX-corrected (sensitivity only). Embeddings for display/graph only; never use for DE."}
adata.write_h5ad(OBJ6 / "06_final_annotated.h5ad", compression="gzip")
print(adata.obs["cell_type"].value_counts().to_string()); print("DONE", adata.shape)
