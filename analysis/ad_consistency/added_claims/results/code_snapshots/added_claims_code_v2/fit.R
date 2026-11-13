# Estimate disease effects within each study using donor or deposited-pool counts.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma)})
fit <- function(x,m,covariates=character()) {
  m$group<-factor(m$group,c('Control','case'))
  if(any(table(m$group)<2)||nrow(m)<6)stop('Need six replicate units total and two per group')
  design<-model.matrix(reformulate(c(covariates,'group')),m)
  if(qr(design)$rank<ncol(design)||nrow(design)-ncol(design)<3)stop('Non-identifiable design or fewer than three residual degrees of freedom')
  y<-DGEList(x);k<-filterByExpr(y,design=design)
  if(sum(k)<100)stop('Fewer than 100 expressed genes')
  y<-calcNormFactors(y[k,,keep.lib.sizes=FALSE]);v<-voom(y,design,plot=FALSE)
  f<-eBayes(lmFit(v,design),robust=TRUE);j<-match('groupcase',colnames(design))
  t<-topTable(f,coef=j,n=Inf,sort.by='none');t$gene<-rownames(t)
  t$SE<-f$stdev.unscaled[,j]*sqrt(f$s2.post)
  t$CI_low<-t$logFC-qt(.975,f$df.total)*t$SE;t$CI_high<-t$logFC+qt(.975,f$df.total)*t$SE
  t$n_case<-sum(m$group=='case');t$n_control<-sum(m$group=='Control');t
}
