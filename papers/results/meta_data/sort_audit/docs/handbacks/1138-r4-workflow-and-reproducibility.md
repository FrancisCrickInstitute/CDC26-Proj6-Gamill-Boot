---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1138
received: 2026-11-13T09:34Z
agent_session: ses_e2bf007b2ffeZIBSwjoRpXYoCW
state: completed
description: R4 workflow and reproducibility
---
<subagent sessionID="ses_e2bf007b2ffeZIBSwjoRpXYoCW" state="completed" description="R4 workflow and reproducibility">
The report is at `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R4-workflow-and-reproducibility.md`. Nothing in the proposed design has run on NEMO: the profile, wrapper scripts and example rule are sketches, and I tested only the Snakemake mechanics, locally, on a toy workflow.

Two things need action before any of the design matters:

- **The project fileset is full.** `df -h /nemo/project/proj-datachallenge` showed 7.0 TB quota with 51 GB free at about 09:10 UTC, 45 GB at 09:16 and 42 GB at 09:26. The context file's "1.4T free" is yesterday's figure.
- **Maintenance on Monday 16 November, 10:00 to 18:00, covers every node.** A job whose time limit crosses Monday 10:00 should not start until Monday evening (standard Slurm behaviour; I did not re-read it today).

## Recommended architecture

1. Install Snakemake ourselves: 9.27.1 with `snakemake-executor-plugin-slurm` 2.8.0, pinned in a lock file, built on the share in a job. NEMO's modules stop at 7.32.3.
2. The controlling process runs on the host, because the container has no Slurm commands. Start it as one small `sbatch` job on `ncpu` from a `run_on_nemo.sh`.
3. Each rule is its own Slurm job, and the rule's command calls the launcher. This sizes each step separately and gives every step its own `sacct` record.
4. The runner-up is one allocation with Snakemake's local executor and the same rule commands under a second profile. It is also the fallback and the smoke-test mode. Snakemake's own container support comes third, because it cannot give different rules different bind mounts.
5. One host-side wrapper holds everything that knows about the launcher. It always sets `BABS_CMD`, takes the bind root as an argument, and passes the thread count explicitly.
6. A skill becomes a rule whose output is `directory(...)` plus a receipt file written after the output contract is checked. Listing the contract files individually fails on the first run for skills that refuse a non-empty folder (tested locally).
7. Each software environment is a `uv.lock` folder built by its own rule. More than one is needed: Azimuth pins `numpy` 1.26, ClawBio's stack is on 2.4.
8. An agent's judgement is a committed decision record: the decision, the request exactly as given, the response, and hashes. No rule calls a model. The run stops with instructions when a decision is missing (tested locally), and should refuse a decision made on evidence that has since changed.
9. Blind-stage rules run with `BABS_PROJECT_ROOT` set to a folder of blinded copies, so the container cannot open the raw data or the answer key. Datasets carry neutral codes, and a leak scan checks the blind tree.
10. A freeze rule checksums the labels and the scoring-rules file. Unblinding needs a signed approval quoting those hashes. Three chained stage records plus Slurm accounting show the order.
11. The package stays where it was pushed this morning: branch `sort-audit`, folder `sort-audit/`, in the project repository. Skills go to ClawBio, and `workflow/` holds nothing Crick-specific.
12. RO-Crate is an optional export at the end of a run. The Snakemake reporter for it is eight days old at version 0.1.0.

## NEMO facts that constrain it

- **Short jobs get reserved nodes.** The submit filter moves any `ncpu` job of 360 minutes or less to QOS `short` and a 12-node reservation that includes our account. The partition must be named explicitly for this to apply.
- **Memory per CPU is capped at 28,000 MB on `ncpu`.** Slurm silently raises the CPU count to fit: a teammate asked for 2 CPUs with 64 GB and was allocated 4.
- **Only `ncpu` is usable.** `nhmem` refuses requests at or under 2 TB, and `nint` refuses `sbatch`.
- **The launcher takes its command from the job name unless `BABS_CMD` is set.** The Slurm plugin names jobs with a UUID, so `BABS_CMD` is mandatory.
- **The container sees very little.** It gets `BABS_PROJECT_ROOT`, `/tmp` and two cache folders; the site Singularity configuration adds only `/etc/localtime` and `/etc/hosts`. Its home is temporary.
- **Requeue is on by default, and the plugin deletes successful jobs' logs by default.** The profile turns both off.
- **Compute nodes reach the internet from inside the container.**

## Questions only a test job can settle

1. Can a job on a compute node submit jobs? The partition allows it on paper. This decides between per-rule jobs and one allocation.
2. With the narrow bind root, are the raw data and the key really invisible inside the container? This decides whether the blinding design holds as written.
3. Does the launcher find Singularity inside a job submitted by the plugin?
4. What thread count does the container see, including when Slurm has raised the CPU count?
5. Does a caller-set `SINGULARITY_BIND` survive the launcher's env files? I could not read them.
6. Do plugin-submitted short jobs land on the reserved nodes, and how long do they queue?
7. Does a controller environment built with host `uv` or `pixi` work?
8. Does the RO-Crate reporter produce a valid crate for a launcher-based workflow?
9. What time and peak memory does each real rule need on the smallest dataset?

Section 11 of the report gives the exact check for each, and section 10 lists what I settled today with read-only commands.

## Where I think your framing is wrong

- **`SBATCH_DEPENDENCY` is not a launcher trap.** `sbatch` reads no such variable: it is absent from the 58 input variables on the current manual page. It is also irrelevant to Snakemake, which does not chain jobs with dependencies.
- **The launcher already forwards the CPU count** as `OMP_NUM_THREADS`. The teammates' loss came from their own script defaulting to 4. The trap for us is one-allocation mode, where every rule would get the whole allocation's count.
- **Not every ClawBio skill refuses a non-empty folder.** `scrna-embedding` does; your three create the folder and overwrite.
- **"Jobs must go through the launcher" is convention.** The custom pipeline calls `singularity exec` directly on the same image, and the evaluation job uses no container.
- **The key cannot be hidden from an agent with a shell on NEMO as the same user, or from one given this repository**, which names every accession. Mount isolation binds the pipeline's jobs only, so a blind agent needs an exported bundle and no cluster or repository access.
- **The current Azimuth run is not blind in the spec's sense.** Its reader whitelists `sort_fraction` and `sample_id`, on top of the caveat already in `docs/log.md`.
- **Snakemake deletes its own outputs before a re-run and after a failure.** The "no `rm`" rule needs an explicit exception limited to our run folder.
- **It is one workflow definition, not one invocation.** A person sits at the decision requests, the freeze and the unblinding.
- **The repository is `internal`, not private to the team.** I could not confirm the protection on `main`; that endpoint returned 404 to my token.
- **"Anyone can re-run" needs qualifying.** The image needs registry credentials and the inputs live on the share, so outside Crick it means re-running from lock files with small numerical differences.

On NEMO I ran read-only commands only and did not read `.env` or `.env.local`. I read two world-readable system files the brief did not name, `/slurm/configs/job_submit.lua` and the Singularity module's `singularity.conf`. The report is the only file written in the package; scratch files are in the session's temporary folder.
</subagent>
