"""Download completed outputs, verify receipts and assemble claim estimates."""
from pathlib import Path
import sys,subprocess,json,hashlib
import pandas as pd
root=Path(__file__).resolve().parents[2];sys.path.insert(0,str(root/'claims_production'));import remote
run=remote.state()['remote_run'];out=Path(__file__).resolve().parent/'results';out.mkdir(exist_ok=True)
for mode in ['original','retained']:
 for paper in ['farrell2025','rodriguez2025']:
  dest=out/paper;dest.mkdir(exist_ok=True)
  source=f'{run}/added_claims_results_v2/{paper}/{mode}'
  remote.ssh('test -f '+source+'/VERIFIED_OUTPUTS.json')
  subprocess.run(['scp','-r',remote.HOST+':'+source,str(dest)+'/'],check=True)
  d=dest/mode;receipt=json.loads((d/'VERIFIED_OUTPUTS.json').read_text())
  for name,digest in receipt['outputs'].items():assert hashlib.sha256((d/name).read_bytes()).hexdigest()==digest,name
for paper,expected in [('farrell2025',5),('rodriguez2025',11)]:
 m=pd.read_csv(out/paper/'original/membership.csv.gz')
 assert m.claim_id.nunique()==expected
 assert not m.duplicated(['claim_id','cell_id']).any()
 assert m.groupby(['claim_id','donor_id']).group.nunique().max()==1
 if paper=='rodriguez2025':
  assert set(m.donor_id)=={'GSE287652_'+s for s in ['AD2','AD3','AD4','AD5','C1','C2','C3','C4']}
# Cell membership remains on NEMO; download only aggregate results for publication.
frames=[pd.read_csv(out/p/m/'claim_effects.csv') for p in ['farrell2025','rodriguez2025'] for m in ['original','retained']]
z=pd.concat(frames,ignore_index=True);assert len(z)==32 and not z.duplicated(['claim_id','layer']).any()
z.to_csv(out/'claim_effects.csv',index=False)
for path in ['added_claims_integrated_v2/cell_coverage.csv','added_claims_integrated_v2/COMPLETE.json','new_claim_inputs/sources.json','added_claims_sources_v1/SOURCES.json']:
 name={'new_claim_inputs/sources.json':'original_sources.json','added_claims_sources_v1/SOURCES.json':'subtype_sources.json'}.get(path,Path(path).name)
 (out/name).write_text(remote.ssh('cat '+run+'/'+path)+'\n')
snap=out/'code_snapshots';snap.mkdir(exist_ok=True)
for version in ['v1','v2']:
 subprocess.run(['scp','-r',remote.HOST+':'+run+'/added_claims_code_'+version,str(snap)+'/'],check=True)
for paper in ['farrell2025','rodriguez2025']:
 for mode in ['original','retained']:
  receipt=json.loads((out/paper/mode/'VERIFIED_OUTPUTS.json').read_text())
  version='v1' if (paper,mode)==('farrell2025','original') else 'v2'
  for name,digest in receipt['code'].items():
   assert hashlib.sha256((snap/('added_claims_code_'+version)/name).read_bytes()).hexdigest()==digest,name
print(z.groupby(['paper','layer']).agg(claims=('claim_id','size'),tested=('P.Value','count')).to_string())
