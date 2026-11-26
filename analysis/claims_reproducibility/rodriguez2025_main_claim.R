#!/usr/bin/env Rscript
# Reproduce BIN1 up in oligodendrocytes and the registered neuronal/subtype claims.
# Input: deposited Seurat objects with author labels; raw RNA counts, donor DESeq2.
# External Leng cells are excluded. Subcluster numbers follow deposited author objects.
a<-commandArgs(TRUE);r<-a[1];Sys.setenv(CLAIMS_FUNCTIONS_ONLY='1');source(file.path(r,'scripts/run_claim_panel.R'))
out<-file.path(r,'claim_panel/GSE287652_deposited_v2');dir.create(out,recursive=TRUE,showWarnings=FALSE)
cl<-read.csv(file.path(r,'scripts/claims.csv'));cl<-cl[cl$study=='GSE287652',];est<-list();status<-list()
files<-c('Oligodendrocyte'='Oligo','Inhibitory neuron'='Inh_neu','Excitatory neuron'='Exc_neu_integrated_with_Leng','Astro_s2'='Astro','Inh_s0'='Inh_neu','Inh_s1'='Inh_neu')
for(ct in names(files)){
 reason<-'';rr<-tryCatch({
  obj<-readRDS(file.path(r,'source_tier12',paste0('GSE287652_',files[ct],'.rds.gz.decoded.rds')))
  m<-slot(obj,'meta.data');assay<-slot(obj,'assays')[['RNA']];x<-if('counts'%in%slotNames(assay))slot(assay,'counts')else SeuratObject::LayerData(SeuratObject::JoinLayers(assay),layer='counts')
  take<-grepl('^(AD[1-5]b?|C[1-5])$',m$sample)
  if(grepl('_s[0-9]$',ct))take<-take&as.character(m$seurat_clusters)==sub('.*_s','',ct)
  x<-x[,take,drop=FALSE];m<-m[take,,drop=FALSE];stopifnot(identical(colnames(x),rownames(m)))
  m$donor_id<-m$sample;m$diagnosis<-ifelse(grepl('^AD',m$sample),'Preclinical AD','Control')
  z<-pb_fit(x,m,'Preclinical AD','Control',min_cells=1)
  # Paper did not state a donor-cell threshold. Keep all deposited donors for this route.
  z
 },error=function(e){reason<<-conditionMessage(e);NULL})
 status[[length(status)+1]]<-data.frame(cell_type=ct,status=if(is.null(rr))'untestable'else'complete',reason)
 if(!is.null(rr)){
  rr$cell_type<-ct;rr$comparison<-'preclinical AD vs control';rr$route<-'deposited_author';rr$analysis<-'paper_DESeq2'
  write.csv(rr,gzfile(file.path(out,paste0(gsub(' ','_',ct),'_de.csv.gz'))),row.names=FALSE)
  c<-cl[cl$cell_type==ct,];z<-merge(c,rr,by=c('gene','cell_type','comparison'),all.x=TRUE);est[[length(est)+1]]<-z
 }
 write.csv(do.call(rbind,status),file.path(out,'status.csv'),row.names=FALSE);cat(ct,reason,'\n');flush.console()
}
if(length(est))write.csv(do.call(rbind,est),file.path(out,'claim_estimates.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'));writeLines('complete',file.path(out,'COMPLETE'))
