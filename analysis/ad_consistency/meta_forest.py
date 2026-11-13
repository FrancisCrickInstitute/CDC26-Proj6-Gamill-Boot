"""Plot completed meta-analysis scenarios using the final Sankey style."""
from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from plot_style import apply,COLORS,INK
apply();ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/final_meta';OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT/'added_claims'));from scoring import score
source=ROOT/'expanded/results/meta_sensitivity.csv';panel=ROOT/'added_claims/claims.csv'
m=pd.read_csv(source);claims=pd.read_csv(panel)
scenarios={'primary_AD':'AD / control','AD_plus_EOAD':'AD + EOAD / control','AD_plus_EOAD_preclinical':'AD + EOAD + preclinical\n/ control','AD_plus_DSAD_preclinical':'AD + DSAD + preclinical\n/ control'}
ids=[c for c in claims.claim_id if c in set(m.loc[m.state.eq('estimated'),'claim_id'])];assert len(ids)==11
fig,axes=plt.subplots(1,4,figsize=(20,8),sharey=True,sharex=True)
fig.subplots_adjust(left=.17,right=.985,top=.88,bottom=.13,wspace=.12)
lookup=claims.set_index('claim_id');labels=[];rows=[]
for cid in ids:
 c=lookup.loc[cid];labels.append(c.gene+' · '+c.evaluation_cell_type)
for ax,(scenario,title) in zip(axes,scenarios.items()):
 ax.axvline(0,color='#9AA6B1',ls='--',lw=1,zorder=0)
 for i,cid in enumerate(ids):
  y=len(ids)-1-i;r=m[m.scenario.eq(scenario)&m.claim_id.eq(cid)];assert len(r)==1;r=r.iloc[0]
  if r.state=='estimated':
   status=score(r.logFC,r.P,r.expected_direction);color=COLORS[status]
   ax.errorbar(r.logFC,y,xerr=[[r.logFC-r.CI_low],[r.CI_high-r.logFC]],fmt='D',color=color,capsize=3,lw=1.6,ms=5)
   ax.text(12.5,y,f'k={int(r.k)}',ha='right',va='center',fontsize=10,color=INK,bbox=dict(facecolor='white',edgecolor='none',pad=1))
   rows.append({**r.to_dict(),'status':status})
  else:ax.text(0,y,'Fewer than 2 studies',ha='center',va='center',fontsize=10,color=COLORS['not_testable'],bbox=dict(facecolor='white',edgecolor='none',pad=1))
 ax.set_title(title,fontsize=12,weight='bold',pad=18)
 ax.set_xlim(-12.6,12.8);ax.set_xticks([-10,-5,0,5,10]);ax.set_ylim(-.7,len(ids)-.3)
 ax.set_yticks(range(len(ids)),labels[::-1]);ax.tick_params(axis='y',length=0)
 ax.grid(axis='y',color='#E3E8ED',lw=.6);ax.set_axisbelow(True)
 for edge in ['top','right','left']:ax.spines[edge].set_visible(False)
 ax.spines['bottom'].set_color('#9AA6B1')
 ax.set_xlabel('log₂ fold change · 95% interval',labelpad=12,fontsize=11)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'ad_meta_forest.{ext}',dpi=200,transparent=True)
svg=OUT/'ad_meta_forest.svg';svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
pd.DataFrame(rows).to_csv(OUT/'plotted_estimates.csv',index=False)
coverage=claims[['claim_id','paper','gene','evaluation_cell_type']].copy();coverage['has_multistudy_estimate']=coverage.claim_id.isin(ids);coverage['reason']=np.where(coverage.has_multistudy_estimate,'Estimated in at least one scenario','Fewer than two eligible independent study estimates for this claim/population');coverage.to_csv(OUT/'panel_coverage.csv',index=False)
paths=[source,panel,Path(__file__),ROOT/'plot_style.py',ROOT/'added_claims/scoring.py']
(OUT/'PROVENANCE.json').write_text(json.dumps({'inputs':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'registered_claims':42,'claims_with_multistudy_estimates':11,'new_claims_with_multistudy_estimates':0,'method':'REML; modified Hartung-Knapp; t(k-1); nominal P support'},indent=2))
print(pd.DataFrame(rows).groupby(['scenario','status']).size().to_string())
