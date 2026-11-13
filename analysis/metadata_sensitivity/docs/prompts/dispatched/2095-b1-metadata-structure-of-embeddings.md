---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2095
dispatched: 2026-11-13T11:48Z
agent: general
description: B1 metadata structure of embeddings
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, before anything else. The second file has the datasets, paths, shared definitions and the rules for working on the cluster (NEMO); it is binding.

Your task is **B1: which metadata shapes the pooled single-cell data.** The team pooled seven Alzheimer's brain snRNA-seq studies and three teams each embedded and clustered the pool. Mrinal wants to know, in his words, "what bits of metadata affect the clustering", and "can a bit of metadata actually define a cluster". Two other agents are working on the sensitivity analysis that follows from your answer (B2 for differential expression, B3 for composition), so finish the metadata inventory first and publish it (step 1).

## What to do

1. **Metadata inventory, first, within the first hour or so.** For each pooled object in the context file, read `obs` only and list every variable: what it is, whether it varies per cell, per library, per donor or per study, its values and their cell and donor counts, and how many values are missing. Add what the team's own inventory says (`interface-branch`: `docs/datasets_backgrounds/snRNAseq_AD_metadata_inventory.xlsx`, `docs/datasets_studies.csv`, `docs/uos_notes.md`). Then build the binary flags defined in the context file, one row per donor, with the donor counts per condition in each group. Write this as `metadata_inventory.tsv` and `donor_flags.tsv` to `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/` and to your NEMO folder, and say in `README.md` there that they are ready. B2 and B3 will look for them.
2. **Find out how this is done properly, before computing.** Search for current best practice on measuring how much a covariate structures a single-cell embedding and a clustering, read what you cite, and choose. The candidates I know of: variance in the principal components explained by the covariate (principal component regression, as in scib-metrics); neighbourhood-based mixing (iLISI, kBET, the cross-level neighbour fraction); silhouette by covariate; agreement between clusters and covariate (adjusted mutual information, ARI); per-cluster dominance (the share and entropy of a covariate's levels within each cluster); variance partitioning on pseudobulk (variancePartition and its relatives). ClawBio's `scrna-embedding-audit` (open pull request #542; fetch it with `gh pr checkout` in a fresh clone or worktree of your own) re-implements nine scib-metrics in numpy and scikit-learn, with a PCA baseline and a random control; use it where it fits.
3. **Respect the structure of the design.** Covariates are nested and confounded: donors sit inside studies, chemistry and region mostly follow study, and disease is a property of the donor. A cell-level test of "this cluster is enriched for AD cells" treats thousands of cells from one donor as independent and rejects everything. So:
   - judge association at the level the covariate varies (donor or study), with a permutation null that shuffles the covariate across donors within study where that is possible;
   - report study-level covariates as not separable from study, rather than as effects;
   - for "a metadata value defines a cluster", report clusters in which one value of a covariate makes up nearly all cells (state the threshold you use and why), and say whether that value is also confined to one study or a handful of donors, because a cluster made of one donor's cells is a different finding from a cluster made of one sex's cells.
4. **Compute, on each team's embedding and clustering** (the `obsm` and cluster columns the objects carry; check what each has), for every variable in the inventory. Do the excGSE263468 pool first (three teams), then ALL. Comparing the three teams' embeddings of the same cells is itself informative: say where they agree.
5. **Figures**: UMAPs coloured by each important covariate, the ranking of covariates by effect, and cluster-by-covariate composition. A UMAP is a picture; do not draw quantitative conclusions from distances in it.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`: the inventory and flags; `report.md` leading with a ranking of covariates by how strongly they structure the embedding, with the method and its null, and a table of clusters defined by one covariate value; then figures and every table behind them; and `methods.md` with the sources you read and why you chose what you chose.

Your final message: the ranking; the clusters defined by metadata, with your reading of each (artefact, biology, or not separable from study); and where the three teams disagree.
