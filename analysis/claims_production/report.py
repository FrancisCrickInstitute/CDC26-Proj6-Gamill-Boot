"""Render verified production outcomes; unfinished layers stay explicitly not run."""
import csv,json
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PAPERS=[('nguyen2020','Nguyen'),('grubman2019','Grubman'),('chia2025','Chia'),('rodriguez2025','Rodriguez'),('farrell2025','Farrell'),('estrella2026','Estrella')]
LAYERS=['original','retained','pooled']
COLORS={'reproduced':'#43836A','direction_only':'#6488AB','contradicted':'#B75858','not_reproduced':'#C19B54','untestable':'#A18B72','not_run':'#B6BEC6'}
NAMES={'reproduced':'Reproduced','direction_only':'Direction only','contradicted':'Contradicted','not_reproduced':'Not reproduced','untestable':'Untestable','not_run':'Not run'}
def main():
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib.path import Path as MPath
 from matplotlib.patches import PathPatch,Rectangle
 with (ROOT.parent/'claims_validation_nobig/claims.csv').open() as f:claims=list(csv.DictReader(f))
 evidence={}
 for path in sorted((ROOT/'verification').glob('*.json')):
  receipt=json.loads(path.read_text())
  layer='original' if receipt['mode']=='paper' else ('retained' if receipt['population']=='study' else 'pooled')
  for claim in receipt['claims']:
   key=(claim['claim_id'],layer)
   if key in evidence:raise ValueError('Duplicate verified claim-layer record')
   evidence[key]=(claim,receipt,path.name)
 rows=[]
 for claim in claims:
  for layer in LAYERS:
   found=evidence.get((claim['claim_id'],layer))
   rows.append({'claim_id':claim['claim_id'],'paper':claim['paper'],'gene':claim['gene'],'cell_type':claim['cell_type'],'layer':layer,'status':found[0]['verdict'] if found else 'not_run','logFC':found[0].get('logFC','') if found else '', 'padj':found[0].get('padj','') if found else '', 'pval':found[0].get('pval','') if found else '', 'reason':found[0]['reason'] if found else 'No verified production result for this layer','verification':found[2] if found else ''})
 out=ROOT/'results';out.mkdir(exist_ok=True)
 with (out/'claim_layers.csv').open('w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');writer.writeheader();writer.writerows(rows)
 lookup={(r['claim_id'],r['layer']):r['status'] for r in rows}
 # Source nodes are papers; each following node is a computed verdict or not run.
 assignments=[[c['paper'] for c in claims]]+[[lookup[c['claim_id'],l] for c in claims] for l in LAYERS]
 fig,ax=plt.subplots(figsize=(17,9),facecolor='#FAFBFD');fig.subplots_adjust(left=.05,right=.95,top=.8,bottom=.2)
 ax.set_xlim(-1.75,11.4);ax.set_ylim(-7,80);ax.axis('off')
 xs=[0,3,6,9];w=.14;nodes={};counts=[Counter(a) for a in assignments]
 for stage in range(4):
  top=72;order=[p for p,_ in PAPERS] if stage==0 else list(COLORS)
  for node in order:
   n=counts[stage].get(node,0)
   if not n:continue
   color='#738CA0' if stage==0 else COLORS[node]
   nodes[stage,node]=(top,top-n,color)
   ax.add_patch(Rectangle((xs[stage],top-n),w,n,facecolor=color,zorder=4))
   label=dict(PAPERS)[node] if stage==0 else NAMES[node]
   ax.text(xs[stage]-.12 if stage==0 else xs[stage]+.25,top-n/2,f'{label} · {n}',ha='right' if stage==0 else 'left',va='center',fontsize=10.5,color='#24364A',bbox=dict(facecolor='#FAFBFD',edgecolor='none',alpha=.88,pad=2),zorder=5)
   top-=n+2.6
 for stage in range(3):
  offsets_l={n:nodes[stage,n][0] for n in counts[stage]};offsets_r={n:nodes[stage+1,n][0] for n in counts[stage+1]}
  links=Counter(zip(assignments[stage],assignments[stage+1]))
  for (left,right),n in links.items():
   sy=offsets_l[left];ty=offsets_r[right];x0=xs[stage]+w;x1=xs[stage+1];bend=(x1-x0)*.45
   v=[(x0,sy),(x0+bend,sy),(x1-bend,ty),(x1,ty),(x1,ty-n),(x1-bend,ty-n),(x0+bend,sy-n),(x0,sy-n),(x0,sy)]
   codes=[MPath.MOVETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.LINETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.CLOSEPOLY]
   color=COLORS[right] if stage==0 else COLORS[left]
   ax.add_patch(PathPatch(MPath(v,codes),facecolor=color,alpha=.2,edgecolor='none',zorder=1))
   offsets_l[left]-=n;offsets_r[right]-=n
 for x,label in zip(xs,['Registered claims','Original paper data','Integrated: same study','Integrated: pooled']):ax.text(x,77,label,ha='center',fontsize=12,weight='bold',color='#24364A')
 fig.text(.045,.94,'Which claims survive each data layer?',fontsize=25,weight='bold',color='#24364A')
 fig.text(.045,.89,'59 registered claims · 6 papers · verified production outputs only · GSE263468 excluded',fontsize=13,color='#526375')
 fig.text(.045,.12,'Not run is not a failed claim. Pooled analyses are deferred under the 30-minute deadline.',fontsize=12,color='#526375')
 fig.text(.045,.065,'Within-study reconstruction is not independent replication. Nguyen uses marker-defined states; Grubman uses a cell-level model.\nFarrell and Estrella retain their recorded primary-method limitations. Ribbon width counts claims, not cells.',fontsize=11,color='#526375',linespacing=1.6)
 for ext in ['png','pdf','svg']:fig.savefig(out/f'claim_layers_sankey.{ext}',dpi=180,facecolor=fig.get_facecolor())
 svg=out/'claim_layers_sankey.svg';svg.write_text('\n'.join(s.rstrip() for s in svg.read_text().splitlines())+'\n');plt.close(fig)
 summary=[]
 for paper,label in PAPERS:
  entry={'paper':label}
  for layer in LAYERS:entry[layer]=dict(Counter(r['status'] for r in rows if r['paper']==paper and r['layer']==layer))
  summary.append(entry)
 (out/'summary.json').write_text(json.dumps(summary,indent=2))
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
