"""Plot matched joint estimates with and without study adjustment."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/no_study'
e=pd.read_csv(OUT/'effects.csv');a=e[e.model.eq('study_adjusted')];b=e[e.model.eq('no_study')]
z=a.merge(b,on=['claim_id','gene','cell_type'],suffixes=('_adjusted','_unadjusted'),validate='one_to_one')
z['effect_change']=z.logFC_unadjusted-z.logFC_adjusted
z['direction_changed']=(z.logFC_adjusted>0)!=(z.logFC_unadjusted>0)
z.to_csv(OUT/'comparison.csv',index=False)
p=z[z.cell_type.ne('Capillary EC')].reset_index(drop=True)
fig,ax=plt.subplots(figsize=(12,10),facecolor='#FAFBFD');ax.set_facecolor('#FAFBFD')
fig.subplots_adjust(left=.30,right=.95,top=.84,bottom=.18)
for i,r in p.iterrows():
 for offset,kind,color in [(.14,'adjusted','#577DA0'),(-.14,'unadjusted','#AC7141')]:
  v=r['logFC_'+kind];lo=r['CI_low_'+kind];hi=r['CI_high_'+kind]
  ax.errorbar(v,i+offset,xerr=[[v-lo],[hi-v]],fmt='o',color=color,capsize=3,label=('Study-adjusted' if kind=='adjusted' else 'No study adjustment') if i==0 else None)
ax.set_yticks(range(len(p)),p.gene+' · '+p.cell_type,fontsize=10);ax.invert_yaxis();ax.axvline(0,color='#9AA6B1',ls='--')
ax.grid(axis='x',alpha=.2);ax.set_xlabel('AD vs control: log₂ fold change (95% confidence interval)',fontsize=11)
for s in ['top','right','left']:ax.spines[s].set_visible(False)
ax.legend(loc='upper right',frameon=False,fontsize=10)
fig.text(.05,.94,'What changes without study adjustment?',fontsize=22,weight='bold',color='#24364A')
fig.text(.05,.89,'Same donor/pool profiles, expressed genes and normalization; only the model design changes.',fontsize=11,color='#526375')
fig.text(.05,.09,'All 12 broad-cell AD claims. The 14 capillary claims use one study and are unchanged.\nModels use raw counts from the approved final integration; donors/pools are the replicate units.',fontsize=10.5,color='#526375',linespacing=1.5)
fig.text(.05,.035,'Without study adjustment, the AD estimate can include differences in study composition and baseline expression.\nNeither model adjusts for age/sex in this matched comparison.',fontsize=10.5,color='#526375',linespacing=1.5)
for ext in ['pdf','png']:fig.savefig(OUT/f'ad_with_without_study.{ext}',dpi=170,facecolor=fig.get_facecolor())
print(z[['gene','cell_type','logFC_adjusted','logFC_unadjusted','FDR_adjusted','FDR_unadjusted','direction_changed']].to_string(index=False))
