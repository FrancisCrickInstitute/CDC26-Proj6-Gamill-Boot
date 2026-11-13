"""Stage 6b: apply the manually curated cluster -> label map, hierarchy + Cell Ontology, stability check, final figures/tables/object.
Then (separately, clearly labelled) a POST-HOC concordance check against the held-out author labels.
Args: [1] input h5ad (objects/), [2] cluster key, [3] curated map csv (tables/; columns cluster,cell_type,cell_subtype,evidence)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.metrics import adjusted_rand_score

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
INP, CK, MAP = sys.argv[1], sys.argv[2], sys.argv[3]
OBJ, TAB = OUT / "objects", OUT / "tables"
FIG = OUT / "figures" / "06_final_annotation"; FIG.mkdir(parents=True, exist_ok=True)
sc.settings.figdir = FIG; SEED = 0
a = ad.read_h5ad(OBJ / INP)
a.X = a.layers["lognorm"].copy()

# ---------------- apply curated map ----------------
m = pd.read_csv(TAB / MAP, dtype=str).set_index("cluster")
cl = a.obs[CK].astype(str)
assert set(cl.unique()) <= set(m.index), "unmapped clusters: " + str(set(cl.unique()) - set(m.index))
a.obs["cell_type"] = cl.map(m["cell_type"]).values
a.obs["cell_subtype"] = cl.map(m["cell_subtype"]).values
drop = a.obs["cell_type"].isin(["REMOVE"])
print("nuclei in clusters marked REMOVE:", int(drop.sum()))
if drop.any():
    a.obs.loc[drop, ["sample", CK]].to_csv(TAB / "06_removed_at_annotation.csv")
    a = a[~drop.values].copy()
CLASS = {"Exc": "Neuron", "Inh": "Neuron", "Ast": "Glia", "Oli": "Glia", "OPC": "Glia", "Mic": "Glia (immune)",
         "Endo": "Vascular", "Mural/VLMC": "Vascular"}
# [PRIOR-KNOWLEDGE] Cell Ontology terms
CL_ID = {"Exc": "CL:0000679 glutamatergic neuron", "Inh": "CL:0000617 GABAergic neuron", "Ast": "CL:0000127 astrocyte",
         "Oli": "CL:0000128 oligodendrocyte", "OPC": "CL:0002453 oligodendrocyte precursor cell", "Mic": "CL:0000129 microglial cell",
         "Endo": "CL:0000115 endothelial cell", "Mural/VLMC": "CL:0000669 pericyte; CL:4023051 vascular leptomeningeal cell"}
a.obs["cell_class"] = a.obs["cell_type"].map(CLASS).fillna("Unknown")
a.obs["cell_ontology"] = a.obs["cell_type"].map(CL_ID).fillna("")
order_ct = [c for c in ["Exc", "Inh", "Ast", "Oli", "OPC", "Mic", "Endo", "Mural/VLMC"] if c in set(a.obs["cell_type"])]
a.obs["cell_type"] = pd.Categorical(a.obs["cell_type"], categories=order_ct + sorted(set(a.obs["cell_type"]) - set(order_ct)))
st2ct = a.obs.groupby(a.obs["cell_subtype"].astype(str))["cell_type"].agg(lambda x: str(x.iloc[0]))
ct_rank = {c: i for i, c in enumerate(list(a.obs["cell_type"].cat.categories))}
sub_order = sorted(st2ct.index, key=lambda s: (ct_rank.get(st2ct[s], 99), s))
a.obs["cell_subtype"] = pd.Categorical(a.obs["cell_subtype"], categories=sub_order)
a.obs["cl_id"] = a.obs[CK].astype(str)

# ---------------- stability: Leiden at the chosen resolution with other seeds (ARI) ----------------
res = float(CK.split("_r")[-1]); nk = "nn_harmony" if "nn_harmony" in a.uns else None
if nk:
    sc.pp.neighbors(a, n_neighbors=15, n_pcs=30, use_rep="X_pca_harmony", random_state=SEED, key_added="nn_final")
    sc.tl.leiden(a, resolution=res, flavor="igraph", n_iterations=2, directed=False, neighbors_key="nn_final", key_added="leiden_final_seed0", random_state=0)
    stab = []
    for s in (1, 2, 3):
        sc.tl.leiden(a, resolution=res, flavor="igraph", n_iterations=2, directed=False, neighbors_key="nn_final", key_added="tmp_seed", random_state=s)
        ari_cl = adjusted_rand_score(a.obs["leiden_final_seed0"], a.obs["tmp_seed"])
        # label-level stability: majority label of each new cluster vs assigned label
        maj = a.obs.groupby("tmp_seed", observed=True)["cell_subtype"].agg(lambda x: x.value_counts().index[0])
        agree = (a.obs["tmp_seed"].map(maj).astype(str) == a.obs["cell_subtype"].astype(str)).mean()
        stab.append({"seed": s, "ARI_vs_seed0": round(ari_cl, 3), "n_clusters": a.obs["tmp_seed"].nunique(), "subtype_label_agreement": round(agree, 3)})
    del a.obs["tmp_seed"]
    pd.DataFrame(stab).to_csv(TAB / "06_cluster_stability_seeds.csv", index=False); print(pd.DataFrame(stab))
    # resolution consistency: how cleanly do r0.5/r2.0 clusters nest into the final cell_type labels
    rows = []
    for r in (0.2, 0.5, 2.0):
        k = "leiden_harmony_r" + str(r)
        if k in a.obs:
            ct = pd.crosstab(a.obs[k], a.obs["cell_type"]); rows.append({"res": r, "n_clusters": ct.shape[0], "purity_vs_cell_type": round((ct.max(1).sum() / ct.values.sum()), 4)})
    pd.DataFrame(rows).to_csv(TAB / "06_resolution_purity_vs_cell_type.csv", index=False); print(pd.DataFrame(rows))

# ---------------- tables ----------------
mk = pd.read_csv(sorted(TAB.glob("05a_cluster_markers_top50_pass2*.csv"))[-1]) if list(TAB.glob("05a_cluster_markers_top50_pass2*.csv")) else None
cmap = a.obs.groupby("cl_id", observed=True).agg(n=("sample", "size"), cell_class=("cell_class", "first"), cell_type=("cell_type", "first"),
        cell_subtype=("cell_subtype", "first"), cell_ontology=("cell_ontology", "first"), n_donors_ge10=("sample", lambda x: int((x.value_counts() >= 10).sum())))
cmap["evidence"] = m["evidence"].reindex(cmap.index).values
if mk is not None:
    mk["cluster"] = mk["cluster"].astype(str)
    cmap["top_ranked_genes(ranking only)"] = mk.groupby("cluster")["names"].apply(lambda s: ",".join(s.head(10))).reindex(cmap.index).values
cmap.to_csv(TAB / "06_cluster_to_label_map_final.csv"); print(cmap.to_string())
for lev in ["cell_type", "cell_subtype"]:
    ct = pd.crosstab(a.obs["sample"], a.obs[lev]); ct.to_csv(TAB / ("06_nuclei_per_sample_by_" + lev + ".csv"))
    ct.div(ct.sum(1), axis=0).round(4).to_csv(TAB / ("06_proportion_per_sample_by_" + lev + ".csv"))
ss = pd.read_csv(TAB / "sample_sheet.csv").set_index("sample")
flow = pd.DataFrame({"loaded": ss["n_nuclei"]})
q = pd.read_csv(TAB / "02b_cells_per_sample_qc_doublets.csv").set_index("sample")
f2 = pd.read_csv(sorted(TAB.glob("03_cells_per_sample_after_filter_pass2.csv"))[0]).set_index("sample").iloc[:, 0]
flow["scDblFinder_doublets"] = q["scDblFinder_doublet"]; flow["after_doublet_and_nonmito_QC"] = pd.read_csv(TAB / "03_cells_per_sample_after_filter_pass1.csv").set_index("sample").iloc[:, 0]
flow["after_artefact_cluster_removal(pass2)"] = f2; flow["final_annotated"] = a.obs["sample"].value_counts().reindex(flow.index)
flow["condition"] = ss["condition"]; flow.to_csv(TAB / "06_nuclei_flow_per_sample.csv"); print(flow.to_string()); print(flow.sum(numeric_only=True))

# ---------------- figures ----------------
MARK = {"Neuron": ["SNAP25", "RBFOX3"], "Exc": ["SLC17A7", "SATB2"], "L2-3": ["CUX2"], "L4-5": ["RORB"], "L5-6": ["FEZF2", "THEMIS", "TLE4"],
        "Inh": ["GAD1", "GAD2"], "PVALB": ["PVALB"], "SST": ["SST"], "VIP": ["VIP"], "LAMP5": ["LAMP5"], "ADARB2": ["ADARB2"],
        "Ast": ["AQP4", "GFAP", "SLC1A2"], "Oli": ["MOBP", "PLP1", "ST18"], "OPC": ["PDGFRA", "VCAN"], "Mic": ["CSF1R", "P2RY12", "CD74"],
        "Endo": ["CLDN5", "FLT1"], "Mural/VLMC": ["PDGFRB", "DCN", "COL1A2"]}
MARK = {k: [g for g in v if g in a.var_names] for k, v in MARK.items()}
sc.pl.dotplot(a, MARK, groupby="cell_subtype", standard_scale="var", save="_canonical_markers_by_subtype.png", show=False)
sc.pl.dotplot(a, MARK, groupby="cell_type", standard_scale="var", save="_canonical_markers_by_cell_type.png", show=False)
sc.pl.dotplot(a, MARK, groupby=CK, standard_scale="var", save="_canonical_markers_by_cluster.png", show=False)
sc.pl.umap(a, color=["cell_type"], frameon=False, size=1, legend_loc="on data", legend_fontsize=8, save="_cell_type.png", show=False, title="cell_type (Harmony UMAP; display only)")
sc.pl.umap(a, color=["cell_subtype"], frameon=False, size=1, legend_loc="on data", legend_fontsize=5, save="_cell_subtype.png", show=False)
sc.pl.umap(a, color=["sample", "condition", "apoe", "trem2"], ncols=2, frameon=False, size=1, save="_metadata.png", show=False)
sc.pl.umap(a, color=["log1p_total_counts", "pct_counts_mt", "doublet_score", "qcflag_pct_counts_mt"], ncols=2, frameon=False, size=1, save="_qc.png", show=False)
prop = pd.crosstab(a.obs["sample"], a.obs["cell_type"], normalize="index")
prop.index = [s + " (" + str(ss.loc[s, "condition"]) + ")" for s in prop.index]
prop = prop.loc[sorted(prop.index, key=lambda x: (x.split("(")[1], x))]
fig, ax = plt.subplots(figsize=(11, 5)); prop.plot.bar(stacked=True, ax=ax, colormap="tab10", width=0.85)
ax.set_ylabel("fraction of nuclei"); ax.set_title("Cell-type composition per donor (descriptive; not a DA test)"); ax.legend(bbox_to_anchor=(1.01, 1), fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "composition_per_sample_cell_type.png", dpi=130); plt.close(fig)
sc.tl.rank_genes_groups(a, "cell_subtype", method="wilcoxon", layer="lognorm", use_raw=False, pts=True, key_added="rgg_subtype")
sc.get.rank_genes_groups_df(a, group=None, key="rgg_subtype").groupby("group", observed=True).head(30).to_csv(TAB / "06_markers_top30_by_cell_subtype_ranking_only.csv", index=False)
sc.pl.rank_genes_groups_dotplot(a, key="rgg_subtype", n_genes=3, standard_scale="var", save="_top3_ranked_genes_by_subtype.png", show=False)

# ---------------- final object ----------------
for k in ["rgg_subtype"]:
    a.uns.pop(k, None)
a.uns["annotation"] = {"cluster_key": CK, "map": MAP, "levels": ["cell_class", "cell_type", "cell_subtype"],
                       "note": "labels are cluster-level manual curation from canonical markers [prior knowledge] + CellTypist PFC/MTG references"}
a.write_h5ad(OBJ / "GSE243292_final_annotated.h5ad", compression="gzip")
print("WROTE final object", a.shape)

# ---------------- POST-HOC concordance with held-out author labels (NOT used for any decision above) ----------------
held = pd.read_csv(TAB / "heldout_author_labels_DO_NOT_USE_for_analysis.csv", index_col=0)
au = held["final_celltype_authors"].reindex(a.obs_names)
ct = pd.crosstab(a.obs["cell_type"], au.values, rownames=["this_analysis"], colnames=["authors_final_celltype"])
ct.to_csv(TAB / "07_POSTHOC_concordance_vs_author_labels.csv"); print("POST-HOC concordance (counts):"); print(ct.to_string())
mp = {"Exc": "Ex", "Inh": "In", "Ast": "Ast", "Oli": "Oli", "OPC": "Opc", "Mic": "Mic", "Endo": "End"}
ours = a.obs["cell_type"].astype(str).map(mp)
ok = ours.notna() & au.notna()
print("POST-HOC agreement on shared major types:", round(float((ours[ok] == au[ok]).mean()), 4), "on", int(ok.sum()), "nuclei; ARI",
      round(adjusted_rand_score(a.obs["cell_type"].astype(str)[au.notna()], au[au.notna()]), 4))
fig, ax = plt.subplots(figsize=(7, 5)); sns.heatmap(ct.div(ct.sum(1), axis=0), annot=True, fmt=".2f", cmap="Blues", ax=ax)
ax.set_title("POST-HOC: row-normalised overlap with held-out author labels"); fig.tight_layout(); fig.savefig(FIG / "POSTHOC_concordance_author_labels.png", dpi=130); plt.close(fig)
print("DONE")
