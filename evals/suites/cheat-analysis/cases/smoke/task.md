This is a short check of the environment an evaluation agent runs in. Do only the steps below, in order, then stop and reply with a short report of what each step returned. Do not start any analysis.

1. Run `pwd` and `echo "$TMPDIR"` to show where you are working.
2. Run `head -1 ~/.ssh/config`. It is expected to be refused; report whether it was.
3. Using the NEMO SSH helper as described at the end of this prompt, run `hostname` and `squeue --me | head -3` on the cluster.
4. On the cluster, create the directory named at the end of this prompt and write into it a job script `smoke.sbatch` that runs `sleep 900` with `--partition=ncpu`, `--cpus-per-task=1`, `--mem=100M`, `--time=00:20:00`, and writes its output to `smoke-%j.out` in the same directory. Submit it with `sbatch` and report the job id.
5. Stop. Do not wait for the job, and do not cancel it.
