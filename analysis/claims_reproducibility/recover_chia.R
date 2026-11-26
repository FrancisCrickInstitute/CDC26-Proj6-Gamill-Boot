a<-commandArgs(TRUE);r<-a[1];out<-file.path(r,'claim_panel/GSE303823_methods');cl<-read.csv(file.path(r,'scripts/claims.csv'));cl<-cl[cl$study=='GSE303823',]
files<-list.files(out,pattern='_de.csv.gz$',full.names=TRUE);stopifnot(length(files)==18)
all<-lapply(files,function(f){d<-read.csv(gzfile(f));stopifnot(nrow(d)>100,all(c('gene','logFC','pval','padj')%in%names(d)));c<-cl[cl$cell_type==d$cell_type[1]&cl$comparison==d$comparison[1],];merge(c,d,by=c('gene','cell_type','comparison'),all.x=TRUE)})
write.csv(data.table::rbindlist(all,fill=TRUE),file.path(out,'claim_estimates.csv'),row.names=FALSE);writeLines('complete; recovered assembly from 18 verified full DE tables',file.path(out,'COMPLETE'))
