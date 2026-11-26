"""Prepare raw-count donor profiles and run all broad cell-type models."""
from pathlib import Path
import sys,subprocess,json,traceback
from contract import sha
base=Path(sys.argv[1]);code=base/'code'
try:
 input_path=Path(sys.argv[2])
 receipt=json.loads((input_path/'COMPLETE.json').read_text())
 for name,digest in receipt['outputs'].items():assert sha(input_path/name)==digest,name
 subprocess.run(['Rscript',str(code/'studies.R'),str(input_path),str(code),str(base/'results')],check=True)
 receipt={'inputs':receipt,'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(base)):sha(p) for p in (base/'results').rglob('*') if p.is_file()}}
 (base/'VERIFIED_OUTPUTS.json').write_text(json.dumps(receipt,indent=2))
except Exception:
 (base/'FAILED.txt').write_text(traceback.format_exc());raise
