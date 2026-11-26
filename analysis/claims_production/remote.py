"""Submit explicit NEMO jobs and retain submission receipts; never poll the scheduler."""
import datetime,json,shlex,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
HOST='ext-moorej@login.nemo.thecrick.org'
PROJECT='/nemo/project/proj-datachallenge/2026/proj6-gamill-boot'
OLD=PROJECT+'/results/biology_reproducibility/jay_20261113T101009Z'
PYTHON=PROJECT+'/results/fable5.1_skill/TIER1/env/.venv/bin/python'
STATE=HERE/'run_state.json'
def ssh(command):
 return subprocess.check_output(['ssh','-o','BatchMode=yes','-o','ConnectTimeout=10',HOST,command],text=True).strip()
def state():return json.loads(STATE.read_text())
def submit(name,script,args=(),mem='16G',hours='01:00:00',dependency=None):
 s=state();run=s['remote_run']
 env={'BABS_DOTENV':PROJECT+'/env/.env','BABS_PROJECT_ROOT':PROJECT,'BABS_LAUNCHER_DIR':run+'/.babs-launchers','BABS_CMD':PYTHON,
 'SINGULARITYENV_R_LIBS_USER':OLD+'/claims_Rlib:'+PROJECT+'/results/fable5.1_skill/TIER1/env/Rlib',
 'SINGULARITYENV_OMP_NUM_THREADS':'1','SINGULARITYENV_OPENBLAS_NUM_THREADS':'1','SINGULARITYENV_MKL_NUM_THREADS':'1'}
 cmd=['sbatch','--parsable','--partition=ncpu','--cpus-per-task=2','--mem='+mem,'--time='+hours,'--output='+run+'/logs/'+name+'_%j.out']
 if dependency:cmd+=['--dependency=afterok:'+dependency]
 cmd += [PROJECT+'/env/R-4.6.0',run+'/'+script,*args]
 job=ssh(' '.join(k+'='+shlex.quote(v) for k,v in env.items())+' '+shlex.join(cmd))
 s['jobs'][name]={'id':job,'script':script,'args':list(args),'dependency':dependency,'submitted_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 STATE.write_text(json.dumps(s,indent=2));print(name,job,flush=True);return job
if __name__=='__main__':
 if STATE.exists():raise RuntimeError('Existing production run; do not duplicate submissions')
 run=PROJECT+'/results/biology_reproducibility/claims_production_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
 ssh(shlex.join(['mkdir','-p',run+'/logs',run+'/scripts']))
 STATE.write_text(json.dumps({'remote_run':run,'host':HOST,'scope':'six approved studies; no GSE263468','jobs':{}},indent=2))
 subprocess.run(['scp','-r',str(HERE.parent/'claims_validation_nobig'),HOST+':'+run+'/code'],check=True)
 subprocess.run(['scp',str(HERE/'audit_inputs.py'),HOST+':'+run+'/scripts/'],check=True)
 submit('audit_inputs','scripts/audit_inputs.py',[run],mem='16G',hours='00:30:00')
