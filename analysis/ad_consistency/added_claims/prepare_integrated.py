"""Recover exact author labels by cell ID and sum retained raw counts per donor."""
from pathlib import Path
import sys,json,hashlib
import pandas as pd,numpy as np,h5py
from scipy import sparse,io
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code'))
from h5ad_metadata import read_frame
from contract import SOURCE,STUDIES,sha
out=run/'added_claims_integrated_v2';out.mkdir(exist_ok=False)
mem=pd.concat([pd.read_csv(run/'added_claims_results_v2'/p/'original/membership.csv.gz') for p in ['farrell2025','rodriguez2025']],ignore_index=True)
assert not mem.duplicated(['claim_id','cell_id']).any()
source_hash=sha(SOURCE)
assert source_hash=='ccd131e7dda6c25f2dc1a5fe4d7744937b2903b8669aea6ef10e501d2505e969'
with h5py.File(SOURCE) as h:
 obs=read_frame(h['obs']);var=read_frame(h['var']);assert set(obs.study.unique())==STUDIES
 assert obs.index.is_unique and var.index.is_unique
 mem['row']=obs.index.get_indexer(mem.cell_id)
 audit=mem.groupby('claim_id').agg(original_cells=('row','size'),retained_cells=('row',lambda a:int((a>=0).sum())))
 audit.to_csv(out/'cell_coverage.csv');mem=mem[mem.row>=0].copy()
 # Deposited author subtype labels have no validated cross-study equivalent.
 # Preserve each claim's exact subtype and disease contrast, without broadening labels.
 for cid,s in mem.groupby('claim_id',sort=False):
  assert s.groupby('donor_id').group.nunique().max()==1
  d=s.groupby('donor_id',sort=True).agg(group=('group','first'),n_cells=('cell_id','size')).reset_index()
  assignment=sparse.csr_matrix((np.ones(len(s),dtype=np.int64),(d.donor_id.get_indexer(s.donor_id) if hasattr(d.donor_id,'get_indexer') else pd.Index(d.donor_id).get_indexer(s.donor_id),s.row)),shape=(len(d),len(obs)))
  counts=np.zeros((len(d),len(var)),dtype=np.int64);a=h['layers/counts'];ptr=a['indptr'][:];assert a.attrs['encoding-type']=='csr_matrix'
  for start in range(0,len(obs),2000):
   end=min(start+2000,len(obs));assign=assignment[:,start:end]
   if not assign.nnz:continue
   lo,hi=int(ptr[start]),int(ptr[end]);v=a['data'][lo:hi]
   assert np.isfinite(v).all() and (v>=0).all() and (v==np.floor(v)).all()
   chunk=sparse.csr_matrix((v,a['indices'][lo:hi],ptr[start:end+1]-lo),shape=(end-start,len(var))).astype(np.int64)
   counts+=(assign@chunk).toarray()
  study=cid.split('_')[0];accession='GSE284141' if study=='farrell2025' else 'GSE287652'
  present=var['present_'+accession].astype(bool).to_numpy()
  io.mmwrite(out/(cid+'.mtx'),sparse.coo_matrix(counts[:,present].T),field='integer')
  (out/(cid+'.genes.txt')).write_text('\n'.join(var.index[present].astype(str))+'\n');d.to_csv(out/(cid+'.donors.csv'),index=False)
  print(cid,len(s),len(d),flush=True)
mem.to_csv(out/'matched_membership.csv.gz',index=False)
(out/'COMPLETE.json').write_text(json.dumps({'source':str(SOURCE),'sha256':source_hash,'claims':int(mem.claim_id.nunique()),'mapping':'exact study-prefixed source barcode','source_studies':sorted(STUDIES),'independent_studies_for_new_claim_contrasts':1,'outputs':{p.name:sha(p) for p in out.iterdir() if p.is_file()}},indent=2))
