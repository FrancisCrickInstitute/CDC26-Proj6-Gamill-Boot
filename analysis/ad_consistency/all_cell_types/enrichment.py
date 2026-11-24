"""Test Hallmark over-representation using each cell type's tested genes."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy.stats import hypergeom
ROOT=Path(__file__).resolve().parent;out=ROOT/'results'
a=pd.read_csv(out/'all_tested_genes.csv.gz');gmt=ROOT/'reference/MSigDB_Hallmark_2020.gmt'
sets={}
for line in gmt.read_text().splitlines():
 f=line.split('\t');sets[f[0]]=set(f[2:])-{''}
assert len(sets)==50
rows=[]
for cell,d in a.groupby('cell_type'):
 bg=set(d.gene)
 for direction in ['up','down']:
  hit=set(d.loc[(d['adj.P.Val']<.05)&((d.logFC>0) if direction=='up' else (d.logFC<0)),'gene'])
  for term,genes in sets.items():
   measured=genes&bg;overlap=measured&hit
   p=float(hypergeom.sf(len(overlap)-1,len(bg),len(measured),len(hit))) if hit and measured else 1.
   rows.append(dict(cell_type=cell,direction=direction,term=term,P=p,overlap=len(overlap),set_measured=len(measured),hit_count=len(hit),background=len(bg),fold_enrichment=(len(overlap)/len(hit))/(len(measured)/len(bg)) if hit and measured else 0,genes=';'.join(sorted(overlap))))
r=pd.DataFrame(rows);p=r.P.to_numpy();order=np.argsort(p);q=np.minimum.accumulate((p[order]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1];adj=np.empty(len(p));adj[order]=np.minimum(q,1);r['FDR_across_all_pathway_tests']=adj
r.sort_values('P').to_csv(out/'hallmark_enrichment.csv',index=False)
(out/'enrichment_provenance.json').write_text(json.dumps({'library':'MSigDB_Hallmark_2020 via Enrichr','sha256':hashlib.sha256(gmt.read_bytes()).hexdigest(),'tests':len(r),'method':'One-sided hypergeometric over-representation, separate up/down lists; all tested genes per cell type as background; BH across all cell-type/direction/term tests; exploratory'},indent=2))
print(r[r.FDR_across_all_pathway_tests<.05].sort_values('P')[['cell_type','direction','term','overlap','fold_enrichment','FDR_across_all_pathway_tests']].to_string(index=False))
