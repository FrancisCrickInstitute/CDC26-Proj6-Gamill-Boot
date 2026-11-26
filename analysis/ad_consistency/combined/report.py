"""Compare completed meta and joint estimates within matching expanded scenarios."""
from pathlib import Path
import sys,json,hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
ROOT=Path(__file__).resolve().parent;BASE=ROOT.parent;OUT=ROOT/'results'
sys.path.insert(0,str(BASE));sys.path.insert(0,str(BASE/'added_claims'))
from plot_style import apply,COLORS,INK
from scoring import score
apply()
paths={'meta':BASE/'expanded/results/meta_sensitivity.csv','claims':BASE/'added_claims/claims.csv'}
m=pd.read_csv(paths['meta']);claims=pd.read_csv(paths['claims']).set_index('claim_id')
scenarios=[('AD_plus_EOAD_preclinical','AD_EOAD_preclinical','AD + EOAD + preclinical / control'),('AD_plus_DSAD_preclinical','AD_DSAD_preclinical','AD + DSAD + preclinical / control')]
rows=[];coverage=[]
with PdfPages(OUT/'ad_meta_vs_joint.pdf') as pdf:
 for page,(ms,js,title) in enumerate(scenarios):
  path=BASE/f'completion/results/results/{js}/joint_effects.csv';paths[js]=path
  joint=pd.read_csv(path);joint=joint[joint.variant.eq('all')&joint.state.eq('estimated')]
  meta=m[m.scenario.eq(ms)&m.state.eq('estimated')]
  z=meta.merge(joint,on='claim_id',suffixes=('_meta','_joint'),validate='one_to_one');assert len(z)==11
  z['order']=z.claim_id.map({cid:i for i,cid in enumerate(claims.index)});z=z.sort_values('order')
  fig,axes=plt.subplots(4,3,figsize=(16,12),sharex=True)
  fig.subplots_adjust(left=.09,right=.98,top=.90,bottom=.07,wspace=.40,hspace=.80)
  fig.text(.09,.965,title,fontsize=16,weight='bold',color=INK)
  fig.text(.09,.928,'Meta = separate study effects · Joint = study-region-adjusted donor/pool counts · Bars = 95% intervals',fontsize=11,color=INK)
  for ax,(_,r) in zip(axes.flat,z.iterrows()):
   ax.axvline(0,c='#9AA6B1',ls='--',lw=1)
   ax.set_title(r.gene_meta+' · '+r.cell_type_meta,loc='left',fontsize=12,weight='bold',pad=9)
   direction=claims.loc[r.claim_id,'direction']
   for y,method,marker,pcol in [(1,'meta','D','P'),(0,'joint','o','P.Value')]:
    effect,lo,hi=[r[v+'_'+method] for v in ['logFC','CI_low','CI_high']]
    p=r[pcol];status=score(effect,p,direction);color=COLORS[status]
    assert lo<=effect<=hi
    ax.errorbar(effect,y,xerr=[[effect-lo],[hi-effect]],fmt=marker,color=color,capsize=3,lw=1.7)
    ax.text(.02,y-.30,f'{effect:+.2f} [{lo:+.2f}, {hi:+.2f}] · P={p:.3g}',transform=ax.get_yaxis_transform(),fontsize=9,color=INK,bbox=dict(facecolor='white',edgecolor='none',pad=1))
    rows.append(dict(scenario=js,claim_id=r.claim_id,gene=r.gene_meta,cell_type=r.cell_type_meta,method=method,k=r['k_'+method],studies=r['studies_'+method],logFC=effect,CI_low=lo,CI_high=hi,P=p,FDR=r.BH_FDR_tested_claims if method=='meta' else r.FDR,status=status))
   ax.set_yticks([1,0],[f'Meta (k={int(r.k_meta)})',f'Joint (k={int(r.k_joint)})'],fontsize=10)
   ax.set_ylim(-.55,1.45);ax.set_xlim(-7.5,7.5);ax.set_xticks([-6,-3,0,3,6]);ax.tick_params(axis='x',labelbottom=True)
   ax.set_xlabel('log₂ fold change',fontsize=10);ax.grid(axis='x',color='#E3E8ED');ax.tick_params(axis='y',length=0)
   for edge in ['top','right','left']:ax.spines[edge].set_visible(False)
   ax.spines['bottom'].set_color('#9AA6B1')
  axes.flat[-1].axis('off')
  axes.flat[-1].text(0,.92,'11 comparable claims / 42 registered',fontsize=12,weight='bold',va='top',transform=axes.flat[-1].transAxes)
  axes.flat[-1].text(0,.65,'Green: expected direction, P < 0.05\nBlue: expected direction only\nk: contributing studies',fontsize=11,linespacing=1.6,va='top',transform=axes.flat[-1].transAxes)
  pdf.savefig(fig,transparent=True)
  stem='ad_meta_vs_joint' if page==0 else 'ad_meta_vs_joint_DSAD'
  for ext in ['png','svg']:fig.savefig(OUT/f'{stem}.{ext}',dpi=180,transparent=True)
  svg=OUT/f'{stem}.svg';svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
  plt.close(fig)
  for cid,c in claims.iterrows():coverage.append(dict(scenario=js,claim_id=cid,paper=c.paper,has_meta=cid in set(meta.claim_id),has_joint=cid in set(joint.claim_id),paired_in_plot=cid in set(z.claim_id)))
pd.DataFrame(rows).to_csv(OUT/'method_comparison.csv',index=False)
pd.DataFrame(coverage).to_csv(OUT/'method_comparison_coverage.csv',index=False)
paths.update(script=Path(__file__),style=BASE/'plot_style.py',scoring=BASE/'added_claims/scoring.py')
(OUT/'method_comparison_provenance.json').write_text(json.dumps({'inputs':{k:{'path':str(p.relative_to(BASE)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for k,p in paths.items()},'models_fitted':0,'pages':2,'claims_per_page':11,'registered_claims':42},indent=2))
print(pd.DataFrame(rows).groupby(['scenario','method','status']).size().to_string())
