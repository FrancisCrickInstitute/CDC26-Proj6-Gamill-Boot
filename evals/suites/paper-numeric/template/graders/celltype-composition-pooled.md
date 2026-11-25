---
type: numeric_output
method: composition_pooled
observed: {output: objects/06_annotation/06_final_annotated.obs.h5ad, obs: [cell_type]}
reference: {file: composition_total.csv}
extra: {label_map: label_map.csv}
---
Stage 06 (annotation): pooled class fractions against the paper's, for every dataset that publishes them (including those with no per-sample counts).
