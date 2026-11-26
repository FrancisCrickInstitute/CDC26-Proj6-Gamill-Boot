"""Report full and shared gene universes separately for meta versus joint results."""
from pathlib import Path
import json,hashlib
import pandas as pd
ROOT=Path(__file__).resolve().parent;out=ROOT/'results'
meta=pd.read_csv(out/'meta_all_genes.csv.gz');joint=pd.read_csv(ROOT.parent/'all_cell_types/results/all_tested_genes.csv.gz');both=pd.read_csv(out/'meta_vs_joint_all_genes.csv.gz')
assert not meta.duplicated(['cell_type','gene']).any()
assert not joint.duplicated(['cell_type','gene']).any()
rows=[]
for cell in sorted(joint.cell_type.unique()):
 m=meta[meta.cell_type.eq(cell)];j=joint[joint.cell_type.eq(cell)];b=both[both.cell_type.eq(cell)]
 mh=m[m.FDR.lt(.05)];jh=j[j['adj.P.Val'].lt(.05)];shared=b[b.meta_hit&b.joint_hit]
 rows.append(dict(cell_type=cell,meta_tested=len(m),meta_hits=len(mh) if len(m) else None,joint_tested=len(j),joint_hits=len(jh),shared_tested=len(b),meta_hits_shared=int(b.meta_hit.sum()),joint_hits_shared=int(b.joint_hit.sum()),hits_both=len(shared),hits_both_same_direction=int(shared.same_direction.sum()),meta_k_min=int(m.k.min()) if len(m) else None,meta_k_max=int(m.k.max()) if len(m) else None))
s=pd.DataFrame(rows);s.to_csv(out/'full_and_shared_hit_counts.csv',index=False)
mh=meta[meta.FDR.lt(.05)];jh=joint[joint['adj.P.Val'].lt(.05)];shared=both[both.meta_hit&both.joint_hit]
summary={'meta_gene_cell_tests':len(meta),'meta_hits':len(mh),'meta_unique_hit_genes':int(mh.gene.nunique()),'joint_gene_cell_tests':len(joint),'joint_hits':len(jh),'joint_unique_hit_genes':int(jh.gene.nunique()),'shared_gene_cell_tests':len(both),'meta_hits_shared':int(both.meta_hit.sum()),'joint_hits_shared':int(both.joint_hit.sum()),'hits_both':len(shared),'hits_both_same_direction':int(shared.same_direction.sum())}
(out/'headline.json').write_text(json.dumps(summary,indent=2)+'\n')
mh.sort_values('FDR').to_csv(out/'meta_FDR_hits.csv',index=False)
receipt={'method':'REML random effects, modified Hartung–Knapp with variance scale >= 1, t(k-1) intervals; BH within cell type across all eligible meta genes','validation':'42 downloaded worker outputs verified by SHA256; input receipt matches all_cell_types; one estimate per study/cell type; unique genes and finite positive SEs checked','inputs':{},'code':{},'outputs':{}}
for p in [ROOT/'download/VERIFIED_OUTPUTS.json',ROOT.parent/'all_cell_types/results/all_tested_genes.csv.gz']:
 receipt['inputs'][str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
for p in [ROOT/'pool_and_compare.py',ROOT.parent/'combined/meta.py',Path(__file__)]:receipt['code'][str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
for p in out.iterdir():
 if p.is_file() and p.name!='POOL_RECEIPT.json':receipt['outputs'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
(out/'POOL_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(s.to_string(index=False));print(json.dumps(summary,indent=2))
print('Top meta hits:');print(mh.sort_values('FDR')[['cell_type','gene','k','logFC','CI_low','CI_high','FDR','I2']].head(20).to_string(index=False))
