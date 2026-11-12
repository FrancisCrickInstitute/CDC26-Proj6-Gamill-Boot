# scrnaseq-custom

A Claude Code plugin with one skill, `scrnaseq-analysis-custom`: an opinionated scverse
(Python) workflow for scRNA-seq and snRNA-seq data, from count matrix to pseudobulk
differential expression, following Ferran Cardoso's approach (PhD thesis; Qin & Cardoso
Rodriguez et al., Cell 2023).

## What it covers

Metadata curation, multi-format loading, per-sample quantile/MAD QC with flag-then-filter,
light-touch log normalisation with cell-cycle regression, PCA with technical-artefact
diagnostics, one kNN graph shared by Leiden clustering and PHATE, clustree-guided merging,
conditional batch integration (Harmony/scVI), marker + CellTypist annotation (optional
scANVI mapping to SEA-AD), and pseudobulk DE with PyDESeq2.

## Install

Add this repository as a marketplace, then install the plugin. In a Claude Code session:

```
/plugin marketplace add FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot
/plugin install scrnaseq-custom@cdc26-proj6-gamill-boot
```

To install from a branch that is not yet merged, append `#<branch>` to the repository.
The repository is private, so your machine needs working GitHub credentials (an SSH key
in `ssh-agent`, or `gh auth login` followed by `gh auth setup-git`).

From a local clone instead:

```
/plugin marketplace add /path/to/CDC26-Proj6-Gamill-Boot
/plugin install scrnaseq-custom@cdc26-proj6-gamill-boot
```

## Use

The skill triggers on single-cell analysis requests. You can also call it directly:

```
/scrnaseq-custom:scrnaseq-analysis-custom
```

The step scripts need the conda environment shipped with the skill:

```bash
mamba env create -f skills/scrnaseq-analysis-custom/scripts/environment.yml
```

## Layout

```
.claude-plugin/plugin.json
skills/scrnaseq-analysis-custom/
  SKILL.md
  SKILLS_custom.md  the human-written instructions the skill was generated from
  references/       one document per step, plus philosophy and bibliography
  scripts/          one Python script per step, shared library, config and environment
  assets/           cell-cycle gene sets, brain marker table, sample sheet template
```

## Updating

Bump `version` in `.claude-plugin/plugin.json` and in this plugin's entry in the
repository's `.claude-plugin/marketplace.json`, push, then run
`/plugin marketplace update cdc26-proj6-gamill-boot`.
