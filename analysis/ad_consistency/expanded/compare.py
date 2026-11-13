"""Compare AD claims across six studies with explicit secondary disease contexts."""
from pathlib import Path
import sys,json
import pandas as pd
ROOT=Path(__file__).resolve().parent;PARENT=ROOT.parent
sys.path.insert(0,str(PARENT/'combined'))
from meta import estimate,bh
old=pd.read_csv(PARENT/'results/claim_effects.csv');old=old[old.model.eq('unadjusted')].copy();old['contrast']='AD vs Control';old['contrast_id']=old.study
new=pd.read_csv(ROOT/'results/claim_effects.csv');new=new[new.model.eq('unadjusted')].copy()
all_effects=pd.concat([old,new],ignore_index=True);all_effects.to_csv(ROOT/'results/six_study_effects.csv',index=False)
claims=pd.read_csv(PARENT/'claims.csv');rows=[]
scenarios={'primary_AD':[], 'AD_plus_EOAD':['farrell_eoad'], 'AD_plus_EOAD_preclinical':['farrell_eoad','rodriguez_preclinical'], 'AD_plus_DSAD_preclinical':['farrell_dsad','rodriguez_preclinical']}
for scenario,tags in scenarios.items():
 data=pd.concat([old,new[new.contrast_id.isin(tags)]],ignore_index=True)
 for _,c in claims.iterrows():
  z=data[data.claim_id.eq(c.claim_id)]
  if z.study.duplicated().any():raise ValueError('Cannot count shared Farrell controls twice')
  record=dict(scenario=scenario,claim_id=c.claim_id,gene=c.gene,cell_type=c.evaluation_cell_type,expected_direction=c.direction,studies=';'.join(z.study),contrasts=';'.join(z.contrast),k=len(z))
  if len(z)<2:rows.append(dict(**record,state='insufficient_studies'));continue
  r,_=estimate(z.logFC,z.SE);record.update(r)
  rows.append(dict(**record,state='estimated',same_direction=bool((z.logFC>0).all() or (z.logFC<0).all())))
result=pd.DataFrame(rows)
for scenario in scenarios:
 mask=result.scenario.eq(scenario)&result.state.eq('estimated');result.loc[mask,'BH_FDR_tested_claims']=bh(result.loc[mask,'P'])
result.to_csv(ROOT/'results/meta_sensitivity.csv',index=False)
summary={s:{'claims_estimable':int((result.scenario.eq(s)&result.state.eq('estimated')).sum()),'claims_FDR_lt_005':int((result.scenario.eq(s)&result.BH_FDR_tested_claims.lt(.05)).sum())} for s in scenarios}
(ROOT/'results/headline.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
# Show the original six comparable claims, with each new disease contrast labelled.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
panel=claims[claims.claim_id.isin(pd.read_csv(PARENT/'results/consistency.csv').query('studies_estimated >= 2').claim_id)]
labels=[('GSE243292','Nguyen · AD'),('GSE138852','Grubman · AD (pools)'),('GSE303823','Chia · AD'),('farrell_eoad','Farrell · EOAD'),('farrell_dsad','Farrell · DSAD'),('rodriguez_preclinical','Rodriguez · preclinical')]
fig,axes=plt.subplots(2,3,figsize=(19,11),facecolor='#FAFBFD');fig.subplots_adjust(left=.15,right=.97,bottom=.16,top=.83,wspace=.6,hspace=.55)
for ax,(_,c) in zip(axes.flat,panel.iterrows()):
 ax.set_facecolor('#FAFBFD');ax.axvline(0,c='#9AA6B1',ls='--',lw=1);ax.set_title(c.gene+' · '+c.evaluation_cell_type,loc='left',fontsize=12,weight='bold')
 z=all_effects[all_effects.claim_id.eq(c.claim_id)]
 for y,(tag,label) in enumerate(labels):
  r=z[z.contrast_id.eq(tag)]
  if r.empty:ax.text(.02,y,'not estimable',transform=ax.get_yaxis_transform(),fontsize=9,color='#999999',va='center');continue
  assert len(r)==1;r=r.iloc[0];color='#547F9F' if y<3 else '#A87849'
  ax.errorbar(r.logFC,y,xerr=[[r.logFC-r.CI_low],[r.CI_high-r.logFC]],fmt='o',color=color,capsize=3)
 ax.set_yticks(range(len(labels)),[label for _,label in labels],fontsize=9);ax.set_ylim(5.6,-.6);ax.set_xlabel('log₂ fold change versus control',fontsize=9);ax.grid(axis='x',alpha=.2)
 for side in ['top','right','left']:ax.spines[side].set_visible(False)
fig.text(.04,.95,'AD claims across additional disease contexts',fontsize=26,weight='bold',color='#24364A')
fig.text(.04,.9,'Same claim panel and donor/pool models · EOAD, DSAD and preclinical pathology remain separate contrasts',fontsize=12,color='#526375')
fig.text(.04,.07,'Points and 95% intervals are study-specific estimates. Missing estimates reflect annotation, donor support or gene filtering.\nFarrell EOAD and DSAD share controls; they are never counted as independent studies in one meta-analysis.',fontsize=11,color='#526375',linespacing=1.6)
fig.text(.04,.025,'Estrella contributes endothelial estimates, not these microglia/oligodendrocyte panels. Original primary AD/control results remain unchanged.',fontsize=11,color='#526375')
for ext in ['pdf','png']:fig.savefig(ROOT/'results'/f'expanded_study_forest.{ext}',dpi=170,facecolor=fig.get_facecolor())
