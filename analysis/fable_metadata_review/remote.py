import subprocess,shlex,json
from pathlib import Path
HERE=Path(__file__).parent
HOST='ext-moorej@login.nemo.thecrick.org'
ROOT='/nemo/project/proj-datachallenge/2026/proj6-gamill-boot'
RUN=ROOT+'/results/biology_reproducibility/fable_metadata_umaps_20261113_v1'
SOURCE=ROOT+'/results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad'
PYTHON=ROOT+'/results/fable5.1_skill/TIER1/env/.venv/bin/python'
def ssh(s):
 return subprocess.check_output(['ssh','-o','BatchMode=yes',HOST,s],text=True).strip()
def upload(names):
 subprocess.run(['scp',*[str(HERE/n) for n in names],HOST+':'+RUN+'/scripts/'],check=True)
def submit(name,cmd,script,args,mem='16G',time='00:30:00',dependency=None):
 env={'BABS_DOTENV':ROOT+'/env/.env','BABS_PROJECT_ROOT':ROOT,'BABS_LAUNCHER_DIR':RUN+'/.babs-launchers','BABS_CMD':cmd,'SINGULARITYENV_R_LIBS_USER':ROOT+'/results/biology_reproducibility/jay_20261113T101009Z/claims_Rlib:'+ROOT+'/results/fable5.1_skill/TIER1/env/Rlib','SINGULARITYENV_OMP_NUM_THREADS':'2','SINGULARITYENV_OPENBLAS_NUM_THREADS':'2'}
 command='cd '+shlex.quote(RUN)+' && '+ ' '.join(k+'='+shlex.quote(v) for k,v in env.items())+' '+shlex.join(['sbatch','--parsable']+(['--dependency=afterok:'+dependency] if dependency else [])+['--partition=ncpu','--cpus-per-task=2','--mem='+mem,'--time='+time,'--output='+RUN+'/logs/'+name+'_%j.out',ROOT+'/env/R-4.6.0',RUN+'/scripts/'+script,*args])
 job=ssh(command)
 statepath=HERE/'run_state.json';state=json.loads(statepath.read_text()) if statepath.exists() else {'remote_run':RUN,'input':SOURCE,'host':HOST}
 state[name+'_job']=job;statepath.write_text(json.dumps(state,indent=2));print(name,job)
if __name__=='__main__':
 ssh('mkdir -p '+RUN+'/scripts '+RUN+'/logs')
 upload(['inspect_h5ad.py'])
 submit('inventory',PYTHON,'inspect_h5ad.py',['--input',SOURCE,'--outdir',RUN+'/inventory'])
