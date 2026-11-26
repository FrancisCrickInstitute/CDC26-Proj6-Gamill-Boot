setwd("/scbio7/mengwei/NNI_brain/revision/04_MIM")
library(Seurat)
library(pbmcapply)
library(stringr)
library(FastIntegration)
library(SeuratData)
library(SeuratDisk)
library(ggplot2)
library(dplyr)
library(ggpubr)
library(RColorBrewer)
library(org.Hs.eg.db)
library(fgsea)
library(msigdbr)
library(clusterProfiler)
library(scales)
library(patchwork)
options(bitmapType = "cairo")
`%!in%` <- Negate('%in%')

rna.data = readRDS("../01_integration/rna_annotated.rds")
rna.data = subset(rna.data, cell.type %in% c("Oligodendrocyte", "Microglia"))

DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
rna.data[["SCT"]] = NULL

rna.data = RunUMAP(rna.data, dims = 1:20)
rna.data = FindNeighbors(rna.data, dims = 1:20)
rna.data = FindClusters(rna.data, algorithm = 2)

DimPlot(rna.data, label = T)

rna.data = subset(rna.data, seurat_clusters %!in% c(9,11))

saveRDS(rna.data, "01_MIM.rds", compress = F)

rna.list = SplitObject(rna.data, split.by = "sample")
features = SelectIntegrationFeatures(rna.list, nfeatures = 1000)

rna.data = subset(rna.data, features = features)
rna.data@assays$RNA@data = rna.data@assays$RNA@counts

rna.data@assays$RNA@meta.features[,"gene"] = rownames(rna.data) 

SaveH5Seurat(rna.data, filename = "01_raw_rna.h5seurat", overwrite = T)
Convert("01_raw_rna.h5seurat", dest = "h5ad", overwrite = T)


rna.data = readRDS("01_MIM.rds")

rna.data = RunUMAP(rna.data, dims = 1:20)
rna.data = FindNeighbors(rna.data, dims = 1:20)
rna.data = FindClusters(rna.data, algorithm = 2)
rna.data = subset(rna.data, seurat_clusters %!in% c(10))

DimPlot(rna.data, label = T)

mm = read.csv("../20_Figure/cell_type_deg.txt", sep = "\t")
mm = mm[which(mm$p_val_adj < 0.01),]
mm.macro = mm$gene[which(mm$cluster == "Microglia" & mm$avg_log2FC > 0)]
mm.oligo = mm$gene[which(mm$cluster == "Oligodendrocyte" & mm$avg_log2FC > 0)]

rna.data = AddModuleScore(
  object = rna.data,
  features = list(mm.macro),
  name = "macro",
  seed = 1
)

rna.data = AddModuleScore(
  object = rna.data,
  features = list(mm.oligo),
  # features = list(myelination.gene),
  name = "oligo",
  seed = 1
)

p = FeaturePlot(rna.data, c("oligo1", "macro1"), min.cutoff = "q05")

ggsave("../20_Figure/MIM/oligo_macro_feature.pdf", p, width = 12, height = 6)

# DimPlot(rna.data, label = T)
rna.data$cell.type = "Oligodendrocyte"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(7,11))] = "Microglia"
rna.data$cell.type[which(rna.data$seurat_clusters %in% c(9))] = "Myelin-enriched microglia"
# rna.data$cell.type[which(rna.data$macro1 > 0.25 & rna.data$oligo1 > 0)] = "Myelin-enriched microglia"

unique(rna.data$cell.type)
rna.data$cell.type = factor(rna.data$cell.type, levels = c("Oligodendrocyte", "Microglia", "Myelin-enriched microglia"))

p = DimPlot(rna.data, group.by = "cell.type", cols = c("#ff7d00","#e32365","#3f51b5"), 
            raster = T, raster.dpi = c(300,300)) 
p
library(ggplot2)
p = FeaturePlot(rna.data, "MSR1", min.cutoff = "q10", 
            max.cutoff = "q90", split.by = "group", ncol = 2)
ggsave("../09_subset/R2_Q3_1.pdf", p, width = 10, height = 3)


ggsave("../20_Figure/MIM/umap_MDE.pdf", p, width = 7, height = 5)


plot.data = data.frame(macro = rna.data$macro1, oligo = rna.data$oligo1, cell.type = rna.data$cell.type)

xdensity = ggplot(plot.data, aes(macro, fill=cell.type)) + 
  geom_density(alpha=.5) + xlab("") +
  theme(legend.position = "none") + scale_fill_manual(values = c("#ff7d00","#e32365","#3f51b5")) 

ydensity = ggplot(plot.data, aes(oligo, fill=cell.type)) + 
  geom_density(alpha=.5) + xlab("") +
  theme(legend.position = "none")+coord_flip() + scale_fill_manual(values = c("#ff7d00","#e32365","#3f51b5")) 

scatterPlot = ggplot(plot.data, aes(x=macro, y=oligo, color=cell.type)) +
  geom_point() + NoLegend() + scale_color_manual(values = c("#ff7d00","#e32365","#3f51b5")) 

p = xdensity + plot_spacer() + scatterPlot + ydensity + 
  plot_layout(ncol = 2, nrow = 2, widths = c(4, 1), heights = c(1, 4))
p


ggsave("../20_Figure/MIM/MDE_identification.pdf", p, width = 5, height = 5)
saveRDS(rna.data, "01_MIM.rds", compress = F)



