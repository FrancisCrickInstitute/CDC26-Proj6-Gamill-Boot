"""Fetch completed model outputs and verify their worker hashes."""
import json,subprocess,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent;s=json.loads((HERE/'run_state.json').read_text())
out=HERE/'download';out.mkdir(exist_ok=True)
subprocess.run(['scp','-q',s['host']+':'+s['remote_run']+'/VERIFIED_OUTPUTS.json',str(out)],check=True)
subprocess.run(['scp','-qr',s['host']+':'+s['remote_run']+'/results',str(out)],check=True)
r=json.loads((out/'VERIFIED_OUTPUTS.json').read_text())
for name,digest in r['outputs'].items():
 assert hashlib.sha256((out/name).read_bytes()).hexdigest()==digest,name
print('Verified',len(r['outputs']),'files')
