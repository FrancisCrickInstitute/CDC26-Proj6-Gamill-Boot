#!/usr/bin/env Rscript
# Compare the stated raw-count pseudobulk method with the archived rounded-mean code.
# The archived no-intercept default coefficient is recorded but is not a disease contrast.
a<-commandArgs(TRUE);r<-a[1];Sys.setenv(CLAIMS_FUNCTIONS_ONLY='1');source(file.path(r,'scripts/run_claim_panel.R'))
inp<-file.path(r,'tier12_inputs_v2/GSE303823');out<-file.path(r,'claim_panel/GSE303823_methods');dir.create(out,recursive=TRUE,showWarnings=FALSE)
x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene;m<-read.csv(file.path(inp,'metadata.csv'))
cl<-read.csv(file.path(r,'scripts/claims.csv'));cl<-cl[cl$study=='GSE303823',];est<-list();audit<-list();status<-list()
for(ct in c('Microglia','Oligodendrocyte'))for(case in c('AD','DLB','PDD')){
 take<-m$author_cell_type==ct&m$diagnosis%in%c(case,'Control');take[is.na(take)]<-FALSE;xx<-x[,take,drop=FALSE];mm<-m[take,]
 for(method in c('Methods_raw_sum_sex','archive_normalized_mean_default','archive_normalized_mean_explicit_contrast')){
 reason<-'';rr<-tryCatch({
 if(method=='Methods_raw_sum_sex')z<-pb_fit(xx,mm,case,'Control','sex',min_cells=1)else{
  # AverageExpression on NormalizeData output averages linear normalized counts.
  norm<-xx%*%Diagonal(x=10000/pmax(colSums(xx),1));keys<-unique(mm$sample_id);ix<-match(mm$sample_id,keys);avg<-norm%*%sparseMatrix(i=seq_len(ncol(norm)),j=ix,x=1,dims=c(ncol(norm),length(keys)));avg<-avg%*%Diagonal(x=1/tabulate(ix,length(keys)));avg<-round(as.matrix(avg));colnames(avg)<-keys;avg<-avg[rowSums(avg)>3,,drop=FALSE]
  meta<-mm[match(keys,mm$sample_id),,drop=FALSE];rownames(meta)<-keys;meta$group<-factor(ifelse(meta$diagnosis=='Control','CTRL',ifelse(meta$diagnosis=='AD','ADD',meta$diagnosis)));meta$group<-relevel(meta$group,ref='CTRL')
  d<-DESeqDataSetFromMatrix(avg,meta,~0+group);d<-DESeq(d,quiet=TRUE);test<-if(case=='AD')'ADD'else case
  rr0<-if(method=='archive_normalized_mean_default')results(d)else results(d,contrast=c('group',test,'CTRL'))
  audit[[length(audit)+1]]<-data.frame(cell_type=ct,case,method,coefficients=paste(resultsNames(d),collapse=';'),default_test=tail(resultsNames(d),1))
  rr0<-as.data.frame(rr0);z<-data.frame(gene=rownames(rr0),logFC=rr0$log2FoldChange,pval=rr0$pvalue,padj=p.adjust(rr0$pvalue,'BH'),method=method)
 }
 z$cell_type<-ct;z$comparison<-paste(case,'vs control');z$route<-'retained_author';z$analysis<-method;z
 },error=function(e){reason<<-conditionMessage(e);NULL})
 status[[length(status)+1]]<-data.frame(cell_type=ct,case,method,status=if(is.null(rr))'untestable'else'complete',reason)
 if(!is.null(rr)){write.csv(rr,gzfile(file.path(out,paste(ct,case,method,'de.csv.gz',sep='_'))),row.names=FALSE);c<-cl[cl$cell_type==ct&cl$case==case,];est[[length(est)+1]]<-merge(c,rr,by=c('gene','cell_type','comparison'),all.x=TRUE)}
 }
 write.csv(do.call(rbind,status),file.path(out,'status.csv'),row.names=FALSE);cat(ct,case,'complete\n');flush.console()
}
write.csv(data.table::rbindlist(est,fill=TRUE),file.path(out,'claim_estimates.csv'),row.names=FALSE);write.csv(do.call(rbind,audit),file.path(out,'coefficient_audit.csv'),row.names=FALSE);writeLines('complete',file.path(out,'COMPLETE'))
