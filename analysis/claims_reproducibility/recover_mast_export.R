a<-commandArgs(TRUE);r<-a[1]
for(n in c('GSE263468_mast_BA9_screen_v2','GSE263468_mast_BA17_screen')){
 d<-file.path(r,'claim_panel',n);v<-read.csv(file.path(d,'claim_estimates.csv'));full<-read.csv(gzfile(file.path(d,'de_results.csv.gz')))
 stopifnot(nrow(full)>=2,'KCNIP4'%in%full$gene,all(is.finite(full$logFC)),all(full$pval>=0&full$pval<=1),all(full$padj>=0&full$padj<=1),nrow(v)>0)
 writeLines('complete; numerical tables validated after optional MAST object serialization failed; conservative screen only',file.path(d,'COMPLETE'))
}
