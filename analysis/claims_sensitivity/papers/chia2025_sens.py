"""Sensitivity panel for Chia 2025 (GSE303823): MSR1 in microglia, HSPA1A in oligodendrocytes.

Baseline is the frozen paper-method reconstruction (donor pseudobulk DESeq2 with sex, nominal
P < .05) on the deposited cells. Every condition changes one thing and reruns the same frozen
`pb_fit` function. Conditions were fixed before any result was seen:

  cells:<arm_pool>     only the deposited cells that arm x pool run kept after its own QC
  lodo:<donor>         leave one donor out
  model:unadjusted     drop the sex covariate
  model:min_cells20    require 20 cells per donor profile (project standard) instead of 1
  model:adj_<qc>       add one donor-level quality covariate computed in the tested population:
                       log10 cell number, mean mitochondrial percentage, mean log10 depth
  stratum:sex=<level>  restrict to one sex (no sex covariate)

Sex is the only clinical covariate the deposit provides; age, PMI and APOE are not recorded.
Usage: python chia2025_sens.py <run_dir>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import panel_lib as L

PAPER, STUDY = 'chia2025', 'GSE303823'
QC_COVARIATES = ['log10_ncells', 'mean_pct_mt', 'mean_log10_depth']


def main():
    run = Path(sys.argv[1])
    out = L.panel_dir(run, PAPER)
    mod = L.paper_module(PAPER)
    claims, report = L.load_claims(PAPER)
    lock_path = L.PROD / 'original_chia/lock.json'
    x, m, genes, lock = L.load_original(mod, lock_path, STUDY)
    qc = L.cell_qc(x, genes)
    arm_masks, support = L.retained_masks(run, STUDY, m.index.astype(str))
    rows, units = [], []
    keys = ['cell_type', 'data_label', 'label_column', 'case', 'control', 'brain_region']
    for k, (values, c) in enumerate(claims.groupby(keys, dropna=False, sort=False)):
        cell, label, column, case, control, region = values
        take = (m[column].eq(label) & m.diagnosis.isin([case, control])).to_numpy()
        mm, xx, q = m.loc[take].copy(), x[take], qc.loc[take]
        per = pd.DataFrame({'donor_id': mm.donor_id.to_numpy(), 'pct_mt': q.pct_mt.to_numpy(), 'log_depth': np.log10(np.maximum(q.depth.to_numpy(), 1))})
        stats = per.groupby('donor_id').agg(n=('pct_mt', 'size'), mean_pct_mt=('pct_mt', 'mean'), mean_log10_depth=('log_depth', 'mean'))
        mm['log10_ncells'] = mm.donor_id.map(np.log10(stats.n)).to_numpy()
        mm['mean_pct_mt'] = mm.donor_id.map(stats.mean_pct_mt).to_numpy()
        mm['mean_log10_depth'] = mm.donor_id.map(stats.mean_log10_depth).to_numpy()
        n = len(mm)
        masks = {'all': np.ones(n, bool)}
        cond = [dict(condition_id='baseline', family='baseline', detail='paper method on all deposited cells', mask='all', fn='pb_fit', covariates='sex', min_cells=1, save_full=1)]
        for name, mask in arm_masks.items():
            masks[name] = mask[take]
            cond.append(dict(condition_id=name, family='cells_retained', detail=name.split(':')[1], mask=name, fn='pb_fit', covariates='sex', min_cells=1, save_full=0))
        for donor in sorted(mm.donor_id.astype(str).unique()):
            masks['lodo:' + donor] = (mm.donor_id.astype(str) != donor).to_numpy()
            cond.append(dict(condition_id='lodo:' + donor, family='leave_one_out', detail=donor, mask='lodo:' + donor, fn='pb_fit', covariates='sex', min_cells=1, save_full=0))
        cond.append(dict(condition_id='model:unadjusted', family='model', detail='no sex covariate', mask='all', fn='pb_fit', covariates='', min_cells=1, save_full=0))
        cond.append(dict(condition_id='model:min_cells20', family='model', detail='at least 20 cells per donor', mask='all', fn='pb_fit', covariates='sex', min_cells=20, save_full=0))
        for cov in QC_COVARIATES:
            cond.append(dict(condition_id='model:adj_' + cov, family='adjust_quality', detail=cov, mask='all', fn='pb_fit', covariates='sex;' + cov, min_cells=1, save_full=0))
        for sex in sorted(mm.sex.dropna().astype(str).unique()):
            masks['stratum:sex=' + sex] = mm.sex.astype(str).eq(sex).to_numpy()
            cond.append(dict(condition_id='stratum:sex=' + sex, family='stratum', detail='sex=' + sex, mask='stratum:sex=' + sex, fn='pb_fit', covariates='', min_cells=1, save_full=0))
        results, status = L.run_r(out / f'contrast_{k:03d}', L.r_functions(mod), xx, mm, genes, masks, cond, report, case, control)
        name = f'{label}: {case} vs {control}'
        rows.append(L.score(mod, c, results, status, {'paper': PAPER, 'study': STUDY, 'contrast': name, 'replicate_unit': 'donor'}))
        units.append(L.unit_expression(xx, genes, mm, report, extra=['sex'] + QC_COVARIATES).assign(paper=PAPER, study=STUDY, contrast=name))
        print(name, 'done', flush=True)
    rows = pd.concat(rows, ignore_index=True)
    checks = pd.concat([L.baseline_check(rows, L.PROD / 'original_chia/chia2025/verdicts.csv', 'baseline', 'original'),
                        L.baseline_check(rows, L.PROD / 'retained/chia2025/verdicts.csv', 'cells:fable_nobig', 'retained_fable_nobig')])
    L.finish(out, rows, pd.concat(units, ignore_index=True), checks, {'paper': PAPER, 'study': STUDY, 'doc': __doc__, 'cells_retained_support': support},
             {'lock': str(lock_path), 'lock_sha256': L.sha(lock_path), 'frozen_code': str(L.FROZEN), 'paper_script_sha256': L.sha(L.FROZEN / 'papers' / f'{PAPER}.py'), 'this_script_sha256': L.sha(__file__)})


if __name__ == '__main__':
    main()
