"""Compare meta-analysis and the joint final-dataset model without merging verdicts."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results'
m=pd.read_csv(OUT/'meta_effects.csv');j=pd.read_csv(OUT/'joint/joint_effects.csv');j=j[j.variant.eq('all')]
z=m[m.state.eq('estimated')].merge(j,on='claim_id',suffixes=('_meta','_joint'),validate='one_to_one')
z.to_csv(OUT/'method_comparison.csv',index=False)
fig,axes=plt.subplots(2,3,figsize=(16,9),facecolor='#FAFBFD',sharex=True)
fig.subplots_adjust(left=.10,right=.97,top=.78,bottom=.23,wspace=.28,hspace=.65)
for ax,(_,r) in zip(axes.flat,z.iterrows()):
 ax.set_facecolor('#FAFBFD');ax.axvline(0,c='#9AA6B1',ls='--',lw=1)
 ax.set_title(r.gene_meta+' · '+r.cell_type_meta,loc='left',fontsize=12,weight='bold')
 for y,method,color in [(1,'meta','#577DA0'),(0,'joint','#AC7141')]:
  effect=r['logFC_'+method];lo=r['CI_low_'+method];hi=r['CI_high_'+method]
  ax.errorbar(effect,y,xerr=[[effect-lo],[hi-effect]],fmt='D' if method=='meta' else 'o',color=color,capsize=4,lw=2)
  ax.text(.02,y-.28,f'{effect:+.2f} [{lo:+.2f}, {hi:+.2f}]',transform=ax.get_yaxis_transform(),fontsize=9,color=color)
 ax.set_yticks([1,0],[f'Meta (k={int(r.k_meta)})',f'Joint (k={int(r.k_joint)})'],fontsize=10)
 ax.set_ylim(-.55,1.5);ax.set_xlim(-13,13);ax.set_xlabel('AD vs control: log₂ fold change',fontsize=10)
 ax.grid(axis='x',color='#E3E8ED');ax.tick_params(axis='y',length=0)
 for s in ['top','right','left']:ax.spines[s].set_visible(False)
fig.text(.04,.94,'Two estimates of the combined AD effect',fontsize=25,weight='bold',color='#24364A')
fig.text(.04,.885,'Meta-analysis combines separate study effects. Joint analysis fits donor/pool counts from the final dataset.',fontsize=12,color='#526375')
fig.text(.04,.845,'Points = log₂ fold changes; bars = 95% confidence intervals. None of these six claims passes either FDR threshold.',fontsize=12,color='#24364A')
fig.text(.04,.145,'Meta: REML with modified Hartung–Knapp intervals; only 2–3 studies. All six intervals include zero.',fontsize=11,color='#526375')
fig.text(.04,.105,'Joint: study-region-adjusted limma-voom. Nguyen microglia contribute to the joint model but lack enough controls\nfor a separate study estimate. Thus the microglia comparison changes both model and study coverage.',fontsize=10.5,color='#526375',linespacing=1.5)
fig.text(.04,.045,'Both use raw counts from TIER1_TIER2_nobig, AD/Control only. Grubman uses donor pools. Age/sex adjustment is limited.\nCohort overlap is unresolved. A joint association is not evidence that the effect reproduces independently across studies.',fontsize=10.5,color='#526375',linespacing=1.5)
for ext in ['pdf','png','svg']:fig.savefig(OUT/f'ad_meta_vs_joint.{ext}',dpi=170,facecolor=fig.get_facecolor())
plt.close(fig)
loo=pd.read_csv(OUT/'joint/joint_effects.csv');loo=loo[loo.variant.str.startswith('omit:')&loo.state.eq('estimated')]
rows=[]
for _,r in j.iterrows():
 zz=loo[loo.claim_id.eq(r.claim_id)]
 # Omission of an ineligible study leaves the population unchanged; exclude it.
 zz=zz[zz.variant.str[5:].isin(r.studies.split(';'))]
 rows.append(dict(claim_id=r.claim_id,gene=r.gene,cell_type=r.cell_type,k=r.k,logFC=r.logFC,CI_low=r.CI_low,CI_high=r.CI_high,P=r['P.Value'],FDR=r.FDR,leave_one_out_min=zz.logFC.min(),leave_one_out_max=zz.logFC.max(),leave_one_out_sign_change=bool(((zz.logFC>0)!=(r.logFC>0)).any()) if len(zz) else None))
pd.DataFrame(rows).to_csv(OUT/'joint_summary.csv',index=False)
print(pd.DataFrame(rows).to_string(index=False))
