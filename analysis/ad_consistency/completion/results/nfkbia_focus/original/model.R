
suppressPackageStartupMessages({library(Matrix);library(edgeR)})
cell_edger<-function(x,m,case,control){
 keep<-m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE];group<-factor(m$diagnosis,levels=c(control,case));if(any(table(group)<3))stop('Fewer than three cells per group')
 x<-x[rowSums(x)>0,,drop=FALSE];design<-model.matrix(~group);y<-DGEList(x);y<-calcNormFactors(y);y<-estimateDisp(y,design);fit<-glmQLFit(y,design);t<-topTags(glmQLFTest(fit,coef=2),n=Inf,sort.by='none')$table
 data.frame(gene=rownames(t),logFC=t$logFC,pval=t$PValue,padj=t$FDR,n_case=sum(group==case),n_control=sum(group==control),n_cells=ncol(x),method='cell-level edgeR QLF; disclosed normalization assumption TMM')
}
a<-commandArgs(TRUE)
if(length(a)>0){
 inp<-a[1];case<-a[2];control<-a[3];out<-a[4]
 x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix')
 rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
 m<-read.csv(file.path(inp,'metadata.csv'))
 stopifnot(ncol(x)==nrow(m),all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
 r<-cell_edger(x,m,case,control)
 write.csv(r,out,row.names=FALSE)
}
