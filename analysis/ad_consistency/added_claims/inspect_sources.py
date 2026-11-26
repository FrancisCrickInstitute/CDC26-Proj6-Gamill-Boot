from pathlib import Path
import sys,gzip,shutil,subprocess,json,hashlib
run=Path(sys.argv[1]);out=run/'new_claim_inputs';out.mkdir(exist_ok=False);sources={};paths=[]
for study,name in [('GSE284141','GSE284141_Farrell_seurat_object.rds.gz'),('GSE287652','GSE287652_General_clusters.RDS.gz')]:
 src=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data')/study/name
 h=hashlib.sha256()
 with src.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 sources[study]={'source':str(src),'sha256':h.hexdigest()};p=src;step=0
 while p.open('rb').read(2)==b'\x1f\x8b':
  step+=1;dest=out/f'{study}_decoded_{step}.rds'
  with gzip.open(p,'rb') as i,dest.open('wb') as o:shutil.copyfileobj(i,o)
  p=dest
 paths.append(str(p));sources[study]['decoded']=str(p)
(out/'sources.json').write_text(json.dumps(sources,indent=2))
subprocess.run(['Rscript',str(run/'new_claim_code/inspect.R'),str(out),*paths],check=True)
