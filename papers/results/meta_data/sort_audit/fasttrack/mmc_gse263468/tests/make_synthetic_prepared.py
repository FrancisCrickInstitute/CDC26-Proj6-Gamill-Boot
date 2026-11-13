#!/usr/bin/env python
"""Write a small synthetic object shaped like GSE263468_prepared.h5ad (for testing F2's scripts on the Mac).

Usage: python make_synthetic_prepared.py <out.h5ad>
"""
import sys

import anndata as ad
import numpy as np
import pandas as pd
import scipy.sparse as sp

rng = np.random.default_rng(1)
n_sorted, n_unsorted, n_genes = 300, 200, 50
n = n_sorted + n_unsorted
barcodes = [f"{''.join(rng.choice(list('ACGT'), 16))}-C{rng.integers(1, 99):04d}" for _ in range(n)]
frac = np.array(["NeuN+ (FANS)"] * n_sorted + ["All nuclei"] * n_unsorted)
rng.shuffle(frac)
obs = pd.DataFrame({"study": "GSE263468", "sample_id": "GSE263468_S1", "sort_fraction": pd.Categorical(frac),
                    "orig_barcode": barcodes}, index=[f"GSE263468_{b}" for b in barcodes])
ens = [f"ENSG{i:011d}" for i in range(n_genes)]
var = pd.DataFrame({"symbol": [f"G{i}" for i in range(n_genes)], "ensembl_id": ens, "ensembl_source": "provided"},
                   index=ens)
X = sp.random(n, n_genes, density=0.2, format="csr", random_state=2, dtype=np.float32)
X.data = np.ceil(X.data * 10).astype(np.float32)
a = ad.AnnData(X=X, obs=obs, var=var)
a.write_h5ad(sys.argv[1], compression="lzf")
print(a)
