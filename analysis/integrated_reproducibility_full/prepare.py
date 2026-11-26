"""Aggregate all QC-passing nuclei into study-specific donor/pool profiles."""
import sys,json,gzip,hashlib
from pathlib import Path
import h5py,numpy as np,pandas as pd
from scipy import sparse,io
from inspect_h5ad import read_frame
KEYS=['study','donor_id','brain_region','cell_type']
def select(obs,cap=None,seed=20261113):
    required=KEYS+['diagnosis','qc_recommended_keep']
    if obs[required].isna().any().any(): raise ValueError('Missing required metadata')
    if obs.study.eq('GSE263468').any(): raise ValueError('Excluded study is present')
    keep=obs.qc_recommended_keep.eq(True)
    eligible=obs.loc[keep].copy()
    if cap is None: return eligible.sort_index()
    # Stable hashes make selection independent of input row order.
    eligible['_order']=[hashlib.sha256(f'{seed}:{c}'.encode()).hexdigest() for c in eligible.index]
    return eligible.sort_values('_order').groupby(KEYS,sort=True,dropna=False).head(cap).drop(columns='_order').sort_index()
def run(src,out):
    out=Path(out);out.mkdir(exist_ok=False)
    with h5py.File(src) as h:
        obs=read_frame(h['obs']);var=read_frame(h['var'])
        for c in obs:
            if not pd.api.types.is_numeric_dtype(obs[c]): obs[c]=obs[c].replace({'nan':None,'None':None,'NA':None,'':None})
        selected=select(obs)
        selected.to_csv(out/'selected_cells.csv.gz',index_label='cell_id')
        obs.groupby(KEYS,dropna=False).size().rename('available_cells').to_csv(out/'available_support.csv')
        tuples=pd.MultiIndex.from_frame(selected[KEYS]);code,unique=pd.factorize(tuples,sort=True)
        meta=pd.DataFrame(unique.tolist(),columns=KEYS)
        conflicts=[]
        fields=['diagnosis','ad_subtype','ad_stage','age','sex','donor_pooled','amyloid_status','tau_status']
        for c in fields:
            vals=[]
            for k in range(len(meta)):
                v=selected.iloc[np.flatnonzero(code==k)][c].dropna().unique()
                if len(v)>1:
                    if c not in ['amyloid_status','tau_status']: raise ValueError(f'Conflicting {c} within biological replicate: {meta.iloc[k].to_dict()}')
                    conflicts.append({'field':c,'values':str(v.tolist()),**meta.iloc[k].to_dict()});v=[]
                vals.append(v[0] if len(v) else None)
            meta[c]=vals
        pd.DataFrame(conflicts).to_csv(out/'unused_metadata_conflicts.csv',index=False)
        meta['n_cells']=np.bincount(code,minlength=len(meta));meta['pb_id']=['pb_'+str(i) for i in range(len(meta))]
        codes=np.full(len(obs),-1,dtype=int);codes[obs.index.get_indexer(selected.index)]=code
        symbols=var.index.astype(str)
        if 'gene_symbol' in var: symbols=var.gene_symbol.fillna(pd.Series(symbols,index=var.index)).astype(str)
        gc,genes=pd.factorize(symbols,sort=False)
        mapper=sparse.csr_matrix((np.ones(len(var),dtype=np.int64),(np.arange(len(var)),gc)),shape=(len(var),len(genes)))
        x=h['layers/counts']
        if x.attrs['encoding-type']!='csr_matrix':raise ValueError('CSR raw counts required')
        sums=np.zeros((len(meta),len(genes)),dtype=np.int64);ptr=x['indptr'][:];total=0
        for start in range(0,len(obs),2000):
            end=min(start+2000,len(obs));cs=codes[start:end];take=cs>=0
            if not take.any():continue
            lo,hi=int(ptr[start]),int(ptr[end]);v=x['data'][lo:hi]
            if not (np.isfinite(v).all() and (v>=0).all() and (v==np.floor(v)).all()):raise ValueError('Invalid counts')
            chunk=sparse.csr_matrix((v,x['indices'][lo:hi],ptr[start:end+1]-lo),shape=(end-start,len(var)))[take].astype(np.int64)
            assignment=sparse.csr_matrix((np.ones(take.sum(),dtype=np.int64),(cs[take],np.arange(take.sum()))),shape=(len(meta),take.sum()))
            sums+=(assignment@chunk@mapper).toarray();total+=int(chunk.sum())
            if start%20000==0:print('cells scanned',end,flush=True)
        assert int(sums.sum())==total
        meta.to_csv(out/'metadata.csv',index=False);pd.DataFrame({'gene':genes}).to_csv(out/'genes.csv',index=False)
        with gzip.open(out/'counts.mtx.gz','wb') as f:io.mmwrite(f,sparse.coo_matrix(sums.T),field='integer')
        stat=Path(src).stat()
        (out/'COMPLETE.json').write_text(json.dumps({'source':src,'source_size':stat.st_size,'source_mtime_ns':stat.st_mtime_ns,'count_layer':'layers/counts','seed':None,'cap':None,'strata':KEYS,'input_cells':len(obs),'selected_cells':len(selected),'pseudobulks':len(meta),'genes':len(genes),'count_sum':total,'qc_filter':'qc_recommended_keep == True','duplicate_gene_symbols':'summed','scope':'full QC-passing integrated dataset; exploratory cross-study comparisons'},indent=2))
if __name__=='__main__':run(*sys.argv[1:])
