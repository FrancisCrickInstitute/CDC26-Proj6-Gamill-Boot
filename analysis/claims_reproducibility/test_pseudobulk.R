suppressPackageStartupMessages({library(edgeR);library(limma)})
# Load only the model function, without running the production entry point.
expr <- parse(commandArgs(TRUE)[1])
for(e in expr) if(is.call(e) && identical(e[[1]],as.name('<-')) && identical(e[[2]],as.name('fit_de'))) eval(e)
set.seed(812)
genes <- data.frame(gene_id=paste0('g',1:2000),gene_symbol=paste0('G',1:2000))
m <- data.frame(condition=factor(rep(c('ref','case'),each=12),c('ref','case')),
                age=rep(seq(60,82,2),2))
mu <- matrix(100,nrow=2000,ncol=24);mu[1:10,13:24] <- 800
x <- matrix(rnbinom(length(mu),mu=mu,size=20),nrow=2000,dimnames=list(genes$gene_id,NULL))
r <- fit_de(x,m,'age')$tab
stopifnot(all(r$logFC[1:10]>2),all(r$adj.P.Val[1:10]<.01),all(r$CI_low[1:10]>0))
m$confounded <- as.numeric(m$condition)
bad <- tryCatch(fit_de(x,m,'confounded'),error=function(e)e)
stopifnot(inherits(bad,'error'),grepl('rank deficient',conditionMessage(bad)))
cat('PASS: planted direction, significance, confidence intervals and confounding guard\n')
