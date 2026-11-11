"""End-to-end scRNA-seq workflow template (scanpy / scverse), stages 1 to 7.

Copy this file into the project, fill in the PARAMETERS block, and run stage by stage.
Every stage saves its object so later stages can be re-run alone. CHECKPOINT comments
mark where a human must look at a plot or table before continuing; do not run the whole
file blind. The reasoning behind each choice is in the skill's references/ directory.

Requirements (see references/tool-versions.md): scanpy >= 1.10, anndata >= 0.10,
scikit-misc (for seurat_v3 HVGs), harmonypy >= 2, celltypist (optional), decoupler >= 2.0
and pydeseq2 >= 0.5 (stage 7). GPU only for scvi-tools / CellBender.

API note: scanpy 1.13 renames `batch_key` to `batch`, `mask_var` to `mask`, and in
`scrublet` `random_state` to `rng`; adjust if you are on 1.13 or later.
"""
from __future__ import annotations

import sys
from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import scanpy as sc

SKILL_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SKILL_SCRIPTS))
from qc_utils import expected_doublet_rate, flag_outliers_mad, qc_summary  # noqa: E402

# ----------------------------------------------------------------------------- PARAMETERS
SAMPLE_SHEET = "sample_sheet.csv"     # columns: sample, path, condition, batch, donor, sex, ...
OUT = Path("processed"); OUT.mkdir(exist_ok=True)
SPECIES = "human"                     # "human" or "mouse" (mito prefix, cell-cycle genes)
IS_NUCLEI = False                     # nuclei: tighter mito floor, intron-inclusive counts
SEED = 0
DOUBLET_PER_1K = 0.008                # 0.004 for 10x HT / GEM-X
REMOVE_DOUBLETS_NOW = True            # False: keep flagged cells, remove doublet clusters at stage 4
MAD_NMADS = 5; MT_NMADS = 3; MT_MIN_PCT = 1.0 if IS_NUCLEI else 8.0
MIN_CELLS_PER_GENE = 20
N_HVG = 2000; SCALE = True; N_PCS_COMPUTE = 50; N_PCS_USE = 30; K_NEIGHBORS = 15
RESOLUTIONS = (0.2, 0.5, 1.0, 2.0)
BATCH_KEY = "sample"                  # what integration (if any) will remove
INTEGRATE = None                      # None | "harmony" | "scvi"  (decide after looking, stage 5)
CONDITION_KEY = "condition"; CONTRAST = ("disease", "control"); DE_COVARIATES = ["sex"]
CELL_CYCLE_CSV = SKILL_SCRIPTS.parent.parent / "assets" / "cell_cycle_genes_tirosh2016.csv"
np.random.seed(SEED)
sc.settings.figdir = OUT / "figures"

# =============================================================================== STAGE 1
# Load each sample separately, attach sample metadata, keep raw counts.
samples = pd.read_csv(SAMPLE_SHEET)
adatas = {}
for _, row in samples.iterrows():
    a = sc.read_10x_h5(f"{row.path}/filtered_feature_bc_matrix.h5", gex_only=True)
    a.var_names_make_unique()
    a.var["ensembl_id"] = a.var["gene_ids"]
    for col in samples.columns:               # keep dtypes (numeric age stays numeric)
        a.obs[col] = row[col]
    a.obs["sample"] = str(row["sample"])
    a.layers["counts"] = a.X.copy()
    adatas[str(row["sample"])] = a
    print(f"[load] {row['sample']}: {a.n_obs} cells x {a.n_vars} genes")

# =============================================================================== STAGE 2
# Per-sample QC metrics, doublet scores, MAD flags. Ambient correction (CellBender/SoupX),
# if needed, happens before this on the raw matrix; see references/02-qc-filtering.md.
mt_prefix = "MT-" if SPECIES == "human" else "mt-"
for name, a in adatas.items():
    a.var["mt"] = a.var_names.str.startswith(mt_prefix)
    a.var["ribo"] = a.var_names.str.match(r"^R[Pp][SsLl]\d")
    a.var["hb"] = a.var_names.str.match(r"^H[Bb][^Pp]")
    sc.pp.calculate_qc_metrics(a, qc_vars=["mt", "ribo", "hb"], percent_top=[20],
                               log1p=True, inplace=True)
    sc.pp.filter_cells(a, min_genes=100)          # only the obviously empty
    sc.pp.scrublet(a, expected_doublet_rate=expected_doublet_rate(a.n_obs, DOUBLET_PER_1K),
                   random_state=SEED)             # before heavy QC filtering
    if "threshold" not in a.uns.get("scrublet", {}):
        print(f"[{name}] Scrublet found no doublet-score threshold (unimodal histogram); "
              "predicted_doublet is all False. Inspect the histogram and set threshold= by hand.")
adata = ad.concat(adatas, label="sample", index_unique="-", join="inner", merge="same")
adata.obs_names_make_unique()
adata.obs["qc_outlier"] = flag_outliers_mad(
    adata, sample_key="sample",
    metrics={"log1p_total_counts": MAD_NMADS, "log1p_n_genes_by_counts": MAD_NMADS,
             "pct_counts_in_top_20_genes": MAD_NMADS},
    mt_key="pct_counts_mt", mt_nmads=MT_NMADS, mt_min_pct=MT_MIN_PCT)
print(qc_summary(adata, "sample", "qc_outlier"))
sc.pl.violin(adata, ["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt"],
             groupby="sample", rotation=90, multi_panel=True, save="_qc_by_sample.png")
sc.pl.scatter(adata, "total_counts", "n_genes_by_counts", color="pct_counts_mt",
              save="_counts_vs_genes.png")
# CHECKPOINT: inspect the violins and the per-sample table. Any sample losing >20% of cells
# needs an explanation. Nuclei should have near-zero mito. Record thresholds in the log.
adata = adata[~adata.obs["qc_outlier"]].copy()
# Doublets: the score is kept either way; doublet-enriched clusters are removed at stage 4.
if REMOVE_DOUBLETS_NOW:
    adata = adata[~adata.obs["predicted_doublet"].astype(bool)].copy()
sc.pp.filter_genes(adata, min_cells=MIN_CELLS_PER_GENE)
adata.write_h5ad(OUT / "02_qc.h5ad")

# =============================================================================== STAGE 3
# Normalise (shifted log, median depth), HVGs per sample on raw counts, scale, cell cycle.
sc.pp.highly_variable_genes(adata, flavor="seurat_v3", n_top_genes=N_HVG, layer="counts",
                            batch_key=BATCH_KEY)
sc.pp.normalize_total(adata, target_sum=None)
sc.pp.log1p(adata)
adata.layers["lognorm"] = adata.X.copy()
technical = adata.var_names.str.match(r"^(MT-|mt-|R[Pp][SsLl]\d|H[Bb][^Pp]|MALAT1|Malat1)")
adata.var.loc[technical, "highly_variable"] = False   # keep in matrix, drop from HVG set
cc = pd.read_csv(CELL_CYCLE_CSV)                      # Tirosh et al. 2016 lists (human symbols)
if SPECIES == "mouse":
    cc["gene"] = cc["gene"].str.capitalize()           # covers most; check the few divergent names
s_genes = [g for g in cc.loc[cc.phase == "S", "gene"] if g in adata.var_names]
g2m_genes = [g for g in cc.loc[cc.phase == "G2M", "gene"] if g in adata.var_names]
sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes)   # adds S_score, G2M_score, phase

# =============================================================================== STAGE 4
# PCA on HVGs (scaled copy), neighbours, Leiden sweep, UMAP, QC overlays.
hv = adata[:, adata.var["highly_variable"]].copy()
if SCALE:
    sc.pp.scale(hv, max_value=10)
sc.tl.pca(hv, n_comps=N_PCS_COMPUTE, svd_solver="arpack", random_state=SEED)
adata.obsm["X_pca"] = hv.obsm["X_pca"]; adata.uns["pca"] = hv.uns["pca"]
sc.pl.pca_variance_ratio(hv, n_pcs=N_PCS_COMPUTE, log=True, save="_variance_ratio.png")
del hv
# CHECKPOINT: PC1/PC2 vs total_counts, pct_counts_mt, phase, sample.
sc.pp.neighbors(adata, n_neighbors=K_NEIGHBORS, n_pcs=N_PCS_USE, use_rep="X_pca",
                random_state=SEED)
sc.tl.umap(adata, min_dist=0.5, random_state=SEED)
for r in RESOLUTIONS:
    sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2, directed=False,
                 key_added=f"leiden_r{r}", random_state=SEED)
sc.pl.umap(adata, color=["sample", CONDITION_KEY, "doublet_score", "pct_counts_mt",
                         "log1p_total_counts", "phase", f"leiden_r{RESOLUTIONS[2]}"],
           ncols=4, save="_overview_unintegrated.png")
adata.write_h5ad(OUT / "04_clustered_unintegrated.h5ad")
# CHECKPOINT: is there a batch effect? Clusters dominated by one sample where the same cell
# type is expected everywhere -> integrate. Clusters defined by doublet_score, mito or phase
# -> remove them, re-run from STAGE 3. Decide INTEGRATE and record why.

# =============================================================================== STAGE 5
# Integration (only if needed). Embedding is for graph/clusters/UMAP, never for DE.
# Names follow references/00: X_pca_harmony, X_scVI. Clusters on the integrated graph get
# their own keys (leiden_int_r*) so both sets can be compared.
INT_REP = None
if INTEGRATE == "harmony":
    import harmonypy as hm
    ho = hm.run_harmony(adata.obsm["X_pca"][:, :N_PCS_USE], adata.obs, [BATCH_KEY],
                        random_state=SEED)
    Z = ho.Z_corr                                     # harmonypy >= 2: cells x PCs
    adata.obsm["X_pca_harmony"] = Z if Z.shape[0] == adata.n_obs else Z.T
    INT_REP = "X_pca_harmony"
elif INTEGRATE == "scvi":
    import scvi
    scvi.settings.seed = SEED
    hv = adata[:, adata.var["highly_variable"]].copy()   # scvi-tools recommends HVGs only
    scvi.model.SCVI.setup_anndata(hv, layer="counts", batch_key=BATCH_KEY)
    vae = scvi.model.SCVI(hv, n_layers=2, n_latent=30, gene_likelihood="nb")
    vae.train()
    adata.obsm["X_scVI"] = vae.get_latent_representation()
    del hv
    INT_REP = "X_scVI"
if INT_REP:
    sc.pp.neighbors(adata, n_neighbors=K_NEIGHBORS, use_rep=INT_REP, random_state=SEED)
    sc.tl.umap(adata, min_dist=0.5, random_state=SEED)
    for r in RESOLUTIONS:
        sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2, directed=False,
                     key_added=f"leiden_int_r{r}", random_state=SEED)
    sc.pl.umap(adata, color=["sample", CONDITION_KEY, f"leiden_int_r{RESOLUTIONS[2]}"],
               ncols=3, save="_overview_integrated.png")
    # Optional scoring: scib_metrics.benchmark.Benchmarker over X_pca and INT_REP
    # (needs a coarse label column). See references/05-integration.md.
    adata.write_h5ad(OUT / "05_integrated.h5ad")

# =============================================================================== STAGE 6
# Annotation: markers for ranking + reference tool + manual curation, on clusters.
CLUSTER_KEY = f"leiden_int_r{RESOLUTIONS[2]}" if INT_REP else f"leiden_r{RESOLUTIONS[2]}"
sc.tl.rank_genes_groups(adata, groupby=CLUSTER_KEY, method="wilcoxon", layer="lognorm",
                        use_raw=False, pts=True)
sc.tl.filter_rank_genes_groups(adata, min_in_group_fraction=0.25, max_out_group_fraction=0.5,
                               min_fold_change=1)                 # -> uns["rank_genes_groups_filtered"]
sc.pl.rank_genes_groups_dotplot(adata, n_genes=5, values_to_plot="logfoldchanges",
                                key="rank_genes_groups_filtered", save="_top_markers.png")
# Canonical markers: replace with a curated list for your tissue (PanglaoDB / CellMarker 2.0).
MARKERS = {"T": ["CD3D", "CD3E"], "CD8 T": ["CD8A"], "NK": ["NKG7", "GNLY"],
           "B": ["MS4A1", "CD79A"], "Mono": ["LYZ", "CD14", "FCGR3A"], "Platelet": ["PPBP"]}
MARKERS = {k: [g for g in v if g in adata.var_names] for k, v in MARKERS.items()}
sc.pl.dotplot(adata, MARKERS, groupby=CLUSTER_KEY, layer="lognorm", standard_scale="var",
              save="_canonical_markers.png")
try:
    import celltypist
    celltypist.models.download_models(model=["Immune_All_Low.pkl"])
    ct_in = adata.copy(); ct_in.X = ct_in.layers["counts"].copy()
    sc.pp.normalize_total(ct_in, target_sum=1e4); sc.pp.log1p(ct_in)     # CellTypist input
    pred = celltypist.annotate(ct_in, model="Immune_All_Low.pkl", majority_voting=True)
    adata.obs["celltypist"] = pred.predicted_labels["majority_voting"].values
    adata.obs["celltypist_conf"] = pred.probability_matrix.max(axis=1).values
    print(pd.crosstab(adata.obs[CLUSTER_KEY], adata.obs["celltypist"]))
except ImportError:
    print("[annotation] celltypist not installed; skipping reference-based labels")
# CHECKPOINT: write the cluster -> label map by hand after reading the dot plots and the
# crosstab. Separate columns for coarse type, fine type, state; add Cell Ontology IDs.
CLUSTER_TO_LABEL = {}   # e.g. {"0": "CD4 T cell", "1": "CD14 monocyte", ...}
if not CLUSTER_TO_LABEL:
    print("[annotation] CLUSTER_TO_LABEL is empty; every cluster will be 'Unknown'. Fill it in.")
adata.obs["cell_type"] = (adata.obs[CLUSTER_KEY].astype(str).map(CLUSTER_TO_LABEL)
                          .fillna("Unknown").astype("category"))
print(pd.crosstab(adata.obs["cell_type"], adata.obs["sample"]))   # needed for DE design
adata.write_h5ad(OUT / "06_annotated.h5ad")

# =============================================================================== STAGE 7
# Pseudobulk DE per cell type: sample is the replicate. Raw counts only.
from pseudobulk_pydeseq2 import make_pseudobulk, run_pseudobulk_de  # noqa: E402
pdata = make_pseudobulk(adata, sample_col="sample", group_col="cell_type", layer="counts",
                        min_cells=10, min_counts=1000)
pdata.write_h5ad(OUT / "07_pseudobulk.h5ad")
results = {}
for ct in sorted(pdata.obs["cell_type"].unique()):
    try:
        results[ct] = run_pseudobulk_de(pdata, ct, "cell_type", CONDITION_KEY, CONTRAST,
                                        covariates=DE_COVARIATES)
        results[ct].to_csv(OUT / f"07_de_{ct.replace(' ', '_')}.csv")
    except ValueError as e:
        print(e)
# CHECKPOINT: for each cell type, PCA of pseudobulks by condition/batch; check top hits for
# ambient (HB*, PPBP, IG*), sex (XIST, RPS4Y1) and stress (FOS, JUN, HSP*) genes; state the
# number of replicates per group in the report. See references/07-differential-expression.md.
