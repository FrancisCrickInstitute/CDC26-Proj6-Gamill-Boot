"""Preparation only: create an immutable validation lock on a NEMO compute node."""
import argparse,json,csv
from pathlib import Path
from contract import SOURCE,STUDIES,ROOT,sha,code_hashes,environment,source_studies

def main():
 import h5py,pandas as pd
 from h5ad_metadata import read_frame
 p=argparse.ArgumentParser();p.add_argument('--schema',type=Path,required=True);p.add_argument('--labels',type=Path,required=True);p.add_argument('--prepared-by',required=True);p.add_argument('--label-provenance',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--mode',choices=['paper','integrated'],required=True);p.add_argument('--paper');p.add_argument('--source',type=Path);p.add_argument('--source-provenance',required=True);p.add_argument('--population',choices=['study','pooled'],default='study');a=p.parse_args()
 expected=source_studies(a.mode,a.paper,a.population)
 source=SOURCE if a.mode=='integrated' else a.source
 if source is None:raise ValueError('Paper mode requires --source')
 if a.mode=='integrated' and a.source is not None and a.source!=SOURCE:raise ValueError('Integrated mode requires the canonical no-big source')
 if a.out.exists():raise ValueError('Lock already exists; use a new run directory')
 if a.out.resolve().is_relative_to(ROOT):raise ValueError('Store the lock outside the source package')
 schema=json.loads(a.schema.read_text())
 if not {'study','donor_id','diagnosis','brain_region'}<=set(schema['columns']):raise ValueError('Required clinical columns missing from schema')
 if not set(schema.get('value_maps',{}))<=set(schema['columns']):raise ValueError('Value mapping references an undeclared column')
 if schema['counts']!='layers/counts':raise ValueError('Validation accepts raw layers/counts only')
 with h5py.File(source) as h:
  obs=read_frame(h['obs']);var=read_frame(h['var'])
  if set(obs[schema['columns']['study']].unique())!=expected:raise ValueError('Object does not contain the allowed studies for this mode')
  if schema['gene_col']!='__index__' and schema['gene_col'] not in var:raise ValueError('Explicit gene-symbol column is missing')
  if not set(schema['columns'].values())<=set(obs):raise ValueError('Schema references missing metadata columns')
  labels=pd.read_csv(a.labels,dtype=str)
  if 'cell_id' not in labels or labels.cell_id.duplicated().any():raise ValueError('Labels require unique exact cell IDs')
  if not labels.cell_id.isin(obs.index).all():raise ValueError('Label sidecar contains cells outside the approved object')
  if set(labels.columns)-{'cell_id','author_cell_type','author_subcluster','microglia_subpopulations'}:raise ValueError('Labels cannot replace donor or disease metadata')
 claims=list(csv.DictReader((ROOT/'claims.csv').open()))
 if len(claims)!=59 or set(r['study'] for r in claims)!=STUDIES:raise ValueError('Expected the frozen 59-claim panel')
 lock={'contract_version':2,'mode':a.mode,'paper':a.paper if a.mode=='paper' else None,'population':a.population,'source_provenance':a.source_provenance,'source':{'path':str(source.resolve()),'sha256':sha(source)},'studies':sorted(expected),'schema':{'path':str(a.schema.resolve()),'sha256':sha(a.schema)},'labels':{'path':str(a.labels.resolve()),'sha256':sha(a.labels)},'code_sha256':code_hashes(),'environment':environment(),'prepared_by':a.prepared_by,'label_provenance':a.label_provenance,'seed':20261113}
 a.out.parent.mkdir(parents=True,exist_ok=True)
 with a.out.open('x') as f:json.dump(lock,f,indent=2)
 print(a.out)
if __name__=='__main__':main()
