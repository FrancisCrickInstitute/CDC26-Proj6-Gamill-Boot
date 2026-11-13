"""Donor-level sensitivity across arms, pools, studies and metadata factors (Parts C, D and E).

Every estimate here is a replicate-unit (donor, pool or library) limma-voom fit on raw-count
pseudobulk. These are donor-aware adaptations: they are never the paper method and never a
reproduction verdict. Conditions were fixed before any result was seen.

For each study, each registered disease contrast and each shared cell-type label:

  arm:<tag>          unadjusted contrast in each arm x pool run (same donors and diagnoses; only
                     the retained cells and their labels differ)
  On the canonical run (Fable no-big; Fable full pool for GSE263468):
  adj:<factor>       add one donor-level factor that varies in the study (sex, age, PMI, RIN,
                     APOE e4 carrier, TREM2 R47H, two-level batch)
  cc:<factor>        the unadjusted model on the same complete-case donors as adj:<factor>
  adjqc:<metric>     add one donor-level quality metric (log10 cells, mean mitochondrial %, mean
                     log10 depth, mean ambient contamination, mean ribosomal %)
  lodo:<donor>       leave one donor out (only where the study has its own registered claim)
  label:author=<x>   deposited author label instead of the arm's label (own claims only)
  dx:<coding>        GSE287652 only: alternative case definitions found in the arms' metadata

GSE263468 only (the one study where technical factors vary within a study):
  technical:joint    libraries as units, donor fixed effects, sorting + chemistry + region
  technical:<factor> the same with one technical factor at a time

Support rules (project standard): >= 20 cells per profile, >= 2 units per group and >= 6 in
total, >= 3 residual degrees of freedom. A model that fails them is `untestable`.
Usage: python 05_pseudobulk_panels.py <run_dir> <study> [<version suffix>]
"""
import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import io, sparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from factors import ARM, POOL

import os
FROZEN_CLAIMS = Path(os.environ.get('SENS_CLAIMS', '/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/claims_production_20261113T114044Z/code_integrated/claims.csv'))
TAGS = ['fable_nobig', 'fable_full', 'custom_nobig', 'custom_full', 'clawbio_nobig', 'clawbio_full']
LABELS = ['Microglia/PVM', 'Oligodendrocyte', 'Endothelial', 'Mural cell', 'Astrocyte', 'Inhibitory neuron', 'Excitatory neuron']
STRESS_GENES = ['FOS', 'JUN', 'DNAJB1', 'HSPB1']
MIN_CELLS = 20
CONTRASTS = {
    'GSE138852': [('AD', 'Control')],
    'GSE243292': [('AD', 'Control'), ('Pathological aging (amyloid only)', 'Control')],
    'GSE303823': [('AD', 'Control'), ('DLB', 'Control'), ('PDD', 'Control')],
    'GSE284141': [('DSAD', 'Control'), ('EOAD', 'Control'), ('DSAD', 'EOAD')],
    'GSE327289': [('AD', 'Control')],
    'GSE287652': [('Preclinical AD neuropathology', 'Control')],
    'GSE263468': [('AD', 'Control'), ('PART', 'Control')],
}
# Claim cell types on the shared vocabulary, and each study's own registered claims.
CLAIM_LABEL = {'Microglia': 'Microglia/PVM', 'Oligodendrocyte': 'Oligodendrocyte', 'Endothelial cell': 'Endothelial', 'Endothelial': 'Endothelial',
               'Capillary EC': 'Endothelial', 'Pericyte': 'Mural cell', 'Astrocyte': 'Astrocyte', 'Inhibitory neuron': 'Inhibitory neuron',
               'Excitatory neuron': 'Excitatory neuron'}
NUMERIC = ['age', 'pmi_hours', 'rin']

R_DRIVER = r"""
suppressPackageStartupMessages({library(Matrix);library(edgeR);library(limma)})
for(inp in readLines(commandArgs(TRUE)[1])){
 x<-as.matrix(readMM(gzfile(file.path(inp,'counts.mtx.gz')))); rownames(x)<-read.csv(file.path(inp,'genes.csv'))$gene
 u<-read.csv(file.path(inp,'units.csv'),check.names=FALSE)
 cond<-read.csv(file.path(inp,'conditions.csv'),stringsAsFactors=FALSE,check.names=FALSE)
 want<-readLines(file.path(inp,'report_genes.txt')); out<-list(); st<-list()
 for(i in seq_len(nrow(cond))){
  k<-u[[cond$mask[i]]]==1; cols<-strsplit(cond$columns[i],';',fixed=TRUE)[[1]]; rep<-strsplit(cond$report[i],';',fixed=TRUE)[[1]]
  r<-tryCatch({
   D<-cbind(Intercept=1,as.matrix(u[k,cols,drop=FALSE]))
   if(any(!is.finite(D))) stop('Missing design values')
   if(qr(D)$rank<ncol(D)) stop('Confounded design')
   if(nrow(D)-ncol(D)<3) stop('Fewer than three residual degrees of freedom')
   y<-DGEList(x[,k,drop=FALSE]); y<-y[filterByExpr(y,design=D),,keep.lib.sizes=FALSE]; y<-calcNormFactors(y)
   v<-voom(y,D); fit<-eBayes(lmFit(v,D),robust=TRUE)
   do.call(rbind,lapply(rep,function(cf){t<-topTable(fit,coef=cf,number=Inf,sort.by='none',confint=TRUE)
    data.frame(coef=cf,gene=rownames(t),logFC=t$logFC,ci_low=t$CI.L,ci_high=t$CI.R,pval=t$P.Value,padj=t$adj.P.Val,n_genes_tested=nrow(t),n_padj_lt_05=sum(t$adj.P.Val<0.05),resid_df=nrow(D)-ncol(D))}))
  },error=function(e) conditionMessage(e))
  if(is.character(r)){st[[i]]<-data.frame(condition_id=cond$condition_id[i],state='stopped',reason=r,n_genes_tested=NA,n_padj_lt_05=NA,resid_df=NA)
  }else{st[[i]]<-data.frame(condition_id=cond$condition_id[i],state='complete',reason='',n_genes_tested=r$n_genes_tested[1],n_padj_lt_05=r$n_padj_lt_05[1],resid_df=r$resid_df[1])
   rr<-r[r$gene%in%want,c('coef','gene','logFC','ci_low','ci_high','pval','padj'),drop=FALSE]
   if(nrow(rr)>0){rr$condition_id<-cond$condition_id[i]; out[[length(out)+1]]<-rr}}
 }
 write.csv(do.call(rbind,st),file.path(inp,'status.csv'),row.names=FALSE)
 res<-if(length(out)) do.call(rbind,out) else data.frame(coef=character(),gene=character(),logFC=numeric(),ci_low=numeric(),ci_high=numeric(),pval=numeric(),padj=numeric(),condition_id=character())
 write.csv(res,file.path(inp,'results.csv'),row.names=FALSE)
 cat(inp,'done\n')
}
"""
DESIGNED_STOPS = ('Confounded design', 'Fewer than three residual degrees of freedom')
_cache = {}


def safe(text):
    return re.sub(r'[^A-Za-z0-9]+', '_', str(text)).strip('_')


def load_pb(run, tag, study):
    folder = run / 'pseudobulk' / (f'{tag}_{study}' if tag.startswith('clawbio') else tag)
    if not (folder / 'COMPLETE.json').exists():
        return None
    if folder not in _cache:
        _cache.clear()
        _cache[folder] = (sparse.load_npz(folder / 'counts.npz').tocsr(), pd.read_csv(folder / 'profiles.csv', dtype={'donor': str, 'sample': str, 'label': str}),
                          pd.read_csv(folder / 'genes.csv').gene.astype(str).to_numpy())
    counts, prof, genes = _cache[folder]
    prof = prof[prof.study.eq(study)]
    return counts, prof, genes


def units(counts, prof, kind, label, by):
    """Sum profiles of one label to replicate units (`by` = donor or sample); keep supported units."""
    p = prof[prof.label_kind.eq(kind) & prof.label.eq(label)]
    if p.empty:
        return None, None
    keys, inverse = np.unique(p[by].to_numpy(), return_inverse=True)
    agg = sparse.csr_matrix((np.ones(len(p)), (inverse, np.arange(len(p)))), shape=(len(keys), len(p))) @ counts[p.profile.to_numpy()]
    meta = pd.DataFrame({'unit': keys, 'n_cells': np.bincount(inverse, weights=p.n_cells.to_numpy(), minlength=len(keys))})
    for col in [c for c in p.columns if c.endswith('_mean')]:
        weighted = np.bincount(inverse, weights=(p[col].fillna(0) * p.n_cells).to_numpy(), minlength=len(keys))
        meta[col] = weighted / np.maximum(meta.n_cells.to_numpy(), 1)
    if by == 'sample':
        meta['donor'] = p.drop_duplicates('sample').set_index('sample').donor.reindex(keys).to_numpy()
    ok = (meta.n_cells >= MIN_CELLS).to_numpy()
    return np.asarray(agg.todense())[ok], meta[ok].reset_index(drop=True)


def donor_covariates(canon):
    c = canon.copy()
    out = pd.DataFrame({'donor': c.donor.astype(str), 'diagnosis': c.diagnosis})
    for name in NUMERIC:
        if name in c:
            out[name] = pd.to_numeric(c[name], errors='coerce')
    if 'sex' in c:
        out['sex_female'] = c.sex.map({'F': 1.0, 'M': 0.0})
    if 'apoe' in c:
        out['apoe_e4_carrier'] = c.apoe.where(c.apoe.notna() & ~c.apoe.astype(str).str.startswith('MIXED')).map(lambda v: np.nan if pd.isna(v) else float('E4' in str(v).upper()))
    if 'trem2' in c:
        out['trem2_r47h'] = c.trem2.map(lambda v: np.nan if pd.isna(v) else float('R47H' in str(v).upper()))
    if 'seq_batch' in c:
        out['seq_batch_raw'] = c.seq_batch
    for extra in ('braak', 'cerad'):
        if extra in c:
            out[extra] = c[extra]
    return out.set_index('donor')


def write_job(folder, counts, genes, unit_table, conditions, report):
    folder.mkdir(parents=True, exist_ok=True)
    with gzip.open(folder / 'counts.mtx.gz', 'wb', compresslevel=1) as f:
        io.mmwrite(f, sparse.csr_matrix(counts.T), field='integer')
    pd.DataFrame({'gene': genes}).to_csv(folder / 'genes.csv', index=False)
    unit_table.to_csv(folder / 'units.csv', index=False)
    pd.DataFrame(conditions).to_csv(folder / 'conditions.csv', index=False)
    (folder / 'report_genes.txt').write_text('\n'.join(report) + '\n')


def group_ok(group):
    return int((group == 1).sum()) >= 2 and int((group == 0).sum()) >= 2 and len(group) >= 6


def disease_jobs(run, study, canon, own, report, out, jobs, meta_rows, unit_rows):
    cov = donor_covariates(canon)
    canonical = 'fable_full' if study == 'GSE263468' else 'fable_nobig'
    codings = {'canonical': cov.diagnosis}
    if study == 'GSE287652' and {'braak', 'cerad'} <= set(cov.columns):
        braak, cerad = pd.to_numeric(cov.braak, errors='coerce'), cov.cerad.astype(str).str.replace('.0', '', regex=False)
        codings['braak_II_vs_0'] = pd.Series(np.where(braak.eq(2), 'Preclinical AD neuropathology', np.where(braak.eq(0), 'Control', None)), index=cov.index)
        strict = np.where(braak.eq(2) & cerad.eq('B'), 'Preclinical AD neuropathology', np.where(braak.eq(0) & cerad.eq('0'), 'Control', None))
        codings['strict_both_vs_neither'] = pd.Series(strict, index=cov.index)
    for tag in TAGS:
        loaded = load_pb(run, tag, study)
        if loaded is None:
            continue
        counts, prof, genes = loaded
        kinds = [('arm', label) for label in LABELS]
        if tag == canonical:
            kinds += [('author', a) for a in sorted({c.data_label for c in own.itertuples()}) if prof[prof.label_kind.eq('author')].label.eq(a).any()]
        for kind, label in kinds:
            x, u = units(counts, prof, kind, label, 'donor')
            if x is None or not len(u):
                continue
            u = u.join(cov, on='unit')
            u['qc_log10_cells'] = np.log10(u.n_cells)
            if 'total_counts_mean' in u:
                u['qc_log10_depth'] = np.log10(np.maximum(u.total_counts_mean, 1))
            qc = {'qc_log10_cells': 'qc_log10_cells', 'qc_pct_mt': 'pct_counts_mt_mean', 'qc_log10_depth': 'qc_log10_depth',
                  'qc_ambient': 'ambient_contamination_mean', 'qc_pct_ribo': 'pct_counts_ribo_mean'}
            conditions, table = [], pd.DataFrame({'unit': u.unit})
            own_here = any(CLAIM_LABEL.get(c.cell_type) == label or (kind == 'author' and c.data_label == label) for c in own.itertuples())
            for case, control in CONTRASTS[study]:
                for coding, dx in codings.items():
                    if coding != 'canonical' and (tag != canonical or kind != 'arm'):
                        continue
                    d = u.unit.map(dx)
                    group = np.where(d.eq(case), 1.0, np.where(d.eq(control), 0.0, np.nan))
                    stem = safe(f'{case}_vs_{control}') + ('' if coding == 'canonical' else '__' + coding)
                    gcol = 'g_' + stem
                    table[gcol] = np.nan_to_num(group, nan=0.0)
                    in_contrast = np.isfinite(group)

                    def add(cid, family, mask, extra_cols=(), detail=''):
                        m = f'm{len(table.columns)}'
                        table[m] = mask.astype(int)
                        n1, n0 = int((group[mask] == 1).sum()), int((group[mask] == 0).sum())
                        row = {'job': None, 'condition_id': f'{stem}||{cid}', 'family': family, 'detail': detail, 'case': case, 'control': control,
                               'dx_coding': coding, 'n_case': n1, 'n_control': n0, 'n_units': n1 + n0, 'n_cells': float(u.n_cells[mask].sum())}
                        if not group_ok(group[mask]):
                            meta_rows.append({**row, 'state': 'untestable', 'reason': 'Need two units per group and six in total (>= 20 cells each)', 'tag': tag, 'label_kind': kind, 'label': label})
                            return
                        if any(not np.isfinite(u.loc[mask, c]).all() or u.loc[mask, c].nunique() < 2 for c in extra_cols):
                            meta_rows.append({**row, 'state': 'untestable', 'reason': 'Covariate missing or constant among contrast units', 'tag': tag, 'label_kind': kind, 'label': label})
                            return
                        conditions.append({'condition_id': row['condition_id'], 'mask': m, 'columns': ';'.join([gcol, *extra_cols]), 'report': gcol})
                        meta_rows.append({**row, 'state': 'submitted', 'reason': '', 'tag': tag, 'label_kind': kind, 'label': label})
                    if coding != 'canonical':
                        add('dx:' + coding, 'diagnosis_definition', in_contrast, detail=coding)
                        continue
                    if kind == 'author':
                        add('label:author=' + label, 'label_source', in_contrast, detail=label)
                        continue
                    add('arm:' + tag, 'arm_pool', in_contrast, detail=tag)
                    if tag != canonical:
                        continue
                    for name in ['sex_female', 'age', 'pmi_hours', 'rin', 'apoe_e4_carrier', 'trem2_r47h']:
                        if name in u and u.loc[in_contrast, name].notna().sum() >= 6:
                            cc = in_contrast & u[name].notna().to_numpy()
                            if u.loc[cc, name].nunique() >= 2:
                                add('adj:' + name, 'adjust_metadata', cc, [name], name)
                                add('cc:' + name, 'complete_case', cc, detail=name)
                    if 'seq_batch_raw' in u and u.loc[in_contrast, 'seq_batch_raw'].nunique() == 2 and u.loc[in_contrast, 'seq_batch_raw'].notna().all():
                        u['seq_batch'] = (u.seq_batch_raw == sorted(u.loc[in_contrast, 'seq_batch_raw'].unique())[0]).astype(float)
                        add('adj:seq_batch', 'adjust_metadata', in_contrast, ['seq_batch'], 'seq_batch')
                    for name, col in qc.items():
                        if col in u and u.loc[in_contrast, col].notna().all():
                            u[name] = u[col]
                            add('adjqc:' + name, 'adjust_quality', in_contrast, [name], name)
                    if own_here:
                        for donor in u.unit[in_contrast]:
                            add('lodo:' + donor, 'leave_one_out', in_contrast & (u.unit != donor).to_numpy(), detail=donor)
            if not conditions:
                continue
            design_cols = [c for c in ['sex_female', 'age', 'pmi_hours', 'rin', 'apoe_e4_carrier', 'trem2_r47h', 'seq_batch', *qc] if c in u]
            job = out / 'jobs' / safe(f'{tag}__{kind}__{label}')
            full = pd.concat([table, u[design_cols].fillna(0)], axis=1)
            write_job(job, x, genes, full, conditions, report)
            jobs.append(job)
            for row in meta_rows:
                if row['job'] is None and row['tag'] == tag and row['label_kind'] == kind and row['label'] == label:
                    row['job'] = str(job)
            if tag == canonical and kind == 'arm':
                lib = x.sum(axis=1)
                index = {g: i for i, g in enumerate(genes)}
                for gene in report:
                    if gene in index:
                        col = x[:, index[gene]]
                        unit_rows.append(pd.DataFrame({'study': study, 'tag': tag, 'label': label, 'gene': gene, 'unit': u.unit, 'diagnosis': u.diagnosis,
                                                       'count': col, 'log2_cpm': np.log2((col + 0.5) / (lib + 1) * 1e6), **{c: u[c] for c in ['n_cells', *design_cols] if c in u}}))


def technical_jobs(run, out, report, jobs, meta_rows):
    obs = pd.read_parquet(run / 'obs' / 'fable_full.parquet', columns=['study', 'sample_id', 'technology', 'sort_fraction', 'brain_region'])
    obs = obs[obs.study.astype(str).eq('GSE263468')]
    sample = obs.astype(str).drop_duplicates('sample_id').set_index('sample_id')
    for tag in ['fable_full', 'custom_full', 'clawbio_full']:
        loaded = load_pb(run, tag, 'GSE263468')
        if loaded is None:
            continue
        counts, prof, genes = loaded
        for label in LABELS:
            x, u = units(counts, prof, 'arm', label, 'sample')
            if x is None or len(u) < 8:
                continue
            u = u.join(sample, on='unit')
            table = pd.DataFrame({'unit': u.unit, 'all': 1})
            donors = sorted(u.donor.unique())
            dcols = []
            for d in donors[1:]:
                table['d_' + safe(d)] = (u.donor == d).astype(float)
                dcols.append('d_' + safe(d))
            fcols = {}
            for factor in ['sort_fraction', 'technology', 'brain_region']:
                levels = u[factor].value_counts()
                fcols[factor] = []
                for level in levels.index[1:]:
                    name = f'{factor}__{safe(level)}__vs__{safe(levels.index[0])}'
                    table[name] = (u[factor] == level).astype(float)
                    fcols[factor].append(name)
            conditions = []
            everything = [c for cols in fcols.values() for c in cols]
            specs = [('technical:joint', everything)] + [('technical:' + f, cols) for f, cols in fcols.items()]
            for cid, cols in specs:
                row = {'condition_id': cid, 'family': 'technical_within_study', 'detail': '; '.join(cols), 'case': '', 'control': '', 'dx_coding': '',
                       'n_case': np.nan, 'n_control': np.nan, 'n_units': len(u), 'n_cells': float(u.n_cells.sum()), 'tag': tag, 'label_kind': 'arm', 'label': label}
                if not cols:
                    meta_rows.append({**row, 'job': None, 'state': 'untestable', 'reason': 'Factor has one level among supported libraries'})
                    continue
                conditions.append({'condition_id': cid, 'mask': 'all', 'columns': ';'.join(dcols + cols), 'report': ';'.join(cols)})
                meta_rows.append({**row, 'job': str(out / 'jobs' / safe(f'technical__{tag}__{label}')), 'state': 'submitted', 'reason': ''})
            job = out / 'jobs' / safe(f'technical__{tag}__{label}')
            write_job(job, x, genes, table, conditions, report)
            jobs.append(job)


def main():
    run, study = Path(sys.argv[1]), sys.argv[2]
    out = run / 'pb_panels' / (study + (sys.argv[3] if len(sys.argv) > 3 else ''))  # optional version suffix, e.g. _v2
    if (out / 'COMPLETE.json').exists():
        raise RuntimeError('Completed output exists; use a new run directory')
    out.mkdir(parents=True, exist_ok=True)
    claims = pd.read_csv(FROZEN_CLAIMS)
    report = sorted(set(claims.gene) | set(STRESS_GENES))
    own = claims[claims.study.eq(study)]
    table = pd.read_csv(run / 'design' / ('donor_table_fable_full.csv' if study == 'GSE263468' else 'donor_table_fable_nobig.csv'))
    canon = table[table.study.eq(study)]
    jobs, meta_rows, unit_rows = [], [], []
    disease_jobs(run, study, canon, own, report, out, jobs, meta_rows, unit_rows)
    if study == 'GSE263468':
        technical_jobs(run, out, report, jobs, meta_rows)
    (out / 'manifest.txt').write_text('\n'.join(str(j) for j in jobs) + '\n')
    (out / 'model.R').write_text(R_DRIVER)
    with (out / 'model.log').open('w') as log:
        subprocess.run(['Rscript', str(out / 'model.R'), str(out / 'manifest.txt')], stdout=log, stderr=subprocess.STDOUT, check=True)
    meta = pd.DataFrame(meta_rows)
    status = pd.concat([pd.read_csv(j / 'status.csv').assign(job=str(j)) for j in jobs], ignore_index=True).fillna({'reason': ''})
    results = pd.concat([pd.read_csv(j / 'results.csv').assign(job=str(j)) for j in jobs], ignore_index=True)
    meta = meta.merge(status, on=['job', 'condition_id'], how='left', suffixes=('', '_r'))
    done = meta.state_r.notna()
    meta.loc[done, 'state'] = meta.loc[done, 'state_r'].replace({'stopped': 'untestable'})
    meta.loc[done, 'reason'] = meta.loc[done, 'reason_r']
    unexpected = meta[meta.state_r.eq('stopped') & ~meta.reason_r.fillna('').apply(lambda r: any(s in r for s in DESIGNED_STOPS))]
    meta = meta.drop(columns=['state_r', 'reason_r'])
    meta.insert(0, 'study', study)
    meta['arm'], meta['pool'] = meta.tag.map(ARM), meta.tag.map(POOL)
    long = meta.merge(results, on=['job', 'condition_id'], how='left')
    split = long.condition_id.str.split('||', regex=False)
    long['condition'] = split.str[-1]
    long.drop(columns=['job']).to_csv(out / 'pb_results.csv', index=False)
    meta.drop(columns=['job']).to_csv(out / 'pb_status.csv', index=False)
    if unit_rows:
        pd.concat(unit_rows, ignore_index=True).to_csv(out / 'pb_unit_expression.csv', index=False)
    if len(unexpected) or meta.state.eq('submitted').any():
        (out / 'FAILED.txt').write_text(unexpected.to_string() + '\n' + meta[meta.state.eq('submitted')].to_string())
        raise RuntimeError('Unexpected model errors or missing results; see FAILED.txt')
    (out / 'COMPLETE.json').write_text(json.dumps({'study': study, 'jobs': len(jobs), 'models': int(len(meta)), 'complete': int(meta.state.eq('complete').sum()),
                                                   'untestable': int(meta.state.eq('untestable').sum()), 'rows': int(len(long))}, indent=2))
    print(study, 'models', len(meta), meta.state.value_counts().to_dict(), flush=True)


if __name__ == '__main__':
    main()
