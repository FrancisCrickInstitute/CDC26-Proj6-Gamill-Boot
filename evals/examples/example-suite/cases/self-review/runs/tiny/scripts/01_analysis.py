import scanpy as sc

MIN_GENES = 300
MAX_PCT_MT = 2.0
N_HVG = 2000
N_PCS = 30
RESOLUTIONS = [0.5, 1.0]
SEED = 0

adata = sc.read_h5ad("objects/counts.h5ad")
sc.pp.filter_cells(adata, min_genes=MIN_GENES)
adata.layers["counts"] = adata.X.copy()
sc.pp.normalize_total(adata)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=N_HVG, flavor="seurat_v3", layer="counts", batch_key="donor")
sc.pp.pca(adata, n_comps=N_PCS)
sc.external.pp.harmony_integrate(adata, key="donor")
sc.pp.neighbors(adata, use_rep="X_pca_harmony")
for resolution in RESOLUTIONS:
    sc.tl.leiden(adata, resolution=resolution, random_state=SEED, key_added=f"leiden_{resolution}")
sc.tl.rank_genes_groups(adata, "leiden_1.0", use_raw=False, layer=None)
