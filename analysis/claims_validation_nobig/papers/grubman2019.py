"""grubman2019: edger.

This file owns this paper's analysis and scoring; no central analysis dispatcher.
Only input integrity and H5AD decoding use shared infrastructure.
The six-study biological validation remains pending.
"""
import argparse
import datetime
import gzip
import json
import os
import subprocess
import sys
import traceback
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import ROOT, SOURCE, STUDIES, sha, validate_lock
PAPER = 'grubman2019'
CONFIG = {'paper': 'grubman2019',
 'study': 'GSE138852',
 'primary_method': 'edger',
 'primary_unavailable_reason': None,
 'interpretation': 'Paper-method reconstruction on the frozen input; input mode and '
                   'population are recorded separately.',
 'claim_count': 12,
 'seed': 20261113}
R_MODEL = r"""
suppressPackageStartupMessages({library(Matrix);library(edgeR)})
cell_edger<-function(x,m,case,control){
 keep<-m$diagnosis%in%c(case,control);x<-x[,keep,drop=FALSE];m<-m[keep,,drop=FALSE];group<-factor(m$diagnosis,levels=c(control,case));if(any(table(group)<3))stop('Fewer than three cells per group')
 x<-x[rowSums(x)>0,,drop=FALSE];design<-model.matrix(~group);y<-DGEList(x);y<-calcNormFactors(y);y<-estimateDisp(y,design);fit<-glmQLFit(y,design);t<-topTags(glmQLFTest(fit,coef=2),n=Inf,sort.by='none')$table
 data.frame(gene=rownames(t),logFC=t$logFC,pval=t$PValue,padj=t$FDR,n_case=sum(group==case),n_control=sum(group==control),n_cells=ncol(x),method='cell-level edgeR QLF; disclosed normalization assumption TMM')
}
a<-commandArgs(TRUE)
if(length(a)>0){
 inp<-a[1];case<-a[2];control<-a[3];out<-a[4]
 x<-as(readMM(gzfile(file.path(inp,'counts.mtx.gz'))),'CsparseMatrix')
 rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
 m<-read.csv(file.path(inp,'metadata.csv'))
 stopifnot(ncol(x)==nrow(m),all(is.finite(x@x)),all(x@x>=0),all(x@x==round(x@x)))
 r<-cell_edger(x,m,case,control)
 write.csv(r,out,row.names=FALSE)
}
"""

def verdict(claim, estimate):
    import math
    if estimate is None:
        return ('untestable', 'Gene absent or excluded by the declared method filter.')
    fc = float(estimate['logFC'])
    p = float(estimate['padj'])
    alpha = float(claim['alpha'])
    cut = float(claim['min_abs_logfc'])
    reason = ''
    if not math.isfinite(fc):
        return ('untestable', 'No finite model estimate.')
    same = fc > 0 if claim['direction'] == 'up' else fc < 0
    sig = math.isfinite(p) and p < alpha and (abs(fc) > cut)
    return (('reproduced' if sig else 'direction_only') if same else 'contradicted' if sig else 'not_reproduced', reason)

def extract(lock, study):
    import h5py, numpy as np, pandas as pd
    from scipy import sparse
    from h5ad_metadata import read_frame
    schema = json.loads(Path(lock['schema']['path']).read_text())
    with h5py.File(lock['source']['path']) as h:
        obs = read_frame(h['obs'])
        var = read_frame(h['var'])
        if set(obs[schema['columns']['study']].unique()) != set(lock['studies']):
            raise ValueError('Unexpected studies in input')
        m = pd.DataFrame({k: obs[v] for k, v in schema['columns'].items()}, index=obs.index)
        for col, values in schema.get('value_maps', {}).items():
            m[col] = m[col].replace(values)
        use = (m.study.notna() if lock['population']=='pooled' else m.study.eq(study)).to_numpy()
        m = m.loc[use].copy()
        if lock['population']=='pooled':
            m['donor_id'] = m['study'].astype(str) + ':' + m['donor_id'].astype('string')
        labels = pd.read_csv(lock['labels']['path'], dtype=str).set_index('cell_id')
        for col in labels:
            m[col] = labels[col].reindex(m.index)
        symbols = (pd.Series(var.index, index=var.index) if schema['gene_col']=='__index__' else var[schema['gene_col']].fillna(pd.Series(var.index, index=var.index))).astype(str).replace(schema.get('gene_aliases', {}))
        codes, genes = pd.factorize(symbols)
        mapper = sparse.csr_matrix((np.ones(len(var)), (np.arange(len(var)), codes)), shape=(len(var), len(genes)))
        a = h['layers/counts']
        if a.attrs.get('encoding-type') not in ['csr_matrix', b'csr_matrix']:
            raise ValueError('Raw matrix must use CSR storage')
        ptr = a['indptr'][:]
        parts = []
        for st in range(0, len(obs), 2000):
            en = min(st + 2000, len(obs))
            mask = use[st:en]
            if not mask.any():
                continue
            lo, hi = (int(ptr[st]), int(ptr[en]))
            values = a['data'][lo:hi]
            if not (np.isfinite(values).all() and (values >= 0).all() and (values == np.round(values)).all()):
                raise ValueError('Counts are not finite nonnegative integers')
            x = sparse.csr_matrix((values, a['indices'][lo:hi], ptr[st:en + 1] - lo), shape=(en - st, len(var)))
            parts.append(x[mask] @ mapper)
        if not parts:
            raise ValueError('No cells for the declared study')
        return (sparse.vstack(parts).tocsr(), m, genes)

def finish(claims, rows, out, lock):
    import pandas as pd
    result = pd.DataFrame(rows)
    if set(result.claim_id) != set(claims.claim_id) or result.claim_id.duplicated().any():
        raise ValueError('Incomplete or duplicated verdict set')
    result['input_mode'] = lock['mode']
    result['population'] = lock['population']
    result['source_sha256'] = lock['source']['sha256']
    result.to_csv(out / 'verdicts.csv', index=False)
    return result.verdict.value_counts().to_dict()

def run_panel(lock, out):
    import numpy as np, pandas as pd
    from scipy import io
    cfg = CONFIG
    claims = pd.read_csv(ROOT / 'claims.csv').fillna({'brain_region': ''})
    claims = claims[claims.paper.eq('grubman2019')]
    if len(claims) != cfg['claim_count']:
        raise ValueError('Unexpected claim count')
    rows = []
    x, m, genes = extract(lock, cfg['study'])
    np.random.seed(lock['seed'])
    keys = ['cell_type', 'data_label', 'label_column', 'case', 'control', 'brain_region']
    for k, (values, c) in enumerate(claims.groupby(keys, dropna=False, sort=False)):
        cell, label, column, case, control, region = values
        reason = ''
        de = None
        dest = out / f'contrast_{k:03d}'
        dest.mkdir()
        if cell in ['a2', 'OPC subpopulations']:
            reason = 'Exact reference population is unspecified or ambiguous; no replacement contrast.'
        elif column not in m or not m[column].eq(label).any():
            reason = 'Frozen exact author label unavailable; no new subtype inference.'
        else:
            take = m[column].eq(label) & m.diagnosis.isin([case, control])
            if region:
                take = take & m.brain_region.eq(region)
            mm = m.loc[take].copy()
            xx = x[take.to_numpy()]
            if mm.empty or not set([case, control]) <= set(mm.diagnosis):
                reason = 'No exact region, annotation and disease comparison in frozen metadata.'
            elif mm.donor_id.isna().any():
                reason = 'Missing donor identifiers.'
            elif any(mm.diagnosis.value_counts().reindex([case, control], fill_value=0) < 3):
                reason = 'Fewer than three cells per group.'
            else:
                mm.to_csv(dest / 'metadata.csv', index_label='cell_id')
                pd.DataFrame({'gene': genes}).to_csv(dest / 'genes.csv', index=False)
                with gzip.open(dest / 'counts.mtx.gz', 'wb', compresslevel=1) as f:
                    io.mmwrite(f, xx.T, field='integer')
                (dest / 'model.R').write_text(R_MODEL)
                with (dest / 'model.log').open('w') as log:
                    subprocess.run(['Rscript', str(dest / 'model.R'), str(dest), case, control, str(dest / 'de_results.csv')], stdout=log, stderr=subprocess.STDOUT, check=True)
                de = pd.read_csv(dest / 'de_results.csv')
        if de is not None:
            if de.gene.duplicated().any():
                raise ValueError('DE table has duplicate symbols')
            de.to_csv(dest / 'de_results.csv.gz', index=False)
        for _, claim in c.iterrows():
            found = None if de is None else de[de.gene.eq(claim.gene)]
            estimate = None if found is None or found.empty else found.iloc[0].to_dict()
            v, why = ('untestable', reason) if reason else verdict(claim, estimate)
            rows.append({**claim.to_dict(), **({} if estimate is None else estimate), 'verdict': v, 'reason': why, 'method': 'edger', 'scope': lock['mode'] + ':' + lock['population']})
    return finish(claims, rows, out, lock)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--lock', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    for name in ['OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS']:
        os.environ[name] = '1'
    lock_hash = sha(a.lock)
    lock = json.loads(a.lock.read_text())
    validate_lock(lock)
    if lock['mode']=='paper' and lock['paper']!=PAPER:
        raise ValueError('Paper input lock belongs to another paper')
    a.out.mkdir(parents=True, exist_ok=False)
    (a.out / 'frozen_lock.json').write_text(json.dumps(lock, indent=2))
    try:
        counts = run_panel(lock, a.out)
        if sha(a.lock) != lock_hash:
            raise ValueError('Lock changed during execution')
        validate_lock(lock)
        receipt = {'paper': PAPER, 'input_mode': lock['mode'], 'population': lock['population'], 'source': lock['source'], 'lock_sha256': sha(a.lock), 'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'verdict_counts': counts, 'outputs': {str(f.relative_to(a.out)): sha(f) for f in sorted(a.out.rglob('*')) if f.is_file()}}
        (a.out / 'COMPLETE.json').write_text(json.dumps(receipt, indent=2))
    except Exception:
        (a.out / 'FAILED.txt').write_text(traceback.format_exc())
        raise
if __name__ == '__main__':
    main()
