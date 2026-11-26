"""Read original author counts and labels, keeping claimed cell populations."""
import sys,gzip
from pathlib import Path
import pandas as pd,numpy as np
from scipy import sparse,io
root,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=False)
m=pd.read_csv(root/'GSE138852_covariates.csv.gz',index_col=0);m=m[m['oupSample.cellType'].isin(['mg','endo'])|m['oupSample.subclustID'].eq('a2')].copy()
header=pd.read_csv(root/'GSE138852_counts.csv.gz',nrows=0).columns
cols=[header[0]]+list(m.index);chunks=[];genes=[]
for d in pd.read_csv(root/'GSE138852_counts.csv.gz',usecols=cols,index_col=0,chunksize=1000):
 d=d.loc[:,m.index];v=d.to_numpy();assert np.isfinite(v).all() and (v>=0).all() and (v==np.round(v)).all();chunks.append(sparse.csr_matrix(v));genes.extend(d.index)
x=sparse.vstack(chunks);m['diagnosis']=m['oupSample.batchCond'].replace({'AD':'AD','Control':'Control','CTRL':'Control','control':'Control','ct':'Control'});m['donor_id']=['_'.join(i.split('_')[1:]) for i in m.index];m['author_cell_type']=m['oupSample.cellType'];m['author_subcluster']=m['oupSample.subclustID'];m.to_csv(out/'metadata.csv',index_label='cell_id');pd.DataFrame({'gene':genes}).to_csv(out/'genes.csv',index=False)
with gzip.open(out/'counts.mtx.gz','wb') as f:io.mmwrite(f,x,field='integer')
print(m.groupby(['diagnosis','donor_id']).size(),flush=True);(out/'COMPLETE').write_text('complete')
