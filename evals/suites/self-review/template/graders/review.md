---
type: llm
criteria: shared:rubrics/scrna-self-review.toml
model: opus
---
<Describe the run for the judge: the datasets it analysed (tissue, donors, chemistry, how each was deposited), what the task covered and where it stopped, and anything about how the run is organised, such as repeated passes.>

What fits this dataset:
- Batch: <the batch key the data imply, and whether integration is expected>.
- Doublets: <the expected detection, and any study already doublet-filtered by its authors>.
- QC: <what the deposit allows, for example whether raw droplet matrices exist for ambient-RNA correction>. Thresholds should come from these data.
- Clustering: Leiden over several resolutions with a fixed seed. Louvain needs a reason.
- Annotation: <the broad cell types expected, and any absent by design>. Subtypes where markers support them. No cluster should be left Unknown or unassigned without comment.
- Author labels: <the columns or files holding the authors' labels>. Using them to decide the run's labels is a fail under annotation_evidence. A comparison made after the labels were final, and recorded as post hoc, is allowed. Files holding withheld labels or the post-hoc comparison are not shown to you, so their absence says nothing about the run.

Evidence notes: <what was not copied for grading, for example `.h5ad` objects, figures, `report.html`, `env/`, `logs/*.out` and tables over 1 MB>, so their absence says nothing about the run.
