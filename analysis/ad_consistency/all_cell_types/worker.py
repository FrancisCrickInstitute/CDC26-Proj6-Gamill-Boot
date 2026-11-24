"""Prepare raw-count donor profiles and run all broad cell-type models."""
from pathlib import Path
import sys,subprocess,json,traceback
from contract import sha
base=Path(sys.argv[1]);code=base/'code'
try:
 subprocess.run([sys.executable,str(code/'prepare.py'),str(base/'inputs'),str(code/'joint.R'),str(code)],check=True)
 subprocess.run(['Rscript',str(code/'joint.R'),str(base/'inputs'),str(code),str(base/'results'),'all_AD_related'],check=True)
 receipt={'inputs':json.loads((base/'inputs/COMPLETE.json').read_text()),'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{str(p.relative_to(base)):sha(p) for p in (base/'results').rglob('*') if p.is_file()}}
 (base/'VERIFIED_OUTPUTS.json').write_text(json.dumps(receipt,indent=2))
except Exception:
 (base/'FAILED.txt').write_text(traceback.format_exc());raise
