"""Verify existing joint inputs and run the paired study-adjustment comparison."""
from pathlib import Path
import sys,subprocess,json,hashlib
base=Path(sys.argv[1]);code=Path(sys.argv[2]);out=base/'no_study_results'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
r=json.loads((base/'joint_results/VERIFIED_OUTPUTS.json').read_text())
assert sha(base/'ad_inputs/COMPLETE.json')==r['prep_receipt_sha256']
for name,digest in r['outputs'].items():assert sha(base/'joint_results'/name)==digest,name
prep=json.loads((base/'ad_inputs/COMPLETE.json').read_text())
for name in ['counts.mtx.gz','genes.csv']:assert sha(base/'ad_inputs'/name)==prep['outputs'][name],name
subprocess.run(['Rscript',str(code/'no_study.R'),str(base),str(code),str(out)],check=True)
receipt={'prior_joint_receipt_sha256':sha(base/'joint_results/VERIFIED_OUTPUTS.json'),'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(out)):sha(p) for p in out.rglob('*') if p.is_file()}}
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps(receipt,indent=2))
