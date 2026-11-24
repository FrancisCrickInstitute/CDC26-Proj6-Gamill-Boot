setwd("/scbio7/mengwei/NNI_brain/revision/03_Disease_DEG/")
library(Seurat)
library(pbmcapply)
library(stringr)
library(FastIntegration)
library(SeuratData)
library(SeuratDisk)
library(ggplot2)
library(dplyr)
library(ggpubr)
library(VennDiagram)

`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")

mm1 = read.csv("01_DEG_PDD_MAST.txt", sep = "\t")
mm2 = read.csv("01_DEG_PDD_bulk.txt", sep = "\t")

rownames(mm1) = paste0(mm1$cell_type, "_", mm1$gene)
rownames(mm2) = paste0(mm2$cell_type, "_", mm2$gene)

set1 = rownames(mm1)
set2 = rownames(mm2)

venn.diagram(
  x = list(set1, set2), imagetype = "svg", fill = c("#8CDCDA", "#F16A70"),
  category.names = c("MAST" , "DESeq2"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/FigureS/Three_DEG_method_overlap_PDD.svg",
  output = T
)

###############################################
mm1 = read.csv("01_DEG_DLB_MAST.txt", sep = "\t")
mm2 = read.csv("01_DEG_DLB_bulk.txt", sep = "\t")

rownames(mm1) = paste0(mm1$cell_type, "_", mm1$gene)
rownames(mm2) = paste0(mm2$cell_type, "_", mm2$gene)

set1 = rownames(mm1)
set2 = rownames(mm2)

venn.diagram(
  x = list(set1, set2), imagetype = "svg", fill = c("#8CDCDA", "#F16A70"),
  category.names = c("MAST" , "DESeq2"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/FigureS/Three_DEG_method_overlap_DLB.svg",
  output = T
)

###############################################
mm1 = read.csv("01_DEG_ADD_MAST.txt", sep = "\t")
mm2 = read.csv("01_DEG_ADD_bulk.txt", sep = "\t")

rownames(mm1) = paste0(mm1$cell_type, "_", mm1$gene)
rownames(mm2) = paste0(mm2$cell_type, "_", mm2$gene)

set1 = rownames(mm1)
set2 = rownames(mm2)

venn.diagram(
  x = list(set1, set2), imagetype = "svg", fill = c("#8CDCDA", "#F16A70"),
  category.names = c("MAST" , "DESeq2"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/FigureS/Three_DEG_method_overlap_ADD.svg",
  output = T
)
