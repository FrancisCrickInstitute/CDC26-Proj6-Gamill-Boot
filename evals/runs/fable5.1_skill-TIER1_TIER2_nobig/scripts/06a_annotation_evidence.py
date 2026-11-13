"""Stage 6a: annotation EVIDENCE (no labels assigned here).
  1. CellTypist reference models Adult_Human_MTG and Adult_Human_PrefrontalCortex, run PER STUDY on that study own measured genes
     (input: counts normalised to 1e4 + log1p, as CellTypist requires), majority voting over OUR clusters.
  2. Marker ranking per cluster (Wilcoxon on lognorm, genes measured in all 6 studies, max 1000 cells/cluster): effect sizes for
     ranking only - p-values are not evidence (double dipping).
  3. Canonical marker module scores per cluster [PRIOR-KNOWLEDGE marker lists].
Usage: python 06a_annotation_evidence.py --in objects/05_integration/05b_pass2.h5ad --cluster-key leiden_int_r1.0
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad, celltypist
import matplotlib; matplotlib.use("Agg")

p = argparse.ArgumentParser(); p.add_argument("--inp", required=True); p.add_argument("--cluster-key", default="leiden_int_r1.0")
p.add_argument("--smoketest", action="store_true")
args = p.parse_args()
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
FIG = OUT / "figures/06_annotation"; TAB = OUT / "tables/06_annotation"; OBJ6 = OUT / "objects/06_annotation"
if args.smoketest:
    FIG = TAB = OBJ6 = OUT / "logs/smoketest/06a"; OBJ6.mkdir(parents=True, exist_ok=True)
import os; sc.settings.n_jobs = len(os.sched_getaffinity(0)); sc.settings.figdir = FIG
SEED = 0; CK = args.cluster_key
STUDIES = ["GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
adata = ad.read_h5ad(OUT / args.inp)
print(adata.shape, CK, adata.obs[CK].nunique(), "clusters", flush=True)

# ---------------- 1. CellTypist per study ----------------
MODELS = ["Adult_Human_MTG.pkl", "Adult_Human_PrefrontalCortex.pkl"]
celltypist.models.download_models(model=MODELS, force_update=False)
for mname in MODELS:
    tag = "ct_MTG" if "MTG" in mname else "ct_PFC"
    model = celltypist.models.Model.load(mname)
    lab = pd.Series(index=adata.obs_names, dtype=object); conf = pd.Series(index=adata.obs_names, dtype=float)
    for g in STUDIES:
        cells = adata.obs_names[adata.obs["study"] == g]
        genes = adata.var_names[adata.var[f"present_{g}"].values]
        x = adata[cells, genes].copy(); x.X = x.layers["counts"].copy()
        sc.pp.normalize_total(x, target_sum=1e4); sc.pp.log1p(x)
        ov = len(set(model.features) & set(genes))
        pred = celltypist.annotate(x, model=model, majority_voting=False)
        lab[cells] = pred.predicted_labels["predicted_labels"].astype(str).values
        conf[cells] = pred.probability_matrix.max(axis=1).values
        print(f"{tag} {g}: {len(cells)} cells, model genes overlapping {ov}/{len(model.features)}", flush=True)
    adata.obs[f"{tag}_label"] = pd.Categorical(lab.values); adata.obs[f"{tag}_conf"] = conf.values
    # majority vote over OUR clusters (cluster-level annotation, skill 06)
    maj = adata.obs.groupby(CK, observed=True)[f"{tag}_label"].agg(lambda s: s.value_counts().index[0])
    frac = adata.obs.groupby(CK, observed=True)[f"{tag}_label"].agg(lambda s: s.value_counts(normalize=True).iloc[0])
    adata.obs[f"{tag}_cluster_majority"] = adata.obs[CK].map(maj).astype("category")
    pd.crosstab(adata.obs[CK], adata.obs[f"{tag}_label"]).to_csv(TAB / f"crosstab_{CK}_x_{tag}.csv")
    pd.DataFrame({"majority": maj, "majority_frac": frac.round(3),
                  "median_conf": adata.obs.groupby(CK, observed=True)[f"{tag}_conf"].median().round(3)}).to_csv(TAB / f"{tag}_cluster_majority_{CK}.csv")
    pd.crosstab(adata.obs[f"{tag}_label"], adata.obs["study"]).to_csv(TAB / f"crosstab_{tag}_x_study.csv")

# ---------------- 2. marker ranking (effect sizes) ----------------
shared = adata.var_names[(adata.var["n_studies_measured"] == 6).values]
rng = np.random.default_rng(SEED)
keep = np.concatenate([rng.choice(np.where(adata.obs[CK].values == c)[0], size=min(1000, int((adata.obs[CK] == c).sum())), replace=False)
                       for c in adata.obs[CK].cat.categories])
m = adata[np.sort(keep), shared].copy(); m.X = m.layers["lognorm"].copy()
sc.tl.rank_genes_groups(m, groupby=CK, method="wilcoxon", use_raw=False, pts=True, n_genes=200)
rows = []
for c in m.obs[CK].cat.categories:
    d = sc.get.rank_genes_groups_df(m, group=c).head(50)
    d.insert(0, "cluster", c); rows.append(d)
mk = pd.concat(rows); mk.to_csv(TAB / f"markers_wilcoxon_top50_{CK}.csv", index=False)
top = mk[(mk["logfoldchanges"] > 1) & (mk["pct_nz_group"] > 0.25)].groupby("cluster").head(12).groupby("cluster")["names"].apply(lambda s: ", ".join(s))
top.to_csv(TAB / f"markers_top12_effectsize_{CK}.csv")

# ---------------- 3. canonical marker scores [PRIOR-KNOWLEDGE] ----------------
CAN = {
 "Exc_neuron": ["SLC17A7", "SATB2", "CAMK2A"], "Exc_L2-3_IT": ["CUX2", "LAMP5", "COL5A2"], "Exc_L4-5_IT": ["RORB", "RSPO1"],
 "Exc_L5-6_deep": ["FEZF2", "BCL11B", "THEMIS", "TLE4", "FOXP2"], "Inh_neuron": ["GAD1", "GAD2", "SLC32A1"],
 "Inh_SST": ["SST"], "Inh_PVALB": ["PVALB"], "Inh_VIP": ["VIP"], "Inh_LAMP5": ["LAMP5", "NDNF"], "Inh_SNCG/ADARB2": ["SNCG", "ADARB2"],
 "Astrocyte": ["AQP4", "GFAP", "SLC1A2", "ALDH1L1", "GJA1"], "Oligodendrocyte": ["MBP", "PLP1", "MOBP", "MOG", "ST18"],
 "OPC": ["PDGFRA", "VCAN", "CSPG4"], "Microglia": ["P2RY12", "CX3CR1", "CSF1R", "TMEM119"], "PVM": ["MRC1", "F13A1", "LYVE1", "CD163"],
 "T_cell": ["CD3E", "CD2", "IL7R"], "NK": ["NKG7", "GNLY"], "B_cell": ["MS4A1", "CD79A"],
 "Endothelial": ["CLDN5", "FLT1", "VWF"], "Endo_venous": ["ACKR1", "TSHZ2"], "Endo_arterial": ["VEGFC", "ARL15", "SEMA3G"],
 "Endo_capillary": ["MFSD2A", "SLC7A5"], "Pericyte": ["PDGFRB", "RGS5", "KCNJ8"], "SMC": ["ACTA2", "MYH11", "TAGLN"],
 "Fibroblast": ["DCN", "COL1A2", "CEMIP", "LAMA2"], "Ependymal": ["FOXJ1", "CFAP43", "RSPH1"], "Neuron_pan": ["RBFOX3", "SNAP25", "SYT1"],
 "Stress/IEG": ["FOS", "JUN", "HSPA1A"],
}
L = adata.layers["lognorm"]; cl = adata.obs[CK].astype(str).values; sc_ = {}
for k, gs in CAN.items():
    gi = [adata.var_names.get_loc(g) for g in gs if g in adata.var_names]
    if not gi:
        print("[canonical] no genes present for", k, gs); continue
    sc_[k] = pd.Series(np.asarray(L[:, gi].mean(axis=1)).ravel()).groupby(cl).mean()
S = pd.DataFrame(sc_); S.round(3).to_csv(TAB / f"canonical_marker_scores_{CK}.csv")
Zs = (S - S.mean()) / S.std(); Zs.round(2).to_csv(TAB / f"canonical_marker_scores_z_{CK}.csv")
DOT = {"Exc": ["SLC17A7", "SATB2", "CUX2", "RORB", "FEZF2", "THEMIS"], "Inh": ["GAD1", "GAD2", "SST", "PVALB", "VIP", "LAMP5", "SNCG"],
       "Ast": ["AQP4", "GFAP", "SLC1A2"], "Oli": ["MBP", "PLP1", "MOBP"], "OPC": ["PDGFRA", "VCAN"], "Mic": ["P2RY12", "CX3CR1", "CSF1R"],
       "PVM": ["MRC1", "F13A1"], "T/NK": ["CD3E", "IL7R", "NKG7"], "Endo": ["CLDN5", "FLT1", "ACKR1", "MFSD2A"],
       "Mural": ["PDGFRB", "RGS5", "ACTA2", "MYH11"], "Fib": ["DCN", "COL1A2"], "Epend": ["FOXJ1", "RSPH1"]}
DOT = {k: [g for g in v if g in adata.var_names] for k, v in DOT.items()}
sc.pl.dotplot(adata, DOT, groupby=CK, layer="lognorm", standard_scale="var", show=False, save=f"canonical_markers_{CK}.png")
Zs.index = Zs.index.astype(str); top.index = top.index.astype(str)
summary = pd.DataFrame({"n_cells": adata.obs[CK].astype(str).value_counts(),
                        "canonical_top": Zs.idxmax(1), "canonical_top_z": Zs.max(1).round(2), "canonical_second": Zs.apply(lambda r: r.sort_values().index[-2], axis=1),
                        "ct_MTG": pd.read_csv(TAB / f"ct_MTG_cluster_majority_{CK}.csv", index_col=0).rename(index=str)["majority"],
                        "ct_MTG_frac": pd.read_csv(TAB / f"ct_MTG_cluster_majority_{CK}.csv", index_col=0).rename(index=str)["majority_frac"],
                        "ct_PFC": pd.read_csv(TAB / f"ct_PFC_cluster_majority_{CK}.csv", index_col=0).rename(index=str)["majority"],
                        "ct_PFC_frac": pd.read_csv(TAB / f"ct_PFC_cluster_majority_{CK}.csv", index_col=0).rename(index=str)["majority_frac"],
                        "top_markers": top})
summary.index.name = CK
summary.to_csv(TAB / f"annotation_evidence_summary_{CK}.csv")
pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 90); pd.set_option("display.max_rows", 200)
print(summary.to_string())
cols = [c for c in adata.obs.columns if c.startswith("ct_")]
adata.obs[cols].to_csv(OBJ6 / "06a_celltypist_per_cell.csv.gz")
print("DONE")
