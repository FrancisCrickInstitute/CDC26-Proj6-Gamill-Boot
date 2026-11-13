# One study per process. Estimate AD effects on all measured expressed genes.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma);library(jsonlite)})
a<-commandArgs(TRUE);code<-a[1];inp<-a[2];out<-a[3];study<-a[4];case<-a[5]
source(file.path(code,'fit.R'))
stopifnot(file.exists(file.path(inp,'COMPLETE.json')),!dir.exists(out));dir.create(out,recursive=TRUE);dir.create(file.path(out,'de'))
m<-read.csv(file.path(inp,'metadata.csv'),stringsAsFactors=FALSE)
g<-read.csv(file.path(inp,'genes.csv'),stringsAsFactors=FALSE)
x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-g$gene
measured<-g[[paste0('present_',study)]]%in%c(TRUE,'True','TRUE',1)
x<-x[measured,,drop=FALSE]
statuses<-list();inclusions<-list();counter<-0
for(cell in c('Microglia','Oligodendrocyte','Endothelial cell','Capillary EC')){
 ix<-which(m$study==study&m$cell_type==cell&m$diagnosis%in%c(case,'Control'))
 regions<-unique(m$brain_region[ix]);if(!length(regions))regions<-'unavailable'
 for(region in regions)for(model in c('unadjusted','age_sex')){
  counter<-counter+1;id<-sprintf('%03d',counter);reason<-''
  keep<-ix[m$brain_region[ix]==region&m$n_cells[ix]>=20]
  d<-m[keep,,drop=FALSE];z<-x[,keep,drop=FALSE]
  d$group<-ifelse(d$diagnosis==case,'case','Control');covs<-character()
  result<-tryCatch({
   if(model=='age_sex'){
    d$age<-suppressWarnings(as.numeric(d$age));d$sex[!d$sex%in%c('M','F')]<-NA
    cc<-complete.cases(d[,c('age','sex')]);d<-d[cc,,drop=FALSE];z<-z[,cc,drop=FALSE]
    if(length(unique(d$sex))<2||length(unique(d$age))<2)stop('Age or sex missing or constant; no automatic covariate removal')
    d$sex<-factor(d$sex);covs<-c('age','sex')
   }
   r<-fit(z,d,covs)
   if(model=='age_sex'){
    base<-fit(z,d);j<-match(r$gene,base$gene)
    r$matched_baseline_logFC<-base$logFC[j];r$matched_baseline_FDR<-base$adj.P.Val[j]
   }
   r
  },error=function(e){reason<<-conditionMessage(e);NULL})
  stat<-data.frame(study,contrast=paste(case,'vs Control'),cell_type=cell,region,model,id,state=if(is.null(result))'untestable'else'complete',reason,n_case=sum(d$group=='case'),n_control=sum(d$group=='Control'),n_cells=sum(d$n_cells),unit=if(any(d$donor_pooled%in%c(TRUE,'True','TRUE')))'deposited donor pool'else'donor')
  statuses[[counter]]<-stat
  if(!is.null(result)){
   for(k in c('study','cell_type','region','model','unit'))result[[k]]<-stat[[k]]
   write.csv(result,gzfile(file.path(out,'de',paste0(id,'.csv.gz'))),row.names=FALSE)
   d$id<-id;inclusions[[length(inclusions)+1]]<-d
  }
  write.csv(do.call(rbind,statuses),file.path(out,'status.csv'),row.names=FALSE)
  cat(study,cell,region,model,stat$state,reason,'\n');flush.console()
 }
}
if(length(inclusions))write.csv(do.call(rbind,inclusions),file.path(out,'inclusions.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
write_json(list(study=study,contrast=paste(case,'vs Control'),scope='within-study donor/pool effects; full approved integrated data',models=length(statuses),complete=sum(vapply(statuses,function(z)z$state=='complete',logical(1)))),file.path(out,'COMPLETE.json'),pretty=TRUE)
