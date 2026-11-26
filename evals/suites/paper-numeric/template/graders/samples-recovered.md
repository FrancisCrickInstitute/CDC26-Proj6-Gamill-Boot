---
type: numeric_output
method: sample_overlap
observed: {output: "objects/02a_harmonised/{subcase}.obs.h5ad", obs: [sample]}
reference: {file: samples.csv}
extra: {sample_map: sample_map.csv}
---
Stage 01-02a (load): the samples the agent loaded for the dataset against the samples the paper analysed. Jaccard needs `sample_map.csv` (agent sample to paper sample); without it only counts are reported.
