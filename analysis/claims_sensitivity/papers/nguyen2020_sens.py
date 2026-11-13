"""Sensitivity panel for Nguyen 2020 (GSE243292): microglial state markers versus homeostatic.

Baseline is the frozen paper-method reconstruction on the deposited microglia: cells with
200-4000 genes and < 5% mitochondrial counts, genes in >= 10 cells, 10,000-count normalisation,
log1p, cell-level Wilcoxon with Benjamini-Hochberg correction. States are the authors' own
marker-defined labels, so these are state contrasts, not AD-versus-control tests.
Conditions were fixed before any result was seen:

  cells:<arm_pool>          only the deposited microglia that arm x pool run kept
  lodo:<donor>              leave one donor out
  stratum:<factor>=<level>  only donors with one level of a donor-level factor that varies in
                            this study: diagnosis (A/T group), APOE genotype, TREM2 genotype
  unit:donor_paired_min10   donors as replicates: per-donor pseudobulk log2 ratio of the state
  unit:donor_paired_min5    versus homeostatic cells, donors with >= 10 (or >= 5) cells in both
                            states, one-sample t test across donors, BH across genes

Leave-one-out and stratum conditions need at least 10 cells per state; fewer is untestable.
The donor-paired tests are adaptations that respect the replicate unit, not the paper method.
Usage: python nguyen2020_sens.py <run_dir>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import panel_lib as L

PAPER, STUDY, COLUMN = 'nguyen2020', 'GSE243292', 'microglia_subpopulations'
STRATA = ['diagnosis', 'apoe', 'trem2']
MIN_CELLS = 10


def prepare(x, m, genes, mask):
    """The frozen script's preprocessing, applied to one cell set."""
    import anndata as ad
    import scanpy as sc
    parent = m[COLUMN].notna().to_numpy() & mask
    a = ad.AnnData(x[parent], obs=m.loc[parent].copy(), var=pd.DataFrame(index=genes))
    a.var['mt'] = a.var_names.str.startswith('MT-')
    sc.pp.calculate_qc_metrics(a, qc_vars=['mt'], percent_top=None, inplace=True)
    a = a[(a.obs.n_genes_by_counts >= 200) & (a.obs.n_genes_by_counts <= 4000) & (a.obs.pct_counts_mt < 5)].copy()
    sc.pp.filter_genes(a, min_cells=10)
    a.layers['counts'] = a.X.copy()
    sc.pp.normalize_total(a, target_sum=10000.0)
    sc.pp.log1p(a)
    return a


def wilcoxon(a, case, control):
    import scanpy as sc
    b = a[a.obs[COLUMN].isin([case, control])].copy()
    b.obs[COLUMN] = b.obs[COLUMN].astype('category')
    sc.tl.rank_genes_groups(b, groupby=COLUMN, groups=[case], reference=control, method='wilcoxon', corr_method='benjamini-hochberg', tie_correct=False)
    de = sc.get.rank_genes_groups_df(b, group=case).rename(columns={'names': 'gene', 'logfoldchanges': 'logFC', 'pvals': 'pval', 'pvals_adj': 'padj'})
    de['SE'] = np.nan
    return de, int(b.obs[COLUMN].eq(case).sum()), int(b.obs[COLUMN].eq(control).sum())


def donor_paired(a, case, control, min_cells):
    """Per-donor pseudobulk log2 ratio (state / homeostatic); one-sample t test across donors."""
    from scipy import stats
    from statsmodels.stats.multitest import multipletests
    obs = a.obs
    counts = a.layers['counts']
    table = obs.groupby(['donor_id', COLUMN], observed=True).size().unstack(fill_value=0)
    donors = [d for d in table.index if table.loc[d].get(case, 0) >= min_cells and table.loc[d].get(control, 0) >= min_cells]
    if len(donors) < 3:
        return None, len(donors), f'Only {len(donors)} donors have >= {min_cells} cells in both states; three are needed'
    ratios = []
    for d in donors:
        cpm = []
        for state in (case, control):
            s = np.asarray(counts[((obs.donor_id == d) & (obs[COLUMN] == state)).to_numpy()].sum(axis=0)).ravel()
            cpm.append(s / s.sum() * 1e6)
        ratios.append(np.log2((cpm[0] + 1) / (cpm[1] + 1)))
    r = np.vstack(ratios)
    mean, se = r.mean(axis=0), r.std(axis=0, ddof=1) / np.sqrt(len(donors))
    with np.errstate(divide='ignore', invalid='ignore'):
        p = stats.ttest_1samp(r, 0, axis=0).pvalue
    ok = np.isfinite(p)
    padj = np.full(len(p), np.nan)
    padj[ok] = multipletests(p[ok], method='fdr_bh')[1]
    de = pd.DataFrame({'gene': a.var_names, 'logFC': mean, 'SE': se, 'pval': p, 'padj': padj, 'n_positive': (r > 0).sum(axis=0)})
    return de, len(donors), ''


def main():
    run = Path(sys.argv[1])
    out = L.panel_dir(run, PAPER)
    mod = L.paper_module(PAPER)
    claims, report = L.load_claims(PAPER)
    lock_path = L.PROD / 'original_nguyen/lock.json'
    x, m, genes, lock = L.load_original(mod, lock_path, STUDY)
    np.random.seed(lock['seed'])
    cell_ids = m.index.astype(str)
    arm_masks, support = L.retained_masks(run, STUDY, cell_ids)
    factors = L.donor_factors(run, STUDY, cell_ids, m.donor_id.astype(str).to_numpy(), STRATA)
    factors.to_csv(out / 'donor_factors.csv')
    everything = np.ones(len(m), bool)
    conditions = [('baseline', 'baseline', 'paper method on all deposited microglia', everything)]
    conditions += [(name, 'cells_retained', name.split(':')[1], mask) for name, mask in arm_masks.items()]
    donor = m.donor_id.astype(str)
    conditions += [('lodo:' + d, 'leave_one_out', d, (donor != d).to_numpy()) for d in sorted(donor.unique())]
    for factor in STRATA:
        if factor not in factors:
            continue
        level_of = donor.map(factors[factor])
        for level in sorted(level_of.dropna().unique()):
            conditions.append((f'stratum:{factor}={level}', 'stratum', f'{factor}={level}', level_of.eq(level).to_numpy()))
    contrasts = list(claims.groupby(['case', 'control'], sort=False))
    results, status = [], []
    state_tables = []
    for cid, family, detail, mask in conditions:
        a = prepare(x, m, genes, mask)
        if family == 'baseline':
            t = a.obs.groupby(['donor_id', COLUMN], observed=True).size().reset_index(name='n_cells_after_qc')
            t.to_csv(out / 'state_by_donor.csv', index=False)
        for (case, control), _ in contrasts:
            n_case, n_control = int(a.obs[COLUMN].eq(case).sum()), int(a.obs[COLUMN].eq(control).sum())
            key = f'{cid}||{case}'
            base = dict(condition_id=key, family=family, detail=detail, fn='wilcoxon', covariates='', min_cells=0, n_case=n_case, n_control=n_control, n_cells=n_case + n_control)
            floor = 1 if family in ('baseline', 'cells_retained') else MIN_CELLS
            if n_case < floor or n_control < floor:
                status.append({**base, 'state': 'untestable', 'reason': f'Fewer than {floor} cells in one state', 'n_genes_tested': np.nan, 'n_padj_lt_05': np.nan})
                continue
            de, _, _ = wilcoxon(a, case, control)
            status.append({**base, 'state': 'complete', 'reason': '', 'n_genes_tested': int(de.pval.notna().sum()), 'n_padj_lt_05': int((de.padj < 0.05).sum())})
            results.append(de[de.gene.isin(report)].assign(condition_id=key))
            if family == 'baseline':
                de.to_csv(out / f'de_full_baseline_{case}.csv.gz', index=False)
        if family == 'baseline':
            for min_cells in (10, 5):
                for (case, control), _ in contrasts:
                    key = f'unit:donor_paired_min{min_cells}||{case}'
                    de, n_donors, why = donor_paired(a, case, control, min_cells)
                    base = dict(condition_id=key, family='replicate_unit', detail=f'donors as replicates, >= {min_cells} cells per state', fn='donor_paired_logratio',
                                covariates='', min_cells=min_cells, n_case=n_donors, n_control=n_donors, n_cells=np.nan)
                    if de is None:
                        status.append({**base, 'state': 'untestable', 'reason': why, 'n_genes_tested': np.nan, 'n_padj_lt_05': np.nan})
                    else:
                        status.append({**base, 'state': 'complete', 'reason': '', 'n_genes_tested': int(de.pval.notna().sum()), 'n_padj_lt_05': int((de.padj < 0.05).sum())})
                        results.append(de[de.gene.isin(report)].drop(columns='n_positive').assign(condition_id=key))
        print(cid, 'done', flush=True)
    results = pd.concat(results, ignore_index=True)
    status = pd.DataFrame(status)
    rows = []
    for (case, control), c in contrasts:
        st = status[status.condition_id.str.endswith('||' + case)].copy()
        res = results[results.condition_id.str.endswith('||' + case)].copy()
        scored = L.score(mod, c, res, st, {'paper': PAPER, 'study': STUDY, 'contrast': f'{case} vs {control}', 'replicate_unit': 'cell (paper method) unless stated'})
        scored['condition_id'] = scored.condition_id.str.split('||', regex=False).str[0]
        rows.append(scored)
    rows = pd.concat(rows, ignore_index=True)
    checks = pd.concat([L.baseline_check(rows, L.PROD / 'original_nguyen/nguyen2020/verdicts.csv', 'baseline', 'original'),
                        L.baseline_check(rows, L.PROD / 'retained/nguyen2020/verdicts.csv', 'cells:fable_nobig', 'retained_fable_nobig')])
    L.finish(out, rows, None, checks, {'paper': PAPER, 'study': STUDY, 'doc': __doc__, 'cells_retained_support': support},
             {'lock': str(lock_path), 'lock_sha256': L.sha(lock_path), 'frozen_code': str(L.FROZEN), 'paper_script_sha256': L.sha(L.FROZEN / 'papers' / f'{PAPER}.py'), 'this_script_sha256': L.sha(__file__)})


if __name__ == '__main__':
    main()
