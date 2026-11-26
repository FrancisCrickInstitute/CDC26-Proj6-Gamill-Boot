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

`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")

mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"

table(mm$disease)

mm$group = paste0(mm$disease, "-",mm$cell_type)
plot.data = data.frame(table(mm$group, mm$type))
a = data.frame(table(mm$group))
a = a[order(a$Freq),]

plot.data$disease = str_match(plot.data$Var1, "^(.*)-")[,2]
plot.data$cell.type = str_match(plot.data$Var1, "-(.*)$")[,2]

plot.data.pos = plot.data[which(plot.data$Var2 == "positive"),]
plot.data.pos = dcast(plot.data.pos, cell.type ~ disease, value.var = "Freq", fill = 0)
rownames(plot.data.pos) = plot.data.pos[,1]
plot.data.pos = plot.data.pos[,-1]

plot.data.neg = plot.data[which(plot.data$Var2 == "negative"),]
plot.data.neg = dcast(plot.data.neg, cell.type ~ disease, value.var = "Freq", fill = 0)
rownames(plot.data.neg) = plot.data.neg[,1]
plot.data.neg = plot.data.neg[,-1]


library(ComplexHeatmap)
library(circlize)

ha1 = HeatmapAnnotation(bar1 = anno_barplot(as.numeric(colSums(plot.data.neg)), ylim = c(0,400)))
ha2 = HeatmapAnnotation(bar2 = anno_barplot(as.numeric(colSums(plot.data.pos)), ylim = c(0,400)))
rowAnnotation = rowAnnotation(bar3 = anno_barplot(as.numeric(rowSums(plot.data.neg+plot.data.pos)), ylim = c(0,700)))


col_fun = colorRamp2(c(0,100), c("#eeeeee", "#f44336"))

ht1 = Heatmap(as.matrix(plot.data.neg), name = "DEG(pos)", cluster_rows = F, cluster_columns = F, col = col_fun, top_annotation = ha1,
              left_annotation = rowAnnotation)
ht2 = Heatmap(as.matrix(plot.data.pos), name = "DEG(neg)", cluster_rows = F, cluster_columns = F, col = col_fun, top_annotation = ha2)
ht_list = ht1 + ht2 
pdf("../20_Figure/Figure2/Figure1_DEG_pos_neg.pdf", width = 8, height = 7)
draw(ht_list)
dev.off()


############################################################
library(VennDiagram)

mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"

mm$group = paste0(mm$gene, "-",mm$cell_type, "-",mm$type)

set1 = mm$group[which(mm$disease == "ADD")]
set2 = mm$group[which(mm$disease == "DLB")]
set3 = mm$group[which(mm$disease == "PDD")]

venn.diagram(
  x = list(set1, set2, set3), imagetype = "svg", fill = c("#8CDCDA", "#B1D877", "#F16A70"),
  category.names = c("ADD" , "DLB " , "PDD"), width = 5, height = 5, resolution = 300,
  filename = "../20_Figure/Figure2/Figure1_deg_all_venn.svg",
  output = T
)

############################################################
mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"

mm$group = paste0(mm$disease, "-", mm$cell_type)

mm.sub = mm[which(mm$gene %in% names(sort(-table(mm$gene))[1:30])),]
plot.data = dcast(group ~ gene, data = mm.sub, value.var = "avg_log2FC", fill = 0)
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]

ht = Heatmap(t(plot.data))
draw(ht)
genes = colnames(plot.data)[row_order(ht)]


pos = as.numeric(apply(t(plot.data)[genes,], 1, function(i){
  length(which(i > 0))
}))
neg = as.numeric(apply(t(plot.data)[genes,], 1, function(i){
  length(which(i < 0))
}))
rowAnno = rowAnnotation(bar3 = anno_barplot(cbind(pos, neg), 
                                            gp = gpar(fill = c("#f44336","#3f51b5"), col = c("white","white"))))

col_fun = colorRamp2(c(-2, 0, 2), c("#3f51b5", "#eeeeee", "#f44336"))
plot.data.ADD = plot.data[grep("ADD", rownames(plot.data)),]
plot.data.ADD = t(plot.data.ADD)
colnames(plot.data.ADD) = str_match(colnames(plot.data.ADD), "-(.*$)")[,2]
ht1 = Heatmap(plot.data.ADD[genes,], name = "ADD", col = col_fun, cluster_rows = F, show_row_names=F, column_names_gp = gpar(fontsize = 8))

plot.data.DLB = plot.data[grep("DLB", rownames(plot.data)),]
plot.data.DLB = t(plot.data.DLB)
colnames(plot.data.DLB) = str_match(colnames(plot.data.DLB), "-(.*$)")[,2]
ht2 = Heatmap(plot.data.DLB[genes,], name = "DLB", col = col_fun, cluster_rows = F, column_names_gp = gpar(fontsize = 8))


plot.data.PDD = plot.data[grep("PDD", rownames(plot.data)),]
plot.data.PDD = t(plot.data.PDD)
colnames(plot.data.PDD) = str_match(colnames(plot.data.PDD), "-(.*$)")[,2]
ht3 = Heatmap(plot.data.PDD[genes,], name = "PDD", col = col_fun, cluster_rows = F, right_annotation = rowAnno,
              row_names_side = "right", row_names_gp = gpar(fontsize = 8), column_names_gp = gpar(fontsize = 8))

pdf("../20_Figure/Figure2/Figure2_common_deg.pdf", width = 7, height = 7)
draw(ht1 + ht2 + ht3)
dev.off()

############################################################
library(VennDiagram)
mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"


mm$group = paste0(mm$gene, "-",mm$cell_type, "-",mm$type)

ct = unique(mm$cell_type)


pbmclapply(
  ct, function(cc) {
    mm.sub = mm[which(mm$cell_type == cc),]
    cc = sub("\\/", "_", cc)
    venn.diagram(
      x = list(mm.sub$group[which(mm.sub$disease == "ADD")], 
               mm.sub$group[which(mm.sub$disease == "DLB")], 
               mm.sub$group[which(mm.sub$disease == "PDD")]),
      category.names = c("ADD", "DLB" , "PDD"), 
      fill = c("#8CDCDA", "#B1D877", "#F16A70"),  width = 5, height = 5, resolution = 300,
      filename = paste0("../20_Figure//deg_overlap/", cc, ".svg"),imagetype = "svg"
    )
  }
)

############################################################
mm$group = paste0(mm$disease, "-", mm$cell_type)
mm = mm[which(mm$gene %in% names(which(table(mm$gene) > 1))),]
mm$avg_log2FC
plot.data = dcast(mm, gene ~ group, value.var = "avg_log2FC", fill = 0)
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]

# plot.data =plot.data[,which(colSums(plot.data) > 0)]
# plot.data =plot.data[which(rowSums(plot.data) > 0),]

pdf("../20_Figure/Figure2/share_gene.pdf", width = 40, height = 6)
pheatmap(t(plot.data), show_rownames = T,  
         color = colorRampPalette(c("navy", "white", "red"))(10),
         breaks = seq(-3,3,length=10))
dev.off()
##########################################
rna.data = readRDS("../01_integration/rna_annotated.rds")

mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"


mm$group = paste0(mm$disease, "-", mm$cell_type)


combinations = expand.grid(1:length(unique(mm$group)), 1:length(unique(mm$group)))
# combinations = combinations[combinations$Var1 < combinations$Var2, , drop = FALSE]
combinations$Var1 = unique(mm$group)[combinations$Var1]
combinations$Var2 = unique(mm$group)[combinations$Var2]


res = pbmclapply(
  1:nrow(combinations), function(i){
    gene1 = mm$gene[which(mm$group == combinations$Var1[i])]
    gene2 = mm$gene[which(mm$group == combinations$Var2[i])]
    
    a = length(intersect(gene1, gene2)) 
    b = length(unique(c(gene1, gene2)))
    return(a/b)
  }
)
combinations$or = unlist(res)
combinations$or[which(combinations$Var1 == combinations$Var2)] = NA

plot.data = dcast(combinations, Var1 ~ Var2, value.var = "or")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]



disease.col = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70")
names(disease.col) = c("CTRL", "ADD", "DLB", "PDD")

cell.type.col = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
                  "#ecaecf", "#2ec4b6")
names(cell.type.col) = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell")

row.anno = data.frame(disease = str_match(rownames(plot.data), "^(.*)-")[,2],
                      cell.type = str_match(rownames(plot.data), "-(.*$)")[,2],
                      row.names = rownames(plot.data))

row.anno.col = list(
  disease = disease.col, cell.type = cell.type.col
)
breaksList = seq(0, 0.5, length = 9)

pdf("../20_Figure/Figure2/deg_shared_or.pdf", width = 14, height = 10)
pheatmap::pheatmap(plot.data, annotation_row = row.anno, annotation_colors = row.anno.col,
                   color=rev(brewer.pal(n = 9, name = "RdYlBu")), breaks = breaksList, 
                   display_numbers = T, number_color = "white"
)
dev.off()


##########################################
mm = read.csv("03_ADD_summary.txt", sep = "\t")
mm$disease = "ADD"
mm = mm[which(mm$keep == "True"),]

rna.data = readRDS("../01_integration/rna_annotated.rds")

rna.data$type = paste0(rna.data$cell.type, "--", rna.data$sample)
DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
rna.avg = AverageExpression(rna.data, group.by = "type")
rna.avg = rna.avg$RNA

rna.avg = melt(rna.avg)
rna.avg$gene = rna.avg$Var1

rna.avg$cell.type = str_match(rna.avg$Var2, "^(.*)--")[,2]
rna.avg$sample = str_match(rna.avg$Var2, "--(.*)$")[,2]
rna.avg = rna.avg[paste0(rna.avg$gene, rna.avg$cell.type) %in% paste0(mm$gene, mm$cell_type),]

rna.avg$gene.ct = paste0(rna.avg$gene, "--",rna.avg$cell.type)


plot.data = dcast(rna.avg, sample ~ gene.ct, value.var = "value")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]


plot.data = plot.data[grep("ADD|CTRL", rownames(plot.data)),]
plot.data = log(plot.data + 1)

col.anno = data.frame(
  cell.type = str_match(colnames(plot.data), "--(.*)$")[,2],
  row.names = colnames(plot.data)
)


cell.type.col = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
                  "#ecaecf", "#2ec4b6")
names(cell.type.col) = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell")

colors = list(
  cell.type = cell.type.col
)


pdf("../20_Figure/Figure2_ADD_DEG.pdf", width = 7, height = 4)
pheatmap::pheatmap(plot.data, scale = "column", annotation_col = col.anno, annotation_colors = colors, show_colnames = F)
dev.off()

##########################################
mm = read.csv("03_DLB_summary.txt", sep = "\t")
mm$disease = "DLB"
mm = mm[which(mm$keep == "True"),]

rna.data$type = paste0(rna.data$cell.type, "--", rna.data$sample)
DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
rna.avg = AverageExpression(rna.data, group.by = "type")
rna.avg = rna.avg$RNA

rna.avg = melt(rna.avg)
rna.avg$gene = rna.avg$Var1

rna.avg$cell.type = str_match(rna.avg$Var2, "^(.*)--")[,2]
rna.avg$sample = str_match(rna.avg$Var2, "--(.*)$")[,2]
rna.avg = rna.avg[paste0(rna.avg$gene, rna.avg$cell.type) %in% paste0(mm$gene, mm$cell_type),]

rna.avg$gene.ct = paste0(rna.avg$gene, "--",rna.avg$cell.type)


plot.data = dcast(rna.avg, sample ~ gene.ct, value.var = "value")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]


plot.data = plot.data[grep("DLB|CTRL", rownames(plot.data)),]
plot.data = log(plot.data + 1)

col.anno = data.frame(
  cell.type = str_match(colnames(plot.data), "--(.*)$")[,2],
  row.names = colnames(plot.data)
)


cell.type.col = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
                  "#ecaecf", "#2ec4b6")
names(cell.type.col) = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell")

colors = list(
  cell.type = cell.type.col
)


pdf("../20_Figure/Figure2_DLB_DEG.pdf", width = 9, height = 4)
pheatmap::pheatmap(plot.data, scale = "column", annotation_col = col.anno, annotation_colors = colors, show_colnames = F)
dev.off()


##########################################
mm = read.csv("03_PDD_summary.txt", sep = "\t")
mm$disease = "PDD"
mm = mm[which(mm$keep == "True"),]


rna.data$type = paste0(rna.data$cell.type, "--", rna.data$sample)
DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
rna.avg = AverageExpression(rna.data, group.by = "type")
rna.avg = rna.avg$RNA

rna.avg = melt(rna.avg)
rna.avg$gene = rna.avg$Var1

rna.avg$cell.type = str_match(rna.avg$Var2, "^(.*)--")[,2]
rna.avg$sample = str_match(rna.avg$Var2, "--(.*)$")[,2]
rna.avg = rna.avg[paste0(rna.avg$gene, rna.avg$cell.type) %in% paste0(mm$gene, mm$cell_type),]

rna.avg$gene.ct = paste0(rna.avg$gene, "--",rna.avg$cell.type)


plot.data = dcast(rna.avg, sample ~ gene.ct, value.var = "value")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]


plot.data = plot.data[grep("PDD|CTRL", rownames(plot.data)),]
plot.data = log(plot.data + 1)

col.anno = data.frame(
  cell.type = str_match(colnames(plot.data), "--(.*)$")[,2],
  row.names = colnames(plot.data)
)


cell.type.col = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
                  "#ecaecf", "#2ec4b6")
names(cell.type.col) = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell")

colors = list(
  cell.type = cell.type.col
)


pdf("../20_Figure/Figure2_PDD_DEG.pdf", width = 9, height = 4)
pheatmap::pheatmap(plot.data, scale = "column", annotation_col = col.anno, annotation_colors = colors, show_colnames = F)
dev.off()



##########################################
mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")

mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]


rna.data$type = paste0(rna.data$cell.type, "--", rna.data$sample)
DefaultAssay(rna.data) = "RNA"
rna.data = NormalizeData(rna.data)
rna.avg = AverageExpression(rna.data, group.by = "type")
rna.avg = rna.avg$RNA

rna.avg = melt(rna.avg)
rna.avg$gene = rna.avg$Var1

rna.avg$cell.type = str_match(rna.avg$Var2, "^(.*)--")[,2]
rna.avg$sample = str_match(rna.avg$Var2, "--(.*)$")[,2]
rna.avg = rna.avg[paste0(rna.avg$gene, rna.avg$cell.type) %in% paste0(mm$gene, mm$cell_type),]

rna.avg$gene.ct = paste0(rna.avg$gene, "--",rna.avg$cell.type)


plot.data = dcast(rna.avg, sample ~ gene.ct, value.var = "value")
rownames(plot.data) = plot.data[,1]
plot.data = plot.data[,-1]


# plot.data = plot.data[grep("PDD|CTRL", rownames(plot.data)),]
plot.data = log(plot.data + 1)

col.anno = data.frame(
  cell.type = str_match(colnames(plot.data), "--(.*)$")[,2],
  row.names = colnames(plot.data)
)


cell.type.col = c("#c0b1a5", "#f3de2c", "#5fa8d3", "#ff7d00", "#57cc99", "#e32365", 
                  "#ecaecf", "#2ec4b6")
names(cell.type.col) = c("Excitatory neuron","Inhibitory neuron","OPC","Oligodendrocyte","Astrocyte","Microglia","Endothelial cell","Ependymal cell")

colors = list(
  cell.type = cell.type.col
)


pdf("../20_Figure/Figure2_ALL_DEG.pdf", width = 9, height = 4)
pheatmap::pheatmap(plot.data, scale = "column", annotation_col = col.anno, annotation_colors = colors, show_colnames = F)
dev.off()



############################################################
library(VennDiagram)

mm1 = read.csv("03_ADD_summary.txt", sep = "\t")
mm1$disease = "ADD"
mm2 = read.csv("03_DLB_summary.txt", sep = "\t")
mm2$disease = "DLB"
mm3 = read.csv("03_PDD_summary.txt", sep = "\t")
mm3$disease = "PDD"


mm = rbind(mm1, mm2, mm3)
mm = mm[which(mm$keep == "True"),]
mm$type = "positive"
mm$type[which(mm$avg_log2FC < 0)] = "negative"

mm = mm[which(mm$gene %in% names(which(table(mm$gene)>1))),]


a = lapply(unique(mm$gene), function(g) {
  paste0(unique(mm$type[which(mm$gene == g)]), collapse = ",")
})
a = unlist(a)


####################################################
rna.data = readRDS("../01_integration/rna_annotated.rds")


unique(rna.data$cell.type)

rna = subset(rna.data, cell.type %in% c("Astrocyte", "Microglia"))
pdf("../20_Figure/FigureS/APOE.pdf", width = 7, height = 4.5)
VlnPlot(rna, "APOE", split.by = "group", pt.size = 0, group.by = "cell.type",
        cols = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70"))
dev.off()


rna = subset(rna.data, cell.type %in% c("Microglia"))

DefaultAssay(rna) = "RNA"
rna = NormalizeData(rna)

phagocytosis_genes <- list(
  Receptors = c("FCGR1", "FCGR2A", "FCGR3A", "FCGR3B", 
                "CR1", "ITGAM", "ITGB2", 
                "MARCO", "CD36", "MSR1", "SCARB1", 
                "TLR2", "TLR4", "TLR6", 
                "CLEC7A", "CLEC4E", "CD209", "CD14", "SIGLEC1"),
  
  Actin_Cytoskeleton_Regulation = c("RAC1", "CDC42", "RHOA", "RHOG",
                                    "ACTB", "WAS", "NCK1", "VAV1", "ARPC1B",
                                    "MYO1F", "TUBB", "DYNLL1"),
  
  Phagosome_Formation_Maturation = c("LAMP1", "LAMP2", "CTSD", "CTSB", "CTSL",
                                     "CYBB", "NCF1", "NCF2", "NCF4",
                                     "TSG101", "VPS4A", "CHMP2A"),
  
  Inflammatory_Signaling = c("IL1B", "TNF", "IL6", "CSF1", 
                             "IL10", "TGFB1", "PPARG",
                             "CCL2", "CCL3", "CCL5", "CXCL8"),
  
  Efferocytosis = c("AXL", "MERTK", "TYRO3", "TIMD4", "ITGB3",
                    "PTX3", "LGALS3", "ANXA1"),
  
  Lipid_Metabolism = c("ABCA1", "NPC1", "LPL",
                       "PPARG", "CD36", "FABP4"),
  
  ROS_Production = c("CYBB", "CYBA", "NCF1", "NCF2", "NOX1",
                     "SOD1", "GPX1", "CAT")
)
rna = AddModuleScore(
  object = rna,
  features = list(phagocytosis_genes$ROS_Production),
  ctrl = 50,
  name = "Phagocytosis",
  seed = 1
)

plot.data = data.frame(score = rna$Phagocytosis1, sample = rna$sample)

plot.data = plot.data %>% group_by(sample) %>% summarise_at("score", mean, na.rm = TRUE)
plot.data$group = str_match(plot.data$sample, "^(.*)_")[,2]

plot.data$group = factor(plot.data$group, levels = c("CTRL", "ADD", "DLB", "PDD"))

ggboxplot(plot.data, x = "group", y = "score",
          add = "jitter", 
          fill = "group")+
  scale_fill_manual(values = c("#4D4D4D", "#8CDCDA", "#B1D877", "#F16A70"))+
  stat_compare_means(comparisons = list(c("ADD", "CTRL"), c("DLB", "CTRL"), c("PDD", "CTRL")), 
                     method = "wilcox.test")


