setwd("/scbio7/mengwei/NNI_brain/revision/00_sample_process/")
library(pbmcapply)
library(Seurat)
library(scDblFinder)
library(ggplot2)
library(stringr)
options(bitmapType = "cairo")
`%!in%` <- Negate('%in%')

fs = list.files("../../raw")

rna.list = pbmclapply(
  fs, function(f) {
    rna = Read10X(paste0("../../raw/",f,"/",f,"/outs/filtered_feature_bc_matrix/")) 
    rna = CreateSeuratObject(rna)
    rna[["percent.mt"]] = PercentageFeatureSet(rna, pattern = "^MT-")
    rna = subset(rna, subset = nFeature_RNA > 500 & percent.mt < 5)
    rna = SCTransform(rna)
    rna = RunPCA(rna)
    rna = RunUMAP(rna, dims = 1:10)
    rna$sample = f
    rna = RenameCells(rna, new.names = paste0(Cells(rna), "--", rna$sample))
    return(rna)
  }, mc.cores = 20
)

rna = readRDS("/scbio7/mengwei/NNI_brain/data/rna_annotated.rds")

for (i in 1:length(rna.list)) {
  print(i)
  cells = intersect(Cells(rna), Cells(rna.list[[i]]))
  rna.list[[i]]$cell.type = NA
  rna.list[[i]]@meta.data[cells,"cell.type"] = as.character(rna@meta.data[cells,"cell.type"])
}

saveRDS(rna.list, "01_rna_list_with_doublet.rds", compress = F)

library(DoubletFinder)

rna = rna.list[[1]]
sweep.res.list = paramSweep(rna, PCs = 1:10, sct = T)
help(paramSweep)
sweep.stats = summarizeSweep(sweep.res.list_kidney, GT = FALSE)
bcmvn_kidney <- find.pK(sweep.stats_kidney)