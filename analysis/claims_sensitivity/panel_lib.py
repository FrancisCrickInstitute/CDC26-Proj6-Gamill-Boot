"""Shared plumbing for the per-paper sensitivity panels.

Each paper keeps its own script, conditions and model. This module only loads the frozen
validation code and inputs, builds cell masks, runs an R model over a table of conditions and
writes results in one long format. It contains no statistical model of its own.
"""
import gzip
import hashlib
import importlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT = Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot')
PROD = PROJECT / 'results/biology_reproducibility/claims_production_20261113T114044Z'
FROZEN = PROD / 'code_integrated'
ARM_TAGS = ['fable_nobig', 'fable_full', 'custom_nobig', 'custom_full', 'clawbio_nobig', 'clawbio_full']
# Stops that a model raises by design when a condition cannot support it. Anything else fails the run.
DESIGNED_STOPS = (
    'Fewer than two donors per group after cell and covariate filters',
    'Confounded design or fewer than two residual degrees of freedom',
    'Fewer than three cells per group',
    'Fewer than two replicate units per group',
    'Fewer than three residual degrees of freedom',
)

R_DRIVER = r"""
args<-commandArgs(TRUE); inp<-args[1]; case<-args[2]; control<-args[3]
x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix')
rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
m<-read.csv(file.path(inp,'metadata.csv'),stringsAsFactors=FALSE)
stopifnot(ncol(x)==nrow(m),all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
masks<-as.matrix(read.csv(file.path(inp,'masks.csv'),check.names=FALSE))
cond<-read.csv(file.path(inp,'conditions.csv'),stringsAsFactors=FALSE,na.strings=character())
want<-readLines(file.path(inp,'report_genes.txt'))
out<-list(); st<-list()
for(i in seq_len(nrow(cond))){
 k<-masks[,cond$mask_id[i]]==1
 covs<-if(is.na(cond$covariates[i])||nchar(cond$covariates[i])==0) character() else strsplit(as.character(cond$covariates[i]),';',fixed=TRUE)[[1]]
 r<-tryCatch({
  if(cond$fn[i]=='pb_fit') pb_fit(x[,k,drop=FALSE],m[k,,drop=FALSE],case,control,covs,min_cells=cond$min_cells[i])
  else if(cond$fn[i]=='cell_edger') cell_edger(x[,k,drop=FALSE],m[k,,drop=FALSE],case,control)
  else if(cond$fn[i]=='pool_edger') pool_edger(x[,k,drop=FALSE],m[k,,drop=FALSE],case,control,cond$min_cells[i])
  else stop('Unknown model function')},error=function(e) conditionMessage(e))
 if(is.character(r)){
  st[[i]]<-data.frame(condition_id=cond$condition_id[i],state='stopped',reason=r,n_case=NA,n_control=NA,n_cells=NA,n_genes_tested=NA,n_padj_lt_05=NA)
 }else{
  st[[i]]<-data.frame(condition_id=cond$condition_id[i],state='complete',reason='',n_case=r$n_case[1],n_control=r$n_control[1],n_cells=r$n_cells[1],n_genes_tested=sum(is.finite(r$pval)),n_padj_lt_05=sum(r$padj<0.05,na.rm=TRUE))
  if(!'SE'%in%names(r)) r$SE<-NA
  rr<-r[r$gene%in%want,c('gene','logFC','SE','pval','padj'),drop=FALSE]
  if(nrow(rr)>0){rr$condition_id<-cond$condition_id[i]; out[[length(out)+1]]<-rr}
  if(cond$save_full[i]==1) write.csv(r,gzfile(file.path(inp,paste0('de_full_',i,'.csv.gz'))),row.names=FALSE)
 }
 cat(cond$condition_id[i],st[[i]]$state,st[[i]]$reason,'\n')
}
write.csv(do.call(rbind,st),file.path(inp,'status.csv'),row.names=FALSE)
res<-if(length(out)) do.call(rbind,out) else data.frame(gene=character(),logFC=numeric(),SE=numeric(),pval=numeric(),padj=numeric(),condition_id=character())
write.csv(res,file.path(inp,'results.csv'),row.names=FALSE)
"""

POOL_EDGER = r"""
pool_edger<-function(x,m,case,control,min_cells){
 keep<-m$diagnosis%in%c(case,control); x<-x[,keep,drop=FALSE]; m<-m[keep,,drop=FALSE]
 keys<-unique(as.character(m$donor_id)); ix<-match(m$donor_id,keys)
 z<-x%*%sparseMatrix(i=seq_len(ncol(x)),j=ix,x=1,dims=c(ncol(x),length(keys)))
 meta<-m[match(keys,m$donor_id),,drop=FALSE]; meta$n_cells<-tabulate(ix,length(keys)); ok<-meta$n_cells>=min_cells
 meta<-meta[ok,,drop=FALSE]; z<-as.matrix(z[,ok,drop=FALSE]); colnames(z)<-as.character(meta$donor_id)
 group<-factor(meta$diagnosis,levels=c(control,case))
 if(any(table(group)<2)) stop('Fewer than two replicate units per group')
 if(length(group)-2<3) stop('Fewer than three residual degrees of freedom')
 y<-DGEList(z); y<-y[filterByExpr(y,group=group),,keep.lib.sizes=FALSE]; y<-calcNormFactors(y)
 design<-model.matrix(~group); y<-estimateDisp(y,design); fit<-glmQLFit(y,design)
 t<-topTags(glmQLFTest(fit,coef=2),n=Inf,sort.by='none')$table
 data.frame(gene=rownames(t),logFC=t$logFC,pval=t$PValue,padj=t$FDR,n_case=sum(group==case),n_control=sum(group==control),n_cells=sum(meta$n_cells),method='replicate-unit pseudobulk edgeR QLF (adaptation, not the paper method)')
}
"""


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(8388608), b''):
            h.update(block)
    return h.hexdigest()


def paper_module(name, frozen=FROZEN):
    """Import a frozen per-paper validation script so its model and scoring are reused verbatim."""
    if str(frozen) not in sys.path:
        sys.path.insert(0, str(frozen))
    return importlib.import_module('papers.' + name)


def r_functions(module):
    """The paper script's R function definitions, without its command-line entry point."""
    return module.R_MODEL.split('a<-commandArgs(TRUE)')[0]


def load_original(module, lock_path, study):
    lock = json.loads(Path(lock_path).read_text())
    x, m, genes = module.extract(lock, study)
    return x.tocsr(), m, pd.Index(genes), lock


def load_claims(paper, frozen=FROZEN):
    claims = pd.read_csv(Path(frozen) / 'claims.csv').fillna({'brain_region': ''})
    return claims[claims.paper.eq(paper)].copy(), sorted(claims.gene.unique())


def retained_masks(run, study, cell_ids):
    """For each arm x pool, which of these deposited cells that run kept (exact cell-ID join)."""
    masks, support = {}, {}
    for tag in ARM_TAGS:
        path = Path(run) / 'retained_ids' / f'{tag}.parquet'
        if not path.exists():
            continue
        t = pd.read_parquet(path, columns=['cell', 'study', 'keep'])
        t = t[t.study.eq(study) & t.keep]
        if t.empty:
            continue
        kept = set(t.cell.str.split(':', n=1).str[1])
        masks['cells:' + tag] = np.fromiter((c in kept for c in cell_ids), dtype=bool, count=len(cell_ids))
        support[tag] = int(masks['cells:' + tag].sum())
    return masks, support


def donor_factors(run, study, cell_ids, donor_ids, factors, tag='fable_nobig'):
    """Donor-level factor values from the canonical harmonised metadata, joined through cells."""
    t = pd.read_parquet(Path(run) / 'retained_ids' / f'{tag}.parquet', columns=['cell', 'study', 'donor'])
    t = t[t.study.eq(study)]
    canon = pd.Series(t.donor.to_numpy(), index=t.cell.str.split(':', n=1).str[1])
    link = pd.DataFrame({'donor_id': np.asarray(donor_ids), 'canon': canon.reindex(cell_ids).to_numpy()}).dropna()
    best = link.groupby('donor_id').canon.agg(lambda s: s.value_counts().index[0])
    table = pd.read_csv(Path(run) / 'design' / f'donor_table_{tag}.csv')
    table = table[table.study.eq(study)].set_index('donor')
    out = pd.DataFrame(index=best.index)
    out['canonical_donor'] = best
    for factor in factors:
        if factor in table:
            out[factor] = best.map(table[factor])
    return out


def cell_qc(x, genes):
    depth = np.asarray(x.sum(axis=1)).ravel()
    mt = np.asarray(x[:, np.flatnonzero(genes.str.startswith('MT-'))].sum(axis=1)).ravel()
    n_genes = np.asarray((x > 0).sum(axis=1)).ravel()
    return pd.DataFrame({'depth': depth, 'pct_mt': 100 * mt / np.maximum(depth, 1), 'n_genes': n_genes})


def unit_expression(x, genes, meta, report_genes, extra=()):
    """Replicate-unit pseudobulk log2 CPM for the reported genes: the data behind every estimate."""
    keys, inverse = np.unique(meta.donor_id.astype(str).to_numpy(), return_inverse=True)
    lib = np.zeros(len(keys))
    np.add.at(lib, inverse, np.asarray(x.sum(axis=1)).ravel())
    rows = []
    first = meta.assign(_u=inverse).drop_duplicates('_u').set_index('_u')
    n_cells = np.bincount(inverse, minlength=len(keys))
    for gene in report_genes:
        if gene not in genes:
            continue
        col = np.asarray(x[:, genes.get_loc(gene)].todense()).ravel()
        count = np.zeros(len(keys))
        np.add.at(count, inverse, col)
        detected = np.zeros(len(keys))
        np.add.at(detected, inverse, (col > 0).astype(float))
        for u, key in enumerate(keys):
            rows.append({'donor_id': key, 'diagnosis': first.diagnosis[u], 'gene': gene, 'count': count[u], 'library_size': lib[u], 'n_cells': int(n_cells[u]),
                         'log2_cpm': float(np.log2((count[u] + 0.5) / (lib[u] + 1) * 1e6)), 'frac_cells_detected': detected[u] / max(n_cells[u], 1),
                         **{e: first[e][u] for e in extra if e in first}})
    return pd.DataFrame(rows)


def run_r(work, functions, x, meta, genes, masks, conditions, report_genes, case, control):
    """Run one contrast: every condition is the same R function applied to a masked cell set."""
    from scipy import io
    work.mkdir(parents=True, exist_ok=True)  # a failed attempt may have left partial inputs; they are rewritten
    meta.to_csv(work / 'metadata.csv', index_label='cell_id')
    pd.DataFrame({'gene': genes}).to_csv(work / 'genes.csv', index=False)
    with gzip.open(work / 'counts.mtx.gz', 'wb', compresslevel=1) as f:
        io.mmwrite(f, x.T, field='integer')
    mask_ids = {name: f'm{i}' for i, name in enumerate(masks)}
    pd.DataFrame({mask_ids[k]: v.astype(int) for k, v in masks.items()}).to_csv(work / 'masks.csv', index=False)
    table = pd.DataFrame(conditions)
    table['mask_id'] = table['mask'].map(mask_ids)
    table.to_csv(work / 'conditions.csv', index=False)
    (work / 'report_genes.txt').write_text('\n'.join(report_genes) + '\n')
    (work / 'model.R').write_text(functions + R_DRIVER)
    with (work / 'model.log').open('w') as log:
        subprocess.run(['Rscript', str(work / 'model.R'), str(work), case, control], stdout=log, stderr=subprocess.STDOUT, check=True)
    status = pd.read_csv(work / 'status.csv').fillna({'reason': ''})
    unexpected = status[status.state.eq('stopped') & ~status.reason.apply(lambda r: any(s in r for s in DESIGNED_STOPS))]
    if len(unexpected):
        raise RuntimeError('Unexpected model errors:\n' + unexpected.to_string())
    status['state'] = status.state.replace({'stopped': 'untestable'})
    return pd.read_csv(work / 'results.csv'), status.merge(table.drop(columns=['mask_id']), on='condition_id')


def score(module, claims, results, status, extra):
    """One row per claim x condition, scored with the paper script's own verdict function."""
    rows = []
    for _, s in status.iterrows():
        res = results[results.condition_id.eq(s.condition_id)] if len(results) else results
        for _, claim in claims.iterrows():
            base = {**extra, 'claim_id': claim.claim_id, 'gene': claim.gene, 'cell_type': claim.cell_type, 'direction': claim.direction,
                    'case': claim.case, 'control': claim.control, 'condition_id': s.condition_id, 'family': s.family, 'detail': s.detail,
                    'model_fn': s.fn, 'covariates': s.covariates, 'min_cells': s.min_cells, 'n_case': s.n_case, 'n_control': s.n_control,
                    'n_cells': s.n_cells, 'n_genes_tested': s.n_genes_tested, 'n_padj_lt_05': s.n_padj_lt_05}
            if s.state != 'complete':
                rows.append({**base, 'state': 'untestable', 'verdict': 'untestable', 'reason': s.reason})
                continue
            found = res[res.gene.eq(claim.gene)]
            estimate = None if found.empty else found.iloc[0].to_dict()
            verdict, why = module.verdict(claim, estimate)
            rows.append({**base, 'state': 'complete', **({} if estimate is None else {k: estimate[k] for k in ['logFC', 'SE', 'pval', 'padj']}), 'verdict': verdict, 'reason': why})
    return pd.DataFrame(rows)


def baseline_check(rows, verdict_csv, condition_id, label):
    """Compare a condition with the team's verified verdict table for the same input."""
    ref = pd.read_csv(verdict_csv).set_index('claim_id')
    mine = rows[rows.condition_id.eq(condition_id)].set_index('claim_id')
    out = []
    for claim_id, r in ref.iterrows():
        if claim_id not in mine.index:
            continue
        q = mine.loc[claim_id]
        out.append({'check': label, 'claim_id': claim_id, 'ref_verdict': r.verdict, 'my_verdict': q.verdict,
                    'ref_logFC': r.get('logFC'), 'my_logFC': q.get('logFC'), 'ref_pval': r.get('pval'), 'my_pval': q.get('pval'),
                    'abs_diff_logFC': abs(float(r.get('logFC')) - float(q.get('logFC'))) if pd.notna(r.get('logFC')) and pd.notna(q.get('logFC')) else np.nan,
                    'verdict_match': r.verdict == q.verdict})
    return pd.DataFrame(out)


def finish(out, rows, units, checks, panel, sources):
    rows.to_csv(out / 'sensitivity_rows.csv', index=False)
    if units is not None:
        units.to_csv(out / 'unit_expression.csv', index=False)
    checks.to_csv(out / 'baseline_check.csv', index=False)
    (out / 'panel.json').write_text(json.dumps(panel, indent=2, default=str))
    original = checks[checks.check.eq('original')]
    if original.empty or not original.verdict_match.all() or (original.abs_diff_logFC.fillna(0) > 1e-6).any():
        (out / 'BASELINE_MISMATCH.txt').write_text(checks.to_string())
        raise RuntimeError('Baseline on the deposited data does not reproduce the verified result')
    receipt = {'panel': panel.get('paper'), 'sources': sources, 'rows': int(len(rows)), 'conditions': int(rows.condition_id.nunique()),
               'outputs': {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob('*')) if p.is_file() and p.suffix in ('.csv', '.json')}}
    (out / 'COMPLETE.json').write_text(json.dumps(receipt, indent=2))


def panel_dir(run, paper):
    """Output folder for one paper; a completed panel is never overwritten."""
    out = Path(run) / 'panels' / paper
    if (out / 'COMPLETE.json').exists():
        raise RuntimeError(f'{out} already holds a completed panel; use a new run directory')
    out.mkdir(parents=True, exist_ok=True)
    return out
