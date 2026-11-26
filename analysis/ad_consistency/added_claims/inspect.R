suppressPackageStartupMessages({library(SeuratObject);library(jsonlite)})
a<-commandArgs(TRUE);out<-a[1];paths<-a[-1];reports<-list()
for(p in paths){
 z<-readRDS(p);m<-slot(z,'meta.data');nm<-basename(p)
 reports[[nm]]<-list(cells=nrow(m),assays=names(slot(z,'assays')),columns=names(m),values=lapply(m,function(v){u<-unique(as.character(v));if(length(u)<=80)u else paste('unique values:',length(u))}),identities=head(as.character(slot(z,'active.ident')),20),cell_ids=head(rownames(m),5))
 write.csv(m,gzfile(file.path(out,paste0(nm,'.metadata.csv.gz'))),row.names=TRUE)
 rm(z);gc()
}
write_json(reports,file.path(out,'inspection.json'),pretty=TRUE,auto_unbox=TRUE)
