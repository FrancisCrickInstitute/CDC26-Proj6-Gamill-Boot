"""Summarize completed joint scenarios and their study/covariate sensitivities."""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results';rows=[];models=[]
primary=pd.read_csv(ROOT.parent/'combined/results/joint/joint_effects.csv');primary['scenario']='primary_AD';rows.append(primary)
for p in sorted((OUT/'results').iterdir()):
 if not p.is_dir():continue
 e=pd.read_csv(p/'joint_effects.csv');e['scenario']=p.name;rows.append(e)
 s=pd.read_csv(p/'status.csv');s['scenario']=p.name;models.append(s)
effects=pd.concat(rows,ignore_index=True);effects.to_csv(OUT/'all_joint_effects.csv',index=False)
status=pd.concat(models,ignore_index=True);status.to_csv(OUT/'all_model_status.csv',index=False)
base=effects[effects.variant.eq('all')].copy();base.to_csv(OUT/'scenario_comparison.csv',index=False)
sensitivity=[]
for _,r in base.iterrows():
 z=effects[effects.scenario.eq(r.scenario)&effects.claim_id.eq(r.claim_id)&effects.variant.str.startswith('omit:')&effects.state.eq('estimated')]
 z=z[z.variant.str[5:].isin(r.studies.split(';'))]
 sensitivity.append(dict(scenario=r.scenario,claim_id=r.claim_id,gene=r.gene,cell_type=r.cell_type,k=r.k,logFC=r.logFC,FDR=r.FDR,loo_min=z.logFC.min(),loo_max=z.logFC.max(),loo_sign_change=bool(((z.logFC>0)!=(r.logFC>0)).any()) if len(z) else None))
pd.DataFrame(sensitivity).to_csv(OUT/'study_sensitivity.csv',index=False)
cov=effects[effects.variant.eq('age_sex')].copy();cov['adjustment_effect_change']=cov.logFC-cov.matched_baseline_logFC;cov.to_csv(OUT/'age_sex_sensitivity.csv',index=False)
summary={s:{'claims_estimated':int(z.state.eq('estimated').sum()),'nominal_P_lt_005':int(z['P.Value'].lt(.05).sum()),'full_gene_FDR_lt_005':int(z.FDR.lt(.05).sum()),'multi_study_claims':int(z.k.ge(2).sum())} for s,z in base.groupby('scenario')}
(OUT/'headline.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
old=base[base.scenario.eq('primary_AD')];new=base[base.scenario.eq('all_AD_related')]
z=old.merge(new,on=['claim_id','gene','cell_type'],suffixes=('_old','_new'),validate='one_to_one');z=z[z.cell_type.ne('Capillary EC')].reset_index(drop=True)
fig,ax=plt.subplots(figsize=(12,10),facecolor='white');fig.subplots_adjust(left=.30,right=.96,top=.90,bottom=.20)
for i,r in z.iterrows():
 for offset,suffix,color,label in [(.14,'old','#547F9F','Primary AD/control'),(-.14,'new','#A87849','All AD-related/control')]:
  v=r['logFC_'+suffix];lo=r['CI_low_'+suffix];hi=r['CI_high_'+suffix]
  ax.errorbar(v,i+offset,xerr=[[v-lo],[hi-v]],fmt='o',color=color,capsize=3,label=label if i==0 else None)
ax.set_yticks(range(len(z)),z.gene+' · '+z.cell_type,fontsize=10);ax.invert_yaxis();ax.axvline(0,color='#999999',ls='--');ax.grid(axis='x',alpha=.2);ax.legend(frameon=False,loc='upper right');ax.set_xlabel('log₂ fold change versus control · 95% confidence interval')
for side in ['top','right','left']:ax.spines[side].set_visible(False)
fig.text(.04,.95,'Joint AD effects with expanded study coverage',fontsize=21,weight='bold')
fig.text(.04,.07,'Both models adjust for study-region and use donor/pool counts. The expanded grouping includes EOAD, DSAD\nand preclinical pathology; it estimates a broader disease association. The 14 single-study capillary claims are unchanged.',fontsize=10.5,linespacing=1.5)
for ext in ['pdf','png']:fig.savefig(OUT/f'completed_joint_comparison.{ext}',dpi=170)
