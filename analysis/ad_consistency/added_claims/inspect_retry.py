from pathlib import Path
import sys,json,subprocess
r=Path(sys.argv[1]);out=r/'new_claim_inspection_v2';out.mkdir(exist_ok=False)
s=json.loads((r/'new_claim_inputs/sources.json').read_text())
subprocess.run(['Rscript',str(r/'new_claim_code/inspect_v2.R'),str(out),*[v['decoded'] for v in s.values()]],check=True)
