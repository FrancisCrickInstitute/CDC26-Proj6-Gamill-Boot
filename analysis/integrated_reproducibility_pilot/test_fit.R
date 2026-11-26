Sys.setenv(PILOT_FUNCTIONS_ONLY='1');source(commandArgs(TRUE)[1]);set.seed(31)
x<-matrix(rnbinom(12000,mu=80,size=20),1000,12);x[1:30,7:12]<-x[1:30,7:12]*5;rownames(x)<-paste0('g',1:1000)
m<-data.frame(group=rep(c('Control','case'),each=6));r<-fit(x,m)
stopifnot(median(r$logFC[match(paste0('g',1:30),r$gene)])>1.5,sum(r$adj.P.Val[match(paste0('g',1:30),r$gene)]<.05)>=25)
m$batch<-m$group
stopifnot(inherits(try(fit(x,m,'batch'),silent=TRUE),'try-error'))
cat('PASS: planted effect and confounded design\n')
