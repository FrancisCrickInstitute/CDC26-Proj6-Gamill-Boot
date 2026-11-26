#!/usr/bin/env Rscript
# Adapted from Zenodo 18113528, V1.0.1, DEG_LMM_bootstrap_pseudobulk.ipynb.
# Archive uses low minus intermediate. Output below uses intermediate minus low.
# Archive normalization, expression filter and model are retained; numeric scaling
# improves conditioning without changing the model space. Paper Methods differ.
suppressPackageStartupMessages({library(Matrix);library(MAST);library(lme4);library(data.table)})
a<-commandArgs(TRUE);r<-a[1];region<-a[2];mode<-a[3];out<-file.path(r,'claim_panel',paste0('GSE263468_mast_',region,'_',mode,'_v3'));dir.create(out,recursive=TRUE,showWarnings=FALSE)
inp<-file.path(r,'tier12_inputs_v2/GSE263468');m<-read.csv(file.path(inp,'metadata.csv'));x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
cl<-read.csv(file.path(r,'scripts/claims.csv'));cl<-cl[cl$study=='GSE263468'&cl$brain_region==region,]
en<-read.csv(file.path(r,'scripts/donor_enrichment.csv'));e<-match(m$donor_id,en$donor);m$pathology<-en$paper_pathology[e];m$age<-en$age[e];m$sex<-en$sex[e]
take<-grepl(region,m$brain_region,fixed=TRUE)&m$pathology%in%c('low','intermediate')&complete.cases(m[,c('donor_id','age','sex')]);x<-x[,take,drop=FALSE];m<-m[take,];colnames(x)<-m$cell_id
meta<-data.frame(test=factor(m$pathology,levels=c('low','intermediate')),subject=factor(m$donor_id),Age=as.numeric(scale(m$age)),Sex=factor(m$sex),total_counts=as.numeric(scale(colSums(x))),cngeneson=as.numeric(scale(colSums(x>0))),row.names=m$cell_id)
logm<-log2(as.matrix(x)+1);sca<-FromMatrix(logm,cData=meta,fData=data.frame(primerid=rownames(x),row.names=rownames(x)),check_sanity=FALSE)
thres<-thresholdSCRNACountMatrix(assay(sca),cutbins=NULL,nbins=10,min_per_bin=30,bin_by='median');assays(sca,withDimnames=FALSE)<-list(thresh=thres$counts_threshold,tpm=assay(sca))
keep<-freq(sca)>.15;sca<-sca[keep,];background<-nrow(sca);write.csv(data.frame(gene=rownames(sca)),file.path(out,'tested_background.csv'),row.names=FALSE)
if(mode=='screen')sca<-sca[rownames(sca)%in%cl$gene,]
if(nrow(sca)<2)stop('Fewer than two eligible genes')
options(mc.cores=4)
form<-~test+(1|subject)+cngeneson+Age+Sex+total_counts
fit<-zlm(form,sca,method='glmer',ebayes=FALSE,parallel=TRUE)
s<-summary(fit,doLRT='testintermediate',parallel=TRUE)$datatable
h<-s[contrast=='testintermediate'&component=='H',.(primerid,`Pr(>Chisq)`)];fc<-s[contrast=='testintermediate'&component=='logFC',.(primerid,coef)];d<-merge(h,fc,by='primerid');setnames(d,c('gene','pval','logFC'));d$padj<-p.adjust(d$pval,'BH',n=background)
d$cell_type<-'Ex5';d$comparison<-'intermediate vs low pathology';d$brain_region<-region;d$route<-'retained_author';d$analysis<-paste0('archive_MAST_',mode);d$method<-'MAST archive V1.0.1 log2(raw+1), thresholding, donor random effect';d$background_genes<-background;d$fdr_scope<-if(mode=='screen')'Conservative BH bound with untested background p=1; nonsignificance is provisional'else'Full expressed-gene BH'
write.csv(d,gzfile(file.path(out,'de_results.csv.gz')),row.names=FALSE);write.csv(merge(cl,d,by=c('gene','cell_type','comparison','brain_region'),all.x=TRUE),file.path(out,'claim_estimates.csv'),row.names=FALSE)
writeLines(deparse(form),file.path(out,'model_formula.txt'));writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'));writeLines('complete',file.path(out,'COMPLETE'))
