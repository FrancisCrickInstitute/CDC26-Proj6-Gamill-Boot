# Estimate disease effects within each study using donor or deposited-pool counts.
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma)})
fit <- function(x,m,covariates=character()) {
  m$group<-factor(m$group,c('Control','case'))
  if(any(table(m$group)<2)||nrow(m)<6)stop('Need six replicate units total and two per group')
  design<-model.matrix(reformulate(c(covariates,'group')),m)
  if(qr(design)$rank<ncol(design)||nrow(design)-ncol(design)<3)stop('Non-identifiable design or fewer than three residual degrees of freedom')
  y<-DGEList(x);k<-filterByExpr(y,design=design)
  if(sum(k)<100)stop('Fewer than 100 expressed genes')
  y<-calcNormFactors(y[k,,keep.lib.sizes=FALSE]);v<-voom(y,design,plot=FALSE)
  f<-eBayes(lmFit(v,design),robust=TRUE);j<-match('groupcase',colnames(design))
  t<-topTable(f,coef=j,n=Inf,sort.by='none');t$gene<-rownames(t)
  t$SE<-f$stdev.unscaled[,j]*sqrt(f$s2.post)
  t$CI_low<-t$logFC-qt(.975,f$df.total)*t$SE;t$CI_high<-t$logFC+qt(.975,f$df.total)*t$SE
  t$n_case<-sum(m$group=='case');t$n_control<-sum(m$group=='Control');t
}
if(Sys.getenv('PILOT_FUNCTIONS_ONLY')!='1') {
  a<-commandArgs(TRUE);inp<-a[1];out<-a[2]
  stopifnot(file.exists(file.path(inp,'COMPLETE.json')),!dir.exists(out));dir.create(out);dir.create(file.path(out,'de'))
  m<-read.csv(file.path(inp,'metadata.csv'),stringsAsFactors=FALSE);x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix');rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
  stopifnot(ncol(x)==nrow(m),all(x@x>=0),all(x@x==round(x@x)))
  allowed<-c('AD','EOAD','DSAD','Preclinical AD pathology','Pathological aging (A+T-)')
  statuses<-list();inclusions<-list();anchors<-list();counter<-0
  groups<-split(seq_len(nrow(m)),interaction(m$study,m$brain_region,m$cell_type,drop=TRUE))
  for(ix in groups) {
    mm<-m[ix,,drop=FALSE]
    for(case in intersect(allowed,unique(mm$diagnosis))) {
      take<-mm$diagnosis%in%c('Control',case)&mm$n_cells>=20
      z<-x[,ix[take],drop=FALSE];d<-mm[take,,drop=FALSE];d$group<-ifelse(d$diagnosis=='Control','Control','case')
      for(model in c('unadjusted','age_sex')) {
        counter<-counter+1;id<-sprintf('%04d',counter);reason<-''
        dd<-d;zz<-z
        result<-tryCatch({
          covs<-character()
          if(model=='age_sex') {
            dd$age<-suppressWarnings(as.numeric(dd$age));dd$sex[!dd$sex%in%c('M','F')]<-NA
            cc<-complete.cases(dd[,c('age','sex')]);dd<-dd[cc,,drop=FALSE];zz<-zz[,cc,drop=FALSE]
            if(length(unique(dd$sex))<2||length(unique(dd$age))<2)stop('Age or reported sex missing or constant')
            dd$sex<-factor(dd$sex);covs<-c('age','sex')
          }
          rr<-fit(zz,dd,covs)
          if(model=='age_sex') {
            baseline<-fit(zz,dd);jj<-match(rr$gene,baseline$gene)
            rr$matched_baseline_logFC<-baseline$logFC[jj];rr$matched_baseline_FDR<-baseline$adj.P.Val[jj]
          }
          rr
        },error=function(e){reason<<-conditionMessage(e);NULL})
        stat<-data.frame(id,study=mm$study[1],region=mm$brain_region[1],cell_type=mm$cell_type[1],case,control='Control',model,state=if(is.null(result))'untestable'else'complete',reason,n_units=nrow(dd),unit=if(any(mm$donor_pooled%in%c(TRUE,'True','TRUE')))'deposited donor pool'else'donor')
        statuses[[counter]]<-stat
        if(!is.null(result)) {
          for(c in c('id','study','region','cell_type','case','control','model','unit'))result[[c]]<-stat[[c]]
          write.csv(result,gzfile(file.path(out,'de',paste0(id,'.csv.gz'))),row.names=FALSE)
          dd$id<-id;inclusions[[length(inclusions)+1]]<-dd
          anchors[[length(anchors)+1]]<-result[result$gene%in%c('CD163','KCNIP4','APOE','TREM2','MSR1','HSPA1A','BIN1','RELN','CX3CR1','P2RY12'),,drop=FALSE]
        }
        write.csv(do.call(rbind,statuses),file.path(out,'status.csv'),row.names=FALSE)
        cat(id,stat$study,stat$cell_type,case,model,stat$state,reason,'\n');flush.console()
      }
    }
  }
  if(length(inclusions))write.csv(do.call(rbind,inclusions),file.path(out,'inclusions.csv'),row.names=FALSE)
  # Model-specific columns differ, so write anchor tables separately.
  for(i in seq_along(anchors))write.csv(anchors[[i]],file.path(out,paste0('anchors_',i,'.csv')),row.names=FALSE)
  writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
  jsonlite::write_json(list(scope='full QC-passing integrated dataset',models=length(statuses),complete=sum(vapply(statuses,function(s)s$state=='complete',logical(1)))),file.path(out,'COMPLETE.json'),pretty=TRUE)
}
