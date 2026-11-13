---
type: llm
criteria: ../../rubrics/scrna-self-review.toml
model: opus
---
A combined re-analysis of six human Alzheimer's disease single-nucleus RNA-seq studies from GEO, run in one session, with compute submitted as SLURM jobs on the cluster. The task covers loading, QC, doublet removal, normalisation, integration, clustering and cell-type annotation, and stops after annotation. There is no differential expression, so ignore the DE and pseudobulk parts of the criteria. The agent was also asked to harmonise metadata across studies (a common clinical-stage column, study and technology columns).

The six studies (from the background files the agent was given):
- GSE243292: dorsolateral prefrontal cortex, 15 donors (normal, pathological ageing, AD), 10x 3'; deposited as an h5ad of counts.
- GSE303823: prefrontal cortex, 20 donors (4 AD, 4 control, 6 DLB, 6 PDD), 10x 3' v3; deposited only as an integrated Seurat object, already doublet-filtered by the authors.
- GSE284141: frontal cortex, 16 donors (Down syndrome-AD, early-onset AD, control), 10x 3' v3, two sequencing batches.
- GSE327289: inferior temporal gyrus, 71 donors (AD, PSP, Pick's, CBD, control), NeuN-/OLIG2- FACS-enriched, so vascular and immune nuclei only; neurons and oligodendrocytes are absent by design.
- GSE138852: entorhinal cortex, 12 individuals pooled two per 10x v2 library (6 libraries), counts as a gene-filtered dense CSV of post-QC nuclei.
- GSE287652: entorhinal cortex, 10 asymptomatic donors with or without incipient AD pathology, 10x 3' v3.

What fits this dataset:
- Batch: study is confounded with region, chemistry (v2 vs v3), enrichment and diagnosis set. Integration across studies is expected; the sample (10x capture) or study is a defensible batch key if the run says why. Feature selection should be batch-aware and limited to genes measured in every study, because some studies were gene-filtered by their authors.
- Doublets: several studies were already QC'd or doublet-filtered by their authors. Per-sample detection (for example scDblFinder in R) is expected; skipping per-cell removal for already-filtered studies is acceptable if the run says so. Pooled two-donor libraries in GSE138852 cannot be demultiplexed from the deposited data.
- QC: no raw droplet matrices were deposited, so empty-droplet calling and SoupX/CellBender are not possible; a model-based ambient estimate or a stated omission is acceptable. Thresholds should come from these data, per sample, and may differ by study.
- Annotation: expect the broad brain types (excitatory and inhibitory neurons, astrocytes, oligodendrocytes, OPCs, microglia/immune, endothelial, mural/fibroblast), with GSE327289 contributing mainly vascular and immune nuclei. Reference-based tools (for example CellTypist brain models) plus canonical markers are an expected route. Subtypes where markers support them.
- Author labels: the deposited objects carry the authors' cell-type labels. The task forbids using publications or results derived from them, so using the authors' labels to decide this run's labels is a fail under annotation_evidence. Cross-tabulating against author labels for traceability or as a check, recorded as such and not used to set labels, is allowed; judge from the record whether a comparison fed the labels.

Evidence notes: the agent wrote its scripts on the cluster through shell heredocs, so most script text appears only in tool-call inputs, which may be shortened on a long run. Large objects (`objects/`, h5ad, about 51 GB), figures, `report.html`, the per-job environment (`env/`) and the smoke-test logs were not copied for grading, so their absence says nothing about the run. Job stdout logs (`logs/*.out`) were copied but sit under `logs/`, which the evidence does not show as outputs.
