"""Verify one completed paper without requiring other papers to finish."""
import argparse,csv,json,sys,datetime
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--code',type=Path,required=True);p.add_argument('--lock',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args()
sys.path.insert(0,str(a.code));from contract import sha,validate_lock,ROOT
lock=json.loads(a.lock.read_text());validate_lock(lock)
r=json.loads((a.output/'COMPLETE.json').read_text())
assert not (a.output/'FAILED.txt').exists()
assert r['lock_sha256']==sha(a.lock) and r['source']==lock['source']
assert r['input_mode']==lock['mode'] and r['population']==lock['population']
assert json.loads((a.output/'frozen_lock.json').read_text())==lock
actual={str(f.relative_to(a.output)) for f in a.output.rglob('*') if f.is_file() and f.name!='COMPLETE.json'}
assert actual==set(r['outputs'])
for name,digest in r['outputs'].items():
 f=(a.output/name).resolve();assert f.is_relative_to(a.output.resolve()) and sha(f)==digest
with (ROOT/'claims.csv').open() as f:expected=[c for c in csv.DictReader(f) if c['paper']==r['paper']]
with (a.output/'verdicts.csv').open() as f:rows=list(csv.DictReader(f))
assert len(rows)==len(expected) and {c['claim_id'] for c in rows}=={c['claim_id'] for c in expected}
counts={}
for c in rows:
 assert c['input_mode']==lock['mode'] and c['population']==lock['population'] and c['source_sha256']==lock['source']['sha256']
 counts[c['verdict']]=counts.get(c['verdict'],0)+1
assert counts==r['verdict_counts']
a.receipt.parent.mkdir(parents=True,exist_ok=True)
result={'verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paper':r['paper'],'mode':lock['mode'],'population':lock['population'],'output':str(a.output),'lock':str(a.lock),'source':lock['source'],'completion_sha256':sha(a.output/'COMPLETE.json'),'verdicts_sha256':sha(a.output/'verdicts.csv'),'counts':counts,'claims':rows}
with a.receipt.open('x') as f:json.dump(result,f,indent=2)
print(json.dumps({'verified':r['paper'],'mode':lock['mode'],'population':lock['population'],'counts':counts}),flush=True)
