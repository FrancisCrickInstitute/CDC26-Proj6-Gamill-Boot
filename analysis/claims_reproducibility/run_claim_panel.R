#!/usr/bin/env Rscript
# Test paper claims on retained nuclei. Keep paper methods and donor tests separate.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(DESeq2)})
pb_fit<-function(x,m,case,control,covariates=character(),min_cells=20){
 keep<-!is.na(m$donor_id)&m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE]
 keys<-unique(as.character(m$donor_id));ix<-match(m$donor_id,keys);z<-x%*%sparseMatrix(i=seq_len(ncol(x)),j=ix,x=1,dims=c(ncol(x),length(keys)))
 meta<-m[match(keys,m$donor_id),,drop=FALSE];rownames(meta)<-keys;meta$n_cells<-tabulate(ix,length(keys));valid<-meta$n_cells>=min_cells
 for(d in keys)if(length(unique(m$diagnosis[m$donor_id==d]))!=1)stop('Donor has inconsistent disease labels')
 for(c in covariates)valid<-valid&!is.na(meta[[c]])
 meta<-meta[valid,,drop=FALSE];z<-z[,valid,drop=FALSE];colnames(z)<-rownames(meta)
 meta$group<-factor(meta$diagnosis,levels=c(control,case));if(any(table(meta$group)<2))stop('Fewer than two donors per group after cell and covariate filters')
 for(c in covariates)if(is.character(meta[[c]]))meta[[c]]<-factor(meta[[c]])
 design<-reformulate(c(covariates,'group'));mm<-model.matrix(design,meta)
 if(qr(mm)$rank<ncol(mm)||nrow(mm)-ncol(mm)<2)stop('Confounded design or fewer than two residual degrees of freedom')
 z<-as.matrix(z);storage.mode(z)<-'integer';z<-z[rowSums(z)>0,,drop=FALSE]
 d<-DESeqDataSetFromMatrix(z,meta,design);d<-DESeq(d,quiet=TRUE);rr<-as.data.frame(results(d,contrast=c('group',case,control)))
 data.frame(gene=rownames(rr),logFC=rr$log2FoldChange,pval=rr$pvalue,padj=rr$padj,n_case=sum(meta$group==case),n_control=sum(meta$group==control),n_cells=sum(meta$n_cells),method=paste('donor pseudobulk DESeq2',paste(covariates,collapse='+')))
}
cell_edger<-function(x,m,case,control){
 keep<-m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE];group<-factor(m$diagnosis,levels=c(control,case));if(any(table(group)<3))stop('Fewer than three cells per group')
 x<-x[rowSums(x)>0,,drop=FALSE];design<-model.matrix(~group);y<-DGEList(x);y<-calcNormFactors(y);y<-estimateDisp(y,design);fit<-glmQLFit(y,design);t<-topTags(glmQLFTest(fit,coef=2),n=Inf,sort.by='none')$table
 data.frame(gene=rownames(t),logFC=t$logFC,pval=t$PValue,padj=t$FDR,n_case=sum(group==case),n_control=sum(group==control),n_cells=ncol(x),method='cell-level edgeR QLF; disclosed normalization assumption TMM')
}
if(Sys.getenv('CLAIMS_FUNCTIONS_ONLY')!='1'){
 a<-commandArgs(TRUE);r<-a[1];study<-a[2];out<-file.path(r,'claim_panel',study);dir.create(out,recursive=TRUE,showWarnings=FALSE)
 claims<-read.csv(file.path(r,'scripts/claims.csv'),stringsAsFactors=FALSE);claims<-claims[claims$study==study,,drop=FALSE]
 inp<-file.path(r,'tier12_inputs_v2',study);m<-read.csv(file.path(inp,'metadata.csv'),stringsAsFactors=FALSE);x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
 stopifnot(ncol(x)==nrow(m),all(x@x>=0),all(x@x==round(x@x)))
 if(study=='GSE263468'){
  en<-read.csv(file.path(r,'scripts/donor_enrichment.csv'));m$diagnosis<-en$paper_pathology[match(m$donor_id,en$donor)];stopifnot(!anyNA(m$diagnosis))
  # The source metadata carries verified low/intermediate/high groups.
 }
 maps<-c('Microglia'='Microglia','Oligodendrocyte'='Oligodendrocyte','Endothelial'='Endothelial cell','Endothelial cell'='Endothelial cell','Pericyte'='Pericyte','Astrocyte'='Astrocyte','Inhibitory neuron'='Inhibitory neuron','Excitatory neuron'='Excitatory neuron','Capillary EC'='UNMAPPED')
 status<-list();estimates<-list();k<-0
 groups<-unique(claims[,c('cell_type','data_label','label_column','case','control','brain_region')])
 for(j in seq_len(nrow(groups))){
  g<-groups[j,,drop=FALSE]
  for(route in c('author','fable')){
   if(route=='author'&&g$label_column=='cell_type_coarse')next
   col<-if(route=='author')g$label_column else 'cell_type_coarse';label<-if(route=='author')g$data_label else unname(maps[g$cell_type])
   methods<-c('pseudobulk','pseudobulk_age_sex');if(study=='GSE138852'&&route=='author')methods<-c('paper_edgeR',methods)
   if(study%in%c('GSE303823','GSE327289')&&route=='author')methods<-c('paper_MAST_design',methods)
   for(method in methods){
    k<-k+1;id<-paste(sprintf('%03d',k),route,method,sep='_');reason<-''
    rr<-tryCatch({
     if(is.na(label)||label=='UNMAPPED'||!col%in%names(m))stop('Exact cell label is unavailable; no subtype substitution')
     take<-!is.na(m[[col]])&m[[col]]==label&m$diagnosis%in%c(g$case,g$control)
     if(study=='GSE263468')take<-take&grepl(g$brain_region,m$brain_region,fixed=TRUE)
     if(!any(take))stop('No cells with exact label and comparison')
     mm<-m[take,,drop=FALSE];xx<-x[,take,drop=FALSE]
     if(method=='paper_MAST_design'){
      mm$group<-factor(mm$diagnosis);mm$donor<-factor(mm$donor_id);des<-model.matrix(~group+donor,mm)
      write.csv(data.frame(rank=qr(des)$rank,columns=ncol(des),cells=nrow(des)),file.path(out,paste0(id,'_rank.csv')),row.names=FALSE)
      if(qr(des)$rank<ncol(des))stop('Author MAST fixed donor is confounded with disease; disease effect is not identifiable')
      stop('Author method requires direct Seurat run')
     }
     if(method=='paper_edgeR')cell_edger(xx,mm,g$case,g$control) else pb_fit(xx,mm,g$case,g$control,if(method=='pseudobulk_age_sex')c('age','sex')else character())
    },error=function(e){reason<<-conditionMessage(e);NULL})
    status[[k]]<-data.frame(id,study,cell_type=g$cell_type,comparison=paste(g$case,'vs',g$control),region=g$brain_region,route,method,status=if(is.null(rr))'untestable'else'complete',reason)
    if(!is.null(rr)){
     rr$cell_type<-g$cell_type;rr$comparison<-paste(g$case,'vs',g$control);rr$region<-g$brain_region;rr$route<-route;rr$analysis<-method
     write.csv(rr,gzfile(file.path(out,paste0(id,'_de.csv.gz'))),row.names=FALSE)
     cl<-claims[claims$cell_type==g$cell_type&claims$case==g$case&claims$control==g$control&claims$brain_region==g$brain_region,,drop=FALSE]
     z<-merge(cl,rr,by=c('gene','cell_type'),all.x=TRUE,suffixes=c('','_run'));z$analysis_id<-id;estimates[[length(estimates)+1]]<-z
    }
    write.csv(do.call(rbind,status),file.path(out,'status.csv'),row.names=FALSE)
    cat(study,id,g$cell_type,reason,'\n');flush.console()
   }
  }
 }
 if(length(estimates))write.csv(do.call(rbind,estimates),file.path(out,'claim_estimates.csv'),row.names=FALSE)
 writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'));writeLines('complete',file.path(out,'COMPLETE'))
}
