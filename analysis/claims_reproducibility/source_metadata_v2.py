import anndata as ad,json,sys
from pathlib import Path
x=ad.read_h5ad(sys.argv[1]);p=Path(sys.argv[2]);p.mkdir(exist_ok=False)
x.obs.to_csv(p/'obs.csv');x.var.to_csv(p/'var.csv')
(p/'schema.json').write_text(json.dumps({c:{str(k):int(v) for k,v in x.obs[c].value_counts().items()} for c in x.obs},indent=2))
