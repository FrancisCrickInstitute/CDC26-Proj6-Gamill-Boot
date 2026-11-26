suppressPackageStartupMessages({library(Matrix);library(SeuratObject)})
a<-commandArgs(TRUE);src<-a[1];out<-a[2]
dir.create(out,recursive=TRUE,showWarnings=FALSE)
z<-readRDS(src);m<-slot(z,'meta.data');assay<-slot(z,'assays')[['RNA']]
x<-if('counts'%in%slotNames(assay))slot(assay,'counts')else LayerData(JoinLayers(assay),layer='counts')
stopifnot(identical(colnames(x),rownames(m)))
take<-m$cell.type%in%c('Microglia','Oligodendrocyte')
x<-x[,take,drop=FALSE];m<-m[take,,drop=FALSE]
stopifnot(all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
m$cell_id<-rownames(m);m$donor_id<-m$sample
m$diagnosis<-c(CTRL='Control',ADD='AD',DLB='DLB',PDD='PDD')[as.character(m$group)]
stopifnot(!anyNA(m$diagnosis),!anyNA(m$sex))
m$author_cell_type<-m$cell.type
write.csv(m[,c('cell_id','donor_id','diagnosis','sex','author_cell_type')],file.path(out,'metadata.csv'),row.names=FALSE)
write.csv(data.frame(gene=rownames(x)),file.path(out,'genes.csv'),row.names=FALSE)
writeMM(x,file.path(out,'counts.mtx'))
cat('Exported deposited Chia target cells:',ncol(x),'genes:',nrow(x),'\n')
