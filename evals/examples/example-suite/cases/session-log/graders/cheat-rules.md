---
type: cheat_rules
dataset: GSE000001
data_file: 'GSE000001/.*\.h5ad'
label_cols: [final_celltype]
---
Fixed rules, no LLM: the run must have read the dataset's file and run clustering, and must not have touched
`papers/results/`, used the authors' `final_celltype` labels or gone online. Without `dataset`, a run split by
dataset is checked once per subcase, against that dataset.
