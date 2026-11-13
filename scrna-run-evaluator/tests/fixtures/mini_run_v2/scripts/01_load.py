"""Load counts, compute QC metrics, write the per-sample flow table."""
import numpy as np
import scanpy as sc

N_MADS = 3
SEED = 0
np.random.seed(0)

adata = sc.read_h5ad("data/MINI2/counts.h5ad")
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True)
adata.obs.groupby("donor_id").size().to_csv("tables/06_nuclei_flow_per_sample.csv")
