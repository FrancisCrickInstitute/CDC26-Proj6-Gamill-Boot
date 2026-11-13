"""Stage 5: integration (scVI and Harmony), scored with scib-metrics; then graph/Leiden/UMAP on the chosen embedding.
Usage: python 05_integration.py      (run on a GPU node with SINGULARITY_NV=1)
In : objects/03_04/03_04_unintegrated.h5ad
Out: objects/05_integration/05_integrated.h5ad, objects/05_integration/scvi_model/, tables/05_integration/*, figures/05_integration/*
The integrated embeddings are used ONLY for neighbours, clustering, UMAP. Raw counts stay in layers[counts] for any DE.
"""
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad, torch
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import scvi, harmonypy as hm

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
FIG = OUT / "figures/05_integration"; TAB = OUT / "tables/05_integration"; OBJ = OUT / "objects/05_integration"
import sys
SMOKE = "--smoketest" in sys.argv   # code test on logs/smoketest/smoketest_03_04.h5ad; outputs to logs/smoketest/05
INP = OUT / "objects/03_04/03_04_unintegrated.h5ad"
if SMOKE:
    FIG = TAB = OBJ = OUT / "logs/smoketest/05"; OBJ.mkdir(parents=True, exist_ok=True)
    INP = OUT / "logs/smoketest/smoketest_03_04.h5ad"
sc.settings.figdir = FIG
SEED = 0; scvi.settings.seed = SEED; np.random.seed(SEED)
BATCH = "sample"; N_LATENT = 30; N_PCS_USE = 30; K = 15
print("cuda:", torch.cuda.is_available(), flush=True)
adata = ad.read_h5ad(INP)

# ---------- first-pass coarse labels from canonical markers on unintegrated clusters [PRIOR-KNOWLEDGE marker sets] ----------
MK = {"Excitatory neuron": ["SLC17A7", "SATB2", "CAMK2A", "RBFOX3"], "Inhibitory neuron": ["GAD1", "GAD2", "SLC32A1"],
      "Astrocyte": ["AQP4", "GFAP", "SLC1A2", "ALDH1L1"], "Oligodendrocyte": ["MBP", "PLP1", "MOBP", "MOG"],
      "OPC": ["PDGFRA", "VCAN", "CSPG4"], "Microglia/macrophage": ["CX3CR1", "P2RY12", "CSF1R", "C3"],
      "Endothelial": ["CLDN5", "FLT1", "VWF"], "Mural": ["PDGFRB", "RGS5", "ACTA2", "MYH11"], "Fibroblast": ["DCN", "COL1A2", "LAMA2"],
      "T/NK": ["CD3E", "CD2", "NKG7"]}
L = adata.layers["lognorm"]; cl = adata.obs["leiden_unint_r1.0"].astype(str).values
score = {}
for k, genes in MK.items():
    gi = [adata.var_names.get_loc(g) for g in genes if g in adata.var_names]
    v = np.asarray(L[:, gi].mean(axis=1)).ravel()
    score[k] = pd.Series(v).groupby(cl).mean()
S = pd.DataFrame(score); Z = (S - S.mean()) / S.std()
first = Z.idxmax(axis=1); adata.obs["coarse_firstpass"] = pd.Categorical(pd.Series(cl).map(first).values)
pd.concat([S.round(3), first.rename("label")], axis=1).to_csv(TAB / "firstpass_cluster_marker_scores.csv")
print(adata.obs["coarse_firstpass"].value_counts().to_string(), flush=True)

# ---------- scVI on HVGs, raw counts, batch = sample ----------
hv = adata[:, adata.var["highly_variable"]].copy()
hv.X = hv.layers["counts"].copy()
scvi.model.SCVI.setup_anndata(hv, layer="counts", batch_key=BATCH)
vae = scvi.model.SCVI(hv, n_layers=2, n_latent=N_LATENT, gene_likelihood="nb", dispersion="gene-batch")
vae.train(max_epochs=3 if SMOKE else 60, batch_size=1024, early_stopping=True, early_stopping_patience=5, check_val_every_n_epoch=1,
          accelerator="gpu" if torch.cuda.is_available() else "cpu", devices=1)
vae.save(str(OBJ / "scvi_model"), overwrite=False, save_anndata=False)
adata.obsm["X_scVI"] = vae.get_latent_representation()
h = vae.history
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(h["elbo_train"].values, label="train ELBO"); ax.plot(h["elbo_validation"].values, label="validation ELBO")
ax.set_xlabel("epoch"); ax.legend(); fig.tight_layout(); fig.savefig(FIG / "scvi_training_elbo.png", dpi=120); plt.close(fig)
pd.concat([h["elbo_train"], h["elbo_validation"]], axis=1).to_csv(TAB / "scvi_training_history.csv")
del hv

# ---------- Harmony on the PCA (comparison) ----------
ho = hm.run_harmony(adata.obsm["X_pca"][:, :N_PCS_USE], adata.obs, [BATCH], random_state=SEED)
Zc = np.asarray(ho.Z_corr); adata.obsm["X_pca_harmony"] = Zc if Zc.shape[0] == adata.n_obs else Zc.T
adata.obsm["X_pca30"] = adata.obsm["X_pca"][:, :N_PCS_USE]

# ---------- scib-metrics on a stratified subsample ----------
from scib_metrics.benchmark import Benchmarker, BioConservation, BatchCorrection
rng = np.random.default_rng(SEED)
n_sub = min(100000, adata.n_obs)
sub_idx = rng.choice(adata.n_obs, size=n_sub, replace=False)
bsub = adata[np.sort(sub_idx)].copy()
results = {}
for bkey in ["study", "sample"]:
    bm = Benchmarker(bsub, batch_key=bkey, label_key="coarse_firstpass", embedding_obsm_keys=["X_pca30", "X_pca_harmony", "X_scVI"],
                     bio_conservation_metrics=BioConservation(), batch_correction_metrics=BatchCorrection(), n_jobs=len(__import__("os").sched_getaffinity(0)))
    bm.benchmark()
    res = bm.get_results(min_max_scale=False)
    res.to_csv(TAB / f"scib_metrics_batch_{bkey}.csv"); results[bkey] = res
    print(f"== scib-metrics, batch_key={bkey}\n", res.to_string(), flush=True)
    try:
        bm.plot_results_table(min_max_scale=False, save_dir=str(FIG))
        p = FIG / "scib_results.svg"
        if p.exists(): p.rename(FIG / f"scib_results_batch_{bkey}.svg")
    except Exception as e:
        print("plot_results_table failed:", e)
adata.uns["integration_scib"] = {k: v.astype(str).to_dict() for k, v in results.items()}
emb = ad.AnnData(obs=adata.obs[["sample", "study", "coarse_firstpass"]].copy(), obsm={k: adata.obsm[k] for k in ["X_pca", "X_pca_harmony", "X_scVI"]})
emb.uns["integration_scib"] = adata.uns["integration_scib"]
emb.write_h5ad(OBJ / "05_embeddings_only.h5ad")
print("DONE embeddings", flush=True)
