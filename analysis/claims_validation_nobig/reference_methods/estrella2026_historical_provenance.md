# Analysis provenance

Authors' code: https://github.com/mindds/Vascular-AD-Tauopathy commit 377a1c17b13cd7cc22c639a0a1a3772c0c403ab4. Endothelial_Cells_FindMarkers.R uses Seurat MAST, min.pct=.05, logfc.threshold=0, donor as fixed latent variable, and default Seurat adjusted p-values. Article describes BH and abslog2FC>.25. Donor is nested in disease: ~disease+donor is rank deficient. Thus the published fixed-donor disease coefficient has no unique estimate. Record the rank audit and do not relabel a dropped-donor fit as reproduction. Retained author Capillary EC labels support separate donor pseudobulk DESeq2 with and without age/sex. No capillary subtype is guessed from Fable broad endothelial labels. Source RDS inspected and preserved; paired GEO uploads are not counted twice.

No original cluster output or shared package library was modified. All compute runs through NEMO sbatch. Source and output receipts are retained.
