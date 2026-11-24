"""Submit one isolated NEMO compute job; retain the submission receipt."""
from pathlib import Path
import datetime,json,subprocess,shlex
HERE=Path(__file__).resolve().parent
HOST='ext-moorej@login.nemo.thecrick.org';PROJECT='/nemo/project/proj-datachallenge/2026/proj6-gamill-boot'
run=PROJECT+'/results/biology_reproducibility/canonical_meta_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
assert not (HERE/'run_state.json').exists()
def ssh(cmd):return subprocess.check_output(['ssh','-o','BatchMode=yes',HOST,cmd],text=True).strip()
ssh(shlex.join(['mkdir','-p',run+'/code',run+'/logs']))
files=[HERE/f for f in ['targets.csv','contract.py','fit.R','studies.R','worker.py']]
subprocess.run(['scp','-q',*map(str,files),HOST+':'+run+'/code/'],check=True)
env={'BABS_DOTENV':PROJECT+'/env/.env','BABS_PROJECT_ROOT':PROJECT,'BABS_LAUNCHER_DIR':run+'/.babs-launchers','BABS_CMD':PROJECT+'/results/fable5.1_skill/TIER1/env/.venv/bin/python','SINGULARITYENV_R_LIBS_USER':PROJECT+'/results/biology_reproducibility/jay_20261113T101009Z/claims_Rlib:'+PROJECT+'/results/fable5.1_skill/TIER1/env/Rlib','SINGULARITYENV_OMP_NUM_THREADS':'1','SINGULARITYENV_OPENBLAS_NUM_THREADS':'1','SINGULARITYENV_MKL_NUM_THREADS':'1'}
cmd=['sbatch','--parsable','--partition=ncpu','--cpus-per-task=2','--mem=32G','--time=01:30:00','--output='+run+'/logs/worker_%j.out',PROJECT+'/env/R-4.6.0',run+'/code/worker.py',run,PROJECT+'/results/biology_reproducibility/all_cell_types_20261113T134206Z/inputs']
job=ssh(' '.join(k+'='+shlex.quote(v) for k,v in env.items())+' '+shlex.join(cmd))
(HERE/'run_state.json').write_text(json.dumps({'host':HOST,'remote_run':run,'job':job,'submitted_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2))
print(run,job)
