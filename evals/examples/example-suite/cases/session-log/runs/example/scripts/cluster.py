import scanpy as sc

RESOLUTION = 0.8
sc.tl.leiden(adata, resolution=RESOLUTION)
