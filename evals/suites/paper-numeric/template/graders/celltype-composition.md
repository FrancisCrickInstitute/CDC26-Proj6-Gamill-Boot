---
type: numeric_output
method: composition_mwu
observed: {output: objects/06_annotation/06_final_annotated.obs.h5ad, obs: [sample, cell_type]}
reference: {file: composition_per_sample.csv}
extra: {label_map: label_map.csv}
params: {min_cells: 50}
---
Stage 06 (annotation): per major class, a two-sided Mann-Whitney U test of per-sample proportions, the agent's samples against the paper's, Holm-adjusted across classes. Report only: a high p-value means no detectable difference, not equivalence, so the median difference per class and the pooled Jensen-Shannon divergence are reported beside it.
