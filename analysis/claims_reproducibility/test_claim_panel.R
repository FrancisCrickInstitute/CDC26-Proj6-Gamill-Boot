Sys.setenv(CLAIMS_FUNCTIONS_ONLY='1');source(commandArgs(TRUE)[1]);set.seed(16)
m<-data.frame(donor_id=rep(paste0('d',1:12),each=25),diagnosis=rep(rep(c('Control','AD'),each=6),each=25),age=rep(55:66,each=25),sex=rep(rep(c('F','M'),6),each=25))
x<-matrix(rnbinom(300*300,mu=10,size=5),300,300);rownames(x)<-paste0('g',1:300);x[1,m$diagnosis=='AD']<-x[1,m$diagnosis=='AD']+100
r<-pb_fit(Matrix(x,sparse=TRUE),m,'AD','Control');stopifnot(r$logFC[r$gene=='g1']>2,r$padj[r$gene=='g1']<.001)
e<-cell_edger(Matrix(x,sparse=TRUE),m,'AD','Control');stopifnot(e$logFC[e$gene=='g1']>2,e$padj[e$gene=='g1']<.001)
stopifnot(inherits(try(pb_fit(Matrix(x,sparse=TRUE),m,'wrong','Control'),silent=TRUE),'try-error'))
m$sex<-m$diagnosis;stopifnot(inherits(try(pb_fit(Matrix(x,sparse=TRUE),m,'AD','Control','sex'),silent=TRUE),'try-error'))
cat('PASS planted signal, wrong label, and confounded covariate tests\n')
