# Audit the published fixed-donor design and fit a separately labelled donor model.
suppressPackageStartupMessages({library(Matrix);library(SeuratObject);library(jsonlite)})
a<-commandArgs(TRUE);src<-a[1];code<-a[2];out<-a[3];stopifnot(!dir.exists(out));dir.create(out,recursive=TRUE)
source(file.path(code,'fit.R'));z<-readRDS(src);m<-slot(z,'meta.data');assay<-slot(z,'assays')[['RNA']]
x<-if('counts'%in%slotNames(assay))slot(assay,'counts')else LayerData(JoinLayers(assay),layer='counts')
stopifnot(identical(colnames(x),rownames(m)))
write_json(list(columns=names(m),diagnoses=as.data.frame(table(m$Diagnosis)),cell_types=as.data.frame(table(m$CellTypeFinalAll))),file.path(out,'metadata_audit.json'),pretty=TRUE)
stopifnot(all(c('Diagnosis','Donor','CellTypeFinalAll')%in%names(m)))
take<-m$Diagnosis%in%c('AD','CTRL')&m$CellTypeFinalAll=='Capillary EC';m<-droplevels(m[take,,drop=FALSE]);x<-x[,take,drop=FALSE]
stopifnot(ncol(x)>0,all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
m$Donor<-factor(m$Donor);m$group<-factor(ifelse(m$Diagnosis=='AD','case','Control'),c('Control','case'))
stopifnot(all(tapply(as.character(m$group),m$Donor,function(v)length(unique(v)))==1))
design<-model.matrix(~group+Donor,m);null<-model.matrix(~Donor,m)
audit<-list(cells=nrow(m),donors=nlevels(m$Donor),full_columns=ncol(design),full_rank=qr(design)$rank,null_rank=qr(null)$rank,disease_estimable=qr(design)$rank>qr(null)$rank,method='Published MAST fixed Donor covariate: rank test of ~group + Donor against ~Donor')
write_json(audit,file.path(out,'design_audit.json'),pretty=TRUE)
claims<-read.csv(file.path(code,'claims.csv'));claims<-claims[claims$paper=='estrella2026',,drop=FALSE]
stopifnot(nrow(claims)==14)
if(!audit$disease_estimable){
 verdicts<-data.frame(claim_id=claims$claim_id,gene=claims$gene,verdict='untestable',reason='Original-data fixed-donor design does not identify a unique diagnosis effect')
 write.csv(verdicts,file.path(out,'paper_method_verdicts.csv'),row.names=FALSE)
}else stop('Expected design limitation not confirmed; requires method review')
# Adaptation: counts summed per donor, using the same model as the joint analysis.
assignment<-sparseMatrix(i=seq_len(nrow(m)),j=as.integer(m$Donor),x=1,dims=c(nrow(m),nlevels(m$Donor)))
pb<-x%*%assignment;colnames(pb)<-levels(m$Donor)
d<-m[match(levels(m$Donor),m$Donor),,drop=FALSE];d$n_cells<-as.integer(table(m$Donor));keep<-d$n_cells>=20;d<-d[keep,,drop=FALSE];pb<-pb[,keep,drop=FALSE]
r<-fit(pb,d);write.csv(r,gzfile(file.path(out,'donor_DE.csv.gz')),row.names=FALSE)
rr<-merge(claims[,c('claim_id','gene','direction')],r,by='gene',all.x=TRUE,sort=FALSE)
rr$analysis<-'Original deposited data: donor-level adaptation, not exact MAST reproduction'
write.csv(rr,file.path(out,'claim_effects.csv'),row.names=FALSE)
write_json(list(complete=TRUE,paper_method='untestable: non-identifiable fixed-donor disease effect',adaptation='TMM/limma-voom, donor-summed raw counts',n_case=sum(d$group=='case'),n_control=sum(d$group=='Control'),cells=sum(d$n_cells),claims=nrow(rr)),file.path(out,'COMPLETE.json'),pretty=TRUE)
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
