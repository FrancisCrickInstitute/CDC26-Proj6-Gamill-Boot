#!/usr/bin/env python3
"""Prepare deposited microglial states and exact-cell Fable subsets for claim tests."""
import argparse
import json
import gzip
from pathlib import Path
import anndata as ad
import h5py
import numpy as np
import pandas as pd
from scipy import sparse, io
from inspect_h5ad import read_frame
from aggregate_counts import validate_counts, sum_chunk


def export(x, out, name):
    x = x.copy()
    validate_counts(x.X.data if sparse.issparse(x.X) else x.X)
    x.raw = None
    # Collapse symbols before testing instead of adding arbitrary suffixes.
    codes, symbols = pd.factorize(x.var_names)
    if len(symbols) != x.n_vars:
        mapping = sparse.csr_matrix((np.ones(x.n_vars),(np.arange(x.n_vars),codes)),shape=(x.n_vars,len(symbols)))
        x = ad.AnnData(sparse.csr_matrix(x.X) @ mapping,obs=x.obs.copy(),var=pd.DataFrame(index=symbols))
    x.write_h5ad(out / f'{name}.h5ad')
    keep=x.obs.microglia_subpopulations.isin(['ARM','Homeostatic'])
    m=x.obs.loc[keep].copy()
    keys=pd.MultiIndex.from_arrays([m.sampleID.astype(str),m.microglia_subpopulations.astype(str)])
    codes,unique=pd.factorize(keys,sort=True)
    counts=sum_chunk(sparse.csr_matrix(x.X[keep.to_numpy()]),codes,len(unique))
    meta=pd.DataFrame(unique.tolist(),columns=['donor','state'])
    meta['n_cells']=np.bincount(codes)
    meta.to_csv(out/f'{name}_metadata.csv',index=False)
    pd.DataFrame({'gene':x.var_names}).to_csv(out/f'{name}_genes.csv',index=False)
    with gzip.open(out/f'{name}_counts.mtx.gz','wb') as f:
        io.mmwrite(f,sparse.coo_matrix(counts.T),field='integer')
    return {'cells':x.n_obs,'genes':x.n_vars,'state_counts':x.obs.microglia_subpopulations.value_counts().to_dict()}


def run(a):
    a.outdir.mkdir(exist_ok=False)
    original=ad.read_h5ad(a.source)
    report={'deposited':export(original,a.outdir,'deposited')}
    with h5py.File(a.fable) as h:
        obs=read_frame(h['obs']);var=read_frame(h['var'])
        ids=pd.Index('GSE243292_'+original.obs_names.astype(str))
        indices=obs.index.get_indexer(ids)
        use=indices>=0
        original=original[use].copy(); indices=indices[use]
        # Require the retained cells to be assigned to microglia by Fable.
        micro=obs.iloc[indices].coarse_label.eq('Microglia/Immune').to_numpy()
        indices=indices[micro]; original=original[micro].copy()
        obj=h['layers/counts'];ptr=obj['indptr'][:]
        blocks=[]
        for i in indices:
            lo,hi=int(ptr[i]),int(ptr[i+1])
            blocks.append(sparse.csr_matrix((obj['data'][lo:hi],obj['indices'][lo:hi],[0,hi-lo]),shape=(1,len(var))))
        if not blocks: raise ValueError('No exact microglial cell matches')
        x=ad.AnnData(sparse.vstack(blocks),obs=original.obs.copy(),var=pd.DataFrame(index=var.gene_symbol.astype(str)))
        report['fable_retained']=export(x,a.outdir,'fable_retained')
        report['cell_matching']='Exact study-prefixed obs index; require Fable Microglia/Immune; retain deposited subtype labels'
    (a.outdir/'COMPLETE.json').write_text(json.dumps(report,indent=2,default=int))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True)
    p.add_argument('--fable',type=Path,required=True);p.add_argument('--outdir',type=Path,required=True)
    run(p.parse_args())
