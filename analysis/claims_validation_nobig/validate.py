"""Code-only validation of one frozen paper panel on the approved no-big object."""
import argparse,csv,datetime,gzip,json,os,subprocess,sys,traceback
from pathlib import Path
from contract import ROOT,SOURCE,STUDIES,sha,validate_lock

def verdict(claim,estimate):
 import math
 if estimate is None:return 'untestable','Gene absent or excluded by the declared method filter.'
 fc=float(estimate['logFC']);p=float(estimate['padj']);alpha=float(claim['alpha']);cut=float(claim['min_abs_logfc']);reason=''
 if claim['paper']=='chia2025':p=float(estimate['pval']);alpha=.05;cut=0;reason='Stated pseudobulk criterion: nominal P<.05; reconstructed on retained nuclei.'
 if claim['paper']=='rodriguez2025' and claim['gene']=='RELN' and claim['cell_type']=='Inhibitory neuron':p=float(estimate['pval']);reason='Published claim uses nominal P; report FDR separately.'
 if not math.isfinite(fc):return 'untestable','No finite model estimate.'
 same=(fc>0 if claim['direction']=='up' else fc<0);sig=math.isfinite(p) and p<alpha and abs(fc)>cut
 return (('reproduced' if sig else 'direction_only') if same else ('contradicted' if sig else 'not_reproduced')),reason

def extract(lock,study):
 import h5py,numpy as np,pandas as pd
 from scipy import sparse
 from h5ad_metadata import read_frame
 schema=json.loads(Path(lock['schema']['path']).read_text())
 with h5py.File(SOURCE) as h:
  obs=read_frame(h['obs']);var=read_frame(h['var'])
  if set(obs[schema['columns']['study']].unique())!=STUDIES:raise ValueError('Unexpected studies in input')
  m=pd.DataFrame({k:obs[v] for k,v in schema['columns'].items()},index=obs.index)
  for col,values in schema.get('value_maps',{}).items():m[col]=m[col].replace(values)
  use=m.study.eq(study).to_numpy();m=m.loc[use].copy()
  labels=pd.read_csv(lock['labels']['path'],dtype=str).set_index('cell_id')
  for col in labels:m[col]=labels[col].reindex(m.index)
  symbols=var[schema['gene_col']].fillna(pd.Series(var.index,index=var.index)).astype(str).replace(schema.get('gene_aliases',{}));codes,genes=pd.factorize(symbols)
  mapper=sparse.csr_matrix((np.ones(len(var)),(np.arange(len(var)),codes)),shape=(len(var),len(genes)))
  a=h['layers/counts']
  if a.attrs.get('encoding-type') not in ['csr_matrix',b'csr_matrix']:raise ValueError('Raw matrix must use CSR storage')
  ptr=a['indptr'][:];parts=[]
  for st in range(0,len(obs),2000):
   en=min(st+2000,len(obs));mask=use[st:en]
   if not mask.any():continue
   lo,hi=int(ptr[st]),int(ptr[en]);values=a['data'][lo:hi]
   if not (np.isfinite(values).all() and (values>=0).all() and (values==np.round(values)).all()):raise ValueError('Counts are not finite nonnegative integers')
   x=sparse.csr_matrix((values,a['indices'][lo:hi],ptr[st:en+1]-lo),shape=(en-st,len(var)))
   parts.append(x[mask]@mapper)
  if not parts:raise ValueError('No cells for the declared study')
  return sparse.vstack(parts).tocsr(),m,genes

def run_panel(paper,lock,out):
 import numpy as np,pandas as pd
 from scipy import io
 cfg=json.loads((ROOT/'papers'/f'{paper}.json').read_text());claims=pd.read_csv(ROOT/'claims.csv').fillna({'brain_region':''});claims=claims[claims.paper.eq(paper)]
 if len(claims)!=cfg['claim_count']:raise ValueError('Unexpected claim count')
 rows=[];method=cfg['primary_method']
 if method=='wilcoxon':
  import pandas as pd
  labels=pd.read_csv(lock['labels']['path'],dtype=str)
  if 'microglia_subpopulations' not in labels or not labels.microglia_subpopulations.notna().any():
   method=None;cfg['primary_unavailable_reason']='Frozen author microglial state labels are unavailable.'
 if method is None:
  for _,c in claims.iterrows():rows.append({**c.to_dict(),'verdict':'untestable','reason':cfg['primary_unavailable_reason'],'method':'not identifiable or subtype unavailable'})
 else:
  x,m,genes=extract(lock,cfg['study']);np.random.seed(lock['seed'])
  if method=='wilcoxon':
   import anndata as ad,scanpy as sc
   parent=m.get('microglia_subpopulations',pd.Series(index=m.index,dtype=object)).notna().to_numpy()
   a=ad.AnnData(x[parent],obs=m.loc[parent].copy(),var=pd.DataFrame(index=genes));a.var['mt']=a.var_names.str.startswith('MT-');sc.pp.calculate_qc_metrics(a,qc_vars=['mt'],percent_top=None,inplace=True)
   a=a[(a.obs.n_genes_by_counts>=200)&(a.obs.n_genes_by_counts<=4000)&(a.obs.pct_counts_mt<5)].copy();sc.pp.filter_genes(a,min_cells=10);sc.pp.normalize_total(a,target_sum=1e4);sc.pp.log1p(a)
  keys=['cell_type','data_label','label_column','case','control','brain_region']
  for k,(values,c) in enumerate(claims.groupby(keys,dropna=False,sort=False)):
   cell,label,column,case,control,region=values;reason='';de=None;dest=out/f'contrast_{k:03d}';dest.mkdir()
   if paper=='grubman2019' and cell in ['a2','OPC subpopulations']:reason='Exact reference population is unspecified or ambiguous; no replacement contrast.'
   elif column not in m or not m[column].eq(label).any():reason='Frozen exact author label unavailable; no new subtype inference.'
   elif method=='wilcoxon':
    if column not in a.obs or not set([case,control])<=set(a.obs[column].dropna()):reason='State comparison lacks one group after QC.'
    else:
     take=a.obs[column].isin([case,control])
     if region:take=take&a.obs.brain_region.eq(region)
     b=a[take].copy()
     if not set([case,control])<=set(b.obs[column].dropna()):raise ValueError('Declared region lacks one state group')
     b.obs[column]=b.obs[column].astype('category')
     sc.tl.rank_genes_groups(b,groupby=column,groups=[case],reference=control,method='wilcoxon',corr_method='benjamini-hochberg',tie_correct=False)
     de=sc.get.rank_genes_groups_df(b,group=case).rename(columns={'names':'gene','logfoldchanges':'logFC','pvals':'pval','pvals_adj':'padj'})
   else:
    take=m[column].eq(label)&m.diagnosis.isin([case,control])
    if region:take=take&m.brain_region.eq(region)
    mm=m.loc[take].copy();xx=x[take.to_numpy()]
    if mm.empty or not set([case,control])<=set(mm.diagnosis):reason='No exact region, annotation and disease comparison in frozen metadata.'
    elif mm.donor_id.isna().any():reason='Missing donor identifiers.'
    elif method=='deseq2_sex' and ('sex' not in mm or mm.sex.isna().any()):reason='Required sex covariate is missing; no automatic covariate removal.'
    elif method.startswith('deseq2') and any(mm.groupby('diagnosis').donor_id.nunique().reindex([case,control],fill_value=0)<2):reason='Fewer than two donors per comparison group.'
    elif method=='edger' and any(mm.diagnosis.value_counts().reindex([case,control],fill_value=0)<3):reason='Fewer than three cells per group.'
    else:
     mm.to_csv(dest/'metadata.csv',index_label='cell_id');pd.DataFrame({'gene':genes}).to_csv(dest/'genes.csv',index=False)
     with gzip.open(dest/'counts.mtx.gz','wb',compresslevel=1) as f:io.mmwrite(f,xx.T,field='integer')
     # This is the only numerical subprocess. No command is accepted from configuration.
     with (dest/'model.log').open('w') as log:subprocess.run(['Rscript',str(ROOT/'engine.R'),str(ROOT),str(dest),method,case,control,str(dest/'de_results.csv')],stdout=log,stderr=subprocess.STDOUT,check=True)
     de=pd.read_csv(dest/'de_results.csv')
   if de is not None:
    if de.gene.duplicated().any():raise ValueError('DE table has duplicate symbols')
    de.to_csv(dest/'de_results.csv.gz',index=False)
   for _,claim in c.iterrows():
    found=None if de is None else de[de.gene.eq(claim.gene)]
    estimate=None if found is None or found.empty else found.iloc[0].to_dict()
    v,why=('untestable',reason) if reason else verdict(claim,estimate)
    rows.append({**claim.to_dict(),**({} if estimate is None else estimate),'verdict':v,'reason':why,'method':method,'scope':'six-study retained nuclei'})
 result=pd.DataFrame(rows)
 if set(result.claim_id)!=set(claims.claim_id) or result.claim_id.duplicated().any():raise ValueError('Incomplete or duplicated verdict set')
 result.to_csv(out/'verdicts.csv',index=False)
 return result.verdict.value_counts().to_dict()

def main(paper=None):
 p=argparse.ArgumentParser();p.add_argument('--paper',choices=[x.stem for x in (ROOT/'papers').glob('*.json')],required=paper is None);p.add_argument('--lock',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();paper=paper or a.paper
 for name in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[name]='1'
 lock_hash=sha(a.lock);lock=json.loads(a.lock.read_text());validate_lock(lock)
 a.out.mkdir(parents=True,exist_ok=False)
 (a.out/'frozen_lock.json').write_text(json.dumps(lock,indent=2))
 try:
  counts=run_panel(paper,lock,a.out)
  if sha(a.lock)!=lock_hash:raise ValueError('Lock changed during execution')
  validate_lock(lock)
  receipt={'paper':paper,'source':lock['source'],'lock_sha256':sha(a.lock),'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verdict_counts':counts,'outputs':{str(f.relative_to(a.out)):sha(f) for f in sorted(a.out.rglob('*')) if f.is_file()}}
  (a.out/'COMPLETE.json').write_text(json.dumps(receipt,indent=2))
 except Exception:
  (a.out/'FAILED.txt').write_text(traceback.format_exc());raise
if __name__=='__main__':main()
