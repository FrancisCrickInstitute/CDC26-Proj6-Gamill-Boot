"""Fit one explicit disease grouping and preserve code/output receipts."""
from pathlib import Path
import sys,json,hashlib,subprocess
base=Path(sys.argv[1]);scenario=sys.argv[2];code=base/'code';inp=base/'ad_inputs';out=base/'results'/scenario
out.parent.mkdir(exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
r=json.loads((inp/'COMPLETE.json').read_text())
for name,digest in r['outputs'].items():assert sha(inp/name)==digest,name
subprocess.run(['Rscript',str(code/'joint.R'),str(inp),str(code),str(out),scenario],check=True)
receipt={'scenario':scenario,'prep_receipt_sha256':sha(inp/'COMPLETE.json'),'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(out)):sha(p) for p in out.rglob('*') if p.is_file()}}
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps(receipt,indent=2))
