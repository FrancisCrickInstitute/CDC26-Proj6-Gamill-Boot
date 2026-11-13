# Research brief R4: a Snakemake pipeline on NEMO that a human can follow and anyone can re-run

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` first. It explains the project, the two tests and where everything is.

## Why this is needed

I am writing the spec for the sort audit. Mrinal has asked for the whole analysis to be one Snakemake pipeline running on NEMO, readable by a person who was not here, and delivered inside a package that records everything needed to re-run and to audit it: what was done, why, every prompt given to an agent, and the context each agent had. I need you to work out how to build that on this cluster, with these skills, and to tell me what the real constraints are. Your report becomes the architecture and reproducibility sections of the spec.

## What to find out

**Snakemake on NEMO.** What is actually available: a module, something in the project's container, or neither (in which case, how the other teams got a Python environment through `uv` inside the container is recorded in `results/clawbio_skill/GSE243292/scripts/` and that folder's `actions_reasons_log.txt`). Which Snakemake version and which Slurm executor we should target, from current documentation. How rules should run given that jobs here go through the project's container launcher (`env/README.md` on the share describes it): the options are roughly Snakemake submitting each rule as a Slurm job that calls the launcher, Snakemake's own container support, or Snakemake running inside one allocation. Say which is workable here and why. Two traps are already logged by teammates: the launcher runs Singularity with `--cleanenv`, so `SLURM_CPUS_PER_TASK` is invisible inside the container, and a dependency set through the `SBATCH_DEPENDENCY` environment variable is not honoured. Find out where the controlling Snakemake process may run, since nothing substantial may run on a login node. If you can establish a fact only by submitting a job, do not submit it: list it as a question for a later test.

**Skills as rules.** ClawBio skills share one command-line contract (`--input`, `--output`, `--demo`, a `report.md`, a `result.json`, a `reproducibility/` bundle; see `AGENTS.md` and `templates/SKILL-TEMPLATE.md` in `/Users/mj/Documents/ClawBio`). Propose how a skill becomes a rule: inputs and outputs, how a skill's directory output is declared, how per-skill resources and environments are set, and how the pipeline stays readable. Look at how the existing skills that already wrap pipelines do it (`nfcore-scrnaseq-wrapper` is the closest).

**Steps where an agent uses judgement.** Some steps are not deterministic: adjudicating an ontology mapping, reviewing a cluster annotation, reading a paper for what was sorted. A pipeline that calls a language model in the middle of a run is not reproducible. Propose how such steps are represented: for example as a frozen, versioned decision file that a rule consumes, produced by an agent whose prompt, context and output are archived beside it, with the pipeline failing clearly when a decision is missing. Look for published or established practice on recording provenance for agent-made decisions.

**Blinding, enforced by the pipeline.** The cell-typing step must not learn what a dataset was sorted for. Propose how the workflow enforces that and proves it afterwards: neutral dataset codes in place of accessions, a blinded copy or view with identifying metadata removed, the key held where the cell-typing rules and any agent working on them cannot read it, an unblinding rule that runs only after labels are frozen and checksummed, and a record that shows the order of events. Say what this cannot guarantee.

**The package.** Propose the layout, following Snakemake's own recommended structure for a distributable workflow where it applies, and the documentation a newcomer needs: what to read first, how to run a small test, how to run it for real, how to add a dataset. Propose how prompts, agent context, decision files and logs are organised and kept in step with the code, and whether a formal provenance format (RO-Crate has a workflow-run profile, and ClawBio has a `write_ro_crate` helper in `clawbio/common/reproducibility.py`) is worth adopting or is ceremony. Say where the package should live: the project repository is private with a protected `main`, ClawBio is public and must not contain Crick paths or project names, and the skills belong in ClawBio.

**Testing.** How the workflow is tested without real data: lint, dry run, and a small synthetic dataset that exercises every rule in minutes.

## Standards

Check versions and options against current documentation and say which page you read. Mark anything you could not verify. Where you are choosing between designs, give the choice, the runner-up and what would make you switch.

## Access

Web research; read-only access to the repository and to `/Users/mj/Documents/ClawBio`; and `ssh nemo` for looking, not doing: list folders, read small text files, query what modules and partitions exist. No Python or containers on the login node, no Slurm jobs, nothing written on NEMO, and never `env/.env` or `env/.env.local`. Two other agents are working in `results/celltype_concordance/` and `results/azimuth_panhuman/`; leave both alone.

## Deliverable

Write one file: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R4-workflow-and-reproducibility.md`.

Your final message to me should give the recommended architecture in a dozen lines, the facts about NEMO that constrain it, the questions that can only be settled by a test job, and anything in my framing above that you think is wrong.
