---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1957
dispatched: 2026-11-13T11:26Z
agent: general
description: A11 running on NEMO
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A11: making the pipeline run on the institute's Slurm cluster, NEMO**. Another agent is writing the Snakemake workflow on a laptop; you are finding out how it has to be launched on this cluster and writing the pieces that do it.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the contracts between packages.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R4-workflow-and-reproducibility.md`, sections 3, 4, 10 and 11. This is the important one. A research agent spent this morning reading the cluster's configuration, the project's container launcher and current Snakemake documentation, and worked out a design. It ran nothing. Section 4 is the design, section 11 lists the questions only a job can settle, with the exact check for each. Your job is to run those checks and turn the design into files that work.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 9 and 10.2.

## What you are building

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/`:

- `workflow/scripts/launch.sh` (contract C13 in the plan): the one host-side script that knows about the project's container launcher. It takes the folder the container may see, the thread count and a receipt path, and runs a command inside the container. `workflow/scripts/run_skill.sh`: what runs inside, sets up caches, threads and temporary space, runs the skill, then checks its output contract and writes the receipt. R4 section 4.6 lists what each must do and why.
- `profiles/nemo/` (each rule its own Slurm job) and `profiles/nemo-oneshot/` (everything inside one allocation), per R4 section 4.5.
- `run_on_nemo.sh`: starts the controlling Snakemake process as one small Slurm job.
- The controller environment built on NEMO from `controller/uv.lock` (already written; do not change the pins without saying why).
- `docs/context/nemo-probe-results.md`: the answer to each question below, with the job ID and the evidence.

On NEMO you work in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/probe/`.

## The questions to settle with small jobs

1. Can a job on a compute node submit jobs? This decides between the two profiles.
2. When the launcher is told that the container may see only one folder, are the project's raw data (`data/`), other teams' results and a sibling folder really out of reach from inside? Try to read each from inside and record what happens. The whole blinding design rests on this, so try hard to break it: absolute paths, symlinks placed inside the visible folder, `/tmp`, the caches the launcher binds.
3. Does the launcher work inside a job submitted by Snakemake's Slurm plugin, and what thread count does the container then see, including when Slurm has raised the CPU count to satisfy the memory-per-CPU cap?
4. Does the controller environment build and run on the host, and with which host tool?
5. Does the container's R have the `crumblr` package, and if not, does it install into a project library?
6. Do short jobs submitted with the partition named land on the reserved nodes, and how long do they queue just now?

Then run a three-rule toy workflow end to end under each profile, through your `launch.sh`, to show the pieces fit: one rule on the host, one in the container with the wide view, one in the container with the narrow view.

## What matters

- **Other people's work.** Three teams are running large jobs on the same account and the same share, which filled completely this morning. Your jobs are tiny: 2 CPUs, 8 GB, 15 minutes is plenty for all but the environment build. Follow the NEMO rules in section 3 of the plan exactly.
- **Report what happened, not what should happen.** R4 is careful to mark what it did not verify. Where a check contradicts R4, the check wins; say so.
- **If question 1 or 2 comes out the wrong way**, do not redesign on your own. Report it at once in your hand-back with what you observed and the alternatives you see, and finish the rest.

Your final message is the hand-back described in section 3 of the plan, led by the answers to the six questions.
