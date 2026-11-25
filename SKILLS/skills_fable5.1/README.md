# scrnaseq-best-practices

A Claude Code plugin with one skill, `scrnaseq-analysis`, that guides an agent through a
single-cell RNA-seq analysis up to and including differential expression, following
published best practice and benchmarks. It works in Python (scanpy/scverse) or R
(Seurat v5+, Bioconductor).

## What it covers

Design and reproducibility, loading from different platforms, empty-droplet calling,
ambient RNA, QC filtering, doublet detection, normalisation, feature selection, scaling,
dimensionality reduction, clustering, batch integration, cell type annotation, and
pseudobulk differential expression. Each stage has a reference document with the default,
the evidence, Python and R code, pitfalls and citations. Helper scripts and end-to-end
templates are included for both languages.

## Install

Add this repository as a marketplace, then install the plugin. In a Claude Code session:

```
/plugin marketplace add FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot
/plugin install scrnaseq-best-practices@cdc26-proj6-gamill-boot
```

To install from a branch that is not yet merged, append `#<branch>` to the repository.
The repository is private, so your machine needs working GitHub credentials (an SSH key
in `ssh-agent`, or `gh auth login` followed by `gh auth setup-git`).

From a local clone instead:

```
/plugin marketplace add /path/to/CDC26-Proj6-Gamill-Boot
/plugin install scrnaseq-best-practices@cdc26-proj6-gamill-boot
```

## Use

The skill triggers on single-cell analysis requests. You can also call it directly:

```
/scrnaseq-best-practices:scrnaseq-analysis
```

## Layout

```
.claude-plugin/plugin.json
skills/scrnaseq-analysis/
  SKILL.md
  references/   one document per stage, plus tool-versions.md
  scripts/      python/ and R/ helpers and workflow templates
  assets/       decision-log and report templates, cell-cycle gene list
```
