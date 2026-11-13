"""Make a four-stage Sankey with basic labels and an optional unlabelled export."""
from pathlib import Path
from collections import Counter
import json,hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'results/final_sankey';OUT.mkdir(exist_ok=True)
paths={'claims':ROOT/'claims.csv','paper_layers':ROOT.parent/'claims_production/results/claim_layers.csv','joint':ROOT/'completion/results/results/all_AD_related/joint_effects.csv','paper_method_audit':ROOT/'estrella_original/results/paper_method_verdicts.csv'}
audited=pd.read_csv(paths['paper_method_audit']).set_index('claim_id');claims=pd.read_csv(paths['claims']);layers=pd.read_csv(paths['paper_layers']);joint=pd.read_csv(paths['joint']);joint=joint[joint.variant.eq('all')]
rows=[]
for _,c in claims.iterrows():
 record={'claim_id':c.claim_id,'paper':c.paper,'gene':c.gene,'cell_type':c.evaluation_cell_type,'expected_direction':c.direction}
 for layer in ['original','retained']:
  r=layers[layers.claim_id.eq(c.claim_id)&layers.layer.eq(layer)];assert len(r)==1;r=r.iloc[0]
  record[layer]=audited.loc[c.claim_id,'verdict'] if layer=='original' and c.claim_id in audited.index else r.status;record[layer+'_verification']=str(paths['paper_method_audit'].relative_to(ROOT)) if layer=='original' and c.claim_id in audited.index else r.verification;record[layer+'_P']=r.pval;record[layer+'_FDR']=r.padj
 r=joint[joint.claim_id.eq(c.claim_id)];assert len(r)==1;r=r.iloc[0]
 matches=r.logFC>0 if c.direction=='up' else r.logFC<0
 record.update(joint=('supported_FDR' if matches and r.FDR<.05 else 'direction_only' if matches else 'opposite_direction_uncertain' if r.FDR>=.05 else 'opposite_FDR'),joint_logFC=r.logFC,joint_P=r['P.Value'],joint_FDR=r.FDR,joint_studies=r.studies,joint_n_studies=r.k)
 rows.append(record)
z=pd.DataFrame(rows);assert len(z)==26 and z.claim_id.is_unique
z.to_csv(OUT/'claim_transitions.csv',index=False)
cols=['paper','original','retained','joint'];assignments=[z[c].tolist() for c in cols];counts=[Counter(a) for a in assignments]
colors={'reproduced':'#43836A','supported_FDR':'#43836A','direction_only':'#6488AB','opposite_direction_uncertain':'#C19B54','opposite_FDR':'#B75858','contradicted':'#B75858','not_reproduced':'#C19B54','untestable':'#A18B72','not_run':'#B6BEC6'}
orders=[['chia2025','grubman2019','estrella2026']]+[list(colors)]*3
fig,ax=plt.subplots(figsize=(16,8));fig.subplots_adjust(left=.015,right=.985,top=.98,bottom=.02)
ax.set_xlim(-.08,9.25);ax.set_ylim(-.7,30.7);ax.axis('off');xs=[0,3,6,9];width=.13;nodes={}
for stage in range(4):
 top=30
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
assert not ax.texts and all(sum(c.values())==26 for c in counts)
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'ad_claim_flow_unlabelled.{ext}',dpi=200,transparent=True)
p=OUT/'ad_claim_flow_unlabelled.svg';p.write_text('\n'.join(s.rstrip() for s in p.read_text().splitlines())+'\n')
# Basic plot labels only: stages, categories and claim counts.
fig.set_size_inches(18,8)
fig.subplots_adjust(left=.02,right=.98,top=.98,bottom=.025)
ax.set_xlim(-1.05,11.15);ax.set_ylim(-.7,34)
labels={'chia2025':'Chia','grubman2019':'Grubman','estrella2026':'Estrella','reproduced':'Reproduced','supported_FDR':'Supported (FDR)','direction_only':'Direction only','opposite_direction_uncertain':'Opposite direction\nNot significant','opposite_FDR':'Opposite (FDR)','contradicted':'Contradicted','not_reproduced':'Not reproduced','untestable':'Untestable','not_run':'Not run'}
for (stage,node),(top,bottom) in nodes.items():
 ax.text(xs[stage]-.12 if stage==0 else xs[stage]+.22,(top+bottom)/2,labels[node]+f' · {counts[stage][node]}',ha='right' if stage==0 else 'left',va='center',fontsize=12,color='#24364A',bbox=dict(facecolor='white',edgecolor='none',alpha=.88,pad=2),zorder=5)
for x,label in zip(xs,['Original paper\nclaims','Within study\nOriginal data','Within study\nIntegrated data','All eligible AD-related cells\nStudy-adjusted model']):
 ax.text(x,32.2,label,ha='center',va='center',fontsize=12,weight='bold',color='#24364A')
for ext in ['png','pdf','svg']:fig.savefig(OUT/f'ad_claim_flow.{ext}',dpi=200,transparent=True)
p=OUT/'ad_claim_flow.svg';p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
summary={col:dict(count) for col,count in zip(cols,counts)}
(OUT/'stage_counts.json').write_text(json.dumps(summary,indent=2))
receipt={'inputs':{k:{'path':str(p.relative_to(ROOT.parent.parent)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for k,p in paths.items()},'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'claim_count':26,'basic_labels_only':True,'unlabelled_export_also_saved':True}
(OUT/'PROVENANCE.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(summary,indent=2))
