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
options(bitmapType = "cairo")

`%!in%` <- Negate('%in%')
options(bitmapType = "cairo")

mm = read.csv("03_PDD_summary.txt", sep = "\t")
mm = mm[which(mm$keep == "True"),]
ct = names(which(table(mm$cell_type) > 10))

res = pbmclapply(
  ct, function(i){
    mm.sub = mm[which(mm$cell_type == i),]
    go = enrichGO(gene = mm.sub$gene,
                  OrgDb = org.Hs.eg.db,
                  keyType = 'SYMBOL',
                  readable = T,
                  ont = "BP",
                  pvalueCutoff = 0.05,
                  qvalueCutoff = 1
    )
    go = go@result
    go = go[!duplicated(go$geneID),]
    # go = go[1:5,] 
    go$cell.type = i
    return(go)
  }, mc.cores = 1
)

res = do.call(rbind, res)
res$disease = "PDD"
res = res[which(res$p.adjust < 0.05),]
write.table(res, "05_pathway_PDD.txt", sep = "\t", row.names = F, quote = F)


#############################
mm = read.csv("03_DLB_summary.txt", sep = "\t")
mm = mm[which(mm$keep == "True"),]

ct = names(which(table(mm$cell_type) > 10))

res = pbmclapply(
  ct, function(i){
    mm.sub = mm[which(mm$cell_type == i),]
    go = enrichGO(gene = mm.sub$gene,
                  OrgDb = org.Hs.eg.db,
                  keyType = 'SYMBOL',
                  readable = T,
                  ont = "BP",
                  pvalueCutoff = 0.05,
                  qvalueCutoff = 1
    )
    go = go@result
    go = go[!duplicated(go$geneID),]
    # go = go[1:5,] 
    go$cell.type = i
    return(go)
  }, mc.cores = 1
)

res = do.call(rbind, res)
res$disease = "DLB"
res = res[which(res$p.adjust < 0.05),]
write.table(res, "05_pathway_DLB.txt", sep = "\t", row.names = F, quote = F)


mm = read.csv("03_ADD_summary.txt", sep = "\t")

res1 = read.csv("05_pathway_DLB.txt", sep = "\t")
res2 = read.csv("05_pathway_PDD.txt", sep = "\t")

res = rbind(res1, res2)
res$type = paste0(res$cell.type, "-", res$disease)

res = res %>%
  group_by(type)  %>%
  slice(1:10)


res$pvalue = -log(res$pvalue)


for (i in 1:nrow(res)) {
  res$GeneRatio[i] = eval(parse(text = res$GeneRatio[i]))
}

res$GeneRatio = as.numeric(res$GeneRatio)


p = ggplot(res, aes(x = Description, y = type)) + 
  geom_point(aes(size = GeneRatio, fill = pvalue), alpha = 0.75, shape = 21) + 
  scale_size_continuous(limits = c(0.000001, 0.5), range = c(1,10), breaks = c(0.1, 0.2, 0.5)) + 
  scale_fill_gradient(low="blue", high="red") +
  scale_y_discrete(labels = label_wrap(50)) +
  theme(axis.text.x = element_text(angle = 90, vjust = 0.5, hjust=1)) 
p

res = dcast(res, type ~ Description, value.var = "pvalue", fill = 0)
rownames(res) = res[,1]
res = res[,-1]
pdf("../20_Figure/pathway/all_pathway.pdf", width = 9, height = 7)
pheatmap::pheatmap(t(res), cluster_cols = F)
dev.off()

#############################

pathway.dlb = read.csv("05_pathway_DLB.txt", sep = "\t")
selected = read.csv("05_DLB_selected.txt", sep = "\t", header = F)
pathway.dlb = pathway.dlb[which(paste0(pathway.dlb$cell.type, pathway.dlb$Description) %in% paste0(selected$V1, selected$V2)),]

pathway.pdd = read.csv("05_pathway_PDD.txt", sep = "\t")
selected = read.csv("05_PDD_selected.txt", sep = "\t", header = F)
pathway.pdd = pathway.pdd[which(paste0(pathway.pdd$cell.type, pathway.pdd$Description) %in% paste0(selected$V1, selected$V2)),]

pathway = rbind(pathway.dlb, pathway.pdd)
pathway = pathway[which(pathway$Description %!in% c("negative regulation of growth","cell growth","developmental cell growth","dendritic spine development","regulation of dendritic spine development","regulation of cell junction assembly","regulation of synapse assembly","cellular response to unfolded protein","chaperone−mediated protein folding","negative regulation of inclusion body assembly","myeloid cell differentiation","chaperone−mediated protein complex assembly","striatum development","neurotransmitter transport","response to toxic substance","response to oxidative stress","learning","regulation of synaptic transmission, glutamatergic","regulation of postsynaptic membrane potential","excitatory postsynaptic potential")),]



pathway$group = paste0(pathway$disease, "-", pathway$cell.type)
pathway$val = -log(pathway$pvalue)

for (i in 1:nrow(pathway)) {
  pathway$GeneRatio[i] = eval(parse(text = pathway$GeneRatio[i]))
}

pathway$GeneRatio = as.numeric(pathway$GeneRatio)

go.data <- clusterProfiler:::get_GO_data(org.Hs.eg.db, "BP", "SYMBOL")
go.data = go.data$PATHID2EXTID
go.data = go.data[unique(pathway$ID)]

p = pathway[!duplicated(pathway$ID),]
rownames(p) = p$ID
names(go.data) = p[names(go.data), "Description"]

library(ggplot2)
library(ComplexHeatmap)
library(igraph)

jaccard_similarity <- function(set1, set2) {
  length(intersect(set1, set2)) / length(union(set1, set2))
}

# Compute Jaccard similarity matrix
pathway_names <- names(go.data)
n <- length(go.data)
jaccard_matrix <- matrix(0, nrow=n, ncol=n, dimnames=list(pathway_names, pathway_names))

for (i in 1:n) {
  for (j in 1:n) {
    jaccard_matrix[i, j] <- jaccard_similarity(go.data[[i]], go.data[[j]])
  }
}

dist_matrix <- as.dist(1 - jaccard_matrix)

# Hierarchical clustering
hc <- hclust(dist_matrix, method = "ward.D2")

# Heatmap visualization
h = Heatmap(jaccard_matrix, name = "Jaccard Similarity", cluster_rows = hc, cluster_columns = hc)
h
row_ordered <- row_order(h)
ordered_pathways_row <- pathway_names[row_ordered]

p = pathway[!duplicated(pathway$ID),]
rownames(p) = p$ID
p$Description
o = p[ordered_pathways_row,"Description"]
pathway$Description = factor(pathway$Description, levels = rev(ordered_pathways_row))

p = ggplot(pathway, aes(x = group, y = Description)) + 
  geom_point(aes(size = GeneRatio, fill = val), alpha = 0.75, shape = 21) + 
  scale_size_continuous(limits = c(0.000001, 0.5), range = c(1,10), breaks = c(0.1, 0.2, 0.5)) + 
  scale_fill_gradient(low="blue", high="red") +
  theme(axis.text.x = element_text(angle = 90, vjust = 0.5, hjust=1))

pathway$Description
p
o
h

ggsave("../20_Figure/Figure2_selected_pathway.pdf", p, width = 8, height = 9)

pdf("../20_Figure/Figure2_pathway_cluster.pdf", width = 7, height = 7)
h
dev.off()
