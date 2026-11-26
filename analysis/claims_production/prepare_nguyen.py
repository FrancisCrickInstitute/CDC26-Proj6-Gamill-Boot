"""Prepare deposited Nguyen counts without cell filtering, then freeze the input."""
import sys,json,subprocess
from pathlib import Path
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code'))
from contract import sha
import anndata as ad,numpy as np,pandas as pd
from scipy import sparse
project=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot')
source=project/'results/biology_reproducibility/jay_20261113T101009Z/source_metadata/microglia.h5ad'
raw=project/'data/GSE243292/GSE243292_Microglia_GEO.h5ad.gz'
out=run/'inputs/nguyen_original';out.mkdir(parents=True,exist_ok=False)
a=ad.read_h5ad(source);x=sparse.csr_matrix(a.X)
if not (np.isfinite(x.data).all() and (x.data>=0).all() and (x.data==np.round(x.data)).all()):raise ValueError('Original X is not raw integer counts')
if not a.obs_names.is_unique:raise ValueError('Original cell IDs are duplicated')
if not {'ARM','Homeostatic','Motile','Dystrophic'}<=set(a.obs.microglia_subpopulations.astype(str)):raise ValueError('Author state labels did not decode correctly')
obs=pd.DataFrame(index=a.obs_names)
obs['study']='GSE243292';obs['donor_id']=a.obs.sampleID.astype(str)
# This panel compares microglial states, not clinical diagnosis.
obs['diagnosis']='not_used_state_comparison'
obs['brain_region']='Dorsolateral prefrontal cortex'
var=pd.DataFrame({'gene_symbol':a.var_names.astype(str)},index=a.var_names)
b=ad.AnnData(obs=obs,var=var,layers={'counts':x});b.write_h5ad(out/'counts.h5ad')
labels=pd.DataFrame({'cell_id':a.obs_names,'microglia_subpopulations':a.obs.microglia_subpopulations.astype(str).to_numpy()})
labels.to_csv(out/'labels.csv',index=False)
schema={'counts':'layers/counts','gene_col':'gene_symbol','columns':{k:k for k in ['study','donor_id','diagnosis','brain_region']},'value_maps':{}}
(out/'schema.json').write_text(json.dumps(schema,indent=2))
provenance={'accession':'GSE243292','deposited_archive':str(raw),'archive_sha256':sha(raw),'decoded_source':str(source),'decoded_sha256':sha(source),'conversion_sha256':sha(__file__),'cells':len(obs),'genes':len(var),'count_sum':float(x.sum()),'states':labels.microglia_subpopulations.value_counts().to_dict(),'cell_filter':'none; paper QC occurs in validation','clinical_diagnosis':'not used for registered state contrasts','region_evidence':'Nguyen paper: dorsolateral prefrontal cortex','label_join':'exact deposited obs index; AnnData decodes author categorical labels'}
(out/'provenance.json').write_text(json.dumps(provenance,indent=2))
subprocess.run([sys.executable,str(run/'code/freeze.py'),'--mode','paper','--paper','nguyen2020','--source',str(out/'counts.h5ad'),'--source-provenance',json.dumps(provenance),'--schema',str(out/'schema.json'),'--labels',str(out/'labels.csv'),'--prepared-by','Codex; paper Methods and Results review recorded in production notes','--label-provenance',str(out/'provenance.json')+' sha256='+sha(out/'provenance.json'),'--out',str(run/'original_nguyen/lock.json')],check=True)
(out/'PREPARED.json').write_text(json.dumps(provenance,indent=2))
print('Nguyen original input frozen',flush=True)
