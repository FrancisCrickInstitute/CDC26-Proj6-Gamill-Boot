"""Freeze exact author labels and observed metadata for the no-big integration."""
import sys,json,subprocess
from pathlib import Path
run=Path(sys.argv[1]);sys.path.insert(0,str(run/'code_integrated'))
from contract import SOURCE,sha
from h5ad_metadata import read_frame
import h5py,anndata as ad,pandas as pd
old=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z')
out=run/'inputs/integrated';out.mkdir(parents=True,exist_ok=False)
with h5py.File(SOURCE) as h:
 obs=read_frame(h['obs']);var=read_frame(h['var'])
labels=pd.DataFrame(index=obs.index)
labels['author_cell_type']=obs.author_cell_type
labels['author_subcluster']=obs.get('orig_oupSample.subclustID')
a=ad.read_h5ad(old/'source_metadata/microglia.h5ad',backed='r')
states=pd.Series(a.obs.microglia_subpopulations.astype(str).to_numpy(),index='GSE243292:'+a.obs_names.astype(str))
labels['microglia_subpopulations']=states.reindex(labels.index)
if labels.microglia_subpopulations.notna().sum()==0:raise ValueError('No exact Nguyen author-state joins')
# Only case and spelling normalization. No inferred clinical diagnoses or cell types.
schema={'counts':'layers/counts','gene_col':'__index__','columns':{'study':'study','donor_id':'donor_id','diagnosis':'diagnosis','brain_region':'tissue_region','sex':'sex'},'value_maps':{'brain_region':{'dorsolateral prefrontal cortex':'Dorsolateral prefrontal cortex','entorhinal cortex':'Entorhinal cortex','inferior temporal gyrus (BA20)':'Inferior temporal gyrus (BA20)'},'sex':{'Female':'F','Male':'M'}},'gene_aliases':{'LOC101926941':'SPRY4-AS1'}}
(out/'schema.json').write_text(json.dumps(schema,indent=2))
labels.to_csv(out/'labels.csv',index_label='cell_id')
provenance={'source':str(SOURCE),'cells':len(obs),'genes':len(var),'gene_symbols':'observed var index; no gene_symbol column exists','clinical_mapping':'case normalization only; source diagnosis preserved','author_labels':'held-out author_cell_type; Grubman author subcluster; exact GSE243292:cell-ID join to deposited microglia','nguyen_cells_matched':int(labels.microglia_subpopulations.notna().sum()),'nguyen_states':labels.microglia_subpopulations.value_counts().to_dict(),'label_provenance_sha256':sha(old/'source_metadata/microglia.h5ad'),'preparation_sha256':sha(__file__),'note':'Rodriguez requires a separate reviewed diagnosis and subtype mapping before its run; do not run it with this generic lock.'}
(out/'provenance.json').write_text(json.dumps(provenance,indent=2))
subprocess.run([sys.executable,str(run/'code_integrated/freeze.py'),'--mode','integrated','--population','study','--source-provenance',json.dumps(provenance),'--schema',str(out/'schema.json'),'--labels',str(out/'labels.csv'),'--prepared-by','Codex; inspected no-big input metadata and exact original author labels','--label-provenance',str(out/'provenance.json')+' sha256='+sha(out/'provenance.json'),'--out',str(run/'retained/lock.json')],check=True)
(out/'PREPARED.json').write_text(json.dumps(provenance,indent=2))
print(json.dumps(provenance,indent=2),flush=True)
