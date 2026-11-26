setwd("/scbio7/mengwei/NNI_brain/revision/01_integration/")
library(Seurat)
library(pbmcapply)
library(stringr)
library(FastIntegration)
library(SeuratData)
library(SeuratDisk)
options(bitmapType = "cairo")

rna.data = readRDS("rna_annotated.rds")

DimPlot(rna.data, label = T) + NoLegend()
DimPlot(rna.data, group.by = "cell.type", label = T) + NoLegend()
FeaturePlot(rna.data, "VCAN", min.cutoff = "q10", max.cutoff = "q90")

# OPC
FeaturePlot(rna.data, "VCAN", min.cutoff = "q10", max.cutoff = "q90")
# OLI
FeaturePlot(rna.data, "PLP1", min.cutoff = "q10", max.cutoff = "q90")
# MIC
FeaturePlot(rna.data, "CD74", min.cutoff = "q10", max.cutoff = "q90")
# AST
FeaturePlot(rna.data, "SLC14A1", min.cutoff = "q10", max.cutoff = "q90")
# END/PER
FeaturePlot(rna.data, c("RGS5", "PECAM1"), min.cutoff = "q10", max.cutoff = "q90")
# Neuron
FeaturePlot(rna.data, c("SYT1"), min.cutoff = "q10", max.cutoff = "q90")
# IN/EN
FeaturePlot(rna.data, c("GAD2", "SLC17A7"), min.cutoff = "q10", max.cutoff = "q90")


FeaturePlot(rna.data, "SLC17A7", min.cutoff = "q10", max.cutoff = "q90")

rna.data = PrepSCTFindMarkers(rna.data, verbose = T)
mm = FindMarkers(rna.data, ident.1 = c(15,18), logfc.threshold = 1, recorrect_umi = FALSE)


table(rna.data$group)
rna.data$group = str_match(rna.data$sample, "^(.*)_")[,2]
DimPlot(rna.data, group.by = "group")

unique(rna.data$cell.type)

# [1] "Oligodendrocyte"   "Astrocyte"         "OPC"               "Microglia"         "Excitatory neuron"
# [6] "Inhibitory neuron" "Endothelial cell"  NA                  "Ependymal cell"   


rna.data$cell.type = "Inhibitory neuron"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(15,0,1,8))] = "Oligodendrocyte"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(2,4,14,22,31,23,12,19,44))] = "Excitatory neuron"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(38,26,9,40))] = "Microglia"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(20,46))] = "Endothelial cell"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(18))] = "Ependymal cell"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(5,45))] = "OPC"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(21,13,11,7,34))] = "Astrocyte"


DimPlot(rna.data, group.by = "cell.type", label = T)
saveRDS(rna.data, "rna_annotated.rds", compress = F)


rna.data = readRDS("rna_annotated.rds")
DimPlot(rna.data, group.by = "cell.type", label = T)
DimPlot(rna.data, label = T, group.by = "sample")

DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
mm = FindMarkers(rna.data, ident.1 = 19, logfc.threshold = 2, recorrect_umi = FALSE)

table(rna.data$sample[which(rna.data$seurat_clusters == 14)])
table(rna.data$sample[which(rna.data$seurat_clusters %in% c(0,11,1))])
mm = FindMarkers(rna.data, ident.1 = 14, logfc.threshold = 1, recorrect_umi = FALSE)

FeaturePlot(rna.data, "GADD45B")
table(rna.data$sample)
rna = subset(rna.data, sample == "DLB_6")
DefaultAssay(rna) = "RNA"
rna = NormalizeData(rna)
rna = FindVariableFeatures(rna)
rna = ScaleData(rna)
rna = RunPCA(rna)
rna = RunUMAP(rna, dims = 1:10)
rna = FindNeighbors(rna, dims = 1:10)
rna = FindClusters(rna, algorithm = 2)
DimPlot(rna, label = T)
DimPlot(rna, group.by = "cell.type", label = T)

mm = FindMarkers(rna, ident.1 = c(11), logfc.threshold = 1)
FeaturePlot(rna, "TNS3", min.cutoff = "q10", max.cutoff = "q90")


mm = FindMarkers(rna, ident.1 = 13, ident.2 = c(7,0,6), logfc.threshold = 0.5)

