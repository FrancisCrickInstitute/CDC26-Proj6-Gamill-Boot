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
library(RColorBrewer)
library(org.Hs.eg.db)
library(fgsea)
library(msigdbr)
library(clusterProfiler)
library(scales)
library(viridis)
library(VennDiagram)
options(bitmapType = "cairo")
library(RColorBrewer)
myCol <- brewer.pal(3, "Pastel2")
`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")

mm = read.csv("03_ADD_summary.txt", sep = "\t")
mm = mm[which(mm$keep == "True"),]
unique(mm$cell_type)

pub1 = read.csv("pub/AD_pmid_38844475.txt", sep = "\t")
pub2 = read.csv("pub/AD_pmid_38987616.txt", sep = "\t")

pub1 = pub1[which(pub1$cell_type %in% intersect(pub1$cell_type, pub2$cell_type)),]
pub2 = pub2[which(pub2$cell_type %in% intersect(pub1$cell_type, pub2$cell_type)),]
mm = mm[which(mm$cell_type %in% intersect(pub1$cell_type, pub2$cell_type)),]

set1 = paste0(mm$gene,mm$cell_type)
set2 = paste0(pub1$gene,pub1$cell_type)
set3 = paste0(pub2$gene,pub2$cell_type)


venn.diagram(
  x = list(set1, set2, set3), imagetype = "svg", lwd = 2,
  lty = 'blank',
  fill = myCol,
  category.names = c("In-house" , "38844475", "38987616"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/compare_deg_with_pub/AD_all.svg",
  output = T
)





for (ct in unique(mm$cell_type)) {
  
  pub1.sub = pub1[which(pub1$cell_type %in% ct),]
  pub2.sub = pub2[which(pub2$cell_type %in% ct),]
  mm.sub = mm[which(mm$cell_type %in% ct),]
  
  set1 = paste0(mm.sub$gene,mm.sub$cell_type)
  set2 = paste0(pub1.sub$gene,pub1.sub$cell_type)
  set3 = paste0(pub2.sub$gene,pub2.sub$cell_type)
  
  
  venn.diagram(
    x = list(set1, set2, set3), imagetype = "svg", lwd = 2,
    lty = 'blank',
    fill = myCol,
    category.names = c("In-house" , "38844475", "38987616"), width = 5, height = 5, resolution = 300,
    filename = paste0("../20_Figure/compare_deg_with_pub/AD_",ct,".svg"),
    output = T
  )
  
}


###############################################################

mm = read.csv("03_PDD_summary.txt", sep = "\t")
mm = mm[which(mm$keep == "True"),]

unique(mm$cell_type)

pub1 = read.csv("pub/PD_pmid_39475571.txt", sep = "\t")

pub1 = pub1[which(pub1$cell_type %in% intersect(pub1$cell_type, mm$cell_type)),]
mm = mm[which(mm$cell_type %in% intersect(pub1$cell_type, mm$cell_type)),]

set1 = paste0(mm$gene,mm$cell_type)
set2 = paste0(pub1$gene,pub1$cell_type)

venn.diagram(
  x = list(set1, set2), imagetype = "svg", lwd = 2,
  lty = 'blank',
  fill = myCol[1:2],
  category.names = c("In-house" , "39475571"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/compare_deg_with_pub/PD_all.svg",
  output = T
)





for (ct in unique(mm$cell_type)) {
  
  pub1.sub = pub1[which(pub1$cell_type %in% ct),]
  mm.sub = mm[which(mm$cell_type %in% ct),]
  
  set1 = paste0(mm.sub$gene,mm.sub$cell_type)
  set2 = paste0(pub1.sub$gene,pub1.sub$cell_type)
  
  
  venn.diagram(
    x = list(set1, set2), imagetype = "svg", lwd = 2,
    lty = 'blank',
    fill = myCol[1:2],
    category.names = c("In-house" , "39475571"), width = 5, height = 5, resolution = 300,
    filename = paste0("../20_Figure/compare_deg_with_pub/PD_",ct,".svg"),
    output = T
  )
  
}

