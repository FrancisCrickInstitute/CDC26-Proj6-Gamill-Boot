"""Run and hash one study's prespecified AD-only models on a compute node."""
import sys,json,subprocess,hashlib
from pathlib import Path
run=Path(sys.argv[1]);study=sys.argv[2];case=sys.argv[3];tag=sys.argv[4]
code=run/'ad_code';out=run/'ad_results'/tag
subprocess.run(['Rscript',str(code/'analyse.R'),str(code),str(run/'ad_inputs'),str(out),study,case],check=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
receipt={'study':study,'case':case,'prep_receipt_sha256':sha(run/'ad_inputs/COMPLETE.json'),'code_sha256':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(out)):sha(p) for p in out.rglob('*') if p.is_file()}}
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps(receipt,indent=2))
