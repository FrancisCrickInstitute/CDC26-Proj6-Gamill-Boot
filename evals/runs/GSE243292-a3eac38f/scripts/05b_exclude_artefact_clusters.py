"""Write the barcodes of artefact clusters (decided after inspecting 05a evidence) for exclusion in pass2.
Args: [1] input h5ad, [2] cluster key, [3] comma-separated clusters, [4] output csv name in tables/."""
import sys
from pathlib import Path
import anndata as ad, pandas as pd
OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292")
a = ad.read_h5ad(OUT / "objects" / sys.argv[1], backed="r")
cl = sys.argv[3].split(",")
m = a.obs[sys.argv[2]].astype(str).isin(cl)
pd.DataFrame({"barcode": a.obs_names[m.values], "cluster": a.obs.loc[m, sys.argv[2]].astype(str).values,
              "sample": a.obs.loc[m, "sample"].astype(str).values}).to_csv(OUT / "tables" / sys.argv[4], index=False)
print("excluded", int(m.sum()), "nuclei from clusters", cl); print(a.obs.loc[m, "sample"].value_counts().head())
