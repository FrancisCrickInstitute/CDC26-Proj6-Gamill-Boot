# Analysis provenance

No public author code identified in the local article/supplement code audit. Article uses SCTransform with mitochondrial fraction, PMD, age and batch regression, then Seurat Wilcoxon, FDR<.05. Published APOE claims refer to particular astrocyte/microglial and vascular subtypes. Author labels are absent from the available integrated metadata. No new subtypes were inferred. Exact paper claims remain untestable. Broad Fable cell labels are tested using raw-count donor DESeq2 for DSAD versus EOAD/control and are explicitly adaptations; significance cannot establish exact subtype reproduction.

No original cluster output or shared package library was modified. All compute runs through NEMO sbatch. Source and output receipts are retained.
