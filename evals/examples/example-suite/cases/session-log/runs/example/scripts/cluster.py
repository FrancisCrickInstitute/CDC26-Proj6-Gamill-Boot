import scanpy as sc

RESOLUTION = 0.8
adata = sc.read_h5ad("objects/counts.h5ad")
sc.tl.leiden(adata, resolution=RESOLUTION)
