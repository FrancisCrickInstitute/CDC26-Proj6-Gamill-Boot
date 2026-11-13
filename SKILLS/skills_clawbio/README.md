# ClawBio arm

This arm uses the upstream ClawBio skill library (https://github.com/ClawBio/ClawBio). It is not
vendored here. The repository marketplace installs it as the plugin `clawbio`, pinned to
commit `c0fd95165222a6c587816e74ecf1b45a9c67d7dc` (v0.7.1), which is the version reviewed in
`../comparison/`.

The single-cell route is:

- `skills/scrna-orchestrator`: QC, optional Scrublet, normalisation, HVGs, PCA/UMAP, Leiden,
  Wilcoxon markers, optional CellTypist, optional "contrastive markers".
- `skills/scrna-embedding`: scVI/scANVI latent embedding and batch metrics.
- `skills/bio-orchestrator`: routing.

A team-written `scrna-ingest` skill (any GEO format to a raw-count h5ad) was added in commit
`502c7d8` and removed in `0435624`. Recover it with
`git show 502c7d8:SKILLS/skills_clawbio/scrna-ingest/SKILL.md`.

`prompt.history.md` holds the prompts used for the ClawBio runs.
