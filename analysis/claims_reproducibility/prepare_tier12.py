"""Export raw counts with deposited and Fable labels for claim comparisons."""
import sys,json,gzip
from pathlib import Path
import h5py,numpy as np,pandas as pd
from scipy import sparse,io
from inspect_h5ad import read_frame
from aggregate_counts import validate_counts
src,out=sys.argv[1:];out=Path(out);out.mkdir(exist_ok=False)
with h5py.File(src) as h:
 obs=read_frame(h['obs']);var=read_frame(h['var']);print(var.columns,flush=True)
 symbol=var['gene_symbol'].fillna(pd.Series(var.index,index=var.index)).astype(str) if 'gene_symbol' in var else var.index.astype(str)
 codes,genes=pd.factorize(symbol,sort=False)
 mapper=sparse.csr_matrix((np.ones(len(var)),(np.arange(len(var)),codes)),shape=(len(var),len(genes)))
 selections={
 'GSE263468':obs.author_cell_type.eq('Ex5:[RORB-CUX2-EYA4-LAMA3]'),
 'GSE303823':obs.author_cell_type.isin(['Microglia','Oligodendrocyte'])|obs.cell_type_coarse.isin(['Microglia','Oligodendrocyte']),
 'GSE284141':obs.cell_type_coarse.isin(['Astrocyte','Microglia','Endothelial cell','Pericyte']),
 'GSE138852':pd.Series(True,index=obs.index),
 'GSE327289':obs.author_cell_type.eq('Capillary EC')|obs.cell_type_coarse.eq('Endothelial cell'),
 'GSE287652':pd.Series(True,index=obs.index)}
 masks={s:(obs.study.eq(s)&v).to_numpy() for s,v in selections.items()}; blocks={s:[] for s in masks};matrix=h['layers/counts'];ptr=matrix['indptr'][:]
 for start in range(0,len(obs),2000):
  end=min(start+2000,len(obs));lo,hi=int(ptr[start]),int(ptr[end]);vals=matrix['data'][lo:hi];validate_counts(vals)
  x=sparse.csr_matrix((vals,matrix['indices'][lo:hi],ptr[start:end+1]-lo),shape=(end-start,len(var)))
  for s,m in masks.items():
   if m[start:end].any():blocks[s].append(x[m[start:end]]@mapper)
 for s,m in masks.items():
  d=out/s;d.mkdir();x=sparse.vstack(blocks[s]).tocsr();meta=obs.loc[m].copy();meta.insert(0,'cell_id',meta.index)
  meta.to_csv(d/'metadata.csv',index=False);pd.DataFrame({'gene':genes}).to_csv(d/'genes.csv',index=False)
  with gzip.open(d/'counts.mtx.gz','wb') as f:io.mmwrite(f,x.T,field='integer')
  print(s,x.shape,int(x.sum()),flush=True)
 (out/'COMPLETE.json').write_text(json.dumps({'input':src,'counts':'layers/counts','cells':{s:int(m.sum()) for s,m in masks.items()},'symbols':'duplicate symbols summed'},indent=2))
