"""Aggregate explicitly labelled AD-related/control cells from the approved Fable integration by study and donor."""
import sys,json,gzip,hashlib
from pathlib import Path
import h5py,numpy as np,pandas as pd
from scipy import sparse,io
sys.path.insert(0,sys.argv[3])
from h5ad_metadata import read_frame
from contract import SOURCE,STUDIES,sha
out=Path(sys.argv[1]);panel=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=False)
with h5py.File(SOURCE) as h:
 obs=read_frame(h['obs']);var=read_frame(h['var'])
 assert set(obs.study.unique())==STUDIES and obs.index.is_unique and var.index.is_unique
 before=Path(SOURCE).stat();source_hash=sha(SOURCE)
 support=obs.groupby(['study','diagnosis','cell_type_coarse'],dropna=False).size().rename('cells').reset_index()
 support.to_csv(out/'available_support.csv',index=False)
 selections=[]
 for cell in ['Microglia','Oligodendrocyte','Endothelial cell','Capillary EC']:
  mask=obs.study.isin(['GSE284141','GSE287652']) & obs.diagnosis.isin(['EOAD','DSAD','Preclinical AD neuropathology','Control'])
  if cell=='Capillary EC':mask &= obs.author_cell_type.eq('Capillary EC')
  elif cell=='Microglia':mask &= obs.cell_type_coarse.eq('Microglia/PVM') & obs.author_cell_type.isin(['Mic','Microglia','mg','Micro'])
  elif cell=='Endothelial cell':mask &= obs.cell_type_coarse.eq('Endothelial')
  else:mask &= obs.cell_type_coarse.eq(cell)
  s=obs.loc[mask,['study','donor_id','diagnosis','tissue_region','age_at_death','sex','donor_pooled']].copy()
  s['cell_type']=cell;s['brain_region']=s.pop('tissue_region');s['age']=pd.to_numeric(s.pop('age_at_death'),errors='coerce')
  s['sex']=s.sex.replace({'Female':'F','Male':'M'});s.loc[~s.sex.isin(['F','M']),'sex']=None
  selections.append(s)
 selected=pd.concat(selections)
 if selected[['study','donor_id','diagnosis','brain_region']].isna().any().any():raise ValueError('Missing clinical keys')
 # Capillary cells also contribute to the separately defined broad endothelial analysis.
 keys=['study','donor_id','brain_region','cell_type']
 groups=selected.groupby(keys,sort=True,dropna=False)
 meta=groups.size().rename('n_cells').reset_index()
 for field in ['diagnosis','age','sex','donor_pooled']:
  nunique=groups[field].nunique(dropna=True)
  if (nunique>1).any():raise ValueError('Inconsistent donor field '+field)
  meta[field]=groups[field].first().to_numpy()
 meta['pb_id']=['pb'+str(i) for i in range(len(meta))]
 lookup={tuple(row):i for i,row in enumerate(meta[keys].itertuples(index=False,name=None))}
 cell_rows=obs.index.get_indexer(selected.index)
 pb_rows=np.array([lookup[tuple(row)] for row in selected[keys].itertuples(index=False,name=None)])
 assignment=sparse.csr_matrix((np.ones(len(selected),dtype=np.int64),(pb_rows,cell_rows)),shape=(len(meta),len(obs)))
 counts=np.zeros((len(meta),len(var)),dtype=np.int64)
 a=h['layers/counts'];ptr=a['indptr'][:]
 assert a.attrs['encoding-type']=='csr_matrix'
 for start in range(0,len(obs),2000):
  end=min(start+2000,len(obs));assign=assignment[:,start:end]
  if not assign.nnz:continue
  lo,hi=int(ptr[start]),int(ptr[end]);v=a['data'][lo:hi]
  if not (np.isfinite(v).all() and (v>=0).all() and (v==np.floor(v)).all()):raise ValueError('Invalid raw counts')
  chunk=sparse.csr_matrix((v,a['indices'][lo:hi],ptr[start:end+1]-lo),shape=(end-start,len(var))).astype(np.int64)
  counts+=(assign@chunk).toarray()
  if start%40000==0:print('scanned',end,flush=True)
 genes=pd.DataFrame({'gene':var.index.astype(str)})
 for study in STUDIES:genes['present_'+study]=var['present_'+study].to_numpy()
 genes.to_csv(out/'genes.csv',index=False);meta.to_csv(out/'metadata.csv',index=False)
 selected.to_csv(out/'selected_cells.csv.gz',index_label='cell_id')
 with gzip.open(out/'counts.mtx.gz','wb',compresslevel=1) as f:io.mmwrite(f,sparse.coo_matrix(counts.T),field='integer')
 after=Path(SOURCE).stat();assert before.st_size==after.st_size and before.st_mtime_ns==after.st_mtime_ns
 receipt={'source':str(SOURCE),'source_sha256':source_hash,'input_cells':len(obs),'selected_unique_cells':len(selected.index.unique()),'profiles':len(meta),'genes':len(var),'diagnoses':['EOAD','DSAD','Preclinical AD neuropathology','Control'],'downsampling':False,'counts':'raw layers/counts','annotation':'final Oligodendrocyte and Endothelial; Microglia/PVM intersected with exact author microglia labels; Capillary EC exact author label','script_sha256':sha(__file__),'panel_sha256':sha(panel),'outputs':{p.name:sha(p) for p in out.iterdir() if p.is_file()}}
 (out/'COMPLETE.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(receipt,indent=2),flush=True)
