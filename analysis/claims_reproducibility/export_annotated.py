"""Export an annotated H5AD to the reusable claim-panel input schema."""
import argparse,gzip,json
from pathlib import Path
import h5py,numpy as np,pandas as pd
from scipy import sparse,io
from inspect_h5ad import read_frame
from aggregate_counts import validate_counts

def export(a):
 a.out.mkdir(parents=True,exist_ok=False)
 with h5py.File(a.input) as h:
  m=read_frame(h['obs']);v=read_frame(h['var']);m=m.rename(columns={a.sample_col:'donor_id',a.diagnosis_col:'diagnosis',a.celltype_col:'author_cell_type'})
  for c in ['donor_id','diagnosis','author_cell_type']:
   if c not in m:raise ValueError('Missing metadata '+c)
  m['cell_id']=m.index
  if 'brain_region' not in m:m['brain_region']='unspecified'
  if a.diagnosis_map:m['diagnosis']=m.diagnosis.replace(json.loads(a.diagnosis_map.read_text()))
  symbol=v[a.gene_col].fillna(pd.Series(v.index,index=v.index)) if a.gene_col else pd.Series(v.index,index=v.index)
  codes,genes=pd.factorize(symbol);mapper=sparse.csr_matrix((np.ones(len(v)),(np.arange(len(v)),codes)),shape=(len(v),len(genes)))
  mat=h[a.counts];ptr=mat['indptr'][:];chunks=[]
  if mat.attrs.get('encoding-type') not in ['csr_matrix',b'csr_matrix']:raise ValueError('Raw counts must use CSR storage')
  for st in range(0,len(m),2000):
   en=min(st+2000,len(m));lo,hi=int(ptr[st]),int(ptr[en]);values=mat['data'][lo:hi];validate_counts(values)
   chunks.append(sparse.csr_matrix((values,mat['indices'][lo:hi],ptr[st:en+1]-lo),shape=(en-st,len(v)))@mapper)
  x=sparse.vstack(chunks)
  with gzip.open(a.out/'counts.mtx.gz','wb',compresslevel=1) as f:io.mmwrite(f,x.T,field='integer')
  m.to_csv(a.out/'metadata.csv',index=False);pd.DataFrame({'gene':genes}).to_csv(a.out/'genes.csv',index=False)
  (a.out/'COMPLETE.json').write_text(json.dumps({'input':str(a.input),'counts':a.counts,'n_cells':len(m),'n_genes':len(genes),'count_sum':int(x.sum())},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--counts',default='layers/counts');p.add_argument('--sample-col',default='donor_id');p.add_argument('--diagnosis-col',default='diagnosis');p.add_argument('--celltype-col',default='author_cell_type');p.add_argument('--gene-col');p.add_argument('--diagnosis-map',type=Path);export(p.parse_args())
