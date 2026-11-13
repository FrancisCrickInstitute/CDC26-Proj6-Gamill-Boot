"""Merge verified primary and secondary donor profiles without duplicated controls."""
from pathlib import Path
import sys,json,hashlib,gzip
import pandas as pd
from scipy import io,sparse
run=Path(sys.argv[1]);dest=run/'ad_complete_v1/ad_inputs';dest.mkdir(parents=True,exist_ok=False)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
folders=[run/'ad_v2/ad_inputs',run/'ad_related_v1/ad_inputs'];ms=[];xs=[];receipts=[];genes=None
for idx,folder in enumerate(folders):
 r=json.loads((folder/'COMPLETE.json').read_text());receipts.append(r)
 for name in ['metadata.csv','counts.mtx.gz','genes.csv']:assert sha(folder/name)==r['outputs'][name],name
 m=pd.read_csv(folder/'metadata.csv');g=pd.read_csv(folder/'genes.csv');x=io.mmread(folder/'counts.mtx.gz').tocsc()
 if genes is None:genes=g
 else:pd.testing.assert_frame_equal(genes.sort_index(axis=1),g.sort_index(axis=1))
 keep=~m.study.isin(['GSE284141','GSE287652']) if idx==0 else m.study.isin(['GSE284141','GSE287652'])
 ms.append(m[keep].copy());xs.append(x[:,keep.to_numpy()])
assert receipts[0]['source_sha256']==receipts[1]['source_sha256']
m=pd.concat(ms,ignore_index=True);assert not m.duplicated(['study','donor_id','brain_region','cell_type']).any()
m['pb_id']=['complete_pb'+str(i) for i in range(len(m))]
x=sparse.hstack(xs,format='csc');assert x.shape[1]==len(m)
m.to_csv(dest/'metadata.csv',index=False);genes.to_csv(dest/'genes.csv',index=False)
with gzip.open(dest/'counts.mtx.gz','wb') as f:io.mmwrite(f,x,field='integer')
r={'source_sha256':receipts[0]['source_sha256'],'parent_receipts':{str(p):sha(p/'COMPLETE.json') for p in folders},'profiles':len(m),'diagnoses':sorted(m.diagnosis.unique()),'script_sha256':sha(Path(__file__)),'outputs':{p.name:sha(p) for p in dest.iterdir() if p.is_file()}}
(dest/'COMPLETE.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
