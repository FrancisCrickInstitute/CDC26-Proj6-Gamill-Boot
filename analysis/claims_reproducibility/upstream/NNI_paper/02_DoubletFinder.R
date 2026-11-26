setwd("/scbio7/mengwei/NNI_brain/revision/00_sample_process/")
library(pbmcapply)
library(Seurat)
library(scDblFinder)
library(ggplot2)
library(DoubletFinder)
library(stringr)
set.seed(2048)
options(bitmapType = "cairo")
`%!in%` <- Negate('%in%')
options(future.globals.maxSize = 500000 * 1024^2)

rna.list = readRDS("01_rna_list_with_doublet.rds")

bcmvn.list = pbmclapply(
  rna.list, function(rna) {
    sweep.res.list = paramSweep(rna, PCs = 1:10, sct = T, num.cores = 20)
    sweep.stats = summarizeSweep(sweep.res.list, GT = FALSE)
    bcmvn = find.pK(sweep.stats)
    return(bcmvn)
  }, mc.cores = 20
)


pk.list = c(0.01,0.03,0.005,0.01,0.005,0.005,0.005,0.02,0.01,0.05,0.01,0.01,0.02,0.01,0.03,0.03,0.03,0.01,0.01,0.01)

for (i in 1:20) {
  print(i)
  rna = rna.list[[i]]
  rna = FindNeighbors(rna, dims = 1:10)
  rna = FindClusters(rna)
  homotypic.prop = modelHomotypic(rna$seurat_clusters)       
  nExp_poi = round(0.075*nrow(rna@meta.data)) 
  nExp_poi.adj = round(nExp_poi*(1-homotypic.prop))
  rna = doubletFinder(rna, PCs = 1:10, pN = 0.25, pK = pk.list[i], nExp = nExp_poi, reuse.pANN = FALSE, sct = T)
  rna.list[[i]] = rna
}

saveRDS(rna.list, "02_rna_list_DoubletFinder.rds", compress = F)


rna.list = pbmclapply(
  rna.list, function(rna) {
    sce = scDblFinder(rna@assays$RNA@counts)
    names(rna@meta.data)[12] = "DoubletFinder"
    rna$scDblFinder = sce@colData@listData[["scDblFinder.class"]]
    return(rna)
  }, mc.cores = 20
)
saveRDS(rna.list, "02_rna_list_DoubletFinder_scDblFinder.rds", compress = F)

for (i in 1:20) {
  print(i)
  rna.list[[i]] = subset(rna.list[[i]], scDblFinder == "singlet")
  rna.list[[i]] = subset(rna.list[[i]], DoubletFinder == "Singlet")
}
saveRDS(rna.list, "02_rna_list_singlet.rds", compress = F)
