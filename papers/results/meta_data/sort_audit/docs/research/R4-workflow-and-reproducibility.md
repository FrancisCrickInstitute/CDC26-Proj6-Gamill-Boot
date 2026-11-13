# R4: a Snakemake pipeline on NEMO that a human can follow and anyone can re-run

Research report for the sort-audit spec (sections 9, 10 and 11, and part of 8 and 12). Written 2026-11-13 by the R4 research agent. NEMO was reachable while this was written; everything marked **N** was read there between 09:00 and 09:27 UTC today.

**How each statement is supported.** Every factual claim carries one of these marks.

| Mark | Meaning |
|---|---|
| **N** | Observed on NEMO today with a read-only command (the command is in section 3 or 10) |
| **S** | Read in source code (file named) |
| **D** | Read in current documentation (page listed in section 13) |
| **L** | Ran it on the Mac: Snakemake 9.27.1, local executor, a toy workflow in a temporary folder |
| **I** | My inference from the above |
| **U** | Not verified. Treat as a question |

Terms follow the spec draft (`docs/spec/2026-11-13-sort-audit-design.md`, section 2): blind stage, scoring stage, answer key, gate.

---

## 1. Short answers

1. **Two things need action before any design question.** The data-challenge fileset is full: 7.0 TB quota, 42 GB free at 09:26 UTC and falling by about 9 GB in a quarter of an hour (N). And every node is reserved for maintenance on Monday 16 November, 10:00 to 18:00 (N), so a job whose time limit crosses Monday 10:00 will not start before Monday evening (I).
2. **Snakemake has to be installed by us.** NEMO's modules stop at Snakemake 7.32.3 (N). Target Snakemake 9.27.1 with `snakemake-executor-plugin-slurm` 2.8.0 (D; the three packages install together on Python 3.12, L). The container has no Slurm commands, so the controlling process runs on the host, outside the container (S, I).
3. **Recommended execution: Snakemake submits each rule as a Slurm job, and the rule's command calls the launcher.** The controller is itself a small `sbatch` job. The runner-up, one allocation with Snakemake's local executor, uses the same Snakefile and the same rule commands with a different profile, so it is also the fallback and the smoke-test mode. Snakemake's own container support is third: it cannot give different rules different bind mounts, which the blinding design needs (D, S).
4. **A skill becomes a rule whose output is `directory(...)` plus a small receipt file.** Declaring a skill's nested contract files as individual outputs breaks skills that refuse a non-empty output folder, on the first run (L).
5. **Agent judgement is a frozen decision record that a rule consumes.** The pipeline builds the request, stops with a clear message when the decision is missing (L), and refuses a decision made on evidence that has since changed. No rule calls a language model.
6. **Blinding can be enforced for the pipeline's own jobs by the container's mount namespace.** The launcher binds only `BABS_PROJECT_ROOT`, `/tmp` and two cache folders (S, N), and the site Singularity configuration adds only `/etc/localtime` and `/etc/hosts` (N). A blind-stage rule launched with `BABS_PROJECT_ROOT` set to a folder of blinded copies cannot open the raw data or the answer key. It cannot be enforced for an agent that has shell access to NEMO as the same Unix user, or that is given this repository, which names every accession.
7. **The package already has a home:** branch `sort-audit`, folder `sort-audit/`, in the project repository, pushed at 09:13 UTC today. Keep the workflow there, keep it free of Crick paths outside `profiles/nemo/`, and keep the skills in ClawBio.
8. **RO-Crate: adopt as an optional export at the end of a run, not as the working format.** A Snakemake reporter that writes a Provenance Run Crate was released eight days ago at version 0.1.0 (D).
9. **Four statements in the brief need correcting** (section 12): `SBATCH_DEPENDENCY` is not a variable `sbatch` reads at all; the launcher already forwards the CPU count; not every ClawBio skill refuses a non-empty folder; and the project repository is `internal`, not private to the team.

---

## 2. Two blockers

### 2.1 The project fileset is full

`df -h /nemo/project/proj-datachallenge` reports the fileset, not the filesystem:

| Time (UTC) | Size | Used | Free |
|---|---|---|---|
| 2026-11-12 (from `nemo-facts.md`) | 7.0T | 81% | 1.4T |
| 2026-11-13 about 09:10 | 7.0T | 100% | 51G |
| 2026-11-13 09:16 | 7.0T | 100% | 45G |
| 2026-11-13 09:26 | 7.0T | 100% | 42G |

(N). `df -h /nemo/project` gives 9.2P with 2.1P free, which is the whole filesystem and is not the limit that applies to us (N, I). Our own Azimuth agent already met this: its script `00c_free_uv_cache.sh` says "The project disk went to 99% full overnight" (S, repository snapshot `sort-audit/code/nemo/azimuth_panhuman/scripts/`).

Consequences for the design:

- A write that hits the quota part-way leaves a truncated file. Snakemake will normally mark it incomplete and delete it, but a truncated `.snakemake/metadata` record or a truncated receipt is harder to detect. The pipeline should check free space before it starts (a preflight rule that fails below a configured threshold) (I).
- Each software environment costs 3 to 4 GB (the ClawBio environment was 4.0 GB including caches; the Azimuth download cache alone was 2.8 GB) (N, S). A blinded copy of each dataset costs about what its counts cost (0.6 to 4.3 GB per study, from `nemo-facts.md`).
- Someone has to free space or have the quota raised. That is a question for the team, not something the pipeline can solve.

### 2.2 Maintenance on Monday 16 November

`scontrol show reservation` lists `hpc_maintenance`, 2026-11-16 10:00 to 18:00, flags `MAINT`, on every CPU, GPU and high-memory node (N). Slurm does not start a job that would still be running when a maintenance reservation begins (I, standard Slurm behaviour; not re-read today). So from now until Monday, a controller job or a rule job with a time limit that reaches past Monday 10:00 waits until Monday 18:00. Keep time limits short until then.

---

## 3. NEMO facts that constrain the design

All N unless marked. Commands are in section 10.

### 3.1 Scheduler

| Fact | Value | What it means for us |
|---|---|---|
| Slurm version, cluster name | 25.11.4, `camp` | Current; the executor plugin's `sacct` and `--parsable` usage applies |
| Operating system on login nodes | Rocky Linux 8.7; `/usr/bin/python3` is 3.6.8 | The system Python cannot run Snakemake 9 (needs 3.11 or later, D) |
| `ncpu` | default partition; 91 nodes; 256 CPUs and 2,048,000 MB per node; 7 days; default time 6 h; `DefMemPerCPU=12000`; `MaxMemPerCPU=28000`; 87 of 91 nodes allocated when checked | Every job we have seen fits on `ncpu`. Memory per CPU is capped |
| `nhmem` | 2 nodes; the submit filter refuses jobs asking for 2,000,000 MB or less per node (S, `job_submit.lua`) | Not usable for us. Our largest request seen is 800 GB |
| `nint` | 2 nodes; 12 h; one running job and 8 CPUs per user (QOS `interactive`); the submit filter refuses `sbatch` jobs here and refuses interactive jobs anywhere else (S) | A controller cannot be an `sbatch` job on `nint`. It could only be an interactive `salloc`/`srun` session, capped at 12 h, using the user's single slot |
| Short jobs | The submit filter moves any `ncpu` job with a time limit of 360 minutes or less to QOS `short` and reservation `short`: 12 nodes, `cn077` to `cn088`, reserved for a list of accounts that includes `u_datachallenge` (S, N). Teammates' short jobs ran on `cn077`, `cn078`, `cn083` and `cn088`; a 12-hour job ran on `cn023` (N, `sacct`) | A rule whose `runtime` is 360 minutes or less gets the reserved nodes. This is the single most useful scheduling fact. The filter tests `job_desc.partition == 'ncpu'`, so the partition must be given explicitly |
| CPU count is raised to satisfy `MaxMemPerCPU` | A teammate's job asked for `--cpus-per-task=2 --mem=64G`. `sacct` shows `ReqCPUS=3`, `AllocCPUS=4` | Slurm silently raises the CPU count to `ceil(mem / 28000 MB)` and then to whole cores (two threads per core). Ask for `threads >= ceil(mem_mb / 28000)`, even numbers, so the request is honest and the CPUs are used |
| Limits on `ncpu` | QOS `ncpu`: 3,000 running jobs and 3,000 CPUs per user, 3,500 CPUs per account. `u_datachallenge` lists 25 users | The account-wide cap is shared with every data-challenge team |
| Our association | account `u_datachallenge`; QOS `ncpu`, `nhm`, `nint`, `normal`, `short`. No GPU QOS | CPU only, as `nemo-facts.md` says. A teammate's script targets the GPU partitions; whether that worked I did not check |
| Scheduler parameters | `bf_max_job_user_part=4`, `kill_invalid_depend`, `defer`, `JobRequeue=1`, `MaxArraySize=10000` | Backfill looks at four of a user's jobs per partition per cycle, so submitting many jobs at once does not start many at once (I). Requeue is on by default: turn it off for our jobs (section 4.5) |
| Who may submit from where | `AllocNodes=ALL` on `ncpu` | The partition does not forbid submitting from a compute node. Whether it works in practice needs a test job |
| Accounting | `slurmdbd`; `sacct` returns `Submit`, `SubmitLine`, `ReqCPUS`, `AllocCPUS`, `NodeList` for other users' jobs too | `sacct` is an independent record of what ran, when and with which command line. The audit trail should use it |
| Login nodes | three addresses behind `login.nemo.thecrick.org`; `tmux` and `screen` are installed; the message of the day says "login nodes are designed for Job submission and script editing only. Please use int and vis nodes for interactive data analysis and visualisation" | A `tmux` session lives on one login node (I landed on `login006` each time) |
| Home | `/camp/home/ext-joshim`, 5.0 GB quota, written from compute nodes (`~/.singularity` was created at 17:51 on the 12th, when the Azimuth setup job started; `slurm-63888847.out` was written there by a job) | Home is visible on compute nodes (I). It is per-user, so it is the wrong place for anything a teammate must be able to re-run |
| Node-local scratch | `TmpDisk=340000` MB on `cn002` | `/tmp` on the node is real disk and is bound into the container |

### 3.2 Software on the host

| Module | Versions seen | Use |
|---|---|---|
| `snakemake` | 5.7.1, 7.32.3 (`foss-2022b`) | Too old. Version 7 predates executor plugins |
| `Anaconda3` | up to 2024.10-1 (Python 3.12; a teammate's evaluation job uses it) | One way to get a host Python |
| `Python` | 3.11.3, 3.11.5, 3.13.1 | Another |
| `uv` | 0.7.15 | Host-side `uv`. The container has `uv` 0.11.11 (N, teammate's setup log) |
| `pixi` | 0.56.0, 0.77.0 | Snakemake's recommended installer (D) |
| `Singularity` | up to 3.11.3 | What the launcher loads |
| `Apptainer` | 1.4.2 | Present; not used by the launcher |
| `Nextflow` | up to 26.04.6 | Not needed |

`uv`, `pixi`, `singularity` and `apptainer` are not on the login node's default `PATH`; `sbatch`, `srun`, `sacct`, `squeue`, `git` and `tmux` are (N).

### 3.3 The launcher

From reading `env/R-4.6.0` (384 lines, header "Version v1.16.0") and `env/README.md`. I did not read `.env` or `.env.local`.

1. **It runs** `singularity exec --bind ${BABS_PROJECT_ROOT} --pwd $(realpath .) --containall --scratch /run,/var/lib/rstudio-server --cleanenv <image> <command> <arguments>` (S). `SINGULARITY_BIND` adds `/tmp` and, where set, the renv cache, the SSH agent socket, TinyTeX and the `uv` cache (S). A teammate's job log prints the full list: `/tmp`, `env/caches/renv`, `env/caches/uv` (N).
2. **`--containall` means the container sees nothing else of the host.** No home, no `/nemo`, no `/flask` beyond what is bound. The site `singularity.conf` for the 3.11.3 module has `mount hostfs = no` and binds only `/etc/localtime` and `/etc/hosts` (N). The home directory inside the container is temporary, so anything a tool caches in `~` is lost unless `HOME` is pointed inside the bound tree; our Azimuth scripts already do this (S).
3. **The command is taken from `BABS_CMD`, and otherwise from the job name.** The source is `basename=${SLURM_JOB_NAME:-$(basename "$0")}` then `cmd=${BABS_CMD:-${basename%-*}}` (S). The Slurm executor plugin names every job with a run UUID (S). So inside a Snakemake job, a launcher call without `BABS_CMD` would try to execute part of a UUID. Always set `BABS_CMD`.
4. **The CPU count is forwarded.** Inside a job the launcher sets `NUM_THREADS=${SLURM_CPUS_PER_TASK:-${NUM_THREADS}}` and exports `SINGULARITYENV_OMP_NUM_THREADS`, `SINGULARITYENV_OPENBLAS_NUM_THREADS` and `SINGULARITYENV_BIOCPARALLEL_WORKER_NUMBER` from it (S). `SLURM_*` variables themselves do not cross `--cleanenv`.
5. **The working directory must be inside a bound path,** because of `--pwd $(realpath .)` (S, I).
6. **It writes runtime state to `./.babs-launchers`** in the launch directory unless `BABS_LAUNCHER_DIR` is set (S). A teammate sets it to one folder per run (N).
7. **The image** is `/flask/apps/containers/all-singularity-images/ghcr.io/franciscrickinstitute/babs-environments/bioconductor_docker_3.23-R-4.6.0-v1.14.0.sif`, 1.65 GB, dated 2026-05-08 (N; path from a teammate's `container_env.sh`). The README's statement that the image is looked up under `.../library/` is wrong for NEMO: the `/library` suffix applies only to the fallback path in the source (S).
8. **Inside the container:** `uv` 0.11.11, `/usr/bin/python3` is CPython 3.12.3, `git`, `curl`, R 4.6.0 (N, teammate's setup log). Compute nodes reach the internet from inside the container: `git clone`, PyPI and model downloads all worked (N).
9. **The README says the launcher sets `umask 002`.** There is no `umask` line in the launcher (S), so it is presumably in `.env`. U.

### 3.4 How teammates submit work: three styles

| Style | Who | Pattern |
|---|---|---|
| The launcher is the job script | ClawBio pipeline, fable5.1 pipeline, our Azimuth run | `BABS_DOTENV=... BABS_PROJECT_ROOT=... BABS_CMD=bash sbatch [resources] env/R-4.6.0 script.sh` |
| Own `sbatch` script, Singularity called directly | custom pipeline (`scripts/project/*.sbatch`, `container_env.sh`) | `ml Singularity/3.11.3` then `singularity exec --cleanenv -B /nemo,/flask "$SIF" "$@"`, with `SINGULARITYENV_*` set by hand |
| Own `sbatch` script, no container | evaluation (`evals/tech_eval_test/technical_evals/run_on_nemo.sh`) | `#SBATCH` header, `module load Anaconda3/2024.10-1`, `cd "$SLURM_SUBMIT_DIR"`, `python3 technical.py "$@"` |

(N). So "jobs must go through the launcher" is the documented route and the majority practice, not something the cluster enforces. The third style is the right model for our controller: a host-side process started by one `sbatch` script named `run_on_nemo.sh`.

Traps teammates recorded that carry over (N, their logs and scripts):

- `TMPDIR` inside the container must be node-local `/tmp`: "project path is too long for AF_UNIX sockets (multiprocessing Manager)".
- `UV_LINK_MODE=copy`, so a virtual environment does not depend on a shared cache that someone else may prune.
- CPU-only PyTorch, because the launcher does not pass `--nv`.
- Scripts uploaded over SSH with heredocs lost quotes twice. Code should arrive on NEMO as a checkout or an archive, never by pasting.

---

## 4. Snakemake on NEMO

### 4.1 What to install

| Component | Version to target | Evidence |
|---|---|---|
| Snakemake | 9.27.1 (PyPI, 2026-10-21; Python 3.11 or later; the stable documentation is for this version) | D |
| Slurm executor | `snakemake-executor-plugin-slurm` 2.8.0 (2026-08-10), which pulls in `snakemake-executor-plugin-slurm-jobstep` 0.6.1 | D, L |
| Formatter | `snakefmt` 2.1.0 | D, L |
| Optional reporter | `snakemake-report-plugin-rocrate` 0.1.0 (2026-11-05) | D |

Pin all of them in a lock file under `controller/` in the package. The environment is small: 181 MB and 67 packages on the Mac (L).

**How to build it on NEMO.** Recommended: a `uv`-built virtual environment on the project share, created in a job, from a hash-pinned requirements file exported from the lock. The team already uses `uv` and lock files everywhere, and the share (not home) is where a teammate can re-use it. Runner-up: `pixi` with a committed `pixi.lock`, which is what Snakemake's installation page recommends (D). Switch to `pixi` if the host `uv` module (0.7.15) cannot read a lock written by a newer `uv` (U), or if a host Python of the right version is awkward to obtain. Neither has been tried on NEMO.

### 4.2 Three ways to run rules

| | A. Slurm executor, each rule calls the launcher | B. One allocation, local executor, each rule calls the launcher | C. Snakemake's container support (`container:` with `--sdm apptainer`) |
|---|---|---|---|
| Where Snakemake runs | Host. Controller in a small job; each rule job runs a second host-side Snakemake that runs the rule's command | Host, inside one `sbatch` job | Host; Snakemake calls `singularity exec` itself |
| Container per rule | Yes, through the launcher | Yes, through the launcher | Yes, but one set of `--apptainer-args` for the whole run (D) |
| Per-rule bind mounts (needed for blinding) | Yes | Yes | No |
| Right-sized resources | Yes, per rule | No. The allocation is sized for the largest step and held throughout | As A |
| Needs a compute node to submit jobs | Yes (U until tested) | No | Yes |
| Independent record per step | One Slurm job per rule, in `sacct` | One Slurm job for everything | As A |
| Uses the team's launcher | Yes | Yes | No. We would reproduce its binds and caches ourselves |
| Works with Singularity 3.11.3 | n/a | n/a | Yes: Snakemake accepts `apptainer` or `singularity` 2.4.1 or later (S, `deployment/singularity.py` at v9.27.1) |

**Choice: A.** The cluster is busy and steps differ by two orders of magnitude in memory (16 GB to 600 GB in teammates' logs). Per-rule jobs ask for what each step needs, short ones land on the reserved nodes, and each leaves its own accounting record.

**Runner-up: B.** It needs nothing that is unverified: the launcher README itself describes launching the container several times inside one allocation (N). Because the rule commands are identical, B is a second profile, not a second pipeline. Use B for the smoke test, and switch to B for real runs if a compute node cannot submit jobs, or if per-job queue waits turn out longer than the work.

**C is third.** Switch to it only if the launcher changes under us, or the pipeline must run somewhere the launcher does not exist. Keeping a global `container:` line in the Snakefile costs nothing: it documents the image, it makes `snakemake --lint` pass, and it is ignored unless `--sdm apptainer` is given (L).

A fourth possibility, the `cluster-generic` executor with the launcher as the submitted script so that Snakemake's job-side process runs inside the container, would let `script:` and notebook rules run in the container. It needs Snakemake inside every environment and a hand-written status script. I did not check that plugin's current options (U). Not recommended unless `script:` rules become important.

### 4.3 Where the controlling process runs

What the sources say:

| Source | Statement |
|---|---|
| Message of the day on the login node (N) | Login nodes are "for Job submission and script editing only" |
| `env/README.md` (N) | "Do not run compute on the login node. Use `sbatch` for anything that runs over data" |
| nf-core's Crick configuration notes (D) | Nextflow "will need to submit the jobs via SLURM to the HPC cluster and as such the commands above will have to be executed on one of the login nodes" |
| The Slurm executor plugin (S) | Running inside a Slurm job logs "This is not recommended ... please run Snakemake directly on the login node", then clears the `SLURM_*` variables and carries on. Version 2.7.0 fixed a hang "when submitting from compute nodes" (D, changelog) |
| `job_submit.lua` (S) | `sbatch` is refused on `nint`; interactive jobs are refused everywhere except `nint` and `vis` |

**Recommendation: the controller is an `sbatch` job on `ncpu`** (2 CPUs, 8 GB), started by `run_on_nemo.sh`. It is the reading most consistent with the project's own rule, it leaves a log and a job ID, and it does not depend on anyone's terminal staying open. Its time limit must cover the whole run, because a controller that dies does not re-attach to the jobs it submitted: a restart would treat their outputs as incomplete and run them again (I). So the controller will usually exceed six hours and will not use the short reservation. That is acceptable: it is one small job.

**If a compute node cannot submit jobs** (a test job settles this): use mode B, which needs no permission at all. A controller on a login node inside `tmux` is the third option. It is what the nf-core notes and the plugin describe and it is a light, mostly sleeping process, but it conflicts with a strict reading of the project README, so it needs Mrinal's or the HPC team's explicit agreement first. An interactive session on `nint` is the fourth: 12 hours at most, and it uses the user's only interactive slot.

### 4.4 How a rule runs, step by step (mode A)

1. The controller (host, in its job) decides a rule is ready and runs `sbatch --parsable --job-name <run uuid> --output <log> --export=ALL --comment rule_<name>_wildcards_<...> -A u_datachallenge -p ncpu -t <runtime> --mem <mem_mb> --ntasks=1 --cpus-per-task=<threads> -D <workdir> --wrap="<snakemake command for this one job>"` (S, `submit_string.py` at v2.8.0).
2. The submit filter gives the job QOS `short` and the `short` reservation when the time limit is 360 minutes or less (S).
3. On the compute node the job step plugin runs `srun -n1 --cpu-bind=q --cpus-per-task=<threads> <snakemake ...>` (S). That inner Snakemake is the controller's own Python interpreter, called by its absolute path, so the controller environment must be on a filesystem the compute nodes see (I, from the plugin returning `sys.executable`).
4. The inner Snakemake runs the rule's `shell:` command with `bash` on the host. The command calls the launcher, which starts the container and runs the skill.
5. The redirect to the rule's log file is done by the host shell, so logs can live outside what the container can see.

Because `--export=ALL` passes the controller's environment to every job (S), and the login environment exports the `module` shell function (N), the launcher's own `module load Singularity/3.11.3` should work inside these jobs as it does in teammates' jobs (I; confirm in the test job).

### 4.5 Settings

A cluster profile, `profiles/nemo/profile.yaml`, passed with `--profile`. Every key below is a documented option of Snakemake 9.27.1 or of the plugin at 2.8.0 (D). The file has not been run on NEMO.

```yaml
executor: slurm
jobs: 20
latency-wait: 60
rerun-incomplete: true
printshellcmds: true
default-resources:
  slurm_account: u_datachallenge
  slurm_partition: ncpu        # must be explicit: the submit filter tests for it
  runtime: 120                 # minutes; 360 or less reaches the reserved nodes
  mem_mb: 8000
slurm-jobname-prefix: sortaudit
slurm-logdir: logs/slurm
slurm-keep-successful-logs: true       # default deletes the log of a successful job
slurm-delete-logfiles-older-than: 0    # default deletes logs after 10 days
slurm-no-requeue: true                 # JobRequeue=1 here; let Snakemake own retries
slurm-efficiency-report: true
```

Why each non-obvious line:

- **`slurm-keep-successful-logs` and `slurm-delete-logfiles-older-than`.** By default the plugin deletes the Slurm log of every successful job and prunes the log folder after ten days (D). An audit needs them, and the team's rule is that nothing on the share is deleted.
- **`slurm-no-requeue`.** The cluster requeues by default. A requeued job would start a skill in a folder that a previous attempt had already written to.
- **`slurm-jobname-prefix`.** Jobs are otherwise named by a bare UUID, which tells teammates nothing in `squeue`.
- **`latency-wait`.** The share is a parallel filesystem; the default of five seconds is short (I).

Per-rule threads, memory and time go in the workflow profile, `workflow/profiles/default/profile.yaml`, which Snakemake loads without being asked (D, L). Snakemake's guidance is to keep such run-time settings out of the config file (D). Rules for choosing them on this cluster:

- `threads >= ceil(mem_mb / 28000)`, and even.
- `runtime <= 360` wherever the step can honestly finish in six hours.
- Starting points from teammates' logs (`nemo-facts.md`): QC of 123 thousand nuclei, 8 CPUs and 96 GB; scVI on 114 thousand, 16 CPUs, 160 GB, 52 minutes; QC of 813 thousand, 16 CPUs, 600 GB, 49 minutes.

### 4.6 The launcher wrapper

Put everything that knows about the launcher in one host-side script, `workflow/scripts/launch.sh`, and one script that runs inside the container, `workflow/scripts/run_skill.sh`. Rules then read as one line. What the two must do, with the reason:

| Requirement | Reason |
|---|---|
| Set `BABS_CMD=bash` always | Section 3.3, item 3 |
| Set `BABS_DOTENV` to the absolute path of `env/.env`, and `BABS_LAUNCHER_DIR` to one folder in the run directory | The launcher looks for `.env` in the current directory otherwise, and litters `.babs-launchers` |
| Take the bind root as an argument, set `BABS_PROJECT_ROOT` to it, and `cd` into it before calling the launcher | Per-rule mount isolation (section 7); `--pwd` must be inside a bound path |
| Pass `{threads}` on the command line; inside, export `OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `NUMBA_NUM_THREADS` and the TensorFlow thread variables from it | Deterministic and visible in the log. The launcher's forwarding works in mode A (I) but in mode B it would hand every rule the whole allocation's CPU count. It is also unknown what the variable holds when Slurm has raised the CPU count (U) |
| Inside, set `HOME`, `XDG_CACHE_HOME`, `MPLCONFIGDIR`, `NUMBA_CACHE_DIR` under the run tree, `TMPDIR=/tmp`, `PYTHONHASHSEED=0`, `UV_LINK_MODE=copy` | Temporary home; teammates' traps |
| Inside, set `CLAWBIO_AUDIT_LOG` to a file in the run tree | ClawBio's audit log defaults to `~/.clawbio/audit.jsonl` (S, `clawbio/common/audit.py`), which is in the temporary home and would vanish |
| Inside, print host, start and end time, thread count, `$SINGULARITY_CONTAINER`, the skill's version and the ClawBio commit | So every log identifies what ran |
| After the skill exits, check the contract and write the receipt (section 5.2) | One place that enforces the ClawBio output contract |

---

## 5. Skills as rules

### 5.1 What the skills actually promise

From `AGENTS.md` and `templates/SKILL-TEMPLATE.md` in the ClawBio checkout (commit `a4a8c728`, S): every skill script takes `--input`, `--output` and `--demo`; writes only under `--output`; writes `report.md`, `result.json`, optional `figures/` and `tables/`, and `reproducibility/` holding `commands.sh`, `environment.yml` and `checksums.sha256`, with checksum labels relative to the output folder so that `sha256sum -c reproducibility/checksums.sha256` passes from inside it.

Two things vary between skills and matter for rules:

- **Whether a non-empty output folder is refused.** `scrna-embedding` refuses (`ensure_output_dir`), and the nf-core wrappers refuse with an allow-list. Mrinal's three skills (`paper-celltype-extractor`, `celltype-ontology-mapper`, `celltype-concordance`) create the folder with `exist_ok=True` and overwrite (S).
- **Extra inputs.** Most real skills need more than `--input`: `celltype-concordance` takes `--ours`, `--cell-meta`, `--ontology` and a dozen column options; `celltype-ontology-mapper` takes `--ontology` and `--curations` (S).

### 5.2 The pattern

```python
rule celltype_azimuth:
    """Blind stage. Label every cell of one coded dataset with Pan-human Azimuth."""
    input:
        counts="blind/in/{code}/counts.h5ad",
        env="blind/envs/azimuth/READY",
    output:
        out=directory("blind/out/{code}/celltype_azimuth"),
        receipt="blind/out/{code}/celltype_azimuth.receipt.json",
    log:
        "logs/celltype_azimuth/{code}.log",
    threads: 8
    resources:
        mem_mb=96000,
        runtime=240,
    params:
        launch=launch_in("blind"),
        skill=skill_command("celltype-azimuth"),
    shell:
        "{params.launch} --threads {threads} --receipt {output.receipt:q} -- "
        "{params.skill} --input {input.counts:q} --output {output.out:q} > {log:q} 2>&1"
```

This is a sketch of the shape, not tested code. The skill name is a placeholder: which skills exist is for R2 and R3. The decisions in it:

**Output is `directory(...)`, never the individual contract files.** I tested the alternatives with a stand-in skill that refuses a non-empty folder (L):

| Declaration | First run | Forced re-run |
|---|---|---|
| Contract files listed individually, including nested ones such as `tables/labels.tsv` | Fails. Snakemake creates the parent folders of declared outputs before the job, so the skill finds `tables/` and `reproducibility/` already there | Fails |
| Only top-level files (`report.md`) | Works | Fails. Snakemake deletes only the declared file; `figures/`, `tables/` and `result.json` from the last run remain |
| `directory("...")` | Works | Works. Snakemake removes the whole folder before the job |

Snakemake's documentation says to prefer files where possible (D). Here it is not possible without changing skills. `directory()` also puts a hidden `.snakemake_timestamp` inside the folder (D, L); it is not in the skill's checksum list, so `sha256sum -c` still passes.

**A receipt file beside the folder.** `run_skill.sh` writes it only after checking that `report.md`, `result.json` and `reproducibility/checksums.sha256` exist and that the checksums verify. Downstream rules take the receipt and the folder as inputs and name files inside the folder through one helper in `common.smk`. The receipt holds content hashes; times and job IDs go in the log. A receipt does not stop downstream rules from re-running when an upstream rule re-runs with identical output: Snakemake re-runs them regardless (L).

**The log is outside the output folder.** A log inside it would make it non-empty before the skill starts. Snakemake does not delete logs on failure (D).

**Environment as an input.** Each software environment is a folder under `workflow/envs/<name>/` holding a `pyproject.toml` and a `uv.lock`. One rule per environment runs `uv sync --frozen` inside the container and writes a `READY` stamp containing the lock's hash. Skill rules list the stamp as an input, so a changed lock rebuilds the environment and re-runs what used it. More than one environment is unavoidable: Pan-human Azimuth pins `numpy==1.26.4` and TensorFlow 2.17, while ClawBio's single-cell stack is on `numpy` 2.4 (S, N). ClawBio itself is pinned by commit in `config/config.yaml`; the ClawBio pipeline pinned `c0fd9516` (N).

**Resources** as defaults in the rule, where a reader sees them, with per-dataset overrides in the workflow profile.

**Readability rules,** taken from Snakemake's best-practice page (D) and from the one ClawBio skill that already ships a Snakemake workflow, `gwas-sumstats-harmonize` (S):

- one `.smk` file per stage; helper functions only in `rules/common.smk`; no `lambda` in rules;
- a docstring on every rule saying which stage it belongs to and what it does;
- only `input`, `output`, `params`, `log` and `threads` reach the shell, each quoted with `:q`;
- `snakemake --lint` clean and `snakefmt --check` clean, enforced by a test;
- a rule graph image and a `workflow/documentation.md` that walks the rules in order.

### 5.3 What to borrow from `nfcore-scrnaseq-wrapper`

That skill wraps a workflow engine; we are doing the reverse. Its conventions still transfer (S, its `SKILL.md`):

| Its convention | Our use |
|---|---|
| `--check`: preflight only, nothing executed | A `preflight` target: free space, image present, environments built, decisions present, config valid against a schema |
| One `params.yaml` as the only source of parameters, checksummed; resume refused if it changed | `config/config.yaml` validated by a schema; its hash in every receipt |
| `pinned_versions.json` | `controller/` lock, `workflow/envs/*/uv.lock`, ClawBio commit, image path and hash |
| Structured errors with an error code and a `fix` hint | Every pipeline-raised error says what to do next (the decision-missing message in section 6 is the model) |
| Separate provenance files: `inputs.json`, `invocation.json`, `runtime.json`, `skill.json` | The receipt and the stage records (section 7.4) |
| An honest "Reproducibility Scope" section: what is guaranteed and what is not | Section 8.5 |

### 5.4 `--demo`

Give the pipeline a `demos` target that runs each skill's `--demo` inside its environment through the launcher. It proves container, environment and skill in minutes without touching data, and it is the cheapest first job to run on NEMO.

---

## 6. Steps where an agent uses judgement

### 6.1 Principle

No rule calls a language model. A judgement enters the pipeline as a file that was written outside it, committed, and is consumed like any other input. This is not new to these skills: `celltype-ontology-mapper` already works this way, with a `--curations` table of adjudicated mappings that the script validates and applies, and a workflow of map, review, curate, re-run (S, its `SKILL.md`).

### 6.2 The three parts of a judgement step

1. **A request rule (deterministic).** Builds a request bundle: the review queue or evidence tables, the prompt rendered from a versioned template, and `request.json` listing every file in the bundle with its SHA-256. The bundle's own hash is the request ID.
2. **The judgement (outside the pipeline).** An agent, or a person, is given the bundle and nothing else, and returns a decision.
3. **An apply rule (deterministic).** Takes the decision as an input and applies it through the skill.

### 6.3 The decision record

```
decisions/<step>/<scope>/
├── decision.tsv          the machine-readable decision; schema-checked; the only file a rule reads
├── DECISION.md           what was decided and why, in prose; status: proposed or accepted
├── request/              the bundle exactly as given: prompt.md, evidence files, request.json
├── response/             the agent's raw output; the session transcript where one exists, redacted
└── provenance.json       request ID; SHA-256 of prompt, of each context file, of decision.tsv;
                          model and provider IDs; harness and version; session ID; start and end;
                          skill name and version; workflow commit; who accepted it and when
```

### 6.4 What the pipeline enforces

| Check | Behaviour | Status |
|---|---|---|
| Decision missing | The run stops while building the job graph, before any job starts, with a message naming the file and the command that builds the request | Tested (L). The message read: "Decision missing: decisions/ontology_adjudication/D01/decision.tsv. Build the request with ..., have it adjudicated, commit the decision, then re-run." |
| Decision stale | `provenance.json` records the request ID. The apply rule recomputes the current request's ID and fails if they differ: the evidence changed after the decision was made | Design |
| Decision edited after sign-off | The hash of `decision.tsv` must equal the one in `provenance.json` | Design |
| Decision not accepted | Configurable per step: decisions that move a headline number require `status: accepted` with a named person | Design |
| Decision invalid | Schema validation, then the skill's own validation (the mapper already rejects unknown or obsolete ontology IDs and exits non-zero) | Part exists (S) |

A changed decision file is a changed input, so Snakemake re-runs everything downstream of it on the next invocation (D).

Because of these gates the pipeline is one workflow definition run in several invocations, with a person between them. The spec should say so plainly: `snakemake requests`, then judgement, then `snakemake all`.

### 6.5 Published and established practice

I found no standard written for exactly this case, frozen agent decisions consumed by a workflow. The closest work, with how much of each I read:

| Source | What it offers | Read |
|---|---|---|
| W3C PROV | Entity, activity, agent; delegation (`actedOnBehalfOf`) for "a person is responsible for what the model did" | Not re-read today (U) |
| PROV-AGENT (Souza et al., arXiv:2508.02866; IEEE e-Science 2025) | Extends PROV to record prompts, responses, model invocations and tool calls and link them to the rest of a workflow's provenance | Abstract only (D) |
| Workflow Run RO-Crate (Leo et al. 2024, PLoS ONE 19(9): e0309210) | Process Run Crate: a `CreateAction` with `instrument` (the tool), `agent` (who is responsible), `object` (inputs) and `result` (outputs). A decision maps onto it directly: instrument is the model, agent is the accepting person, object is the request bundle, result is `decision.tsv` | Profile pages (D) |
| SSSOM | For ontology mappings: `mapping_justification` (for example `semapv:ManualMappingCuration`), author, reviewer, mapping tool, date, confidence. The mapper already writes SSSOM. I did not find a vocabulary term specific to a language model as the matcher (U) | Search results and the specification's landing page |
| OpenTelemetry GenAI semantic conventions | Attribute names for model calls. ClawBio's audit log follows them and notes they are "pre-stable" (S) | ClawBio source only |

The record in 6.3 holds every field these ask for, in plain files. If an RO-Crate is exported (section 8.4), each decision becomes one `CreateAction`.

---

## 7. Blinding, enforced by the pipeline

### 7.1 What has to be hidden, and from what

The answer key is, per dataset: which accession a code stands for, the gate, the target set, and what the authors report. The blind stage must not be able to read it or anything that reveals it. Two different things can be blind:

- **The pipeline's blind-stage jobs.** Enforceable.
- **An agent or person making a blind-stage judgement.** Enforceable only by what they are given, never by file permissions on NEMO.

The current state shows why instruction is not enough. Our Azimuth run reads the prepared objects through a whitelist that includes `sort_fraction` and `sample_id` (S, `h5ad_blind.py`: `SAFE_OBS_COLS = ("technology", "batch", "sort_fraction", "region", "sample_id")`), and its agent was told that one dataset is about 60% NeuN-sorted (S, `docs/log.md`). R5 found that every prepared object reveals the sort and that no team hid it from its annotation step.

### 7.2 Mechanism

**1. Neutral codes.** Datasets are `D01`, `D02`, and so on, assigned in a random order from a recorded seed, never in accession order. Codes are the only dataset identifier in rule names, wildcards, file paths, log names, Slurm job comments (the plugin writes the wildcards into the job comment, S) and receipts. Unsorted datasets and controls get codes from the same sequence, so the blind stage cannot tell a sorted dataset from a control.

**2. A blinded copy, built from a whitelist of what is kept.** One rule on the unblinded side reads the source and the key and writes `blind/in/{code}/counts.h5ad` containing only:

- raw counts;
- gene identifiers in one common namespace (the style of a gene table can identify a dataset);
- cell IDs rewritten as `{code}_{n}` in shuffled order (the prepared objects prefix every cell ID with the accession, and barcode suffixes carry the sample);
- library and donor identifiers recoded as opaque values, because the blind stage needs them (spec 6.3: a doublet score per library);
- nothing else: no other `obs` column, no `uns`, no `obsm`, no extra layers.

The mapping from new IDs back to original IDs goes to the sealed side. The spec's requirement to start from the least-processed counts and filter nothing is unaffected.

**3. Mount isolation.** The run directory has two trees:

```
<run>/blind/     the only project path a blind-stage container can see
<run>/sealed/    answer key, ID maps, source checksums; never bound into a blind-stage container
```

Blind-stage rules call the launcher with `BABS_PROJECT_ROOT=<run>/blind`. With `--containall`, `mount hostfs = no`, and only the root, `/tmp` and two caches bound (section 3.3), the process inside cannot open `data/<GSE>/`, teammates' results or `sealed/`. Everything a blind-stage job needs must therefore live under `blind/`: its environments, the skill code at the pinned commit, and the scripts. The rule that makes the blinded copies and the rule that unblinds are the only ones launched with the wider root.

**4. A leak scan.** A rule on the unblinded side builds a deny-list from the key (accessions, first-author names, gate words such as marker names, original sample and donor IDs) and scans the `blind/` tree: file names, text files, string fields inside each `.h5ad`, blind-stage logs, and any prompt marked as given to a blind agent. Its report is an output, and the freeze depends on it being clean.

**5. Freeze.** One rule writes a manifest of every blind-stage output with its SHA-256, and a freeze record holding the manifest's hash and the hash of the scoring-rules file (spec 6.2). The label and evidence tables are declared `protected()`, which makes Snakemake write-protect them (D).

**6. Unblinding needs a recorded approval.** The unblind rule takes two inputs: the freeze record, and `decisions/unblind/<run-id>/approval.yaml` naming the freeze manifest's hash and the scoring-rules hash. If either hash differs from what is on disk, it fails. The approval is a decision record like any other, signed by Mrinal, committed. Scoring rules then re-verify the frozen files' checksums before using them. This also implements the spec's rule that scoring refuses labels frozen under a different version of the rules file: the comparison is of hashes, not version numbers.

**7. A commitment to the key.** When the blinded copies are made, record the SHA-256 of the key file in the first stage record. The key file includes a random line, so the hash cannot be reversed by trying candidate keys. When the key is revealed and committed after unblinding, anyone can check it is the key that was used.

### 7.3 Where the key lives

- **On NEMO:** `<run>/sealed/`, read only by the two unblinded-side rules.
- **In the repository:** not until unblinding. Before that the repository holds only `config/datasets.blind.tsv`: code and technical parameters (where the counts are in the file, which column holds gene symbols).
- **Stronger, optional:** have the blinding rule write the key encrypted to a public key whose private half only Mrinal holds, and supply the private key only for the unblind invocation. The ClawBio environment already contains the `cryptography` package (N, setup log). I do not recommend it as the default: on a share where the same user can read the original data, it stops accidental unblinding and nothing more. Switch to it if an agent has to work on NEMO with a shell during the blind stage.

### 7.4 The record of the order of events

Three stage records, each an ordinary immutable output holding the SHA-256 of the previous one:

| Record | Written by | Holds |
|---|---|---|
| `ledger/010_blinded.json` | the blinding rule | key commitment; code list; hash of each blinded copy; source checksums stay sealed |
| `ledger/020_frozen.json` | the freeze rule | hash of `010`; freeze manifest hash; scoring-rules hash; leak-scan report hash |
| `ledger/030_unblinded.json` | the unblind rule | hash of `020`; hash of the approval; hash of the revealed key |

Three clocks we do not control corroborate the order:

- **Slurm accounting.** Every rule is a job with submit, start and end times held by `slurmdbd`, which users cannot edit. Snakemake stores each output's job ID, start, end and exact shell command in `.snakemake/metadata` (L: the record has `external_jobid`, `starttime`, `endtime`, `shellcmd`, `input_checksums`). A final rule exports `sacct` for the run's jobs into the package.
- **Git.** `020_frozen.json` is committed and pushed before the approval is written; the approval quotes its hash, so the approval cannot predate it.
- **The approval itself,** a signed decision by a named person.

A trusted timestamp service could be added for the freeze hash. I did not evaluate one (U), and for this project it would be ceremony.

### 7.5 What this proves afterwards

A reader can verify, from files alone: every blind-stage command ran with the narrow bind root; nothing on the deny-list appears in the blind tree, the logs or the blind prompts; the labels used for scoring are byte-identical to the labels frozen; the scoring rules were fixed before the freeze; the key revealed is the key committed; and the order is blinded, frozen, approved, unblinded.

### 7.6 What it cannot guarantee

1. **A dataset can be recognised without its name.** 424,528 nuclei is one specific study. Cell count, gene set and the expression values themselves are fingerprints. A classifier with fixed parameters is not influenced by that; a person or agent is.
2. **The composition is visible.** A dataset that is 95% neurons is plainly neuron-enriched. Blinding hides the claim, not the data. This is why the blind stage should contain no judgement at all if it can be avoided: fixed classifiers, fixed parameters, per-cell labels, as the spec already says.
3. **The network is open.** Compute nodes reach the internet from inside the container (N). Nothing stops a blind-stage process from fetching a public record. The pipeline's own code does not; an agent could.
4. **`/tmp` is shared with other jobs on the node.**
5. **Anyone running as the same Unix user on NEMO can read everything,** and the original data sit a few folders away. Mount isolation binds the pipeline's jobs, not a shell.
6. **This repository unblinds whoever reads it.** `docs/context/`, the research reports and the log name every accession, cell count and gate. A blind agent must be given an exported bundle and no access to the repository or the cluster.
7. **The people are not blind.** Mrinal and the orchestrating agent know the design. What is protected is the cell-typing computation and any judgement inside the blind stage.
8. **Earlier labels were not made under these rules.** The Azimuth labels now being produced come from a reader that could see `sort_fraction` and an agent that knew the gate of one dataset. Either regenerate them through the pipeline or report them with that caveat.
9. **Re-runs after unblinding are blind only mechanically.**
10. **Reference atlases may contain the very datasets under test.** That is a question for R2, not something a workflow can fix.

The case for blind analysis as a guard against tuning towards an expected answer is MacCoun and Perlmutter, "Blind analysis: Hide results to seek the truth", Nature 526:187 to 189 (2015), doi:10.1038/526187a (citation checked; article not re-read).

---

## 8. The package

### 8.1 Where it lives

| Thing | Place | Reason |
|---|---|---|
| The package: workflow, config, profiles, decisions, docs, prompts, run records | Project repository, branch `sort-audit`, folder `sort-audit/`. It was pushed there at 09:13 UTC today (S, `gh`) | Holds Crick paths, project names, teammates' names and the answer key after unblinding. None of that may enter ClawBio |
| The skills | ClawBio, one skill per pull request, generic names, synthetic demo data | ClawBio's rules (S, `AGENTS.md`, `CONTRIBUTING.md`: no hard-coded absolute paths) |
| Possibly later: the generic workflow as a ClawBio skill | `skills/<name>/workflow/`, as `gwas-sumstats-harmonize` does (S) | Only if a public, reusable sort-audit workflow is wanted. Design for it now by keeping `workflow/` free of anything Crick-specific |

A test should fail if `workflow/` contains `/nemo/`, `proj6` or a GEO accession. The cluster lives in `profiles/nemo/`, the study in `config/`.

Two facts about the repository that differ from the context file: GitHub reports its visibility as `internal`, so it is readable across the organisation and not only by the team (S, `gh api`); and I could not confirm the protection on `main`, because the protection endpoint returned 404 to my token (U).

Merge to `main` by pull request at milestones: spec approved, smoke test passing, first real run. Each review is then an audit checkpoint. Tag each real run.

**How the code reaches NEMO** is undecided. The repository needs credentials to clone. Options: clone with a read-only deploy key or forwarded SSH agent (the launcher binds the agent socket when it is set, S); or copy a `git archive` of one commit with its SHA recorded and checked on arrival. Either is fine. Pasting scripts over SSH is not (section 3.4).

### 8.2 Layout

Snakemake's recommended structure (D, "Distribution and Reproducibility") applies inside `sort-audit/`, which is the workflow root. Run it with `--directory` pointing at a run folder on NEMO.

```
sort-audit/
├── README.md                       what this is, status, where to start
├── run_on_nemo.sh                  starts the controller as one sbatch job
├── docs/
│   ├── START_HERE.md               reading order for a newcomer
│   ├── HOW_TO_RUN.md               smoke test, real run, resume, add a dataset
│   ├── context/  research/  spec/  plan/  log.md
│   └── prompts/{research,briefs,dispatched}/     every brief, verbatim
├── workflow/                       nothing Crick-specific below here
│   ├── Snakefile
│   ├── documentation.md            the rules in order, one paragraph each
│   ├── rules/                      common, preflight, envs, blind, celltype, evidence, freeze,
│   │                               unblind, negative_test, positive_test, report, audit
│   ├── scripts/                    launch.sh, run_skill.sh, and the unblinded-side helpers
│   ├── envs/<name>/                pyproject.toml and uv.lock, one folder per environment
│   ├── schemas/                    config, dataset table, decision, receipt
│   ├── profiles/default/profile.yaml   threads, memory and time per rule
│   └── report/                     captions for Snakemake's HTML report
├── config/
│   ├── README.md
│   ├── config.yaml                 parameters, skill versions, ClawBio commit
│   ├── datasets.blind.tsv          code and technical fields only
│   └── scoring_rules.yaml          the rules fixed before scoring (spec 6.2)
├── profiles/
│   ├── nemo/profile.yaml           mode A: Slurm executor
│   ├── nemo-oneshot/profile.yaml   mode B: one allocation
│   └── local/profile.yaml          a laptop, no launcher
├── controller/                     pyproject.toml and lock for Snakemake itself
├── decisions/<step>/<scope>/       section 6.3
├── runs/<run-id>/                  small text only: stage records, freeze manifest, receipts,
│                                   snakemake --summary, sacct export, efficiency report, report.html
├── .test/                          test config, synthetic-data generator, expected values
├── images/rulegraph.svg
└── tools/                          archive_prompts.py, audit_package.py
```

Notes on choices:

- `.test/` is the name Snakemake's own workflow template uses; the WorkflowHub guidance in the documentation says `.tests/integration` and `.tests/unit` (D). Either is acceptable. Pick one.
- `workflow/profiles/default/` is where Snakemake looks for the workflow profile by itself (D, L). An empty folder there is an error (L).
- The key is deliberately absent from `config/` until unblinding.

On NEMO, one run:

```
results/sort_audit/<run-id>/        the only tree Snakemake may create or delete in
├── code/        the package at one commit, and ClawBio at one commit
├── blind/       code and environments for blind rules, in/, out/, freeze/
├── sealed/      answer key, ID maps, source checksums
├── scored/      scoring-stage outputs, by accession
├── ledger/      the three stage records
├── logs/        per rule, and logs/slurm/
└── .snakemake/
```

### 8.3 Documentation a newcomer needs

| Document | Answers |
|---|---|
| `README.md` | What is this, what state is it in, what do I read next |
| `docs/START_HERE.md` | The question; the two tests; the three stops (requests, freeze, unblind); a reading order of about six files |
| `images/rulegraph.svg` with `workflow/documentation.md` | What runs, in what order, and why each step exists |
| `config/README.md` | Every config key, the dataset table, the scoring rules file |
| `docs/HOW_TO_RUN.md` | Build the controller environment; run the smoke test on a laptop and on NEMO; run for real; what to do at each stop; resume after a failure; add a dataset (add it to the key on the unblinded side, re-run blinding, which assigns the code) |
| `decisions/README.md` | How to read a decision record and check it |
| `runs/<run-id>/report.html` | What this run found, with the commit it ran at |

Snakemake's own HTML report (`--report`) gives run-time statistics, the rule graph and annotated results for free (D), and is a reasonable front page for a run.

### 8.4 Keeping prompts, context, decisions and code in step

1. **Prompts are generated, not copied by hand.** `tools/archive_prompts.py` already rebuilds `docs/prompts/dispatched/` and `docs/context/user-requests.md` from the session database (S). Run it before every commit that closes a piece of work.
2. **Every decision points at its evidence and its code:** request ID, file hashes and workflow commit in `provenance.json`.
3. **Every receipt points at its code:** workflow commit, ClawBio commit, lock hashes, config hash, image.
4. **One command checks the package without data,** `tools/audit_package.py`, exposed as a Snakemake target: every decision has a request, a response and a provenance file; every hash matches; every prompt named exists; the stage records chain; no file under `docs/prompts/` marked as a blind prompt contains a deny-listed token.
5. **Transcripts are redacted before they are committed,** as the ClawBio team did with theirs (N).

### 8.5 A formal provenance format

**Recommendation: export an RO-Crate at the end of a run as an option; do not build on it.**

What exists:

- **`snakemake-report-plugin-rocrate` 0.1.0,** first released 2026-11-05 (D, PyPI and the plugin catalogue). `snakemake --reporter rocrate` writes a Provenance Run Crate 0.5: one `CreateAction` per job with times, inputs, outputs and shell command. With `--report-rocrate-metadata-only` it writes only `ro-crate-metadata.json` and copies nothing. It records software versions from Conda environments only, so our `uv` environments would be absent from it. It validates the crate with `roc-validator`.
- **ClawBio's `write_ro_crate`** (S): RO-Crate 1.1 with one bare `CreateAction`, no profile declaration, listing every file under the output folder. Two of the skills call it. It is not part of the skill contract.
- **The profiles themselves** have moved on: the Process Run Crate page now shows version 0.6 on RO-Crate 1.3 (D).

Why not more: the substance of the audit trail is the plain files (receipts, stage records, decision records, checksums, `sacct`). A crate is an index over them in a standard vocabulary. A plugin eight days old at version 0.1.0 should not sit on the critical path. Try it on the synthetic run with the metadata-only flag; keep it if it validates.

Switch to "required" if the package is to be deposited in WorkflowHub or Zenodo, or if a reviewer wants a standard validator to pass.

### 8.6 What "anyone can re-run" will honestly mean

| Guaranteed by the package | Not guaranteed |
|---|---|
| The workflow at a commit; Snakemake and plugins from a lock | Byte-identical results. scVI and TensorFlow are stochastic, and thread count can change floating-point results |
| Each environment from a `uv.lock` | The container image off NEMO. It is in a GitHub container registry namespace that needs credentials to pull (N, README section 2), and is referenced by tag, not digest. Record the `.sif` file's SHA-256 once, in a job |
| Every input's checksum; every output's checksum | The inputs themselves. They are teammates' prepared objects and GEO files on a share |
| Every decision with its request and response | That a different model, given the same request, would decide the same |
| The order of blinding, freezing and unblinding | Blindness of anything outside the pipeline's jobs (section 7.6) |

So: anyone with access to the project share can re-run it as it ran. Anyone else can re-run the workflow from the lock files in another Linux container, on data they fetch themselves, and should expect small numerical differences.

---

## 9. Testing without real data

| Level | What | Where | Time |
|---|---|---|---|
| 1 | `snakefmt --check`; `snakemake --lint` | laptop, CI | seconds |
| 2 | Dry run on the test config: `snakemake -n --configfile .test/config/config.yaml` | laptop, CI | seconds |
| 3 | Gate tests by dry run: a missing decision stops the run with the right message; a stale decision is refused; unblinding without approval is refused; a planted accession is caught by the leak scan | laptop, CI | seconds |
| 4 | `pytest` for the helper scripts and for `common.smk` functions | laptop, CI | seconds |
| 5 | Scoring-stage rules on fixture label tables with planted truth | laptop | a minute or two |
| 6 | The whole graph on synthetic data, profile `local` | laptop | minutes (U: depends on the classifiers) |
| 7 | The whole graph on synthetic data on NEMO, mode B then mode A | NEMO | one short job, then a handful |
| 8 | `snakemake demos`: each skill's `--demo` through the launcher | NEMO | minutes |

What I confirmed locally (L): lint reports one complaint per rule, "Specify a conda environment or container for each rule", and passes once the Snakefile has a global `container:` line; `snakefmt` runs; a dry run reports a missing decision before any job starts.

**The synthetic dataset.** A generator script with a fixed seed, committed with its output's expected checksums. Three small datasets of a few hundred cells from two or three donors each, with real human gene symbols so that label tools run, built from marker-gene profiles for about five broad classes. One is "sorted": one class dominant with a known number of off-target cells planted. A truth file records what was planted. ClawBio requires demo data to be plainly synthetic (S); name the files accordingly.

Two honest limits. Whether a reference classifier labels synthetic profiles sensibly is unknown (U), so level 6 asserts on plumbing for the cell-typing rules and on numbers only for the scoring rules, which is why level 5 uses fixture labels. And a pipeline with a mock classifier would test a path the real run never takes, so do not add one.

`snakemake --generate-unit-tests` can produce one `pytest` case per rule from a completed small run (D). Worth doing once level 7 passes.

**Continuous integration.** Levels 1 to 4 need only Snakemake. `snakemake/snakemake-github-action` is at v2.1.2 (D, GitHub releases). Whether Actions is enabled for this internal repository I did not check (U). The skills' own tests stay in ClawBio, where CI already runs them.

---

## 10. Checked on the cluster today

Each row is a question from the brief or from my own list, the read-only command that settled it, and the answer.

| Question | Command | Answer |
|---|---|---|
| Is there a Snakemake module? | `module -t spider snakemake` | 5.7.1 and 7.32.3 only |
| What can provide a host Python or an installer? | `module -t avail 2>&1 \| grep -E '^(Python/3|Anaconda3|uv/|pixi/|Mamba|Miniconda)'` | Section 3.2 |
| Is Snakemake in the container? | read a teammate's setup log and `requirements` | Not in the image's Python as far as the logs show; nobody has installed it. Not checked directly (U) |
| Slurm version | `sbatch --version` | 25.11.4 |
| Partition limits | `scontrol show partition ncpu` (and `nint`, `nhmem`) | Section 3.1 |
| QOS limits | `sacctmgr -P show qos format=name,maxwall,maxjobspu,maxsubmitpu,maxtrespu,maxtrespa` | Section 3.1 |
| Our association | `sacctmgr -P show assoc user=ext-joshim format=cluster,account,user,partition,qos` | `u_datachallenge`; `ncpu,nhm,nint,normal,short` |
| What the submit filter does | `cat /slurm/configs/job_submit.lua` (world-readable, 4.3 kB) | Section 3.1: short QOS and reservation at 360 minutes or less; `nint` rules; `nhmem` minimum |
| Reservations | `scontrol show reservation` | `short` on `cn077` to `cn088` includes our account; `hpc_maintenance` Monday 10:00 to 18:00 |
| Does Slurm raise CPUs for memory? | `sacct -X -j 63966813 --format=JobID,ReqCPUS,AllocCPUS,ReqMem,SubmitLine%120 -P` | Yes: asked 2, `ReqCPUS=3`, `AllocCPUS=4` for 64G |
| May jobs be submitted from compute nodes, as far as configuration goes? | `scontrol show partition ncpu \| grep AllocNodes` | `AllocNodes=ALL` |
| What does the launcher bind and run? | `cat env/R-4.6.0`; `cat env/README.md`; head of a teammate's job log | Section 3.3 |
| Does the site Singularity configuration bind more? | `grep -n -E '^(bind path|mount hostfs|mount home|mount tmp|user bind control)' /flask/apps/eb/software/Singularity/3.11.3/etc/singularity/singularity.conf` | `bind path` is `/etc/localtime` and `/etc/hosts`; `mount hostfs = no` |
| Where is the image? | `ls -la /flask/apps/containers/all-singularity-images/ghcr.io/franciscrickinstitute/babs-environments/` | Section 3.3, item 7 |
| Is the `module` function exported to jobs? | `env \| grep -c '^BASH_FUNC_module'` | 1 |
| Is home on compute nodes? | `ls -la --time-style=long-iso ~` | Files there were written by jobs |
| Free space | `df -h /nemo/project/proj-datachallenge` | Section 2.1 |
| Login-node policy text | `head -40 /etc/motd` | Section 3.1 |
| How teammates submit | `cat` of `evals/tech_eval_test/technical_evals/run_on_nemo.sh`, `results/skills_custom/.../scripts/project/{run_step.sbatch,container_env.sh}`, `results/fable5.1_skill/TIER1/scripts/submit.sh`, `results/clawbio_skill/GSE243292/{scripts/*,actions_reasons_log.txt}` | Section 3.4 |

Not settled by reading, and not a test-job matter either:

- **What `.env` and `.env.local` set.** I may not read them. Someone who may should confirm that they do not set `SINGULARITY_BIND` in a way that discards a value set by the caller, and where `umask` is set.
- **The HPC wiki page** the message of the day points to (`wiki.thecrick.org/display/HPCuserwiki/Slurm+on+Nemo`). Internal; I did not try it. It may state the policy on long-running submit processes.

---

## 11. Questions only a test job can settle

One small job in mode B on the synthetic data, then one run in mode A, answer all of these. None has been run.

| # | Question | How the test shows it |
|---|---|---|
| T1 | Can a job on a compute node submit jobs? | The controller job runs `sbatch --wrap hostname` and reports the job ID |
| T2 | Does a controller environment built with host `uv` (or `pixi`) run, and is it visible on compute nodes at the same path? | `snakemake --version` from the controller job and from a rule job |
| T3 | Inside a job submitted by the plugin (`sbatch --wrap`, then `srun`), does the launcher find Singularity? | A rule that calls the launcher with `BABS_CMD=bash` and prints `$SINGULARITY_CONTAINER` |
| T4 | With `BABS_PROJECT_ROOT` set to `<run>/blind`, is the rest of the project invisible inside the container? | Inside: `ls /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data` must fail, and `ls <run>/sealed` must fail |
| T5 | Does a `SINGULARITY_BIND` value set by the caller survive the launcher's sourcing of the env files, and is a read-only bind honoured? | Needed only if anything a blind rule uses must live outside `blind/`. Set one, list it inside |
| T6 | What thread count does the container see: when `threads` is N; and when Slurm has raised the CPU count for memory (for example threads 2 with 64 GB)? | Print `OMP_NUM_THREADS` and `nproc` inside, compare with the `--threads` argument |
| T7 | Do plugin-submitted jobs with `runtime` of 360 or less get QOS `short` and the reserved nodes? | `sacct -X -j <id> --format=JobID,QOS,Reservation,NodeList` |
| T8 | Does the plugin's status polling work for our account, and how long do short jobs queue today? | The run completes; read `Submit` and `Start` from `sacct` |
| T9 | Is 60 seconds of `latency-wait` enough on this filesystem, and does Snakemake's directory lock behave there? | No "missing output" errors after successful jobs; a second controller refuses to start |
| T10 | Does `--reporter rocrate --report-rocrate-metadata-only` produce a crate that validates for a launcher-based workflow? | Run it after the synthetic run |
| T11 | Time and peak memory of each real rule on the smallest real dataset | The plugin's efficiency report and `sacct` `MaxRSS`, to fill in the workflow profile |
| T12 | SHA-256 of the image file | `sha256sum` of the `.sif` in a job, once, recorded in the package |

T1 decides between mode A and mode B. T4 decides whether the blinding design in section 7 holds as written.

Questions for people, not for a job:

1. Who frees space on the fileset, or asks for more?
2. If T1 fails, is a controller on a login node acceptable to the HPC team?
3. Which ClawBio reference will hold all the skills the pipeline needs? Three are still on local branches.
4. How does the package reach NEMO: deploy key, forwarded agent, or archive?
5. May Snakemake delete its own outputs inside `results/sort_audit/<run-id>/`? (Section 12, item 6.)

---

## 12. Where I think the brief's framing is wrong or incomplete

1. **"A dependency set through `SBATCH_DEPENDENCY` is not honoured."** It is not a launcher trap. `sbatch` has no such input variable: the "Input environment variables" section of the current manual page names 58 `SBATCH_*` variables, `SBATCH_DEPENDENCY` is not among them, and the word "dependency" does not occur in that section (D, counted on the live page today). The lesson, pass `--dependency=` on the command line, stands for hand-chained jobs. It does not touch Snakemake, which submits a job only when its inputs exist and does not chain with dependencies unless `--immediate-submit` is used.
2. **"`--cleanenv` makes `SLURM_CPUS_PER_TASK` invisible."** True of the variable, but the launcher already forwards the count as `OMP_NUM_THREADS` (S). The teammates' loss of 28 CPUs came from their own script defaulting to 4 (N, their log). The real trap for us is different: in one-allocation mode the launcher would give every rule the whole allocation's count. Pass the thread count explicitly.
3. **"ClawBio skills refuse to write into a non-empty output directory."** Some do. Mrinal's three do not (S). The rule design must work for both, which is why it uses `directory()`.
4. **"Jobs here go through the project's container launcher."** Documented and usual, not universal: the custom pipeline calls `singularity exec` on the same image directly, and the evaluation runs on a host module with no container (N). Keep the launcher: it is what the per-rule bind root relies on. But it is a team convention, and its README has at least one error about the image path (section 3.3, item 7).
5. **"The key held where the cell-typing rules and any agent working on them cannot read it."** Achievable for rules. Not achievable for an agent with a shell on NEMO as the same user, and not for any agent given this repository. The spec should separate the two and say what a blind agent is given.
6. **The team rule "no destructive actions" meets Snakemake's design.** Snakemake deletes a rule's declared outputs before re-running it and after a failed job (D, L). The spec should state the exception explicitly: Snakemake may create and delete only inside our own run folder, and frozen files are write-protected. The alternative, never re-running in place and starting a new run folder each time, is what teammates did with `_run2` folders and costs disk we do not have.
7. **"One Snakemake pipeline."** It is one workflow definition. It cannot be one invocation: there is a person at the request stop, at the freeze and at unblinding.
8. **"The project repository is private with a protected `main`."** GitHub reports `internal` (S). The package is already on a branch there.
9. **`nhmem` and `nint` as places to run.** `nhmem` refuses anything at or under 2 TB; `nint` refuses `sbatch` (S). Everything of ours is an `ncpu` job.
10. **"Anyone can re-run."** See section 8.6. The image needs credentials and the inputs live on a share.
11. **Disk.** The context says 1.4 TB free. It is 42 GB.
12. **The existing Azimuth labels are not blind in the spec's sense** (section 7.1). This is the orchestrator's own caveat in `docs/log.md`; I add that the reader's whitelist includes `sort_fraction`.

---

## 13. Sources

**Documentation read (2026-11-12 cache checked against the live site today, or fetched today).**

| Page | Used for |
|---|---|
| Snakemake 9.27.1 stable documentation: Installation; Distribution and Reproducibility; Best practices; Rules (resources, log files, directories as outputs, `ensure`, protected files, local rules, sub-path helper, path variables); Command line interface; Reports; Automatically generating unit tests | Versions, layout, options, behaviours |
| Snakemake plugin catalogue: executor plugin `slurm`; report plugin `rocrate` | Plugin settings, resource mapping, crate contents |
| PyPI JSON for `snakemake`, `snakemake-executor-plugin-slurm`, `snakemake-executor-plugin-slurm-jobstep`, `snakemake-report-plugin-rocrate`, `snakefmt`, `snakedeploy`, `rocrate`, `roc-validator` | Versions and dates |
| `snakemake-executor-plugin-slurm` changelog | 2.7.0 fix for submitting from compute nodes; 2.8.0 `no-requeue` |
| Slurm `sbatch` manual page; `slurm.conf` manual page (`MaxMemPerCPU`) | Input environment variables; CPU auto-increase |
| nf-core/configs: `docs/crick.md`, `conf/crick.config` | Where Crick's own notes say a workflow controller runs; image store; 2 TB and 256 CPU limits |
| Workflow Run RO-Crate site: landing page, profile list, Process Run Crate | Profiles, versions, implementations |
| arXiv:2508.02866 abstract page | PROV-AGENT |
| GitHub API: latest release of `snakemake/snakemake-github-action` | v2.1.2 |

**Source code read.**

- `snakemake-executor-plugin-slurm` v2.8.0: `__init__.py`, `submit_string.py`. `snakemake-executor-plugin-slurm-jobstep` (main): `__init__.py`. Snakemake v9.27.1: `deployment/singularity.py`.
- ClawBio at `a4a8c728`: `AGENTS.md`, `templates/SKILL-TEMPLATE.md`, `clawbio/common/reproducibility.py`, `clawbio/common/audit.py` (head), `skills/nfcore-scrnaseq-wrapper/SKILL.md`, `skills/gwas-sumstats-harmonize/workflow/`, `skills/scrna-embedding/scrna_embedding.py` (output-folder check and arguments), `pyproject.toml`.
- ClawBio worktrees: the argument parsers and output-folder handling of the three cell-type skills; `celltype-ontology-mapper/SKILL.md`.
- Project repository, branch `sort-audit`: `sort-audit/README.md`, `code/README.md`, `docs/log.md`, and under `code/nemo/azimuth_panhuman/`: `common_env.sh`, `run_step.sh`, `00_setup_env.sh`, `00c_free_uv_cache.sh` and its log, the heads of `h5ad_blind.py` and `02_annotate.py`, `requirements_pinned.txt`.
- This package: both context files, the spec draft's headings and sections 2, 6.2 and 6.3, and parts of R2 and R5.

**Read on NEMO.** `env/README.md`, `env/R-4.6.0`; under `results/clawbio_skill/GSE243292/`: `actions_reasons_log.txt`, five scripts, the head of one job log; under `results/skills_custom/TIER1n2excGSE263468/scripts/project/`: three `.sbatch` files, `container_env.sh`, `00_setup_env_inner.sh`; `results/fable5.1_skill/TIER1/scripts/submit.sh`; under `evals/tech_eval_test/technical_evals/`: `run_on_nemo.sh`, `inspect_runs.sh`, the head of `README.md`; `/slurm/configs/job_submit.lua` and `README.md`; the Singularity 3.11.3 module's `singularity.conf` (selected lines); `/etc/motd`.

**Run locally.** A toy workflow with a stand-in skill and a stand-in launcher under Snakemake 9.27.1: profile discovery, missing-decision failure, the three output declarations of section 5.2 on first run and forced re-run, the receipt pattern, lint with and without a `container:` line, `--summary`, and the contents of a `.snakemake/metadata` record.

---

## 14. What I did and did not do

- **On NEMO:** read-only commands only. No job submitted, no Python or container run, nothing written. I did not read `env/.env` or `env/.env.local`. I did not open `results/azimuth_panhuman/` or `results/celltype_concordance/`; what I say about the Azimuth scripts comes from their snapshot in the repository. Two things I read that the brief did not name: `/slurm/configs/job_submit.lua` and the Singularity module's `singularity.conf`, both world-readable system configuration files, because they settled questions that would otherwise have needed test jobs.
- **Locally:** this report is the only file written in the package. Scratch files (downloaded documentation, plugin source, the toy workflow and its virtual environment) are in the session's temporary folder, `.../T/opencode/r4/`. That folder already held documentation pages fetched on the evening of 12 November, apparently by an earlier attempt at this task; I used them only after confirming against the live sites that the versions matched.
- **Not done:** nothing in the proposed design has run on NEMO. The profile, the wrapper scripts and the rule in section 5.2 are sketches. Section 11 is the list of what must be shown before the spec treats mode A and the mount isolation as facts.
