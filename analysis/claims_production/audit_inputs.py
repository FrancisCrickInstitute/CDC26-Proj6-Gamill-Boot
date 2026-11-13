"""Compute-node inventory of approved inputs and installed analysis dependencies."""
import sys,json,traceback
from pathlib import Path
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code'))
from contract import SOURCE,environment
from h5ad_metadata import read_frame
import h5py,anndata as ad
old=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z')
report={}
with h5py.File(SOURCE) as h:
 obs=read_frame(h['obs']);var=read_frame(h['var'])
 report['integrated']={'path':str(SOURCE),'cells':len(obs),'genes':len(var),'columns':list(obs),'var_columns':list(var),'index_head':obs.index[:8].tolist(),'matrix_encoding':str(h['layers/counts'].attrs.get('encoding-type'))}
 report['integrated']['values']={c:{str(k):int(v) for k,v in obs[c].value_counts(dropna=False).head(80).items()} for c in ['study','diagnosis','tissue_region','author_cell_type','sex'] if c in obs}
 obs.to_csv(run/'integrated_metadata.csv.gz',index_label='cell_id')
 for study in obs.study.unique():
  z=obs[obs.study.eq(study)]
  report['integrated'][study]={'head':z.head(3).astype(str).to_dict('index'),'labels':z.author_cell_type.value_counts().to_dict()}
a=ad.read_h5ad(old/'source_metadata/microglia.h5ad',backed='r')
report['nguyen']={'shape':list(a.shape),'obs_columns':list(a.obs),'var_columns':list(a.var),'states':{str(k):int(v) for k,v in a.obs.microglia_subpopulations.value_counts().items()},'head':a.obs.head().astype(str).to_dict('index')}
try:report['environment']=environment()
except Exception:report['environment_error']=traceback.format_exc()
(run/'input_audit.json').write_text(json.dumps(report,indent=2,default=str))
print(json.dumps(report,indent=2,default=str),flush=True)
(run/'AUDIT_COMPLETE').write_text('complete\n')
