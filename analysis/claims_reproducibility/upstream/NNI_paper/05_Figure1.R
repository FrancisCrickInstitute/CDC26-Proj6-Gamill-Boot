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
`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")

rna.data = readRDS("../01_integration/rna_annotated.rds")
rna.data$cell.type = factor(rna.data$cell.type, levels = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell"))
colors = data.frame(
  color = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
            "#ecaecf", "#2ec4b6"),
  cell.type = levels(rna.data$cell.type)
)


p = DimPlot(rna.data, label = T, group.by = "cell.type", raster = T, cols = colors$color,
            repel = F, raster.dpi = c(500,500)) + NoLegend() + ggtitle("Cell type")
p
ggsave("../20_Figure/Figure1_global_umap.pdf", p, width = 7, height = 7)
##############################################################################

slices <- as.numeric(table(rna.data$cell.type))
lbls <- names(table(rna.data$cell.type))
pct <- round(slices/sum(slices)*100)
lbls <- paste0(lbls, "(",pct)
# add percents to labels
lbls <- paste0(lbls,"%",")") # ad % to labels

pdf("../20_Figure/FigureS1_cell_pct_pie.pdf", width = 8, height = 6)
pie(slices, labels = lbls, main="Percentage of Cell Type", col = colors$color)
dev.off()

##############################################################################
colors.disease = data.frame(
  color = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70"),
  cell.type = c("CTRL", "ADD", "DLB", "PDD")
)


plot.data = data.frame(table(rna.data$cell.type, rna.data$sample))
plot.data$Var2 = as.character(plot.data$Var2)
plot.data$Var1 = as.character(plot.data$Var1)

plot.data$ratio = NA

for (i in 1:nrow(plot.data)) {
  plot.data$ratio[i] = plot.data$Freq[i]/sum(plot.data$Freq[which(plot.data$Var2 == plot.data$Var2[i])])
} 

plot.data$disease = str_match(plot.data$Var2, "^(.*)_")[,2]
plot.data$disease = factor(plot.data$disease, levels = c("CTRL", "ADD", "DLB", "PDD"))
table(rna.data$sample)
# plot.data = plot.data[which(plot.data$Var2 %!in% c("PDD_1","PDD_2","PDD_4","DLB_4")),]

plot.list = list()

for (i in 1:length(unique(plot.data$Var1))) {
  
  plot.data.sub  = plot.data[which(plot.data$Var1 == unique(plot.data$Var1)[i]),]
  
  plot.list[[i]] = ggboxplot(plot.data.sub, "disease", "ratio",
                             color = "disease", palette = colors.disease$color,
                             add = "jitter")  + NoLegend() + ggtitle(unique(plot.data$Var1)[i])
}
plot.list[[8]] =  plot.list[[8]] + ylim(c(0,0.03))
p = cowplot::plot_grid(plotlist = plot.list, ncol = 4)

pdf("../20_Figure/FigureS2_pct_disease.pdf",width = 12, height = 7)
p
dev.off()

my_comparisons <- list( c("ADD", "CTRL"), c("ADD", "CTRL"), c("DLB", "CTRL"), c("PDD", "CTRL"))

pdf("../20_Figure/Figure1_microglia.pdf",width = 5, height = 5)
plot.list[[6]] +
  stat_compare_means(comparisons = my_comparisons) 
dev.off()

##############################################################################
rna.data = SetIdent(rna.data, value = "cell.type")
mm = FindAllMarkers(rna.data, logfc.threshold = 0.5, recorrect_umi = FALSE)
mm = mm[which(mm$p_val_adj < 0.05),]
write.table(mm, "../20_Figure/cell_type_deg.txt", sep = "\t", quote = F, row.names = F)

mm %>%
  group_by(cluster) %>%
  dplyr::filter(avg_log2FC > 1) %>%
  slice_head(n = 2) %>%
  ungroup() -> top10


p = DotPlot(object = rna.sub, features = c("SYT1", top10$gene)) + 
  theme(axis.text.x = element_text(angle = 90, vjust = 0.5, hjust=1)) + xlab("") + ylab("") 

ggsave("../20_Figure/Figure1_global_marker.pdf", p, width = 8, height = 6)

##############################################################################
rna.data$group = str_match(rna.data$sample, "^(.*)_")[,2]
rna.data$group = factor(rna.data$group, levels = c("CTRL", "ADD", "DLB", "PDD"))
p = DimPlot(rna.data, label = T, split.by = "group", group.by = "cell.type", ncol = 2, repel = T, cols = colors$color, label.size = 3) + NoLegend() + ggtitle("Cell Type")

p
ggsave("../20_Figure/global_umap_disease.pdf", p, width = 12, height = 12)

########################################################################
colors.disease = data.frame(
  color = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70"),
  cell.type = c("CTRL", "ADD", "DLB", "PDD")
)


plot.data = data.frame(table(rna.data$cell.type, rna.data$sample))
plot.data$Var2 = as.character(plot.data$Var2)
plot.data$Var1 = as.character(plot.data$Var1)

plot.data$ratio = NA

for (i in 1:nrow(plot.data)) {
  plot.data$ratio[i] = plot.data$Freq[i]/sum(plot.data$Freq[which(plot.data$Var2 == plot.data$Var2[i])])
} 

plot.data$disease = str_match(plot.data$Var2, "^(.*)_")[,2]
plot.data$disease = factor(plot.data$disease, levels = c("CTRL", "ADD", "DLB", "PDD"))
plot.data = plot.data[which(plot.data$Var2 %!in% c("PDD_1","PDD_2","PDD_4","DLB_4")),]
plot.data = dcast(plot.data, Var1 ~ Var2, value.var = "ratio")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]
library(ggbiplot)

pc <- prcomp(t(plot.data),
             center = T,
             scale. = F)
plot.data = data.frame(PC1 = pc$x[,1], PC2 = pc$x[,2], disease = str_match(colnames(plot.data), "^(.*)_")[,2])
plot.data$disease = factor(plot.data$disease, levels = c("CTRL", "ADD", "DLB", "PDD"))

p = ggplot(plot.data, aes(x=PC1, y=PC2, color=disease)) + 
  geom_point(size=6) + scale_color_manual(values=colors.disease$color)
p
ggsave("../20_Figure/Figure1_pca_pct.pdf", width = 5, height = 4.2)

########################################################################
colors.disease = data.frame(
  color = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70"),
  cell.type = c("CTRL", "ADD", "DLB", "PDD")
)


plot.data = data.frame(table(rna.data$cell.type, rna.data$sample))
plot.data$Var2 = as.character(plot.data$Var2)
plot.data$Var1 = as.character(plot.data$Var1)

plot.data$ratio = NA

for (i in 1:nrow(plot.data)) {
  plot.data$ratio[i] = plot.data$Freq[i]/sum(plot.data$Freq[which(plot.data$Var2 == plot.data$Var2[i])])
} 

plot.data$disease = str_match(plot.data$Var2, "^(.*)_")[,2]
plot.data$disease = factor(plot.data$disease, levels = c("CTRL", "ADD", "DLB", "PDD"))
plot.data = plot.data[which(plot.data$Var2 %!in% c("PDD_1","PDD_2","PDD_4","DLB_4")),]
plot.data = dcast(plot.data, Var1 ~ Var2, value.var = "ratio")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]

col.anno = data.frame(disease = str_match(colnames(plot.data), "(^.*)_")[,2], row.names = colnames(plot.data))

disease.col = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70")
names(disease.col) = c("CTRL", "ADD", "DLB", "PDD")

col.anno.col = list(
  disease = disease.col
)
pdf("../20_Figure/Figure1_cell_pct_pheatmap.pdf", width = 7, height = 3)
pheatmap::pheatmap(plot.data, annotation_col = col.anno, annotation_colors = col.anno.col)
dev.off()
########################################################################
library(lisi)


combinations = data.frame(
  group1 = c("CTRL", "CTRL", "CTRL", "ADD", "ADD", "DLB"),
  group2 = c("ADD", "DLB", "PDD", "DLB", "PDD", "PDD")
)

score = pbmclapply(
  1:nrow(combinations), function(j){
    rna = subset(rna.data, group %in% combinations[j,])
    rna = FindNeighbors(rna, dims = 1:20)
    res = pbmclapply(1:ncol(rna), function(i){
      sum(rna$group[rna@graphs[["RNA_nn"]][i,] > 0] == combinations[j,1])
    }, mc.cores = 30)
    res = unlist(res)
    res = data.frame(cell = Cells(rna), cell.type = rna$cell.type, res = res)
    res$group1 = combinations[j,1]
    res$group2 = combinations[j,2]
    return(res)
  }
)
score = do.call(rbind, score)

saveRDS(score, "cell_level_similarity.rds")



########################################################################
library(lisi)


combinations = data.frame(
  group1 = c("CTRL", "CTRL", "CTRL", "ADD", "ADD", "DLB"),
  group2 = c("ADD", "DLB", "PDD", "DLB", "PDD", "PDD")
)

score = pbmclapply(
  1:nrow(combinations), function(j){
    rna = subset(rna.data, group %in% combinations[j,])
    rna = FindNeighbors(rna, dims = 1:20)
    res = res = compute_lisi(rna@reductions$pca@cell.embeddings, rna@meta.data, c('group'))
    res = data.frame(cell = Cells(rna), cell.type = rna$cell.type, res = 2 - res[,1])
    res$group1 = combinations[j,1]
    res$group2 = combinations[j,2]
    return(res)
  }, mc.cores = 10
)
score = do.call(rbind, score)

saveRDS(score, "cell_level_lisi.rds")

