# Assessing Multi-Dataset Transcriptional Changes in Alzheimer's Disease

## Project Goal

Which cell-type-specific transcriptional changes in the Alzheimer's disease (AD) brain reproduce *across every public single-cell RNA-seq (scRNAseq) dataset*, and which are one-study artefacts? Despite dozens of single-cell AD studies, cross-study irreproducibility is a known, unsolved problem: reported disease-associated cell states and marker genes frequently fail to replicate between cohorts, and no group has assembled a consensus map over the *complete* public landscape.

### Aims

How reproducible are cell type specific transcriptional changes between:

1. 5 public datasets
2. 5-15 public datasets
3. 15+ public datasets

As part of this we need to ask how reliable are the agentic analyses, so within each of these aims we ask:

- How correct is analysis compared to ground truth?
- How justified are decisions? (Compared to a real bioinformatician)
- How reproducible are agent runs on the same dataset?
- How reproducible are different skills?

## Team Working Practices

- Work in your own branch
- When you want something committed to `main` that others can access, simply commit, push and open a PR and run through it with another person in the team
  - This gives others a chance to review and learn about what you've been working on
  - Be kind when giving code reviews, we have little time in the challenge 
- For any code, also have Claude write tests so work by others isn't regressed

## Repo Organisation

### NEMO Project Path

```bash
/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
```

### Claude Sandbox

Claude's sandbox modes restricts what files, tools and commands it can access, although most of these restrictions come in the form of permissions blocks. The NEMO `ssh` tunnel can only be made outside of the sandbox, so anything run there will work bar the `nemo-guardrails`.

```bash
claude --settings .claude/sandbox.local.json
```

Replace the `<path_to_...>` placeholders in `.claude/sandbox.local.json` with your own paths first.

This settings file applies only to Claude Code. `--settings` is a flag of the `claude` command-line tool, so the file is not picked up by other Claude apps; the Claude Code tab in the desktop app may honour the same sandbox settings, but this has not been tested. In Claude Science, restrict which folders it can access in the app's interface instead. `CLAUDE.md` tells a sandboxed session to call the `nemo` skill's SSH helper (`nemo_ssh.sh`) by its full path without quotes, because the sandbox exclusion does not match the quoted form the skill uses, and the connection then fails.

TBC

## Interesting Links

- [ClawBio - Bioinformatics AI skills](https://github.com/ClawBio/ClawBio)
- [K-Dense - Scientific AI Skills](https://github.com/k-dense-ai/scientific-agent-skills)
- [bioSkills - Bioinformatics AI skills](https://github.com/GPTomics/bioSkills)
- [SkillsBench - assessing agent performance acorss tasks](https://www.skillsbench.ai/)
