---
type: numeric
method: jaccard
observed: {output: tables/composition.csv, column: cell_type}
reference: {file: composition.csv, column: cell_type}
pass_when: {metric: jaccard, min: 0.5}
---
Cell types found in each dataset against the published ones.
