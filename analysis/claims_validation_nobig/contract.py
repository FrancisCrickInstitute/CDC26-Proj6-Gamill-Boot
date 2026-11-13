"""Freeze and verify the inputs and software used by code-only validation."""
import hashlib,json,subprocess,sys,platform,importlib.metadata
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SOURCE=Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad')
STUDIES={'GSE138852','GSE243292','GSE284141','GSE287652','GSE303823','GSE327289'}

def sha(path):
 h=hashlib.sha256()
 with Path(path).open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()

def code_hashes():
 return {str(p.relative_to(ROOT)):sha(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p.suffix in {'.py','.R','.json','.csv','.md'} and 'reference_methods' not in p.parts and 'tests' not in p.parts}

def environment():
 return {'python':platform.python_version(),'packages':{p:importlib.metadata.version(p) for p in ['numpy','scipy','pandas','h5py','anndata','scanpy']},'R':json.loads(subprocess.check_output(['Rscript',str(ROOT/'runtime.R')],text=True))}

def validate_lock(lock,check_source=True,check_environment=True):
 if lock.get('contract_version')!=1:raise ValueError('Unsupported or missing contract version')
 if Path(lock['source']['path'])!=SOURCE:raise ValueError('Only the canonical six-study no-big object is allowed')
 if len(lock['studies'])!=6 or set(lock['studies'])!=STUDIES:raise ValueError('The approved study set must contain exactly the six allowed studies')
 if lock['code_sha256']!=code_hashes():raise ValueError('Code, claims, parameters or contract changed after freeze')
 for kind in ['schema','labels']:
  if sha(lock[kind]['path'])!=lock[kind]['sha256']:raise ValueError(kind+' changed after freeze')
 if check_source and sha(SOURCE)!=lock['source']['sha256']:raise ValueError('Source object changed after freeze')
 if check_environment and environment()!=lock['environment']:raise ValueError('Software environment changed after freeze')
 if not lock.get('prepared_by') or not lock.get('label_provenance'):raise ValueError('Preparation identity and label provenance are required')
 return True
