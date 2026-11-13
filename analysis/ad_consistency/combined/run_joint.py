"""Run the joint model and save hashes of its code, inputs and outputs."""
from pathlib import Path
import sys,subprocess,json,hashlib
base=Path(sys.argv[1]); code=Path(sys.argv[2]); out=base/'joint_results'
subprocess.run(['Rscript',str(code/'joint.R'),str(base/'ad_inputs'),str(code),str(out)],check=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
r={'prep_receipt_sha256':sha(base/'ad_inputs/COMPLETE.json'),'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(out)):sha(p) for p in out.rglob('*') if p.is_file()}}
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps(r,indent=2))
