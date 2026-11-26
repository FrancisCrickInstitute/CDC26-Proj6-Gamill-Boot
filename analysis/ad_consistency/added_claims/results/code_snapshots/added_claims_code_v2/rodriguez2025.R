# Validate this paper using its author labels and donor-summed raw counts.
PAPER<-"rodriguez2025"

suppressPackageStartupMessages({library(Matrix);library(SeuratObject);library(jsonlite)})
a<-commandArgs(TRUE);run<-a[1];mode<-a[2];code<-file.path(run,'added_claims_code_v2');out<-file.path(run,'added_claims_results_v2',PAPER,mode);dir.create(out,recursive=TRUE,showWarnings=FALSE)
source(file.path(code,'fit.R'));claims<-read.csv(file.path(code,'new_claims.csv'));claims<-claims[claims$paper==PAPER,,drop=FALSE];results<-list();members<-list()
COUNTS <- function(z){s<-slot(z,'assays')[['RNA']];v<-attr(s,'counts');if(is.null(v))stop('Raw RNA counts slot missing');v}
for(i in seq_len(nrow(claims))){
 c<-claims[i,,drop=FALSE];reason<-'';cells<-0;rr<-NULL
 tryCatch({
 if(mode=='original'){
 
 files<-c('Oligodendrocyte'='Oligo','Inhibitory neuron'='Inh_neu','Excitatory neuron'='Exc_neu_integrated_with_Leng','Astro_s2'='Astro','Inh_s0'='Inh_neu','Inh_s1'='Inh_neu')
 z<-readRDS(file.path(run,'added_claims_sources_v1',paste0(files[c$evaluation_cell_type],'.rds')));m<-slot(z,'meta.data')
 own<-readRDS(file.path(run,'new_claim_inputs/GSE287652_decoded_2.rds'));ownids<-rownames(slot(own,'meta.data'));x<-COUNTS(own);m<-m[rownames(m)%in%colnames(x),,drop=FALSE];x<-x[,rownames(m),drop=FALSE];rm(own)
 m$donor_id<-paste0('GSE287652_',sub('b$','',as.character(m$sample)));m$group<-ifelse(grepl('^AD',m$sample),'case','Control')
 take<-as.character(m$sample)%in%c('AD2','AD2b','AD3','AD3b','AD4','AD5','C1','C2','C3','C4')&rownames(m)%in%ownids
 if(grepl('_s[0-9]$',c$evaluation_cell_type))take<-take&as.character(m$seurat_clusters)==sub('.*_s','',c$evaluation_cell_type)

 stopifnot(identical(colnames(x),rownames(m)));m<-m[take,,drop=FALSE];x<-x[,take,drop=FALSE]
 stopifnot(nrow(m)>0,all(x@x>=0),all(x@x==round(x@x)))
 m$cell_id<-paste0(c$study,':',rownames(m));m$claim_id<-c$claim_id
 members[[length(members)+1]]<-m[,c('cell_id','claim_id','donor_id','group')]
 donors<-unique(m$donor_id);assign<-sparseMatrix(i=seq_len(nrow(m)),j=match(m$donor_id,donors),x=1,dims=c(nrow(m),length(donors)))
 pb<-x%*%assign;colnames(pb)<-donors;d<-m[match(donors,m$donor_id),,drop=FALSE];d$n_cells<-as.integer(table(factor(m$donor_id,levels=donors)))
 }else{
 prefix<-file.path(run,'added_claims_integrated_v2',c$claim_id)
 pb<-readMM(paste0(prefix,'.mtx'));d<-read.csv(paste0(prefix,'.donors.csv'));rownames(pb)<-readLines(paste0(prefix,'.genes.txt'));colnames(pb)<-d$donor_id
 }
 stopifnot(all(tapply(as.character(d$group),d$donor_id,function(v)length(unique(v)))==1))
 keep<-d$n_cells>=20;d<-d[keep,,drop=FALSE];pb<-pb[,keep,drop=FALSE];cells<-sum(d$n_cells)
 full<-fit(pb,d);write.csv(full,gzfile(file.path(out,paste0(c$claim_id,'_DE.csv.gz'))),row.names=FALSE)
 gene<-c$gene;if(gene=='SPRY4-AS1'&&!gene%in%full$gene&&'LOC101926941'%in%full$gene)gene<-'LOC101926941'
 rr<-full[full$gene==gene,,drop=FALSE];if(nrow(rr)!=1)stop('Claim gene absent or excluded by expression filter')
 },error=function(e)reason<<-conditionMessage(e))
 z<-data.frame(claim_id=c$claim_id,paper=PAPER,layer=mode,gene=c$gene,direction=c$direction,comparison=c$comparison,cell_type=c$evaluation_cell_type,logFC=NA_real_,P.Value=NA_real_,FDR=NA_real_,n_case=NA_integer_,n_control=NA_integer_,cells=cells,k=1,studies=c$study,reason=reason)
 if(!is.null(rr)&&nrow(rr)==1&&reason==''){z$logFC<-rr$logFC;z$P.Value<-rr$P.Value;z$FDR<-rr$adj.P.Val;z$n_case<-rr$n_case;z$n_control<-rr$n_control}
 results[[i]]<-z;write.csv(do.call(rbind,results),file.path(out,'claim_effects.csv'),row.names=FALSE);cat(c$claim_id,reason,'\n');flush.console()
}
if(length(members))write.csv(do.call(rbind,members),gzfile(file.path(out,'membership.csv.gz')),row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'));write_json(list(complete=TRUE,claims=nrow(claims),mode=mode),file.path(out,'COMPLETE.json'),pretty=TRUE)
