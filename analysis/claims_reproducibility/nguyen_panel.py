"""Test all registered microglial state claims using the deposited author labels."""
import sys,json
from pathlib import Path
import anndata as ad,scanpy as sc,pandas as pd,numpy as np
r=Path(sys.argv[1]);out=r/'claim_panel/GSE243292_v2';out.mkdir(parents=True,exist_ok=False)
claims=pd.read_csv(r/'scripts/claims.csv');claims=claims[claims.study.eq('GSE243292')];results=[]
for route in ['deposited','fable_retained']:
 a=ad.read_h5ad(r/f'cd163_inputs_v2/{route}.h5ad');a.var['mt']=a.var_names.str.startswith('MT-');sc.pp.calculate_qc_metrics(a,qc_vars=['mt'],percent_top=None,inplace=True)
 a=a[(a.obs.n_genes_by_counts>=200)&(a.obs.n_genes_by_counts<=4000)&(a.obs.pct_counts_mt<5)].copy();sc.pp.filter_genes(a,min_cells=10);sc.pp.normalize_total(a,target_sum=1e4);sc.pp.log1p(a)
 for state in ['ARM','Motile','Dystrophic']:
  b=a[a.obs.microglia_subpopulations.isin([state,'Homeostatic'])].copy();sc.tl.rank_genes_groups(b,groupby='microglia_subpopulations',groups=[state],reference='Homeostatic',method='wilcoxon',corr_method='benjamini-hochberg',tie_correct=False)
  df=sc.get.rank_genes_groups_df(b,group=state).rename(columns={'names':'gene','logfoldchanges':'logFC','pvals':'pval','pvals_adj':'padj'});df['method']='Scanpy Wilcoxon BH';df['cell_type']=state;df['comparison']=state+' vs homeostatic';df['route']=route;df.to_csv(out/f'{route}_{state}_de.csv.gz',index=False)
  c=claims[claims.cell_type.eq(state)];z=c.merge(df,on=['gene','cell_type','comparison']);results.append(z)
pd.concat(results).to_csv(out/'claim_estimates.csv',index=False);(out/'COMPLETE').write_text('complete')
