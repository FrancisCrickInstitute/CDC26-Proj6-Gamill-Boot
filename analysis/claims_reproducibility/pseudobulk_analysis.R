#!/usr/bin/env Rscript
# Donor-level expression contrasts and metadata sensitivity on retained nuclei.
suppressPackageStartupMessages({library(Matrix); library(edgeR); library(limma)})
args <- commandArgs(TRUE)
if (length(args) != 3) stop('Usage: pseudobulk_analysis.R pseudobulk_dir outdir enrichment.csv')
input <- args[1]; out <- args[2]
if (dir.exists(out)) stop('Output directory already exists')
dir.create(out, recursive=TRUE)
dir.create(file.path(out, 'de'))
enrich <- read.csv(args[3], stringsAsFactors=FALSE, na.strings=c('', 'n/a'))
genes <- read.csv(file.path(input, 'genes.csv'), stringsAsFactors=FALSE)
statuses <- list(); claims <- list(); variance <- list(); sensitivity <- list(); inclusions <- list()
status <- function(id, model, state, reason='', n=NA, residual_df=NA) {
  statuses[[length(statuses)+1]] <<- data.frame(id,model,state,reason,n,residual_df)
}
write_table <- function(x, name) write.csv(x,file.path(out,name),row.names=FALSE)
safe <- function(x) gsub('[^A-Za-z0-9_]+','_',x)
known <- function(x) x[!is.na(x)]
one <- function(x) { z <- unique(known(x)); if(length(z)>1) stop('Conflicting donor metadata'); if(length(z)) z[1] else NA }
wmean <- function(x,w) { ok <- !is.na(x); if(any(ok)) weighted.mean(x[ok],w[ok]) else NA_real_ }

fit_de <- function(counts, meta, covs) {
  design <- model.matrix(reformulate(c('condition',covs)), meta)
  if(qr(design)$rank != ncol(design)) stop('Confounded design: rank deficient')
  if(nrow(design)-ncol(design)<3) stop('Fewer than 3 residual degrees of freedom')
  if(any(table(meta$condition)<2)) stop('Fewer than 2 donors in a condition')
  y <- DGEList(counts=counts)
  keep <- filterByExpr(y,group=meta$condition)
  if(sum(keep)<100) stop('Fewer than 100 expressed genes')
  y <- calcNormFactors(y[keep,,keep.lib.sizes=FALSE])
  v <- voom(y,design,plot=FALSE)
  fit <- eBayes(lmFit(v,design),robust=TRUE)
  j <- match('conditioncase',colnames(design))
  tab <- topTable(fit,coef=j,number=Inf,sort.by='none')
  tab$gene_id <- rownames(tab)
  tab$gene <- genes$gene_symbol[match(tab$gene_id, genes$gene_id)]
  tab$SE <- fit$stdev.unscaled[,j] * sqrt(fit$s2.post)
  tab$CI_low <- tab$logFC-qt(.975,fit$df.total)*tab$SE
  tab$CI_high <- tab$logFC+qt(.975,fit$df.total)*tab$SE
  list(tab=tab, df=nrow(design)-ncol(design))
}

evaluate <- function(counts, meta, id, claim_gene=NA) {
  keep <- meta$n_cells>=20 & colSums(counts)>0 & !is.na(meta$condition)
  counts <- counts[,keep,drop=FALSE]; meta <- meta[keep,,drop=FALSE]
  meta$condition <- factor(meta$condition,c('ref','case'))
  if(nrow(meta)<6 || any(table(meta$condition)<2)) {
    status(id,'all','untestable','Need at least 6 donors total and 2 per condition',nrow(meta)); return(invisible(NULL))
  }
  # Same complete-case donors are used for adjusted and matched baseline fits.
  specs <- list(unadjusted=character(), age='age', sex='sex', age_sex=c('age','sex'),
                pmi='pmi_hours', rin='rin', sorting='fraction_neun',
                chemistry=c('fraction_dropseq','fraction_v2'), apoe='apoe4',
                age_sex_pmi=c('age','sex','pmi_hours'),
                age_sex_technical=c('age','sex','fraction_neun','fraction_dropseq','fraction_v2'))
  for(model in names(specs)) {
    cv <- specs[[model]]
    selected <- complete.cases(meta[,c('condition',cv),drop=FALSE])
    m <- meta[selected,,drop=FALSE]; z <- counts[,selected,drop=FALSE]
    # Constant terms have no estimable effect; record every such exclusion.
    constant <- cv[vapply(m[,cv,drop=FALSE],function(v) length(unique(v))<2,logical(1))]
    cv <- setdiff(cv,constant)
    if(length(constant)) status(id,model,'constant_terms',paste(constant,collapse=','),nrow(m))
    if(model!='unadjusted' && !length(cv)) {
      status(id,model,'untestable','All requested covariates missing or constant',nrow(m)); next
    }
    if(nrow(m)<6 || any(table(m$condition)<2)) {
      status(id,model,'untestable','Insufficient complete-case donors',nrow(m));next
    }
    for(c in cv) {
      if(is.numeric(m[[c]])) m[[c]] <- as.numeric(scale(m[[c]]))
      else m[[c]] <- droplevels(factor(m[[c]]))
    }
    result <- tryCatch(fit_de(z,m,cv),error=function(e) e)
    if(inherits(result,'error')) {status(id,model,'untestable',conditionMessage(result),nrow(m));next}
    tab <- result$tab
    tab$analysis_id <- id; tab$model <- model
    tab$n_ref <- sum(m$condition=='ref');tab$n_case <- sum(m$condition=='case')
    tab$method <- 'donor pseudobulk limma-voom; TMM; robust empirical Bayes'
    con <- gzfile(file.path(out,'de',paste0(safe(id),'__',model,'.csv.gz')),'wt')
    write.csv(tab,con,row.names=FALSE);close(con)
    status(id,model,'complete',paste('terms:',paste(cv,collapse='+')),nrow(m),result$df)
    inclusions[[length(inclusions)+1]] <<- data.frame(analysis_id=id,model=model,donor=m$donor,
                                                   condition=m$condition,n_cells=m$n_cells)
    if(!is.na(claim_gene)) {
      row <- tab[tab$gene==claim_gene,,drop=FALSE]
      if(nrow(row)==1) {
        row$verdict <- if(row$logFC>0) if(row$adj.P.Val<.05 && row$logFC>.1) 'reproduced_pseudobulk' else 'direction_only' else
          if(row$adj.P.Val<.05 && row$logFC<(-.1)) 'contradicted_pseudobulk' else 'not_reproduced'
        row$scope <- 'retained nuclei; author labels; donor pseudobulk adaptation, not full paper method'
        claims[[length(claims)+1]] <<- row
      } else status(id,model,'claim_untestable','Claim gene absent, filtered or ambiguous',nrow(m))
    }
    if(length(cv)) {
      baseline <- tryCatch(fit_de(z,m,character())$tab,error=function(e) NULL)
      if(!is.null(baseline)) {
        j <- match(tab$gene_id,baseline$gene_id)
        delta <- data.frame(analysis_id=id,model=model,gene_id=tab$gene_id,gene=tab$gene,
          baseline_logFC=baseline$logFC[j],adjusted_logFC=tab$logFC,
          baseline_FDR=baseline$adj.P.Val[j],adjusted_FDR=tab$adj.P.Val,
          sign_changed=sign(baseline$logFC[j])!=sign(tab$logFC))
        hit <- delta$baseline_FDR<.05 | delta$adjusted_FDR<.05 | delta$gene %in% c('CD163','KCNIP4','APOE','TREM2','MSR1')
        sensitivity[[length(sensitivity)+1]] <<- delta[hit,,drop=FALSE]
      }
    }
  }
  # Descriptive variance associations in independent donor pseudobulks.
  y <- calcNormFactors(DGEList(counts=counts))
  keep_gene <- filterByExpr(y,group=meta$condition)
  if(sum(keep_gene)>100) {
    expression <- cpm(y,log=TRUE,prior.count=2)[keep_gene,,drop=FALSE]
    pc <- prcomp(t(expression),center=TRUE,scale.=FALSE,rank.=min(10,nrow(meta)-2))
    scores <- pc$x; weights <- pc$sdev[seq_len(ncol(scores))]^2
    for(cv in c('condition','age','sex','pmi_hours','rin','fraction_neun','fraction_dropseq','fraction_v2','apoe4')) {
      sel <- !is.na(meta[[cv]])
      if(sum(sel)<6 || length(unique(meta[[cv]][sel]))<2) next
      d <- data.frame(value=meta[[cv]][sel]); mm <- model.matrix(~value,d)
      if(qr(mm)$rank<ncol(mm) || nrow(mm)-ncol(mm)<3) next
      centered <- scale(scores[sel,,drop=FALSE],center=TRUE,scale=FALSE)
      rss <- colSums(qr.resid(qr(mm),scores[sel,,drop=FALSE])^2)
      tss <- colSums(centered^2)
      r2 <- 1-rss/tss
      variance[[length(variance)+1]] <<- data.frame(analysis_id=id,covariate=cv,n=sum(sel),
        weighted_PC_R2=weighted.mean(r2,weights),
        scope='marginal association across first 10 donor PCs; not causal or unique variance')
    }
  }
}

for(level in c('coarse','author_claim')) {
  f <- file.path(input,paste0(level,'_metadata.csv'))
  if(!file.exists(f)) next
  meta <- read.csv(f,stringsAsFactors=FALSE,na.strings=c('','nan','None','<NA>'))
  for(c in c('age','pmi_hours','rin')) meta[[c]] <- suppressWarnings(as.numeric(meta[[c]]))
  e <- match(meta$donor,enrich$donor)
  for(c in c('age','sex','pmi_hours')) {
    fill <- is.na(meta[[c]]) & !is.na(e)
    meta[[c]][fill] <- enrich[[c]][e[fill]]
  }
  check <- !is.na(e) & !is.na(enrich$paper_pathology[e]) & !is.na(meta$pathology_stage)
  if(any(meta$pathology_stage[check]!=enrich$paper_pathology[e[check]])) stop('Pathology differs from paper donor table')
  con <- gzfile(file.path(input,paste0(level,'_counts.mtx.gz')),'rt')
  counts <- as(readMM(con),'CsparseMatrix');close(con)
  rownames(counts) <- genes$gene_id
  groups <- split(seq_len(nrow(meta)),paste(meta$study,meta$brain_region,meta$cell_type,sep='|'))
  for(ix in groups) {
    m <- meta[ix,,drop=FALSE]; cc <- counts[,ix,drop=FALSE]
    donors <- unique(m$donor)
    donor_matrix <- sparseMatrix(i=seq_len(nrow(m)),j=match(m$donor,donors),x=1,
                                 dims=c(nrow(m),length(donors)))
    donor_counts <- as.matrix(cc %*% donor_matrix)
    colnames(donor_counts) <- donors
    dm <- do.call(rbind,lapply(donors,function(d) {
      v <- m[m$donor==d,,drop=FALSE]; w <- v$n_cells
      data.frame(donor=d,n_cells=sum(w),diagnosis=one(v$diagnosis),pathology_stage=one(v$pathology_stage),
        age=one(v$age),sex=one(v$sex),pmi_hours=wmean(v$pmi_hours,w),rin=wmean(v$rin,w),
        apoe4=if(all(is.na(v$apoe_genotype))) NA else as.numeric(grepl('E4',one(v$apoe_genotype))),
        fraction_neun=weighted.mean(v$sort_fraction=='NeuN+',w),
        fraction_dropseq=weighted.mean(v$technology=='Drop-seq',w),
        fraction_v2=weighted.mean(v$technology=='10x 3prime v2',w))
    }))
    base_id <- paste(level,m$study[1],m$brain_region[1],m$cell_type[1],sep='|')
    contrasts <- if(level=='coarse') list(AD_vs_Control=c('Control','AD')) else list()
    if(level=='coarse' && m$study[1]=='GSE284141') contrasts <- list(
      EOAD_vs_Control=c('Control','AD (early-onset)'),DSAD_vs_Control=c('Control','AD (Down syndrome)'))
    if(level=='coarse' && m$study[1]=='GSE243292') contrasts$intermediate_vs_low <- c('low','intermediate')
    if(level=='author_claim' && startsWith(m$cell_type[1],'Ex5:')) contrasts <- list(
      intermediate_vs_low=c('low','intermediate'),high_vs_intermediate=c('intermediate','high'))
    for(nm in names(contrasts)) {
      vals <- if(grepl('intermediate',nm)) dm$pathology_stage else dm$diagnosis
      dm$condition <- ifelse(vals==contrasts[[nm]][1],'ref',ifelse(vals==contrasts[[nm]][2],'case',NA))
      id <- paste(base_id,nm,sep='|')
      message(id)
      eligible_claim <- level=='author_claim' && nm=='intermediate_vs_low' &&
        m$brain_region[1] %in% c('Prefrontal cortex (BA9)','Primary visual cortex (BA17)')
      tryCatch(evaluate(donor_counts,dm,id,if(eligible_claim) 'KCNIP4' else NA),
               error=function(e) status(id,'all','failed',conditionMessage(e)))
      write_table(do.call(rbind,statuses),'model_status.csv')
    }
  }
}
for(item in c('claims','variance','sensitivity','inclusions')) {
  x <- get(item)
  if(length(x)) write_table(do.call(rbind,x),paste0(item,'.csv'))
}
write_table(do.call(rbind,statuses),'model_status.csv')
writeLines(capture.output(sessionInfo()),file.path(out,'sessionInfo.txt'))
jsonlite::write_json(list(completed_utc=format(Sys.time(),tz='UTC'),
  failed_models=sum(vapply(statuses,function(x) x$state=='failed',logical(1))),
  method='TMM/limma-voom; not a literal reproduction of MAST/DESeq2'),file.path(out,'COMPLETE.json'),pretty=TRUE)
