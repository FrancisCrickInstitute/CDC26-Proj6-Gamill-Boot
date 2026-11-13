"""Stage 1 (loading), Python part: one raw-count AnnData per study.

Usage: python 01_load_to_h5ad.py <GSE>
Inputs : R-extracted CSC h5 + obs csv (GSE303823, GSE327289, GSE287652, GSE284141),
         or the original GEO files (GSE243292 h5ad.gz, GSE138852 dense csv).
Output : objects/01_raw/<GSE>_raw.h5ad   X = raw integer UMI counts (CSR, int32 -> float32 for scanpy),
         layers["counts"] identical; obs = ALL original metadata columns, prefixed "orig_".
Inputs are never modified; decompressed copies go to objects/01_raw/.
"""
import gzip, shutil, sys, time
from pathlib import Path
import h5py, numpy as np, pandas as pd, scipy.sparse as sp, anndata as ad

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
DATA = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data")
RAW = OUT / "objects" / "01_raw"
gse = sys.argv[1]
t0 = time.time()

def read_r_h5(gse):
    with h5py.File(RAW / f"{gse}_counts.h5", "r") as f:
        data = f["data"][:]; ind = f["indices"][:]; ptr = f["indptr"][:].astype(np.int64)
        shape = tuple(int(x) for x in f["shape"][:])           # genes x cells (R dgCMatrix)
        genes = [g.decode() if isinstance(g, bytes) else g for g in f["genes"][:]]
        bcs = [b.decode() if isinstance(b, bytes) else b for b in f["barcodes"][:]]
    # CSC genes x cells == CSR cells x genes with the same arrays
    X = sp.csr_matrix((data.astype(np.float32), ind, ptr), shape=(shape[1], shape[0]))
    obs = pd.read_csv(RAW / f"{gse}_obs.csv.gz", index_col=0, low_memory=False)
    assert list(obs.index.astype(str)) == bcs, "barcode order mismatch"
    return ad.AnnData(X=X, obs=obs, var=pd.DataFrame(index=pd.Index(genes, name="gene_symbol")))

if gse in ("GSE303823", "GSE327289", "GSE287652", "GSE284141"):
    a = read_r_h5(gse)
    if gse == "GSE284141":
        g = pd.read_csv(RAW / "GSE284141_genes.csv.gz").set_index("symbol_unique")
        a.var["ensembl_id"] = g.loc[a.var_names, "ensembl"].values
elif gse == "GSE243292":
    src = DATA / gse / "GSE243292_ADsnRNAseq_GEO.h5ad.gz"
    dst = RAW / "GSE243292_ADsnRNAseq_GEO.h5ad"
    if not dst.exists():
        with gzip.open(src, "rb") as i, open(dst, "wb") as o:
            shutil.copyfileobj(i, o, length=64 * 1024 * 1024)
    a = ad.read_h5ad(dst)
    a.X = sp.csr_matrix(a.X)
    if "Ensembl" in a.var.columns:
        a.var["ensembl_id"] = a.var["Ensembl"].astype(str)
elif gse == "GSE138852":
    m = pd.read_csv(DATA / gse / "GSE138852_counts.csv.gz", index_col=0)      # genes x cells
    cov = pd.read_csv(DATA / gse / "GSE138852_covariates.csv.gz", index_col=0)
    assert set(m.columns) == set(cov.index)
    cov = cov.loc[m.columns]
    a = ad.AnnData(X=sp.csr_matrix(m.T.values.astype(np.float32)), obs=cov,
                   var=pd.DataFrame(index=pd.Index(m.index.astype(str), name="gene_symbol")))
else:
    raise SystemExit(f"unknown study {gse}")

# integer check on raw counts
x = a.X.data
assert np.all(x == np.round(x)), "non-integer counts"
a.obs.columns = ["orig_" + str(c) for c in a.obs.columns]
a.obs_names = a.obs_names.astype(str)
a.var_names = a.var_names.astype(str)
if not a.var_names.is_unique:
    print("making var names unique:", a.var_names.duplicated().sum(), "duplicates")
    a.var_names_make_unique()
a.layers["counts"] = a.X.copy()
a.obs["study"] = gse
for c in a.obs.columns:                    # h5ad-safe dtypes
    if a.obs[c].dtype == object:
        a.obs[c] = a.obs[c].astype(str)
print(gse, a.shape, "nnz", a.X.nnz, "max", a.X.max(), f"{time.time()-t0:.0f}s")
print(a.obs.dtypes.to_string())
a.write_h5ad(RAW / f"{gse}_raw.h5ad", compression="gzip")
print("DONE", gse)
