"""Run one frozen paper script on a compute node and save verified receipts."""
from pathlib import Path
import sys,gzip,shutil,subprocess,json,hashlib
run=Path(sys.argv[1]);paper=sys.argv[2];mode=sys.argv[3];code=run/'added_claims_code_v2'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
sources={}
if paper=='rodriguez2025' and mode=='original' and not (run/'added_claims_sources_v1/SOURCES.json').exists():
 out=run/'added_claims_sources_v1';out.mkdir(exist_ok=False)
 for name in ['Oligo','Inh_neu','Astro','Exc_neu_integrated_with_Leng']:
  src=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE287652')/f'GSE287652_{name}.rds.gz'
  sources[name]={'path':str(src),'sha256':sha(src)};p=src;step=0
  while True:
   with p.open('rb') as f:magic=f.read(2)
   if magic!=b'\x1f\x8b':break
   step+=1;dest=out/f'{name}.{step}.rds'
   with gzip.open(p,'rb') as i,dest.open('wb') as o:shutil.copyfileobj(i,o)
   p=dest
  p.rename(out/f'{name}.rds')
 (out/'SOURCES.json').write_text(json.dumps(sources,indent=2))
subprocess.run(['Rscript',str(code/f'{paper}.R'),str(run),mode],check=True)
out=run/'added_claims_results_v2'/paper/mode
(out/'VERIFIED_OUTPUTS.json').write_text(json.dumps({'code':{p.name:sha(p) for p in code.iterdir() if p.is_file()},'outputs':{p.name:sha(p) for p in out.iterdir() if p.is_file()},'sources':sources},indent=2))
