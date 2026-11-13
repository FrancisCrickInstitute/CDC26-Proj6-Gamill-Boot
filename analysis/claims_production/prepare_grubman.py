"""Freeze the deposited Grubman target-cell count export with source provenance."""
import sys,json,subprocess,gzip
from pathlib import Path
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code'))
from contract import sha
import anndata as ad,numpy as np,pandas as pd
from scipy import io,sparse
project=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot')
old=project/'results/biology_reproducibility/jay_20261113T101009Z'
source=old/'grubman_deposited_inputs';out=run/'inputs/grubman_original';out.mkdir(parents=True,exist_ok=False)
m=pd.read_csv(source/'metadata.csv',index_col=0)
g=pd.read_csv(source/'genes.csv').gene.astype(str)
with gzip.open(source/'counts.mtx.gz','rb') as handle:x=sparse.csr_matrix(io.mmread(handle).T)
assert x.shape==(len(m),len(g))
assert np.isfinite(x.data).all() and (x.data>=0).all() and (x.data==np.round(x.data)).all()
assert m.index.is_unique and set(m.diagnosis)=={'AD','Control'}
obs=pd.DataFrame({'study':'GSE138852','donor_id':m.donor_id.astype(str),'diagnosis':m.diagnosis,'brain_region':'Entorhinal cortex'},index=m.index)
a=ad.AnnData(obs=obs,var=pd.DataFrame({'gene_symbol':g.to_numpy()},index=[str(i) for i in range(len(g))]),layers={'counts':x});a.write_h5ad(out/'counts.h5ad')
m[['author_cell_type','author_subcluster']].to_csv(out/'labels.csv',index_label='cell_id')
schema={'counts':'layers/counts','gene_col':'gene_symbol','columns':{k:k for k in obs},'value_maps':{}}
(out/'schema.json').write_text(json.dumps(schema,indent=2))
files=[source/'metadata.csv',source/'genes.csv',source/'counts.mtx.gz',project/'data/GSE138852/GSE138852_counts.csv.gz',project/'data/GSE138852/GSE138852_covariates.csv.gz',old/'scripts/prepare_grubman.py']
provenance={'accession':'GSE138852','files':{str(p):sha(p) for p in files},'conversion_sha256':sha(__file__),'cells':len(obs),'genes':len(g),'count_sum':float(x.sum()),'selection':'prior direct export of deposited mg, endo and a2 target cells; no integration or new gene filter','donor_unit':'pooled library identifiers from deposited metadata; not resolved individual donors','method':'cell-level edgeR QLF; TMM assumption retained; no claim of donor independence'}
(out/'provenance.json').write_text(json.dumps(provenance,indent=2))
subprocess.run([sys.executable,str(run/'code/freeze.py'),'--mode','paper','--paper','grubman2019','--source',str(out/'counts.h5ad'),'--source-provenance',json.dumps(provenance),'--schema',str(out/'schema.json'),'--labels',str(out/'labels.csv'),'--prepared-by','Codex; source export and declared target-cell comparisons reviewed','--label-provenance',str(out/'provenance.json')+' sha256='+sha(out/'provenance.json'),'--out',str(run/'original_grubman/lock.json')],check=True)
(out/'PREPARED.json').write_text(json.dumps(provenance,indent=2))
