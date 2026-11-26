setwd("/scbio7/mengwei/NNI_brain/revision/02_Figure1/")
library(Seurat)
library(pbmcapply)
library(stringr)
library(FastIntegration)
library(SeuratData)
library(SeuratDisk)
library(ggplot2)
library(dplyr)
library(ggpubr)
library(miloR)
`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")
library(ggbeeswarm)

rna.data = readRDS("../01_integration/rna_annotated.rds")
rna.data$cell.type = factor(rna.data$cell.type, levels = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell"))
score = readRDS("cell_level_lisi.rds")
score$res = 2 - score$res

score.sub =  score %>% group_by(group1, group2) %>%
  summarise_at(vars(res), list(name = mean))


plot.data = dcast(score.sub, group1 ~ group2, value.var = "name")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]
pheatmap::pheatmap(plot.data)


score.sub =  score %>% group_by(group1, group2,cell.type) %>%
  summarise_at(vars(res), list(name = mean))

score.sub$group = paste0(score.sub$group1, "_", score.sub$group2)
plot.data = dcast(score.sub, group ~ cell.type, value.var = "name")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]
pheatmap::pheatmap(plot.data)
