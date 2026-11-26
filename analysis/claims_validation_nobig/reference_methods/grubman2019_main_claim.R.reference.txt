#!/usr/bin/env Rscript
# Test named endothelial and microglial claims using deposited labels and edgeR QLF.
# Authors' source code is unavailable. TMM and a cell-level design are explicit assumptions.
a<-commandArgs(TRUE);r<-a[1];Sys.setenv(CLAIMS_FUNCTIONS_ONLY='1');source(file.path(r,'scripts/run_claim_panel.R'))
inp<-file.path(r,'grubman_deposited_inputs');out<-file.path(r,'claim_panel/GSE138852_deposited');dir.create(out,recursive=TRUE,showWarnings=FALSE)
x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene;m<-read.csv(file.path(inp,'metadata.csv'))
claims<-read.csv(file.path(r,'scripts/claims.csv'));claims<-claims[claims$study=='GSE138852',];est<-list();status<-list()
for(ct in unique(claims$cell_type)){
 c<-claims[claims$cell_type==ct,];col<-c$label_column[1];label<-c$data_label[1];take<-!is.na(m[[col]])&m[[col]]==label
 for(method in c('paper_edgeR','pooled_library_DESeq2')){
  reason<-'';rr<-tryCatch({if(!any(take))stop('Exact subtype contrast is not specified or label is missing');if(method=='paper_edgeR')cell_edger(x[,take,drop=FALSE],m[take,],'AD','Control')else pb_fit(x[,take,drop=FALSE],m[take,],'AD','Control',min_cells=1)},error=function(e){reason<<-conditionMessage(e);NULL})
  status[[length(status)+1]]<-data.frame(cell_type=ct,method,status=if(is.null(rr))'untestable'else'complete',reason)
  if(!is.null(rr)){rr$cell_type<-ct;rr$comparison<-'AD vs control';rr$route<-'deposited_author';rr$analysis<-method;write.csv(rr,gzfile(file.path(out,paste0(gsub(' ','_',ct),'_',method,'_de.csv.gz'))),row.names=FALSE);est[[length(est)+1]]<-merge(c,rr,by=c('gene','cell_type','comparison'),all.x=TRUE)}
 }
 write.csv(do.call(rbind,status),file.path(out,'status.csv'),row.names=FALSE);cat(ct,'complete\n');flush.console()
}
if(length(est))write.csv(do.call(rbind,est),file.path(out,'claim_estimates.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'));writeLines('complete',file.path(out,'COMPLETE'))
