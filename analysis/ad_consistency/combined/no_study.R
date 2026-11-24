# Compare models with identical donors, genes and normalization.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma);library(jsonlite)})
a<-commandArgs(TRUE);base<-a[1];code<-a[2];out<-a[3]
stopifnot(!dir.exists(out));dir.create(out);dir.create(file.path(out,'de'))
g<-read.csv(file.path(base,'ad_inputs/genes.csv'))
x<-as(readMM(gzfile(file.path(base,'ad_inputs/counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-g$gene
inc<-read.csv(file.path(base,'joint_results/inclusions.csv'));status<-read.csv(file.path(base,'joint_results/status.csv'));claims<-read.csv(file.path(code,'claims.csv'))
rows<-list();checks<-list()
for(i in which(status$variant=='all'&status$state=='complete')){
 s<-status[i,];id<-sprintf('%03d',s$id);d<-inc[inc$id==s$id,,drop=FALSE]
 prior<-read.csv(gzfile(file.path(base,'joint_results/de',paste0(id,'.csv.gz'))))
 stopifnot(!anyDuplicated(d$pb_id),!anyDuplicated(prior$gene))
 z<-x[prior$gene,d$matrix_index,drop=FALSE];y<-calcNormFactors(DGEList(z))
 d$group<-factor(d$group,c('Control','case'));d$stratum<-factor(d$stratum)
 for(model in c('study_adjusted','no_study')){
  design<-model.matrix(if(model=='study_adjusted'&&nlevels(d$stratum)>1)~stratum+group else ~group,d)
  stopifnot(qr(design)$rank==ncol(design),nrow(d)-ncol(design)>=3)
  v<-voom(y,design,plot=FALSE);f<-eBayes(lmFit(v,design),robust=TRUE);j<-match('groupcase',colnames(design))
  r<-topTable(f,coef=j,n=Inf,sort.by='none');r$gene<-rownames(r);r$SE<-f$stdev.unscaled[,j]*sqrt(f$s2.post)
  r$CI_low<-r$logFC-qt(.975,f$df.total)*r$SE;r$CI_high<-r$logFC+qt(.975,f$df.total)*r$SE
  if(model=='study_adjusted'){
   delta<-max(abs(r$logFC-prior$logFC),abs(r$adj.P.Val-prior$adj.P.Val));stopifnot(delta<1e-8)
   checks[[length(checks)+1]]<-data.frame(cell_type=s$cell_type,max_prior_difference=delta,n_genes=nrow(r),n_profiles=nrow(d),n_cells=sum(d$n_cells))
  }
  write.csv(r,gzfile(file.path(out,'de',paste0(id,'_',model,'.csv.gz'))),row.names=FALSE)
  cs<-claims[claims$evaluation_cell_type==s$cell_type,,drop=FALSE]
  for(k in seq_len(nrow(cs))){
   rr<-r[r$gene==cs$gene[k],,drop=FALSE];stopifnot(nrow(rr)==1)
   rows[[length(rows)+1]]<-data.frame(claim_id=cs$claim_id[k],gene=cs$gene[k],cell_type=s$cell_type,model,logFC=rr$logFC,CI_low=rr$CI_low,CI_high=rr$CI_high,P=rr$P.Value,FDR=rr$adj.P.Val,n_studies=s$k,n_case=s$n_case,n_control=s$n_control)
  }
  cat(s$cell_type,model,'complete\n');flush.console()
 }
}
write.csv(do.call(rbind,rows),file.path(out,'effects.csv'),row.names=FALSE)
write.csv(do.call(rbind,checks),file.path(out,'matched_checks.csv'),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
write_json(list(complete=TRUE,contrast='AD vs Control',comparison='Identical profiles, genes and TMM normalization; refit voom and limma for each design'),file.path(out,'COMPLETE.json'),pretty=TRUE)
