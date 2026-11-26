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
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/key_claim_meta';OUT.mkdir(exist_ok=True)
sp=ROOT/'results/six_study_effects.csv';mp=ROOT/'results/meta_sensitivity.csv'
s=pd.read_csv(sp);m=pd.read_csv(mp)
claims=['grubman2019_C03','chia2025_C02','grubman2019_C04','grubman2019_C05','grubman2019_C09','chia2025_C01']
scenarios=[('AD_plus_EOAD_preclinical','AD + early-onset AD + preclinical pathology','EOAD'),('AD_plus_DSAD_preclinical','AD + Down syndrome-associated AD + preclinical pathology','DSAD')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'svg.fonttype':'none'})
ink='#172C3C';blue='#547F9F';teal='#087E80';records=[]
with PdfPages(OUT/'key_claim_study_meta.pdf') as pdf:
 for scenario,title,tag in scenarios:
  selected=s[s.contrast_id.str.startswith('GSE')|s.contrast_id.isin(['farrell_'+tag.lower(),'rodriguez_preclinical'])]
  fig,axes=plt.subplots(3,2,figsize=(16,13))
  fig.subplots_adjust(left=.175,right=.97,top=.79,bottom=.20,wspace=.65,hspace=.65)
  for ax,claim in zip(axes.flat,claims):
   meta=m[(m.scenario==scenario)&(m.claim_id==claim)].iloc[0]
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
   ax.axvline(0,color='#929DA5',ls='--',lw=.9)
   ax.set_ylim(-.65,len(d)+.65);ax.set_yticks([])
   bounds=[d.CI_low.min(),d.CI_high.max(),meta.CI_low,meta.CI_high];span=max(abs(float(x)) for x in bounds)*1.12
   ax.set_xlim(-span,span);ax.set_xlabel('Log₂ fold change versus control',fontsize=9)
   name=meta.cell_type.replace('Endothelial cell','Endothelium').replace('Oligodendrocyte','Oligodendrocytes')
   ax.set_title(f'{meta.gene} · {name}',loc='left',weight='bold',fontsize=13,pad=36,color=ink)
   ax.text(0,1.045,f'Meta {meta.logFC:+.2f} [{meta.CI_low:+.2f}, {meta.CI_high:+.2f}]  |  FDR {meta.BH_FDR_tested_claims:.3f}  |  I² {meta.I2:.0f}%',transform=ax.transAxes,fontsize=9,color='#526375')
   ax.grid(axis='x',alpha=.13)
   for edge in ['top','right','left']:ax.spines[edge].set_visible(False)
   ax.spines['bottom'].set_color('#C4CFD5')
  fig.text(.045,.958,'Key registered claims: study-level meta-analysis',fontsize=24,weight='bold',color=ink)
  fig.text(.045,.918,title+' versus control',fontsize=15,color=ink)
  fig.text(.045,.88,'Squares: individual studies (area reflects weight)   •   Diamonds: combined effects   •   Bars/diamond widths: 95% intervals',fontsize=11,color='#526375')
  fig.text(.045,.075,'Raw counts from retained cells, aggregated by donor/pool. Each study is fitted separately with limma-voom.\nREML random effects with modified Hartung–Knapp intervals. FDR covers all 11 estimable registered claims in this scenario.\nPanel x-axis ranges differ to keep full intervals visible. Missing study estimates reflect donor support, labels or gene filtering.\nEOAD and DSAD are kept separate because they share controls. These panels do not include the new exploratory gene shortlist.',fontsize=10,color='#526375',linespacing=1.5)
  pdf.savefig(fig)
  for ext in ['png','svg']:fig.savefig(OUT/f'key_claim_study_meta_{tag}.{ext}',dpi=190)
  plt.close(fig)
pd.DataFrame(records).to_csv(OUT/'plotted_estimates.csv',index=False)
(OUT/'PROVENANCE.json').write_text(json.dumps({'inputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [sp,mp]},'claims':claims,'note':'No model refits. Inverse-variance weights reconstructed from saved SE and tau2; weighted effects checked against saved meta-estimates. Shared Farrell controls never counted twice.'},indent=2)+'\n')
print(OUT)
