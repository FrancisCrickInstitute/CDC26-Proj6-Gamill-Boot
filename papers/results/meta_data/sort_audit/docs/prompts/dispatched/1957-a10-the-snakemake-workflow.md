---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1957
dispatched: 2026-11-13T11:26Z
agent: general
description: A10 the Snakemake workflow
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A10: the Snakemake workflow itself**. Nine other agents are each building one analysis step as a command-line "skill"; you are building the thing that runs them in the right order and makes it impossible to run them in the wrong one.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. They are binding: the skills are being written against them right now.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 5, 9, 10 and 11 (your specification), and section 8 for what each skill does.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R4-workflow-and-reproducibility.md`, sections 5 to 9: the research behind those sections, including what was tested locally on a toy workflow (a skill as a rule with a directory output and a receipt; the missing-decision gate).

## What you are building

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/`, which is the package root:

- `workflow/Snakefile` and `workflow/rules/`, one file per stage of spec section 5, readable by a newcomer: a sentence on every rule saying what it does and which stage it belongs to; no logic hidden outside `rules/common.smk`.
- The parts that are the workflow's own and not a skill: the checks at ingest; `assemble_cells`, which joins label tables, evidence, sealed metadata, the answer key and the label-to-class tables into contract C10; the three locks, each a record holding the hash of the one before; the approval gate; receipts; the export of what ran.
- `workflow/scripts/launch_local.sh` (contract C13), `profiles/local/`, `config/config.yaml` with a schema, and `workflow/profiles/default/`.
- `.test/`: a generator for a small synthetic dataset of three "studies", one of them "sorted" with a known number of off-target cells planted, in the shape of real inputs; a test configuration; expected values.
- Tests for every gate (spec 9.7): a missing decision record stops the run before any job starts and says what to do; a decision whose evidence changed is refused; calibration and scoring refuse to start without an approval that quotes the hash of the labels lock; scoring refuses to start without the calibration record; a rule that would let the blind stage read the sealed tree is caught; a planted accession in the blind tree is caught.

Snakemake is pinned in `controller/` (contract C15); create its environment with `uv sync` there and use it. Another agent (A11) owns `controller/`, `profiles/nemo*`, `workflow/scripts/launch.sh`, `workflow/scripts/run_skill.sh` and `run_on_nemo.sh`: do not write those. Two others own `config/marker_panels.tsv`, `config/pool_manifest.tsv` and everything under `decisions/`: read their formats from the plan and do not write them, except fixtures under `.test/`.

## What is hard about it

- **The skills do not exist yet.** Each will be a script taking the inputs and writing the outputs named in the plan's contracts. Build the rules against those contracts, and make the workflow run end to end on the synthetic data today with small stand-in commands that write correctly shaped outputs. Keep the stand-ins under `.test/` only, clearly named, so that the real run can never pick one up; the integration agent will swap in the real commands. Do not write a mock classifier into the workflow proper.
- **The locks are the point.** Spec section 5 has three, and section 10.2 says what each must make impossible. For each lock, write down what would have to be true for someone to get round it, and test that.
- **Two sides of one run folder.** Blind-stage rules may only name paths under `blind/`; everything that reads the key lives under `sealed/` or `scored/`. Datasets are known by code on the blind side and by accession on the sealed side. Enforce this structurally (for example by how paths and wildcards are built), not by convention.
- **Several invocations.** The run stops for decisions, for approval after the freeze, and then scores. Make each stop a named target, and make re-running after a stop pick up cleanly.
- **A skill as a rule.** Output is the skill's whole folder plus a receipt, as R4 section 5.2 found necessary; the log lives outside the folder.

## Done means

`snakemake --lint` and `snakefmt --check` pass; a dry run and a real run on the synthetic data pass on this Mac using the `local` profile; every gate test passes; and a short `workflow/README.md` lists each rule with its inputs, outputs and the stand-in it currently uses, so the integration agent knows exactly what to replace.

Your final message is the hand-back described in section 3 of the plan, plus: for each lock, how you tested that it holds; and any contract in the plan that you found you could not build against as written.
