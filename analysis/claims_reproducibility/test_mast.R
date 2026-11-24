suppressPackageStartupMessages({library(MAST);library(lme4)})
set.seed(8);n<-240;group<-factor(rep(c('low','intermediate'),each=120),levels=c('low','intermediate'));donor<-factor(rep(1:12,each=20));x<-matrix(rpois(20*n,5),20,n);x[1,group=='intermediate']<-x[1,group=='intermediate']+20;rownames(x)<-paste0('g',1:20);colnames(x)<-paste0('c',1:n)
m<-data.frame(test=group,subject=donor,Age=rnorm(n),Sex=factor(rep(c('F','M'),n/2)),total_counts=as.numeric(scale(colSums(x))),cngeneson=rnorm(n),row.names=colnames(x))
s<-FromMatrix(log2(x+1),cData=m,fData=data.frame(primerid=rownames(x),row.names=rownames(x)),check_sanity=FALSE)
th<-thresholdSCRNACountMatrix(assay(s),cutbins=NULL,nbins=10,min_per_bin=30,bin_by='median');assays(s,withDimnames=FALSE)<-list(thresh=th$counts_threshold,tpm=assay(s))
f<-zlm(~test+(1|subject)+Age+Sex+cngeneson+total_counts,s,method='glmer',ebayes=FALSE)
d<-summary(f,doLRT='testintermediate')$datatable
fc<-d[d$primerid=='g1'&d$component=='logFC'&d$contrast=='testintermediate','coef'];stopifnot(length(fc)==1,as.numeric(fc)>0)
cat('PASS archived MAST transform and planted direction\n')
