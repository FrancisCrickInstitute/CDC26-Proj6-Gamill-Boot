"""Show claims whose nominal support differs between meta and joint analysis."""
from pathlib import Path
import sys
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_pdf import PdfPages
ROOT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT.parent))
from plot_style import apply,COLORS,INK
apply();OUT=ROOT/'results';z=pd.read_csv(OUT/'method_comparison.csv')
scenarios=[('AD_EOAD_preclinical','AD + EOAD + preclinical'),('AD_DSAD_preclinical','AD + DSAD + preclinical')]
with PdfPages(OUT/'ad_meta_vs_joint_slides.pdf') as pdf:
 for scenario,title in scenarios:
  d=z[z.scenario.eq(scenario)].copy()
  support=d.assign(supported=d.status.eq('supported_nominal')).pivot(index='claim_id',columns='method',values='supported')
  changed=set(support.index[support['meta'].ne(support['joint'])])
  ids=[cid for cid in d.claim_id.drop_duplicates() if cid in changed]
  d=d[d.claim_id.isin(ids)]
  assert len(ids)>0
  d.to_csv(OUT/('changed_comparison_'+scenario+'.csv'),index=False)
  fig,ax=plt.subplots(figsize=(16,9));fig.subplots_adjust(left=.27,right=.95,top=.79,bottom=.16)
  fig.patch.set_facecolor('white');ax.set_facecolor('white')
  fig.text(.055,.93,'Claims with different support',fontsize=27,weight='bold',color=INK)
  fig.text(.055,.865,title+' / control · '+str(len(ids))+' claims',fontsize=18,color='#526375')
  ax.axvline(0,color='#9AA6B1',lw=1,ls='--',zorder=0)
  labels=[]
  for i,cid in enumerate(ids):
   r=d[d.claim_id.eq(cid)];y=len(ids)-1-i
   c=r.iloc[0];labels.append(c.gene+'  ·  '+{'Endothelial cell':'Endothelium','Oligodendrocyte':'Oligodendrocytes'}.get(c.cell_type,c.cell_type))
   if i%2==0:ax.axhspan(y-.48,y+.48,color='#F3F6F8',zorder=0)
   for method,offset,marker in [('meta',.16,'D'),('joint',-.16,'o')]:
    q=r[r.method.eq(method)].iloc[0];color=COLORS[q.status]
    ax.errorbar(q.logFC,y+offset,xerr=[[q.logFC-q.CI_low],[q.CI_high-q.logFC]],fmt=marker,color=color,ms=8,capsize=3,lw=2,markeredgecolor='white',markeredgewidth=.7,zorder=3)
  ax.set_yticks(range(len(ids)),labels[::-1],fontsize=18);ax.tick_params(axis='y',length=0,pad=12)
  ax.set_xlim(-7.2,7.2);ax.set_ylim(-.6,len(ids)-.4);ax.set_xticks([-6,-3,0,3,6]);ax.tick_params(axis='x',labelsize=14)
  ax.set_xlabel('log₂ fold change · 95% confidence interval',fontsize=16,labelpad=12)
  for edge in ['top','right','left']:ax.spines[edge].set_visible(False)
  ax.spines['bottom'].set_color('#9AA6B1')
  handles=[Line2D([],[],marker='D',color=INK,ls='',ms=8,label='Meta-analysis'),Line2D([],[],marker='o',color=INK,ls='',ms=8,label='Joint analysis'),Line2D([],[],color=COLORS['supported_nominal'],lw=4,label='Expected direction, P < 0.05'),Line2D([],[],color=COLORS['direction_only'],lw=4,label='Direction only')]
  fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.025),ncol=4,frameon=False,fontsize=13,handlelength=1.2,columnspacing=1.8)
  pdf.savefig(fig,facecolor='white',transparent=False)
  stem='ad_meta_vs_joint_slide_'+('EOAD' if 'EOAD' in scenario else 'DSAD')
  for ext in ['png','svg']:fig.savefig(OUT/(stem+'.'+ext),dpi=200,facecolor='white',transparent=False)
  p=OUT/(stem+'.svg');p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n');plt.close(fig)
