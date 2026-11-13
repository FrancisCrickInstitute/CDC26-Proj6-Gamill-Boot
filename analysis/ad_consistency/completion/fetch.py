"""Download and verify completed joint scenario summaries and primary DE tables."""
from pathlib import Path
import sys,subprocess,shlex,tarfile,io,json,hashlib,csv
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/'claims_production'));import remote
base=remote.state()['remote_run']+'/ad_complete_v1';out=ROOT/'results';out.mkdir(exist_ok=True)
scenarios=['AD_EOAD','AD_EOAD_preclinical','AD_DSAD_preclinical','all_AD_related']
names=['ad_inputs/COMPLETE.json']
for s in scenarios:names += [f'results/{s}/{f}' for f in ['COMPLETE.json','VERIFIED_OUTPUTS.json','joint_effects.csv','status.csv']]
def get(names):
 b=subprocess.check_output(['ssh','-o','ConnectTimeout=15',remote.HOST,shlex.join(['tar','-czf','-','-C',base,*names])])
 with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:t.extractall(out,filter='data')
get(names);de=[]
for s in scenarios:
 p=out/'results'/s;r=json.loads((p/'VERIFIED_OUTPUTS.json').read_text())
 for name in ['COMPLETE.json','joint_effects.csv','status.csv']:assert hashlib.sha256((p/name).read_bytes()).hexdigest()==r['outputs'][name]
 assert hashlib.sha256((out/'ad_inputs/COMPLETE.json').read_bytes()).hexdigest()==r['prep_receipt_sha256']
 for row in csv.DictReader((p/'status.csv').open()):
  if row['state']=='complete' and row['variant'] in ['all','age_sex']:de.append(f"results/{s}/de/{int(row['id']):03d}.csv.gz")
get(de)
for name in de:
 p=out/name;r=json.loads((p.parent.parent/'VERIFIED_OUTPUTS.json').read_text());assert hashlib.sha256(p.read_bytes()).hexdigest()==r['outputs']['de/'+p.name]
print('Verified four scenarios and',len(de),'full DE tables.')
