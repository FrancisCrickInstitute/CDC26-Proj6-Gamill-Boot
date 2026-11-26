import gzip,shutil,json,h5py,sys
from pathlib import Path
from inspect_h5ad import read_frame
root=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
src=root/'data/GSE243292/GSE243292_Microglia_GEO.h5ad.gz'
with gzip.open(src,'rb') as f,open(out/'microglia.h5ad','wb') as g:shutil.copyfileobj(f,g)
with h5py.File(out/'microglia.h5ad') as h:
 obs=read_frame(h['obs']);var=read_frame(h['var']);obs.to_csv(out/'microglia_obs.csv');var.to_csv(out/'microglia_var.csv')
 (out/'microglia_schema.json').write_text(json.dumps({'columns':{c:{str(k):int(v) for k,v in obs[c].value_counts().head(30).items()} for c in obs},'var_columns':list(var),'var_head':var.head().astype(str).to_dict(),'layers':list(h.get('layers',{}))},indent=2))
