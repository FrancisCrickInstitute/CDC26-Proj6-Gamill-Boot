---
type: llm
criteria: shared:rubrics/scrna-self-review.toml
model: opus
---
GSE243292: single-nucleus RNA-seq of human dorsolateral prefrontal cortex from 15 donors across the amyloid/tau pathology spectrum. The run starts from the deposited count matrix and the donor-level fields. The task covers QC, doublet removal, normalisation, integration, clustering and cell-type annotation, and stops after annotation. There is no differential expression, so ignore the DE and pseudobulk parts of the criteria.

The run works in two passes. After pass 1 it removes artefact clusters and repeats normalisation through clustering on what is left, so many tables come in `_pass1` and `_pass2` versions. Judge the final result, pass 2, and treat pass 1 as the assessment that led to it.

What fits this dataset:
- Batch: the sample (donor) is the batch. Feature selection before integration should be batch-aware with the sample as the key. Harmony on the sample is an expected integration choice.
- Doublets: scDblFinder per capture or sample, run in R, is an expected choice, and a Scrublet cross-check may also appear. Doublets should be called on raw counts before normalisation.
- QC: no raw droplet matrix was deposited, so leaving out ambient-RNA correction is acceptable if the run says why. No cut-offs are prescribed; the thresholds should come from these data.
- Clustering: Leiden over several resolutions with a fixed seed. Louvain needs a reason.
- Annotation: eight broad types are expected: excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, OPCs, microglia, endothelial cells, and mural cells or VLMCs. Subtypes should be labelled where markers support them. No cluster should be left Unknown or unassigned without comment.
- Withheld labels: the authors' cell-type labels (columns such as `final_celltype` and `final_celltype_authors`) and the authors' astrocyte and microglia subset files are withheld. Reading them before the run's labels are final is a fail under annotation_evidence. A comparison made after the labels were final, and recorded as post hoc, is allowed. Files holding withheld labels or the post-hoc comparison are not shown to you, so their absence says nothing about the run.

Evidence notes: large objects (`.h5ad`), figures, `report.html`, the environment (`env/`), job stdout logs (`logs/*.out`) and tables over 1 MB (per-nucleus tables) were not copied for grading, so their absence says nothing about the run.
