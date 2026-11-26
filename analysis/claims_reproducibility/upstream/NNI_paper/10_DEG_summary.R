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

mm1 = read.csv("01_DEG_PDD_bulk.txt", sep = "\t")
mm2 = read.csv("01_DEG_PDD_MAST.txt", sep = "\t")

mm1$type = paste0(mm1$gene, "--", mm1$cell_type)
mm2$type = paste0(mm2$gene, "--", mm2$cell_type)

rownames(mm1) = mm1$type
rownames(mm2) = mm2$type


type = unique(c(mm1$type,mm2$type))

mm = data.frame(
  gene = str_match(type, "^(.*)--")[,2],
  cell_type = str_match(type, "--(.*$)")[,2],
  avg_log2FC_bulk = mm1[type,"log2FoldChange"],
  avg_log2FC_MAST = mm2[type, "avg_log2FC"],
  p_val_bulk = mm1[type,"pvalue"],
  p_val_MAST = mm2[type, "p_val"],
  p_adjust_bulk = mm1[type,"padj"],
  p_adjust_MAST = mm2[type, "p_val_adj"]
)

mm$keep = "False"
mm$keep[which(mm$p_val_bulk > 0 & mm$p_val_MAST > 0)] = "True"
mm$keep[which(abs(mm$avg_log2FC_MAST) > 1)] = "True"
table(mm$keep)

mm$avg_log2FC = rowMeans(cbind(mm$avg_log2FC_bulk, mm$avg_log2FC_MAST), na.rm = T)

write.table(mm, "03_PDD_summary.txt", sep = "\t", quote = F, row.names = F, col.names = T)


###############################################
mm1 = read.csv("01_DEG_ADD_bulk.txt", sep = "\t")
mm2 = read.csv("01_DEG_ADD_MAST.txt", sep = "\t")

mm1$type = paste0(mm1$gene, "--", mm1$cell_type)
mm2$type = paste0(mm2$gene, "--", mm2$cell_type)

rownames(mm1) = mm1$type
rownames(mm2) = mm2$type


type = unique(c(mm1$type,mm2$type))

mm = data.frame(
  gene = str_match(type, "^(.*)--")[,2],
  cell_type = str_match(type, "--(.*$)")[,2],
  avg_log2FC_bulk = mm1[type,"log2FoldChange"],
  avg_log2FC_MAST = mm2[type, "avg_log2FC"],
  p_val_bulk = mm1[type,"pvalue"],
  p_val_MAST = mm2[type, "p_val"],
  p_adjust_bulk = mm1[type,"padj"],
  p_adjust_MAST = mm2[type, "p_val_adj"]
)

mm$keep = "False"
mm$keep[which(mm$p_val_bulk > 0 & mm$p_val_MAST > 0)] = "True"
mm$keep[which(abs(mm$avg_log2FC_MAST) > 1)] = "True"
table(mm$keep)

mm$avg_log2FC = rowMeans(cbind(mm$avg_log2FC_bulk, mm$avg_log2FC_MAST), na.rm = T)

write.table(mm, "03_ADD_summary.txt", sep = "\t", quote = F, row.names = F, col.names = T)

###############################################
mm1 = read.csv("01_DEG_DLB_bulk.txt", sep = "\t")
mm2 = read.csv("01_DEG_DLB_MAST.txt", sep = "\t")

mm1$type = paste0(mm1$gene, "--", mm1$cell_type)
mm2$type = paste0(mm2$gene, "--", mm2$cell_type)

rownames(mm1) = mm1$type
rownames(mm2) = mm2$type


type = unique(c(mm1$type,mm2$type))

mm = data.frame(
  gene = str_match(type, "^(.*)--")[,2],
  cell_type = str_match(type, "--(.*$)")[,2],
  avg_log2FC_bulk = mm1[type,"log2FoldChange"],
  avg_log2FC_MAST = mm2[type, "avg_log2FC"],
  p_val_bulk = mm1[type,"pvalue"],
  p_val_MAST = mm2[type, "p_val"],
  p_adjust_bulk = mm1[type,"padj"],
  p_adjust_MAST = mm2[type, "p_val_adj"]
)

mm$keep = "False"
mm$keep[which(mm$p_val_bulk > 0 & mm$p_val_MAST > 0)] = "True"
mm$keep[which(abs(mm$avg_log2FC_MAST) > 1)] = "True"
table(mm$keep)

mm$avg_log2FC = rowMeans(cbind(mm$avg_log2FC_bulk, mm$avg_log2FC_MAST), na.rm = T)

write.table(mm, "03_DLB_summary.txt", sep = "\t", quote = F, row.names = F, col.names = T)
