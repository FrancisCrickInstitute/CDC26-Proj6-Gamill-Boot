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

def source_studies(mode, paper=None, population='study'):
 if mode not in {'paper','integrated'}:raise ValueError('Input mode must be paper or integrated')
 if population not in {'study','pooled'}:raise ValueError('Population must be study or pooled')
 if mode=='integrated':return STUDIES
 if population!='study':raise ValueError('Paper data cannot use pooled population')
 config=ROOT/'papers'/f'{paper}.json'
 if not config.is_file():raise ValueError('Paper mode requires an approved paper')
 return {json.loads(config.read_text())['study']}

def validate_lock(lock,check_source=True,check_environment=True):
 if lock.get('contract_version')!=2:raise ValueError('Unsupported or missing contract version; freeze a new version 2 lock')
 expected=source_studies(lock['mode'],lock.get('paper'),lock['population'])
 if lock['mode']=='integrated' and Path(lock['source']['path'])!=SOURCE:raise ValueError('Only the canonical six-study no-big object is allowed for integrated mode')
 if len(lock['studies'])!=len(expected) or set(lock['studies'])!=expected:raise ValueError('Input must contain exactly the allowed studies for this mode')
 if not lock.get('source_provenance'):raise ValueError('Source provenance is required')
 if lock['code_sha256']!=code_hashes():raise ValueError('Code, claims, parameters or contract changed after freeze')
 for kind in ['schema','labels']:
  if sha(lock[kind]['path'])!=lock[kind]['sha256']:raise ValueError(kind+' changed after freeze')
 if check_source and sha(lock['source']['path'])!=lock['source']['sha256']:raise ValueError('Source object changed after freeze')
 if check_environment and environment()!=lock['environment']:raise ValueError('Software environment changed after freeze')
 if not lock.get('prepared_by') or not lock.get('label_provenance'):raise ValueError('Preparation identity and label provenance are required')
 return True
