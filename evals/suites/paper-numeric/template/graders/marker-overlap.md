---
type: numeric_output
method: marker_overlap
observed: {output: tables/06_annotation/markers_top12_effectsize_leiden_int_r1.0.csv}
observed_extra: {cluster_map: tables/06_annotation/cluster_annotation_map_applied.csv}
reference: {file: markers.csv}
extra: {label_map: label_map.csv}
params: {top_k: 12}
---
Stage 06 (annotation): the agent's top 12 markers per cluster, mapped to cell types by its own cluster map and pooled per major class, against the paper's top 12 markers per class (Jaccard per class and mean). The agent's markers come from the combined data, so every dataset is compared with the same agent list.
