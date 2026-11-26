"""Summarize all broad cell-type models and study sensitivity."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent;source=ROOT/'download/results';out=ROOT/'results';out.mkdir(exist_ok=True)
status=pd.read_csv(source/'status.csv');main=status[(status.variant=='all')&(status.state=='complete')]
def read(r):return pd.read_csv(source/'de'/f'{int(r.id):03d}.csv.gz')
frames=[]
for _,r in main.iterrows():
 d=read(r);d['cell_type']=r.cell_type;d['studies']=r.k
 variants=status[(status.cell_type==r.cell_type)&(status.state=='complete')]
 loo=variants[variants.variant.str.startswith('omit:') & variants.variant.str[5:].isin(r.studies.split(';'))]
 d['loo_expected']=int(r.k);d['loo_completed']=len(loo);d['loo_tested']=0;d['loo_same_direction']=0;d['loo_FDR_supported']=0;d['loo_max_FDR']=0.;d['loo_min_abs_logFC']=np.inf
 for _,v in loo.iterrows():
  t=read(v).set_index('gene').reindex(d.gene)
  fc=t.logFC.to_numpy();q=t['adj.P.Val'].to_numpy();present=np.isfinite(fc)
  same=np.sign(fc)==np.sign(d.logFC.to_numpy())
  d['loo_tested']+=present;d['loo_same_direction']+=same;d['loo_FDR_supported']+=same&(q<.05)
  d['loo_max_FDR']=np.maximum(d.loo_max_FDR,np.where(present,q,1))
  d['loo_min_abs_logFC']=np.minimum(d.loo_min_abs_logFC,np.where(present,np.abs(fc),0))
 for key in ['strict_AD','age_sex']:
  z=variants[variants.variant==key]
  if len(z):
   t=read(z.iloc[0]).set_index('gene').reindex(d.gene)
   d[key+'_logFC']=t.logFC.to_numpy();d[key+'_FDR']=t['adj.P.Val'].to_numpy();d[key+'_studies']=z.iloc[0].k
  else:d[key+'_logFC']=np.nan;d[key+'_FDR']=np.nan;d[key+'_studies']=0
 d['stable_direction']=(d.studies>=3)&(d.loo_completed==d.loo_expected)&(d.loo_same_direction==d.loo_expected)
 d['supported_every_omission']=d.stable_direction&(d.loo_FDR_supported==d.loo_expected)
 frames.append(d)
a=pd.concat(frames,ignore_index=True)
p=a['P.Value'].to_numpy();order=np.argsort(p);q=np.minimum.accumulate((p[order]*len(p)/np.arange(1,len(p)+1))[::-1])[::-1];globalq=np.empty(len(p));globalq[order]=np.minimum(q,1);a['FDR_all_cell_types']=globalq
# A stricter exploratory shortlist needs global correction and every study omission.
a['shortlist']=a['adj.P.Val'].lt(.05)&a.FDR_all_cell_types.lt(.05)&a.supported_every_omission
hits=a[a['adj.P.Val']<.05].copy();hits.sort_values(['shortlist','FDR_all_cell_types'],ascending=[False,True]).to_csv(out/'all_hits.csv',index=False)
a.to_csv(out/'all_tested_genes.csv.gz',index=False)
a[a.shortlist].sort_values('FDR_all_cell_types').to_csv(out/'study_robust_shortlist.csv',index=False)
rows=[]
for _,r in main.iterrows():
 d=a[a.cell_type==r.cell_type];s=d[d['adj.P.Val']<.05]
 rows.append(dict(cell_type=r.cell_type,studies=r.k,cells=r.n_cells,case_profiles=r.n_case,control_profiles=r.n_control,tested=len(d),hits=len(s),up=sum(s.logFC>0),down=sum(s.logFC<0),global_FDR_hits=sum(d.FDR_all_cell_types<.05),stable_direction_hits=sum(s.stable_direction),supported_every_omission=sum(s.supported_every_omission),shortlist=sum(d.shortlist)))
summary=pd.DataFrame(rows);summary.to_csv(out/'cell_type_summary.csv',index=False)
status[status.state!='complete'].to_csv(out/'untestable_models.csv',index=False)
print(summary.to_string(index=False));print('GENE_CELL_HITS',len(hits),'UNIQUE_GENES',hits.gene.nunique(),'GLOBAL_HITS',sum(a.FDR_all_cell_types<.05),'SHORTLIST',sum(a.shortlist))
print('SHORTLIST TOP PER TYPE')
print(a[a.shortlist].sort_values('FDR_all_cell_types').groupby('cell_type').head(5)[['cell_type','gene','logFC','FDR_all_cell_types','loo_max_FDR','strict_AD_FDR']].to_string(index=False))
# Check the two broad models that have identical definitions in the earlier analysis.
checks=[]
for cell,num in [('Endothelial','017'),('Oligodendrocyte','007')]:
 old=pd.read_csv(ROOT.parent/'completion/results/results/all_AD_related/de'/f'{num}.csv.gz').set_index('gene');new=a[a.cell_type==cell].set_index('gene')
 assert set(old.index)==set(new.index),cell
 error=float(np.max(np.abs(old.logFC-new.loc[old.index,'logFC'])))
 assert error<1e-8,(cell,error)
 checks.append({'cell_type':cell,'max_effect_difference':error})
(out/'verification.json').write_text(json.dumps({'earlier_model_checks':checks,'gene_cell_tests':len(a),'hits':len(hits),'unique_hit_genes':int(hits.gene.nunique()),'global_FDR_hits':int(sum(a.FDR_all_cell_types<.05)),'shortlist':int(sum(a.shortlist))},indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'svg.fonttype':'none'})
s=summary.sort_values('hits');fig,ax=plt.subplots(figsize=(11,max(6,len(s)*.48+2.5)))
fig.subplots_adjust(left=.27,right=.90,bottom=.22,top=.83)
y=np.arange(len(s));ax.barh(y,-s.down,color='#B75F4C',label='Lower in cases');ax.barh(y,s.up,color='#087E80',label='Higher in cases')
ax.set_yticks(y,s.cell_type);ax.axvline(0,color='#647580',lw=.7);ax.set_xlabel('Significant gene–cell-type results (FDR < 0.05 within each model)')
for i,(_,r) in enumerate(s.iterrows()):ax.text(r.up+max(s.up)*.025,i,f'{r.hits:,} hits · {r.studies} studies',va='center',fontsize=9)
ax.set_xlim(-max(s.down)*1.15,max(s.up)*1.75);ax.legend(frameon=False,loc='lower right');ax.grid(axis='x',alpha=.15)
for side in ['top','right','left']:ax.spines[side].set_visible(False)
fig.text(.06,.94,'AD-related expression changes across broad cell types',fontsize=18,weight='bold')
fig.text(.06,.89,f'{len(hits):,} gene–cell-type hits · {hits.gene.nunique():,} distinct genes · {len(summary)} fitted cell types',fontsize=12)
fig.text(.06,.07,'Raw counts aggregated by donor/pool; models adjust for study–region. Cases include AD, EOAD, DSAD and preclinical AD.\nBroad labels are disjoint; Microglia/PVM includes perivascular macrophages. Hit counts depend on sample support and power.\nStudy-robust shortlist requires global FDR < 0.05 and same-direction FDR < 0.05 after every study omission (≥3 studies).',fontsize=9,linespacing=1.5)
for ext in ['png','pdf','svg']:fig.savefig(out/f'all_cell_types_hits.{ext}',dpi=180)
