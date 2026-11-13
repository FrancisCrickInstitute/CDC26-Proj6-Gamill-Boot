# One frozen contrast per invocation. Unexpected model errors fail the run.
a<-commandArgs(TRUE);source(file.path(a[1],'models.R'))
inp<-a[2];method<-a[3];case<-a[4];control<-a[5];out<-a[6]
x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene;m<-read.csv(file.path(inp,'metadata.csv'))
stopifnot(ncol(x)==nrow(m),all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
if(method=='edger')r<-cell_edger(x,m,case,control)else if(method=='deseq2')r<-pb_fit(x,m,case,control,min_cells=1)else if(method=='deseq2_sex')r<-pb_fit(x,m,case,control,'sex',min_cells=1)else stop('Unsupported frozen method')
write.csv(r,out,row.names=FALSE)
