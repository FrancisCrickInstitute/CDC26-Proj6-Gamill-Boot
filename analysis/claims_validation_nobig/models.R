#!/usr/bin/env Rscript
# Test paper claims on retained nuclei. Keep paper methods and donor tests separate.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(DESeq2)})
pb_fit<-function(x,m,case,control,covariates=character(),min_cells=20){
 keep<-!is.na(m$donor_id)&m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE]
 keys<-unique(as.character(m$donor_id));ix<-match(m$donor_id,keys);z<-x%*%sparseMatrix(i=seq_len(ncol(x)),j=ix,x=1,dims=c(ncol(x),length(keys)))
 meta<-m[match(keys,m$donor_id),,drop=FALSE];rownames(meta)<-keys;meta$n_cells<-tabulate(ix,length(keys));valid<-meta$n_cells>=min_cells
 for(d in keys)if(length(unique(m$diagnosis[m$donor_id==d]))!=1)stop('Donor has inconsistent disease labels')
 for(c in covariates)for(d in keys)if(length(unique(m[[c]][m$donor_id==d]))!=1)stop('Donor has inconsistent covariate values')
 for(c in covariates)valid<-valid&!is.na(meta[[c]])
 meta<-meta[valid,,drop=FALSE];z<-z[,valid,drop=FALSE];colnames(z)<-rownames(meta)
 meta$group<-factor(meta$diagnosis,levels=c(control,case));if(any(table(meta$group)<2))stop('Fewer than two donors per group after cell and covariate filters')
 for(c in covariates)if(is.character(meta[[c]]))meta[[c]]<-factor(meta[[c]])
 design<-reformulate(c(covariates,'group'));mm<-model.matrix(design,meta)
 if(qr(mm)$rank<ncol(mm)||nrow(mm)-ncol(mm)<2)stop('Confounded design or fewer than two residual degrees of freedom')
 z<-as.matrix(z);storage.mode(z)<-'integer';z<-z[rowSums(z)>0,,drop=FALSE]
 d<-DESeqDataSetFromMatrix(z,meta,design);d<-DESeq(d,quiet=TRUE);rr<-as.data.frame(results(d,contrast=c('group',case,control)))
 data.frame(gene=rownames(rr),logFC=rr$log2FoldChange,SE=rr$lfcSE,pval=rr$pvalue,padj=rr$padj,n_case=sum(meta$group==case),n_control=sum(meta$group==control),n_cells=sum(meta$n_cells),method=paste('donor pseudobulk DESeq2',paste(covariates,collapse='+')))
}
cell_edger<-function(x,m,case,control){
 keep<-m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE];group<-factor(m$diagnosis,levels=c(control,case));if(any(table(group)<3))stop('Fewer than three cells per group')
 x<-x[rowSums(x)>0,,drop=FALSE];design<-model.matrix(~group);y<-DGEList(x);y<-calcNormFactors(y);y<-estimateDisp(y,design);fit<-glmQLFit(y,design);t<-topTags(glmQLFTest(fit,coef=2),n=Inf,sort.by='none')$table
 data.frame(gene=rownames(t),logFC=t$logFC,pval=t$PValue,padj=t$FDR,n_case=sum(group==case),n_control=sum(group==control),n_cells=ncol(x),method='cell-level edgeR QLF; disclosed normalization assumption TMM')
}
