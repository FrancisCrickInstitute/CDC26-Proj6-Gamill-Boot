---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2266
dispatched: 2026-11-13T12:00Z
agent: general
description: B4 embedding and clustering sensitivity
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, then `COORDINATION.md` at the package root, before anything else. The context file has the datasets, paths, shared definitions (donor as unit, the metadata flags) and the rules for working on the cluster (NEMO); it is binding.

Your task is **B4: does the structure of the pooled data hold when the data are filtered by a metadata flag?** Mrinal asked for "a UMAP comparison and sensitivity analysis": filter the data by a flag (for example female only, male only) and see whether the findings of the full data can be recapitulated on one filtered set. Other agents test the differential-expression findings (B2), the composition findings (B3) and the published claims (B5). You test the most basic finding: the cell populations themselves, as an embedding and clustering find them. Agent B1 is measuring which metadata structures the teams' existing embeddings, and will publish `metadata_inventory.tsv` and `donor_flags.tsv` in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`; use them when they appear.

## The question, made precise

For each flag and each half of it, and for the full data: run one fixed embedding and clustering protocol, and ask whether the populations found in the full data are found again in the half, as well as they would be in a random subset of the same size. Three measures, at least:

- **Recovery of each full-data cluster:** for each cluster of the full data, its best match among the half's clusters, by Jaccard index on shared cells, with the match's reciprocity.
- **Agreement of the whole partition:** adjusted mutual information (or ARI) between the half's clustering and the full clustering restricted to the half's cells.
- **Preservation of neighbourhoods:** the share of each cell's nearest neighbours in the full embedding that remain its neighbours in the half's embedding.

## Do it the statistically valid way

Search for current best practice on clustering stability and on comparing embeddings across subsets, read what you cite, and choose. The points I already know matter:

- **Size matters more than metadata.** A half of the data with fewer cells and donors will cluster differently whatever the flag. Every measure is therefore compared with many random subsets drawn with the same number of donors per condition and per study (so that the comparison removes size and leaves the flag). A flag affects the structure only if its halves recover the full-data populations worse than matched random subsets do. Give the percentile of each half within the random distribution, and the number of random subsets.
- **Clustering itself is unstable.** Rerun the protocol on the full data with different seeds and report how much the full-data clustering varies with itself. That is the ceiling.
- **Confounding.** A flag that splits along study lines (chemistry, region) is not separable from study; say so instead of reporting it as an effect.
- **One fixed protocol**, chosen before any result is seen and not tuned per subset: genes, normalisation, number of components, any integration across studies, neighbours, the clustering resolution. Use what the teams used where it is documented in their logs, and record the choice. Integration across studies (for example Harmony on the PCA, as one team used) affects how much study structure remains, so run with and without it, and say what changes.
- **A UMAP is a picture.** Show the full-data UMAP and each half side by side, coloured by the full-data clusters, but draw conclusions only from the measures above.

## Data and compute

Use the excGSE263468 pool first, then ALL. Start from the custom team's object (it keeps raw counts and its own normalisation; check which layers exist, B1's inventory will say), and compare one flag on a second team's object as a check that the answer does not depend on the team. Raw counts and the normalised matrix are large: read the genes you need in chunks, never load a whole object. If a flag needs many random subsets on the full pool, subsample cells to a fixed number per subset (and say how many) rather than exceed the job limits in the context file.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_clustering/`, and on NEMO in `results/sort_audit/analyses/metadata_sensitivity_clustering/`: `report.md` leading with one table (flag by half: each measure, its percentile among matched random subsets, and a verdict: structure holds, structure changes, not separable from study, not assessable), then the per-cluster recovery table (which populations are lost or merged in which half), the seed-to-seed ceiling, and the figures; `methods.md` with the sources you read and the protocol you fixed; your code and an `actions_reasons_log.txt`.

Your final message: the headline table; which populations depend on which flag, with your reading of each; what is provisional.
