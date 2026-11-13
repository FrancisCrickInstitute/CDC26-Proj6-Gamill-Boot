# Fit AD effects jointly using raw donor/pool counts from the final integration.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma);library(jsonlite)})
a<-commandArgs(TRUE);input<-a[1];code<-a[2];out<-a[3];scenario<-a[4]
cases<-switch(scenario,AD_EOAD=c('AD','EOAD'),AD_EOAD_preclinical=c('AD','EOAD','Preclinical AD neuropathology'),AD_DSAD_preclinical=c('AD','DSAD','Preclinical AD neuropathology'),all_AD_related=c('AD','EOAD','DSAD','Preclinical AD neuropathology'),stop('Unknown scenario'))
source(file.path(code,'fit.R'));stopifnot(!dir.exists(out));dir.create(out,recursive=TRUE);dir.create(file.path(out,'de'))
m<-read.csv(file.path(input,'metadata.csv'));g<-read.csv(file.path(input,'genes.csv'))
x<-as(readMM(gzfile(file.path(input,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-g$gene
claims<-read.csv(file.path(code,'claims.csv'));statuses<-list();effects<-list();included<-list();i<-0
for(cell in unique(claims$evaluation_cell_type)){
 base<-which(m$cell_type==cell&m$n_cells>=20&m$diagnosis%in%c(cases,'Control'))
 studies<-unique(m$study[base]);variants<-c('all','age_sex',paste0('omit:',studies))
 for(variant in variants){
  i<-i+1;id<-sprintf('%03d',i);ix<-base;reason<-''
  if(startsWith(variant,'omit:'))ix<-ix[m$study[ix]!=substring(variant,6)]
  d<-m[ix,,drop=FALSE];d$matrix_index<-ix
  result<-tryCatch({
   if(variant=='age_sex'){
    d$age<-suppressWarnings(as.numeric(d$age));d$sex[!d$sex%in%c('M','F')]<-NA
    d<-d[complete.cases(d[,c('age','sex')]),,drop=FALSE]
    if(length(unique(d$sex))<2||length(unique(d$age))<2)stop('Age or sex unavailable or constant')
    d$sex<-factor(d$sex)
   }
   # Only strata with both diagnoses contribute to the disease contrast.
   d$stratum<-paste(d$study,d$brain_region,sep='::')
   supported<-names(which(tapply(d$diagnosis,d$stratum,function(z)length(unique(ifelse(z=='Control','Control','case'))))==2))
   d<-d[d$stratum%in%supported,,drop=FALSE]
   if(!nrow(d))stop('No study-region stratum has both AD and Control')
   if(anyDuplicated(paste(d$study,d$donor_id)))stop('Repeated donor across regions requires a repeated-measures model')
   d$stratum<-factor(d$stratum);d$group<-ifelse(d$diagnosis%in%cases,'case','Control')
   covs<-if(nlevels(d$stratum)>1)'stratum'else character()
   common<-Reduce('&',lapply(unique(d$study),function(s)g[[paste0('present_',s)]]%in%c(TRUE,'True','TRUE',1)))
   z<-x[common,d$matrix_index,drop=FALSE]
   r<-fit(z,d,c(covs,if(variant=='age_sex')c('age','sex')else character()))
   if(variant=='age_sex'){
    b<-fit(z,d,covs);j<-match(r$gene,b$gene);r$matched_baseline_logFC<-b$logFC[j];r$matched_baseline_FDR<-b$adj.P.Val[j]
   }
   r
  },error=function(e){reason<<-conditionMessage(e);NULL})
  studies_used<-paste(sort(unique(d$study)),collapse=';')
  statuses[[i]]<-data.frame(id,cell_type=cell,variant,state=if(is.null(result))'untestable'else'complete',reason,studies=studies_used,k=length(unique(d$study)),n_case=sum(d$diagnosis%in%cases),n_control=sum(d$diagnosis=='Control'),n_cells=sum(d$n_cells))
  if(!is.null(result)){
   write.csv(result,gzfile(file.path(out,'de',paste0(id,'.csv.gz'))),row.names=FALSE)
   d$id<-id;included[[length(included)+1]]<-d
   cs<-claims[claims$evaluation_cell_type==cell,,drop=FALSE]
   for(j in seq_len(nrow(cs))){
    rr<-result[result$gene==cs$gene[j],,drop=FALSE]
    effects[[length(effects)+1]]<-data.frame(claim_id=cs$claim_id[j],gene=cs$gene[j],cell_type=cell,variant,k=length(unique(d$study)),studies=studies_used,state=if(nrow(rr))'estimated'else'filtered_or_unmeasured',logFC=if(nrow(rr))rr$logFC else NA,SE=if(nrow(rr))rr$SE else NA,CI_low=if(nrow(rr))rr$CI_low else NA,CI_high=if(nrow(rr))rr$CI_high else NA,P.Value=if(nrow(rr))rr$P.Value else NA,FDR=if(nrow(rr))rr$adj.P.Val else NA,matched_baseline_logFC=if(nrow(rr)&&'matched_baseline_logFC'%in%names(rr))rr$matched_baseline_logFC else NA)
   }
  }
  write.csv(do.call(rbind,statuses),file.path(out,'status.csv'),row.names=FALSE)
  cat(cell,variant,tail(statuses,1)[[1]]$state,reason,'\n');flush.console()
 }
}
write.csv(do.call(rbind,effects),file.path(out,'joint_effects.csv'),row.names=FALSE)
write.csv(do.call(rbind,included),file.path(out,'inclusions.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
write_json(list(scenario=scenario,cases=cases,contrast='Explicit AD-related grouping vs Control',input=input,model='TMM/limma-voom: study-region + AD; all measured genes common to contributing studies',complete=TRUE),file.path(out,'COMPLETE.json'),pretty=TRUE)
