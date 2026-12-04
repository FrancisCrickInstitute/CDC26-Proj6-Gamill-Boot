"""Stage 6c: apply the curated cluster -> label map (decided from tables/05_cluster_evidence_leiden_r1.0.csv,
05_top_markers_leiden_r1.0.csv and tables/06b_*; reasoning in actions_reasons_log.txt STEP 6c), then:
 - neuronal subclass = majority CellTypist Adult_Human_MTG subclass (suffix _n stripped) within each leiden_r2.0 cluster,
   among nuclei of the same coarse neuronal class [external reference model]; the fraction is kept as confidence;
 - Cell Ontology IDs for coarse/medium labels [PRIOR-KNOWLEDGE: CL term IDs];
 - ambient-leakage check per study, concordance with held-out author labels, per-sample composition, figures;
 - writes objects/06_annotated.h5ad (final processed object; raw counts in layers[counts]).
Flags: annotation_flag in {ok, low_complexity, stress_high, ambient_high, study_specific_unresolved, doublet_or_mixed, low_quality};
keep_downstream = flag not in {low_quality, doublet_or_mixed, study_specific_unresolved}."""
import os, re, numpy as np, pandas as pd, scanpy as sc, anndata as ad, scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
TT = os.environ["TT"]; OBJ = f"{TT}/objects"; TAB = f"{TT}/tables"; FIG = f"{TT}/figures"; SEED = 0
sc.settings.figdir = FIG
EXC, INH = "Excitatory neuron", "Inhibitory neuron"
# r1.0 cluster -> (coarse, medium, flag); vascular/immune clusters are refined by sub-clusters below
R1 = {}
for c in [3, 4, 5, 7, 8, 9, 10, 26, 28, 30, 33]: R1[c] = (EXC, EXC, "ok")
R1[6] = (EXC, EXC, "low_complexity")
for c in [12, 13, 24, 25]: R1[c] = (INH, INH, "ok")
for c in [14, 22, 23]: R1[c] = ("Neuron (unresolved)", "Neuron FOXP2+/PDE10A+ (GSE303823-specific)", "study_specific_unresolved")
for c in [15, 16, 17, 32]: R1[c] = ("Oligodendrocyte", "Oligodendrocyte", "ok")
R1[18] = ("Oligodendrocyte", "Oligodendrocyte", "stress_high")
R1[19] = ("Astrocyte", "Astrocyte", "ok"); R1[35] = ("Astrocyte", "Astrocyte (GFAP-high)", "ok")
R1[20] = ("Ependymal cell", "Ependymal cell", "ok")
R1[27] = ("OPC", "Oligodendrocyte precursor cell", "ok")
R1[1] = ("Low quality", "Low quality (neuronal ambient, low genes, raised mito/stress)", "low_quality")
R1[0] = ("Endothelial cell", "Endothelial cell", "ok"); R1[2] = ("Mural cell", "Mural cell", "ok")
R1[21] = ("Unresolved", "Mixed vascular/astrocyte (doublet-enriched)", "doublet_or_mixed")
R1[34] = ("Fibroblast/VLMC", "Fibroblast/VLMC", "ok")
R1[11] = ("Microglia", "Microglia", "ok"); R1[29] = ("T cell", "T cell", "ok"); R1[31] = ("Perivascular macrophage", "Perivascular macrophage", "ok")
SUB = {"vascular_0": ("Endothelial cell", "Endothelial cell", "ok"), "vascular_1": ("Endothelial cell", "Endothelial cell", "ok"),
       "vascular_2": ("Endothelial cell", "Endothelial cell", "ok"), "vascular_6": ("Endothelial cell", "Endothelial cell", "ok"),
       "vascular_3": ("Unresolved", "Endothelial-mural doublet/mixed", "doublet_or_mixed"),
       "vascular_8": ("Unresolved", "Vascular-oligodendrocyte doublet/mixed", "doublet_or_mixed"),
       "vascular_10": ("Unresolved", "Endothelial-astrocyte mixed", "doublet_or_mixed"),
       "vascular_11": ("Unresolved", "Ambient/mixed (oligodendrocyte-astrocyte)", "doublet_or_mixed"),
       "vascular_4": ("Fibroblast/VLMC", "Fibroblast/VLMC", "ok"), "vascular_9": ("Fibroblast/VLMC", "Fibroblast/VLMC", "ok"),
       "vascular_5": ("Mural cell", "Mural cell (pericyte/SMC mixed)", "ok"), "vascular_7": ("Pericyte", "Pericyte", "ok"),
       "vascular_12": ("Smooth muscle cell", "Vascular smooth muscle cell", "ok"),
       "immune_0": ("Microglia", "Microglia", "ambient_high"), "immune_1": ("Microglia", "Microglia", "ok"),
       "immune_3": ("Microglia", "Microglia", "ok"), "immune_2": ("Microglia", "Microglia (PVM-like, CD163+/F13A1+)", "ok"),
       "immune_5": ("Perivascular macrophage", "Perivascular macrophage", "ok"),
       "immune_6": ("Perivascular macrophage", "Perivascular macrophage", "ok"),
       "immune_4": ("T cell", "T cell (T/NK not separable)", "ok"), "immune_8": ("T cell", "T cell (T/NK not separable)", "ok"),
       "immune_7": ("Unresolved", "Microglia-oligodendrocyte doublet/mixed", "doublet_or_mixed")}
CL = {"Excitatory neuron": "CL:0000679", "Inhibitory neuron": "CL:0000617", "Neuron (unresolved)": "CL:0000540",
      "Oligodendrocyte": "CL:0000128", "OPC": "CL:0002453", "Astrocyte": "CL:0000127", "Ependymal cell": "CL:0000065",
      "Microglia": "CL:0000129", "Perivascular macrophage": "CL:0000881", "T cell": "CL:0000084",
      "Endothelial cell": "CL:0000115", "Pericyte": "CL:0000669", "Smooth muscle cell": "CL:0000359",
      "Mural cell": "CL:0008034", "Fibroblast/VLMC": "CL:0000057", "Unresolved": "", "Low quality": ""}

adata = ad.read_h5ad(f"{OBJ}/05_integrated.h5ad")
r1 = adata.obs["leiden_r1.0"].astype(int).values
assert set(np.unique(r1)) == set(R1), "r1.0 clusters differ from the curated map"
coarse = np.array([R1[c][0] for c in r1], dtype=object); medium = np.array([R1[c][1] for c in r1], dtype=object)
flag = np.array([R1[c][2] for c in r1], dtype=object)
subcl = pd.Series("", index=adata.obs_names, dtype=object)
for comp in ["vascular", "immune"]:
    s = pd.read_csv(f"{TAB}/06b_subclusters_{comp}.csv.gz").set_index("cell")[f"sub_{comp}"]
    subcl.loc[s.index] = s.values
sv = subcl.values
for k, (c0, m0, f0) in SUB.items():
    ii = sv == k; coarse[ii] = c0; medium[ii] = m0; flag[ii] = f0
unmapped_sub = sorted(set(sv[sv != ""]) - set(SUB)); assert not unmapped_sub, unmapped_sub
adata.obs["subcluster_vascular_immune"] = pd.Categorical(sv)

# neuronal subclass from CellTypist MTG majority per leiden_r2.0 cluster within the same coarse class
mtg = adata.obs["ct_Adult_Human_MTG"].astype(str).str.replace(r"_\d+$", "", regex=True).values
fine = medium.copy(); fine_conf = np.full(adata.n_obs, np.nan)
r2 = adata.obs["leiden_r2.0"].astype(str).values
# [PRIOR-KNOWLEDGE] MTG subclass names that belong to each class; a majority outside the class (small r1.0/r2.0 overlaps) is not used
EXC_SUB = {"L2/3 IT", "L4 IT", "L5 IT", "L6 IT", "L6 IT Car3", "L5 ET", "L5/6 NP", "L6 CT", "L6b"}
INH_SUB = {"Lamp5", "Lamp5 Lhx6", "Pvalb", "Sst", "Sst Chodl", "Vip", "Sncg", "Pax6", "Chandelier"}
rows = []
for cls in [EXC, INH]:
    for c in np.unique(r2[coarse == cls]):
        ii = (r2 == c) & (coarse == cls)
        vc = pd.Series(mtg[ii]).value_counts(normalize=True)
        top = vc.index[0]
        consistent = top in (EXC_SUB if cls == EXC else INH_SUB)
        fine[ii] = top if consistent else cls + " (subclass unassigned)"; fine_conf[ii] = vc.iloc[0] if consistent else np.nan
        rows.append({"class": cls, "leiden_r2.0": c, "n": int(ii.sum()), "subclass": vc.index[0], "frac": round(vc.iloc[0], 3),
                     "second": vc.index[1] if len(vc) > 1 else "", "second_frac": round(vc.iloc[1], 3) if len(vc) > 1 else np.nan})
pd.DataFrame(rows).to_csv(f"{TAB}/06c_neuron_subclass_by_r2.0.csv", index=False)
adata.obs["cell_type_coarse"] = pd.Categorical(coarse); adata.obs["cell_type"] = pd.Categorical(medium)
adata.obs["cell_type_fine"] = pd.Categorical(fine); adata.obs["cell_type_fine_conf"] = fine_conf
adata.obs["cell_type_ontology_id"] = pd.Categorical([CL[c] for c in coarse])
adata.obs["annotation_flag"] = pd.Categorical(flag)
adata.obs["keep_downstream"] = ~pd.Series(flag).isin(["low_quality", "doublet_or_mixed", "study_specific_unresolved"]).values

# cluster -> label map table (r1.0 and sub-clusters)
mp = pd.DataFrame([{"level": "leiden_r1.0", "cluster": c, "coarse": v[0], "label": v[1], "flag": v[2], "CL": CL[v[0]]} for c, v in R1.items()]
                  + [{"level": "subcluster", "cluster": k, "coarse": v[0], "label": v[1], "flag": v[2], "CL": CL[v[0]]} for k, v in SUB.items()])
n1 = adata.obs["leiden_r1.0"].astype(int).value_counts(); ns = pd.Series(sv).value_counts()
mp["n"] = [int(n1.get(c, 0)) if l == "leiden_r1.0" else int(ns.get(c, 0)) for l, c in zip(mp.level, mp.cluster)]
mp.to_csv(f"{TAB}/06c_cluster_label_map.csv", index=False)
summ = adata.obs.groupby(["cell_type_coarse"], observed=True).agg(n=("study", "size"), n_samples=("sample_id", "nunique"),
        n_studies=("study", "nunique"), median_genes=("n_genes_by_counts", "median"), keep=("keep_downstream", "mean"))
summ.to_csv(f"{TAB}/06c_label_summary.csv"); print(summ.to_string())
print(pd.crosstab(adata.obs.cell_type_fine, adata.obs.cell_type_coarse).loc[lambda d: d[[EXC, INH]].sum(1) > 0, [EXC, INH]].to_string())

# ambient leakage per study: detection of other-lineage markers [PRIOR-KNOWLEDGE markers] in confidently labelled nuclei
C = adata.layers["counts"]
def det(g):
    j = adata.var_names.get_loc(g); x = C[:, j]; x = x.toarray().ravel() if sp.issparse(x) else np.asarray(x).ravel(); return x > 0
D = {g: det(g) for g in ["SNAP25", "SYT1", "PLP1", "MBP", "GFAP", "AQP4", "P2RY12", "CSF1R"]}
ok = adata.obs.keep_downstream.values; cc = adata.obs.cell_type_coarse.astype(str).values; st = adata.obs.study.astype(str).values
amb = []
for s in np.unique(st):
    for tgt, genes in [("Oligodendrocyte", ["SNAP25", "SYT1"]), ("Microglia", ["SNAP25", "SYT1"]), (EXC, ["PLP1", "MBP"]),
                       (EXC, ["P2RY12", "CSF1R"]), (INH, ["PLP1", "MBP"]), ("Astrocyte", ["PLP1", "MBP"])]:
        ii = ok & (cc == tgt) & (st == s)
        if ii.sum() < 50: continue
        both = D[genes[0]][ii] & D[genes[1]][ii]
        amb.append({"study": s, "cell_type": tgt, "markers_checked": "+".join(genes), "n": int(ii.sum()), "frac_both_detected": round(float(both.mean()), 4)})
amb = pd.DataFrame(amb); amb.to_csv(f"{TAB}/06c_ambient_leakage_by_study.csv", index=False)
print(amb.pivot_table(index=["cell_type", "markers_checked"], columns="study", values="frac_both_detected").round(3).to_string())

# concordance with held-out author labels (post hoc only; never used to assign labels)
from sklearn.metrics import adjusted_rand_score
conc = []
for s in np.unique(st):
    for col in ["author_cell_type_major", "author_cell_type"]:
        if col not in adata.obs: continue
        a = adata.obs[col].astype(object).where(adata.obs[col].notna(), "nan").astype(str).values  # pandas 3: astype(str) keeps NaN
        ii = (st == s) & ~pd.Series(a).isin(["nan", "", "None", "NA"]).values
        if ii.sum() < 100: continue
        ct = pd.crosstab(pd.Series(cc[ii], name="cell_type_coarse"), pd.Series(a[ii], name=col))
        ct.to_csv(f"{TAB}/06c_concordance_{s}_{col}.csv")
        conc.append({"study": s, "author_column": col, "n": int(ii.sum()), "n_author_labels": int(ct.shape[1]),
                     "ARI": round(adjusted_rand_score(a[ii], cc[ii]), 3)})
conc = pd.DataFrame(conc); conc.to_csv(f"{TAB}/06c_author_concordance_summary.csv", index=False); print(conc.to_string())

# per-sample and per-study composition (counts and proportions), confidently labelled nuclei only
k = adata.obs[ok]
comp = pd.crosstab(k.sample_id, k.cell_type_coarse); comp.to_csv(f"{TAB}/06c_composition_counts_per_sample.csv")
comp.div(comp.sum(1), axis=0).round(4).to_csv(f"{TAB}/06c_composition_props_per_sample.csv")
cst = pd.crosstab(k.study, k.cell_type_coarse, normalize="index"); cst.round(4).to_csv(f"{TAB}/06c_composition_props_per_study.csv")
pd.crosstab(adata.obs.study, adata.obs.annotation_flag).to_csv(f"{TAB}/06c_flags_by_study.csv")
fig, ax = plt.subplots(figsize=(10, 5)); cst.plot(kind="bar", stacked=True, ax=ax, width=0.85, colormap="tab20")
ax.set_ylabel("proportion of nuclei (keep_downstream)"); ax.legend(bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=8)
ax.set_title("Cell-type composition per study (reflects sorting and region; not a disease comparison)"); fig.tight_layout()
fig.savefig(f"{FIG}/06c_composition_per_study.png", dpi=130); plt.close(fig)

# figures
sc.pl.umap(adata, color=["cell_type_coarse", "annotation_flag", "study", "disease_group"], ncols=2, size=0.5, frameon=False,
           show=False, save="_06c_annotation_overview.png")
sc.pl.umap(adata[ok & np.isin(cc, [EXC, INH])], color="cell_type_fine", size=0.5, frameon=False, show=False, save="_06c_neuron_subclasses.png")
MK = {"Exc": ["SLC17A7", "SATB2"], "Inh": ["GAD1", "GAD2"], "Astro": ["AQP4", "GFAP"], "Epend": ["FOXJ1", "CFAP54"],
      "Oligo": ["MBP", "MOBP"], "OPC": ["PDGFRA", "VCAN"], "Micro": ["P2RY12", "CSF1R"], "PVM": ["CD163", "F13A1"],
      "T": ["PTPRC", "IL7R"], "Endo": ["CLDN5", "FLT1"], "Peri": ["PDGFRB", "ABCC9"], "SMC": ["ACTA2", "MYH11"], "Fibro": ["DCN", "COL1A2"]}
MK = {a: [g for g in b if g in adata.var_names] for a, b in MK.items()}
sc.pl.dotplot(adata, MK, groupby="cell_type_coarse", layer="lognorm", standard_scale="var", show=False, save="_06c_final_labels_markers.png")
for c in ["cell_type_coarse", "cell_type", "cell_type_fine", "annotation_flag", "subcluster_vascular_immune"]:
    adata.obs[c] = adata.obs[c].astype(str).astype("category")
adata.uns["annotation_params"] = {"working_resolution": "leiden_r1.0", "fine_resolution": "leiden_r2.0",
    "subclustering": "vascular (r1.0 0,2,21,34) and immune (11,29,31), Harmony k15 Leiden r0.5",
    "neuron_subclass_source": "CellTypist Adult_Human_MTG majority per r2.0 cluster", "map_table": "tables/06c_cluster_label_map.csv"}
adata.write_h5ad(f"{OBJ}/06_annotated.h5ad")
print("wrote", f"{OBJ}/06_annotated.h5ad", adata.shape, "keep_downstream", int(ok.sum()))
