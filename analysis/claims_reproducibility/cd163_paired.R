suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma)})
args <- commandArgs(TRUE); input <- args[1];out <- args[2]
if(dir.exists(out)) stop('Output exists')
dir.create(out,recursive=TRUE);verdicts <- list()
for(name in c('deposited','fable_retained')) {
  meta <- read.csv(file.path(input,paste0(name,'_metadata.csv')))
  genes <- read.csv(file.path(input,paste0(name,'_genes.csv')))$gene
  con <- gzfile(file.path(input,paste0(name,'_counts.mtx.gz')),'rt')
  counts <- as.matrix(readMM(con));close(con);rownames(counts)<-genes
  eligible <- meta$n_cells>=10 & colSums(counts)>0
  eligible_donors <- names(which(table(meta$donor[eligible])==2))
  sel <- eligible & meta$donor %in% eligible_donors
  m <- meta[sel,];z <- counts[,sel,drop=FALSE]
  if(length(eligible_donors)<3) {
    verdicts[[name]] <- data.frame(dataset=name,verdict='untestable',reason='Fewer than 3 paired donors',n_donors=length(eligible_donors))
    next
  }
  m$donor <- factor(m$donor);m$state <- factor(m$state,c('Homeostatic','ARM'))
  design <- model.matrix(~donor+state,m)
  y <- DGEList(counts=z);keep <- filterByExpr(y,group=m$state)
  y <- calcNormFactors(y[keep,,keep.lib.sizes=FALSE]);v <- voom(y,design,plot=FALSE)
  fit <- eBayes(lmFit(v,design),robust=TRUE)
  tab <- topTable(fit,coef='stateARM',number=Inf,sort.by='none');tab$gene<-rownames(tab)
  write.csv(tab,file.path(out,paste0(name,'_all_genes.csv')),row.names=FALSE)
  write.csv(m,file.path(out,paste0(name,'_donors.csv')),row.names=FALSE)
  g<-tab[tab$gene=='CD163',,drop=FALSE]
  if(nrow(g)!=1) {
    verdicts[[name]]<-data.frame(dataset=name,verdict='untestable',reason='CD163 absent or filtered',n_donors=length(eligible_donors));next
  }
  verdicts[[name]]<-data.frame(dataset=name,verdict=if(g$logFC>0) if(g$adj.P.Val<.05 && g$logFC>.1) 'reproduced_paired' else 'direction_only' else if(g$adj.P.Val<.05 && g$logFC<(-.1)) 'contradicted_paired' else 'not_reproduced',
      reason='Deposited subtype labels; paired donor pseudobulk adaptation',n_donors=length(eligible_donors),logFC=g$logFC,FDR=g$adj.P.Val)
}
cols<-unique(unlist(lapply(verdicts,names)))
verdicts<-lapply(verdicts,function(x){for(c in setdiff(cols,names(x))) x[[c]]<-NA;x[,cols]})
write.csv(do.call(rbind,verdicts),file.path(out,'verdicts.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
writeLines('Completed; inspect verdicts for testability',file.path(out,'COMPLETE.txt'))
