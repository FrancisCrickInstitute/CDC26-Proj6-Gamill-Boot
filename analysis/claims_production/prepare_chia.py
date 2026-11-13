"""Prepare Chia's deposited raw RNA target cells and freeze its original-data run."""
import sys,json,subprocess
from pathlib import Path
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code'))
from contract import sha
import anndata as ad,numpy as np,pandas as pd
from scipy import sparse,io
source=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE303823/GSE303823_rna_annotated.rds')
out=run/'inputs/chia_original';out.mkdir(parents=True,exist_ok=False)
subprocess.run(['Rscript',str(run/'scripts/export_chia.R'),str(source),str(out/'export')],check=True)
m=pd.read_csv(out/'export/metadata.csv',index_col='cell_id');g=pd.read_csv(out/'export/genes.csv').gene.astype(str)
x=sparse.csr_matrix(io.mmread(out/'export/counts.mtx').T)
assert x.shape==(len(m),len(g)) and m.index.is_unique
assert np.isfinite(x.data).all() and (x.data>=0).all() and (x.data==np.round(x.data)).all()
obs=m[['donor_id','diagnosis','sex']].copy();obs['study']='GSE303823';obs['brain_region']='Prefrontal cortex'
a=ad.AnnData(obs=obs,var=pd.DataFrame({'gene_symbol':g.to_numpy()},index=[str(i) for i in range(len(g))]),layers={'counts':x});a.write_h5ad(out/'counts.h5ad')
m[['author_cell_type']].to_csv(out/'labels.csv',index_label='cell_id')
schema={'counts':'layers/counts','gene_col':'gene_symbol','columns':{k:k for k in obs},'value_maps':{}}
(out/'schema.json').write_text(json.dumps(schema,indent=2))
provenance={'accession':'GSE303823','source':str(source),'source_sha256':sha(source),'preparation_sha256':sha(__file__),'export_sha256':sha(run/'scripts/export_chia.R'),'cells':len(obs),'genes':len(g),'count_sum':float(x.sum()),'selection':'deposited Microglia and Oligodendrocyte labels; no integration, gene filter or further cell QC','diagnosis_mapping':{'CTRL':'Control','ADD':'AD','DLB':'DLB','PDD':'PDD'},'donor':'deposited sample; no pooling across donors','sex':'deposited sex','method':'article stated raw donor-sum DESeq2 with sex; nominal P<.05; authors code differs; this is a stated-method reconstruction','claim_review':'Chia paper abstract line 22 and discussion line 332 support both genes across AD, DLB and PDD'}
(out/'provenance.json').write_text(json.dumps(provenance,indent=2))
subprocess.run([sys.executable,str(run/'code/freeze.py'),'--mode','paper','--paper','chia2025','--source',str(out/'counts.h5ad'),'--source-provenance',json.dumps(provenance),'--schema',str(out/'schema.json'),'--labels',str(out/'labels.csv'),'--prepared-by','Codex; article and deposited metadata reviewed','--label-provenance',str(out/'provenance.json')+' sha256='+sha(out/'provenance.json'),'--out',str(run/'original_chia/lock.json')],check=True)
(out/'PREPARED.json').write_text(json.dumps(provenance,indent=2))
