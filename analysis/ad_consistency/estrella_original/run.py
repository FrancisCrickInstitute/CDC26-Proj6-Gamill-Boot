"""Hash original Estrella data and code, then audit and analyse on a compute node."""
from pathlib import Path
import sys,json,subprocess,hashlib
run=Path(sys.argv[1]);code=run/'estrella_original_code_v2';out=run/'estrella_original_audit_v2'
source=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE327289/GSE327289_Vascular_Cells.rds')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
source_hash=sha(source)
subprocess.run(['Rscript',str(code/'analyse.R'),str(source),str(code),str(out)],check=True)
assert sha(source)==source_hash
r={'source':str(source),'source_sha256':source_hash,'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{p.name:sha(p) for p in out.iterdir() if p.is_file()}}
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps(r,indent=2))
