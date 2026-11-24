"""Show individual study effects and registered-claim meta-estimates."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.transforms import blended_transform_factory
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/original_claims_meta_joint';OUT.mkdir(exist_ok=True)
sp=ROOT/'results/six_study_effects.csv';mp=ROOT/'results/meta_sensitivity.csv'
s=pd.read_csv(sp);m=pd.read_csv(mp)
jp=ROOT.parent/'combined/results/method_comparison.csv';joint=pd.read_csv(jp)
claims=['grubman2019_C03','chia2025_C02','grubman2019_C04','grubman2019_C05','grubman2019_C09','chia2025_C01']
scenarios=[('AD_plus_EOAD_preclinical','AD + early-onset AD + preclinical pathology','EOAD'),('AD_plus_DSAD_preclinical','AD + Down syndrome-associated AD + preclinical pathology','DSAD')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'svg.fonttype':'none'})
ink='#172C3C';blue='#547F9F';teal='#087E80';records=[]
with PdfPages(OUT/'original_claims_meta_joint.pdf') as pdf:
 for scenario,title,tag in scenarios:
  selected=s[s.contrast_id.str.startswith('GSE')|s.contrast_id.isin(['farrell_'+tag.lower(),'rodriguez_preclinical'])]
  fig,axes=plt.subplots(3,2,figsize=(16,15))
  fig.subplots_adjust(left=.175,right=.97,top=.79,bottom=.20,wspace=.65,hspace=.65)
  for ax,claim in zip(axes.flat,claims):
   meta=m[(m.scenario==scenario)&(m.claim_id==claim)].iloc[0]
   jr=joint[(joint.scenario==scenario.replace('_plus',''))&(joint.claim_id==claim)&(joint.method=='joint')]
   assert len(jr)==1
   jr=jr.iloc[0]
   d=selected[selected.claim_id==claim].sort_values('study').copy()
   assert len(d)==meta.k and not d.study.duplicated().any()
   weights=1/(d.SE.to_numpy()**2+meta.tau2);weights=weights/weights.sum()
   assert np.isclose(np.dot(weights,d.logFC),meta.logFC,rtol=1e-6,atol=1e-7)
   transform=blended_transform_factory(ax.transAxes,ax.transData)
   for j,(_,r) in enumerate(d.iterrows()):
    y=len(d)-j
    disease='AD' if r.contrast_id.startswith('GSE') else ('preclinical' if r.contrast_id=='rodriguez_preclinical' else tag)
    label=f'{r.study} · {disease}'
    ax.hlines(y,r.CI_low,r.CI_high,color=blue,lw=1.4)
    ax.scatter(r.logFC,y,s=200*weights[j]+15,marker='s',color=blue,zorder=3)
    ax.text(-.025,y,label,transform=transform,ha='right',va='center',fontsize=9)
    records.append(dict(scenario=scenario,claim_id=claim,gene=meta.gene,cell_type=meta.cell_type,row_type='study',study=r.study,contrast=r.contrast,logFC=r.logFC,CI_low=r.CI_low,CI_high=r.CI_high,weight=weights[j]))
   ax.axhline(.5,color='#D8E1E5',lw=.8)
   ax.add_patch(Polygon([(meta.CI_low,0),(meta.logFC,.22),(meta.CI_high,0),(meta.logFC,-.22)],facecolor=teal,edgecolor=teal,zorder=4))
   ax.text(-.025,0,'Random-effects meta',transform=transform,ha='right',va='center',weight='bold',fontsize=9,color=teal)
   records.append(dict(scenario=scenario,claim_id=claim,gene=meta.gene,cell_type=meta.cell_type,row_type='meta',study='combined',contrast=title,logFC=meta.logFC,CI_low=meta.CI_low,CI_high=meta.CI_high,weight=1))
   ax.hlines(-1,jr.CI_low,jr.CI_high,color='#B75F4C',lw=2)
   ax.scatter(jr.logFC,-1,s=65,marker='o',color='#B75F4C',zorder=5)
   ax.text(-.025,-1,'Study-adjusted joint',transform=transform,ha='right',va='center',weight='bold',fontsize=9,color='#B75F4C')
   records.append(dict(scenario=scenario,claim_id=claim,gene=meta.gene,cell_type=meta.cell_type,row_type='joint',study=jr.studies,contrast=title,logFC=jr.logFC,CI_low=jr.CI_low,CI_high=jr.CI_high,weight=np.nan,FDR=jr.FDR,k=jr.k))
   ax.axvline(0,color='#929DA5',ls='--',lw=.9)
   ax.set_ylim(-1.65,len(d)+.65);ax.set_yticks([])
   bounds=[d.CI_low.min(),d.CI_high.max(),meta.CI_low,meta.CI_high,jr.CI_low,jr.CI_high];span=max(abs(float(x)) for x in bounds)*1.12
   ax.set_xlim(-span,span);ax.set_xlabel('Log₂ fold change versus control',fontsize=9)
   name=meta.cell_type.replace('Endothelial cell','Endothelium').replace('Oligodendrocyte','Oligodendrocytes')
   ax.set_title(f'{meta.gene} · {name}',loc='left',weight='bold',fontsize=13,pad=48,color=ink)
   ax.text(0,1.045,f'Meta: {int(meta.k)} studies · FDR {meta.BH_FDR_tested_claims:.3f} · I² {meta.I2:.0f}%\nJoint: {int(jr.k)} studies · FDR {jr.FDR:.3f}',transform=ax.transAxes,fontsize=9,color='#526375')
   ax.grid(axis='x',alpha=.13)
   for edge in ['top','right','left']:ax.spines[edge].set_visible(False)
   ax.spines['bottom'].set_color('#C4CFD5')
  fig.text(.045,.958,'Original paper claims: individual studies, meta-analysis and joint model',fontsize=21,weight='bold',color=ink)
  fig.text(.045,.918,title+' versus control',fontsize=15,color=ink)
  fig.text(.045,.88,'Squares: studies (area reflects weight)   •   Teal diamonds: random-effects meta   •   Rust circles: joint model   •   95% intervals',fontsize=11,color='#526375')
  fig.text(.045,.065,'Both methods use raw donor/pool counts from retained cells. Meta: separate study effects, REML and modified Hartung–Knapp intervals.\nJoint: limma-voom with study–region adjustment. Case definitions match within each page; eligible studies and genes can differ.\nMeta FDR covers 11 estimable claims; joint FDR covers all tested genes within each cell-type model. The thresholds are not equivalent.\nPanel x-axis ranges differ; full intervals are shown. EOAD and DSAD remain separate because they share controls.\nThe joint model is not another meta-analysis. This plot covers registered claims, not the new exploratory gene shortlist.',fontsize=10,color='#526375',linespacing=1.5)
  pdf.savefig(fig)
  for ext in ['png','svg']:fig.savefig(OUT/f'original_claims_meta_joint_{tag}.{ext}',dpi=190)
  plt.close(fig)
pd.DataFrame(records).to_csv(OUT/'plotted_estimates.csv',index=False)
(OUT/'PROVENANCE.json').write_text(json.dumps({'inputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [sp,mp,jp]},'claims':claims,'note':'No model refits. Inverse-variance weights reconstructed from saved SE and tau2; weighted effects checked against saved meta-estimates. Shared Farrell controls never counted twice.'},indent=2)+'\n')
print(OUT)
