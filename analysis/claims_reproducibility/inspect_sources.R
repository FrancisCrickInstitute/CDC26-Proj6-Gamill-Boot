suppressPackageStartupMessages(library(Matrix))
a<-commandArgs(TRUE); root<-a[1]; out<-a[2]; dir.create(out,recursive=TRUE,showWarnings=FALSE)
paths<-c(list.files(file.path(root,'data/GSE287652'),pattern='rds.gz$|RDS.gz$',full.names=TRUE),file.path(root,'data/GSE327289/GSE327289_Vascular_Cells.rds'))
for(p in paths){
 cat('\nINPUT',p,'\n'); obj<-tryCatch(readRDS(p),error=function(e)NULL)
 if(is.null(obj)){tmp<-tempfile(); con<-gzfile(p,'rb'); w<-file(tmp,'wb'); repeat{b<-readBin(con,'raw',1e6);if(!length(b))break;writeBin(b,w)};close(con);close(w);obj<-readRDS(tmp);unlink(tmp)}
 m<-slot(obj,'meta.data');m$cell_id<-rownames(m);write.csv(m,file.path(out,paste0(basename(p),'.metadata.csv')),row.names=FALSE)
 print(dim(m));print(names(m));for(n in names(m)){if(length(unique(m[[n]]))<60)print(table(m[[n]],useNA='ifany'))}
 saveRDS(obj,file.path(out,paste0(basename(p),'.decoded.rds')),compress=FALSE)
 rm(obj);gc()
}
writeLines('complete',file.path(out,'COMPLETE'))
