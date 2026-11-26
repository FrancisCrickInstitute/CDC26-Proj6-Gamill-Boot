"""Make a four-stage Sankey with basic labels and an optional unlabelled export."""
from pathlib import Path
from collections import Counter
import json,hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from plot_style import apply, COLORS
apply()
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/final_sankey';OUT.mkdir(exist_ok=True)
import sys
sys.path.insert(0,str(ROOT/'added_claims'))
from scoring import score
paths={'claims':ROOT/'added_claims/claims.csv','paper_layers':ROOT.parent/'claims_production/results/claim_layers.csv','joint':ROOT/'completion/results/results/all_AD_related/joint_effects.csv','estrella_original':ROOT/'estrella_original/results/claim_effects.csv','estrella_retained':ROOT/'combined/results/joint/joint_effects.csv','added':ROOT/'added_claims/results/claim_effects.csv'}
claims=pd.read_csv(paths['claims']);layers=pd.read_csv(paths['paper_layers']);joint=pd.read_csv(paths['joint']);joint=joint[joint.variant.eq('all')]
est_o=pd.read_csv(paths['estrella_original']);est_r=pd.read_csv(paths['estrella_retained']);est_r=est_r[est_r.variant.eq('all')];added=pd.read_csv(paths['added'])
def one(table,cid):
 r=table[table.claim_id.eq(cid)];assert len(r)==1,(cid,len(r));return r.iloc[0]
rows=[]
for _,c in claims.iterrows():
 record={'claim_id':c.claim_id,'paper':c.paper,'gene':c.gene,'cell_type':c.evaluation_cell_type,'expected_direction':c.direction,'comparison':c.comparison}
 for layer in ['original','retained','joint']:
  if c.paper in ['farrell2025','rodriguez2025']:
   r=one(added[added.layer.eq('retained' if layer=='joint' else layer)],c.claim_id)
   fc,pval,fdr=r.logFC,r['P.Value'],r.FDR
   verification='Exact author population; donor-level DE; single-study contrast'
   if layer=='joint':record.update(joint_studies=r.studies,joint_n_studies=r.k)
  elif layer=='joint':
   r=one(joint,c.claim_id);fc,pval,fdr=r.logFC,r['P.Value'],r.FDR
   verification='All eligible AD-related/control cells; study-region adjusted donor/pool DE'
   record.update(joint_studies=r.studies,joint_n_studies=r.k)
  elif c.paper=='estrella2026':
   r=one(est_o if layer=='original' else est_r,c.claim_id)
   fc,pval,fdr=r.logFC,r['P.Value'],r['adj.P.Val'] if layer=='original' else r.FDR
   verification='Donor-level DE adaptation; not exact fixed-donor MAST reproduction'
  else:
   r=one(layers[layers.layer.eq(layer)],c.claim_id);fc,pval,fdr=r.logFC,r.pval,r.padj;verification=r.verification
  record.update({layer:score(fc,pval,c.direction),layer+'_logFC':fc,layer+'_P':pval,layer+'_FDR':fdr,layer+'_verification':verification})
 rows.append(record)
z=pd.DataFrame(rows);assert len(z)==42 and z.claim_id.is_unique
z.to_csv(OUT/'claim_transitions.csv',index=False)
cols=['paper','original','retained','joint'];assignments=[z[c].tolist() for c in cols];counts=[Counter(a) for a in assignments]
colors=COLORS
orders=[['chia2025','grubman2019','estrella2026','farrell2025','rodriguez2025']]+[list(colors)]*3
fig,ax=plt.subplots(figsize=(16,8));fig.subplots_adjust(left=.015,right=.985,top=.98,bottom=.02)
ax.set_xlim(-.08,9.25);ax.set_ylim(-2,52);ax.axis('off');xs=[0,3,6,9];width=.13;nodes={}
for stage in range(4):
 top=50
 for node in orders[stage]:
  n=counts[stage].get(node,0)
  if not n:continue
  nodes[stage,node]=(top,top-n)
  ax.add_patch(Rectangle((xs[stage],top-n),width,n,facecolor=colors.get(node,'#738CA0'),zorder=3))
  top-=n+1.8
for stage in range(3):
 left={n:nodes[stage,n][0] for n in counts[stage]};right={n:nodes[stage+1,n][0] for n in counts[stage+1]}
 for (a,b),n in Counter(zip(assignments[stage],assignments[stage+1])).items():
  sy=left[a];ty=right[b];x0=xs[stage]+width;x1=xs[stage+1];bend=(x1-x0)*.45
  v=[(x0,sy),(x0+bend,sy),(x1-bend,ty),(x1,ty),(x1,ty-n),(x1-bend,ty-n),(x0+bend,sy-n),(x0,sy-n),(x0,sy)]
  codes=[MPath.MOVETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.LINETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.CLOSEPOLY]
  ax.add_patch(PathPatch(MPath(v,codes),facecolor=colors.get(b if stage==0 else a,'#738CA0'),alpha=.32,edgecolor='none'))
  left[a]-=n;right[b]-=n
assert not ax.texts and all(sum(c.values())==42 for c in counts)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'ad_claim_flow_unlabelled.{ext}',dpi=200,transparent=True)
p=OUT/'ad_claim_flow_unlabelled.svg';p.write_text('\n'.join(s.rstrip() for s in p.read_text().splitlines())+'\n')
# Basic plot labels only: stages, categories and claim counts.
fig.set_size_inches(18,8)
fig.subplots_adjust(left=.02,right=.98,top=.98,bottom=.025)
ax.set_xlim(-1.05,11.15);ax.set_ylim(-2,56)
labels={'supported_nominal':'Supported (P < 0.05)','direction_only':'Direction only','opposite_nominal':'Opposite (P < 0.05)','opposite_uncertain':'Opposite direction\nP ≥ 0.05','not_testable':'Not testable','no_direction':'No direction','farrell2025':'Farrell','rodriguez2025':'Rodriguez','chia2025':'Chia','grubman2019':'Grubman','estrella2026':'Estrella'}
for (stage,node),(top,bottom) in nodes.items():
 ax.text(xs[stage]-.12 if stage==0 else xs[stage]+.22,(top+bottom)/2,labels[node]+f' · {counts[stage][node]}',ha='right' if stage==0 else 'left',va='center',fontsize=12,color='#24364A',bbox=dict(facecolor='white',edgecolor='none',alpha=.88,pad=2),zorder=5)
for x,label in zip(xs,['Original paper\nclaims','Within study\nOriginal data','Within study\nIntegrated data','Final integrated data\nAll eligible cells']):
 ax.text(x,53,label,ha='center',va='center',fontsize=12,weight='bold',color='#24364A')
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'ad_claim_flow.{ext}',dpi=200,transparent=True)
p=OUT/'ad_claim_flow.svg';p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
summary={col:dict(count) for col,count in zip(cols,counts)}
(OUT/'stage_counts.json').write_text(json.dumps(summary,indent=2))
receipt={'inputs':{k:{'path':str(p.relative_to(ROOT.parent.parent)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for k,p in paths.items()},'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'style_sha256':hashlib.sha256((ROOT/'plot_style.py').read_bytes()).hexdigest(),'scoring_sha256':hashlib.sha256((ROOT/'added_claims/scoring.py').read_bytes()).hexdigest(),'claim_count':42,'basic_labels_only':True,'unlabelled_export_also_saved':True}
(OUT/'PROVENANCE.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(summary,indent=2))
