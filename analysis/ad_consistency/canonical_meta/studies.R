# Fit each study separately using the verified canonical donor/pool counts.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma);library(jsonlite)})
a<-commandArgs(TRUE);input<-a[1];code<-a[2];out<-a[3]
source(file.path(code,'fit.R'));stopifnot(!dir.exists(out));dir.create(out,recursive=TRUE);dir.create(file.path(out,'de'))
m<-read.csv(file.path(input,'metadata.csv'));g<-read.csv(file.path(input,'genes.csv'))
x<-as(readMM(gzfile(file.path(input,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-g$gene
cases<-c('AD','EOAD','DSAD','Preclinical AD neuropathology')
targets<-read.csv(file.path(code,'targets.csv'));statuses<-list();inclusions<-list();i<-0
for(cell in unique(targets$cell_type))for(study in sort(unique(m$study))){
 i<-i+1;id<-sprintf('%03d',i);reason<-''
 ix<-which(m$cell_type==cell&m$study==study&m$n_cells>=20&m$diagnosis%in%c(cases,'Control'))
 d<-m[ix,,drop=FALSE];d$matrix_index<-ix
 r<-tryCatch({
  d$group<-ifelse(d$diagnosis=='Control','Control','case');d$stratum<-d$brain_region
  supported<-names(which(tapply(d$group,d$stratum,function(z)length(unique(z)))==2))
  d<-d[d$stratum%in%supported,,drop=FALSE]
  if(!nrow(d))stop('No supported region with both case and control')
  if(anyDuplicated(d$donor_id))stop('Repeated donors across regions require repeated-measures model')
  d$stratum<-factor(d$stratum);covs<-if(nlevels(d$stratum)>1)'stratum'else character()
  measured<-g[[paste0('present_',study)]]%in%c(TRUE,'True','TRUE',1)
  fit(x[measured,d$matrix_index,drop=FALSE],d,covs)
 },error=function(e){reason<<-conditionMessage(e);NULL})
 statuses[[i]]<-data.frame(id,cell_type=cell,study,state=if(is.null(r))'untestable'else'complete',reason,n_case=sum(d$diagnosis%in%cases),n_control=sum(d$diagnosis=='Control'),n_cells=sum(d$n_cells))
 if(!is.null(r)){
  write.csv(r,gzfile(file.path(out,'de',paste0(id,'.csv.gz'))),row.names=FALSE)
  d$id<-id;inclusions[[length(inclusions)+1]]<-d
 }
 write.csv(do.call(rbind,statuses),file.path(out,'status.csv'),row.names=FALSE)
 cat(cell,study,tail(statuses,1)[[1]]$state,reason,'\n');flush.console()
}
write.csv(do.call(rbind,inclusions),file.path(out,'inclusions.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
write_json(list(cases=cases,complete=TRUE,unit='donor/pool',model='within-study TMM/limma-voom; region adjusted where identifiable',input=input),file.path(out,'COMPLETE.json'),pretty=TRUE)
