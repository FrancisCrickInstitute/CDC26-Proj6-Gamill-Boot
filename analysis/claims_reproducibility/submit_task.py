import pathlib,subprocess,shlex,json,sys,os
p=pathlib.Path(__file__).parent
state=json.loads((p/'run_state.json').read_text());r=state['remote_run'];host=state['host'];root=r.split('/results/biology_reproducibility')[0]
name,script,cmd,mem,hours,*args=sys.argv[1:]
subprocess.run(['scp',str(p/script),host+':'+r+'/scripts/'],check=True)
env={'BABS_DOTENV':root+'/env/.env','BABS_PROJECT_ROOT':root,'BABS_LAUNCHER_DIR':r+'/.babs-launchers','BABS_CMD':cmd,'SINGULARITYENV_R_LIBS_USER':r+'/claims_Rlib:'+root+'/results/fable5.1_skill/TIER1_TIER2_nobig/env/Rlib:'+root+'/results/fable5.1_skill/TIER1/env/Rlib','SINGULARITYENV_OMP_NUM_THREADS':'4','SINGULARITYENV_OPENBLAS_NUM_THREADS':'4'}
s=' '.join(k+'='+shlex.quote(v) for k,v in env.items())+' '+shlex.join(['sbatch','--parsable']+(['--dependency='+os.environ['CLAIMS_DEPENDENCY']] if os.environ.get('CLAIMS_DEPENDENCY') else [])+['--partition=ncpu','--cpus-per-task=4','--mem='+mem,'--time='+hours,'--output='+r+'/logs/'+name+'_%j.out',root+'/env/R-4.6.0',r+'/scripts/'+script]+args)
a=subprocess.run(['ssh','-o','ConnectTimeout=20',host,s],text=True,capture_output=True);print(a.stdout);print(a.stderr,file=sys.stderr);a.check_returncode()
state[name+'_job']=a.stdout.strip();(p/'run_state.json').write_text(json.dumps(state,indent=2))
