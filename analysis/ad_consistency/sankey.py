"""Trace the 26 AD claims through completed analysis layers."""
from pathlib import Path
from collections import Counter
import json,hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results'
claims=pd.read_csv(ROOT/'claims.csv');s=pd.read_csv(OUT/'consistency.csv');m=pd.read_csv(ROOT/'combined/results/meta_effects.csv');j=pd.read_csv(ROOT/'combined/results/joint/joint_effects.csv');j=j[j.variant.eq('all')]
z=claims[['claim_id','paper','gene','evaluation_cell_type']].merge(s[['claim_id','studies_estimated','interpretation']],on='claim_id',validate='one_to_one').merge(m[['claim_id','state','P']],on='claim_id',validate='one_to_one').merge(j[['claim_id','k','P.Value','FDR']],on='claim_id',validate='one_to_one')
assert len(z)==len(claims)==26
z['consistency']=z.apply(lambda r:'Insufficient coverage' if r.studies_estimated<2 else ('Same direction' if r.interpretation.startswith('Same') else 'Mixed directions'),axis=1)
z['meta']=z.apply(lambda r:'Not estimable' if r.state!='estimated' else ('P ≥ 0.05' if r.P>=.05 else 'Nominal P < 0.05'),axis=1)
z['joint']=z.apply(lambda r:'Single study only' if r.k<2 else ('Multi-study: FDR < 0.05' if r.FDR<.05 else ('Multi-study: nominal only' if r['P.Value']<.05 else 'Multi-study: P ≥ 0.05')),axis=1)
z.to_csv(OUT/'ad_claim_layers.csv',index=False)
columns=['paper','consistency','meta','joint'];assignments=[z[c].tolist() for c in columns]
orders=[['chia2025','grubman2019','estrella2026'],['Same direction','Mixed directions','Insufficient coverage'],['Nominal P < 0.05','P ≥ 0.05','Not estimable'],['Multi-study: FDR < 0.05','Multi-study: nominal only','Multi-study: P ≥ 0.05','Single study only']]
colors={'chia2025':'#738CA0','grubman2019':'#738CA0','estrella2026':'#738CA0','Same direction':'#4E8975','Mixed directions':'#BE905B','Insufficient coverage':'#A4AEB9','P ≥ 0.05':'#827B9F','Not estimable':'#A4AEB9','Multi-study: nominal only':'#B18A54','Multi-study: P ≥ 0.05':'#827B9F','Single study only':'#A4AEB9','Multi-study: FDR < 0.05':'#4E8975','Nominal P < 0.05':'#B18A54'}
names={'chia2025':'Chia','grubman2019':'Grubman','estrella2026':'Estrella','Insufficient coverage':'Fewer than 2 studies','Not estimable':'Fewer than 2 studies','Multi-study: nominal only':'Multi-study\nNominal P < 0.05 only','Multi-study: P ≥ 0.05':'Multi-study\nP ≥ 0.05','Single study only':'Single-study coverage'}
fig,ax=plt.subplots(figsize=(18,9),facecolor='#FAFBFD');fig.subplots_adjust(left=.06,right=.97,top=.77,bottom=.23)
ax.set_xlim(-1.3,14.8);ax.set_ylim(-1,34);ax.axis('off');xs=[0,4,8,12];width=.14;nodes={};counts=[Counter(a) for a in assignments]
for stage in range(4):
 top=32
 for node in orders[stage]:
  n=counts[stage].get(node,0)
  if not n:continue
  nodes[stage,node]=(top,top-n);color=colors[node]
  ax.add_patch(Rectangle((xs[stage],top-n),width,n,facecolor=color,zorder=3))
  ax.text(xs[stage]-.12 if stage==0 else xs[stage]+.23,top-n/2,names.get(node,node)+f' · {n}',ha='right' if stage==0 else 'left',va='center',fontsize=11,color='#24364A',bbox=dict(facecolor='#FAFBFD',edgecolor='none',alpha=.92,pad=2),zorder=4)
  top-=n+2
for stage in range(3):
 left={n:nodes[stage,n][0] for n in counts[stage]};right={n:nodes[stage+1,n][0] for n in counts[stage+1]}
 for (a,b),n in Counter(zip(assignments[stage],assignments[stage+1])).items():
  sy=left[a];ty=right[b];x0=xs[stage]+width;x1=xs[stage+1];bend=(x1-x0)*.45
  v=[(x0,sy),(x0+bend,sy),(x1-bend,ty),(x1,ty),(x1,ty-n),(x1-bend,ty-n),(x0+bend,sy-n),(x0,sy-n),(x0,sy)]
  codes=[MPath.MOVETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.LINETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.CLOSEPOLY]
  ax.add_patch(PathPatch(MPath(v,codes),facecolor=colors[b] if stage==0 else colors[a],alpha=.22,edgecolor='none'));left[a]-=n;right[b]-=n
for x,label in zip(xs,['Published AD claims','Study-specific\ndirection agreement','Random-effects\nmeta-analysis','Joint final dataset\nstudy-adjusted']):ax.text(x,35,label,ha='center',fontsize=12,weight='bold',color='#24364A')
fig.text(.04,.94,'Where do the AD claims stand now?',fontsize=26,weight='bold',color='#24364A')
fig.text(.04,.885,'26 AD claims · approved final integration · ribbon widths count claims, not cells',fontsize=13,color='#526375')
fig.text(.04,.16,'No claim passes its FDR threshold in either combined analysis. Same direction and nominal P < 0.05 do not establish replication.',fontsize=12,color='#24364A')
fig.text(.04,.105,'The joint model estimates all 26 claims, but 14 capillary claims still use one study. The meta-analysis has 6 eligible claims;\nall six intervals include zero. Missing coverage is not failed replication. Layers use different criteria, shown in their labels.',fontsize=11,color='#526375',linespacing=1.6)
fig.text(.04,.045,'The joint model can use profiles/genes that cannot support a separate study estimate. Primary models lack complete age/sex adjustment.\nThis AD-only figure supersedes the mixed-disease Sankey for the current question; it does not rerun the original-paper reconstruction.',fontsize=10.5,color='#526375',linespacing=1.6)
for ext in ['pdf','png']:fig.savefig(OUT/f'ad_claim_layers_sankey.{ext}',dpi=180,facecolor=fig.get_facecolor())
summary={c:dict(Counter(z[c])) for c in columns};(OUT/'ad_sankey_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
