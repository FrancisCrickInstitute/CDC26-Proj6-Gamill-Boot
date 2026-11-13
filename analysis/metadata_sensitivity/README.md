# Metadata structure and sensitivity of the pooled Tier 1 and Tier 2 data

Owner: Mrinal Joshi. Work in progress, started 2026-11-13.

Two questions about the team's pooled snRNA-seq data (`TIER1+TIER2 ALL` and `TIER1+TIER2_excGSE263468`), using what the three team pipelines have already computed:

1. **Which metadata shapes the data?** Which variables structure each team's embedding and clustering, and can one value of a variable define a cluster?
2. **How sensitive are the findings to metadata?** Filter by a flag (sex, chemistry, region, sort, APOE4, age, post-mortem interval, or leave one study out) and test whether the findings of the full data hold in each part: cell-type differential expression, cell-type composition, the clustering itself, and 59 published claims from the six studies of the excGSE263468 pool.

The rules every analysis follows: donors, not cells, are the replicates; whether a flag matters is tested by a flag-by-condition interaction in one model of all donors, not by comparing significance between two halves; every half is compared with many random subsets of matched donor counts, so that a loss of power is not read as an effect; and a flag that splits along study lines is reported as not separable from study.

| Folder | What it holds |
|---|---|
| `docs/log.md` | What was done, in order, and why |
| `docs/context/` | The context every agent was given, and Mrinal's requests as made |
| `docs/prompts/`, `docs/handbacks/` | Every brief sent to an agent and every agent's final message, verbatim |
| `analyses/metadata_structure/` | Which metadata structures the embeddings and clusters; the metadata inventory and per-donor flags |
| `analyses/metadata_sensitivity_de/` | Sensitivity of cell-type differential expression |
| `analyses/metadata_sensitivity_composition/` | Sensitivity of cell-type composition |
| `analyses/metadata_sensitivity_clustering/` | Sensitivity of the embedding and clustering |
| `analyses/metadata_sensitivity_claims/` | Sensitivity of the published claims |
| `tools/` | The archiving and push scripts |

The analysis folders appear as each agent produces code and results. Large tables stay on NEMO under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/`.

This work runs in its own session beside the sort-audit work on cell typing (branch `sort-audit`), which it does not touch.
