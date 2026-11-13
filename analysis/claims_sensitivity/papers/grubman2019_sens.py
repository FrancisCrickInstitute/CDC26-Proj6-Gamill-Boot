"""Sensitivity panel for Grubman 2019 (GSE138852): AD vs control in entorhinal cell types.

Baseline is the frozen paper-method reconstruction (cell-level edgeR quasi-likelihood F test)
on the deposited cells. Libraries are pools of two donors, so the replicate unit is the pool.
Conditions were fixed before any result was seen:

  cells:<arm_pool>            only the deposited cells that arm x pool run kept
  lopo:<pool>                 leave one pooled library out (cell-level paper method)
  unit:pool_pseudobulk_min20  pools as replicates, edgeR QLF, at least 20 cells per pool
  unit:pool_pseudobulk_all    pools as replicates, every pool with at least one cell

The pool-level tests are adaptations that respect the replicate unit; they are not the paper
method. The deposit records no sex, age, PMI or genotype, so no clinical factor can be
conditioned on. The two claims the validation registers as untestable stay untestable.
Usage: python grubman2019_sens.py <run_dir>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import panel_lib as L

PAPER, STUDY = 'grubman2019', 'GSE138852'


def main():
    run = Path(sys.argv[1])
    out = L.panel_dir(run, PAPER)
    mod = L.paper_module(PAPER)
    claims, report = L.load_claims(PAPER)
    lock_path = L.PROD / 'original_grubman/lock.json'
    x, m, genes, lock = L.load_original(mod, lock_path, STUDY)
    arm_masks, support = L.retained_masks(run, STUDY, m.index.astype(str))
    rows, units = [], []
    keys = ['cell_type', 'data_label', 'label_column', 'case', 'control', 'brain_region']
    for k, (values, c) in enumerate(claims.groupby(keys, dropna=False, sort=False)):
        cell, label, column, case, control, region = values
        name = f'{cell}: {case} vs {control}'
        common = {'paper': PAPER, 'study': STUDY, 'contrast': name, 'replicate_unit': 'pooled library (two donors)'}
        if cell in ['a2', 'OPC subpopulations'] or column not in m or not m[column].eq(label).any():
            for _, claim in c.iterrows():
                rows.append(pd.DataFrame([{**common, 'claim_id': claim.claim_id, 'gene': claim.gene, 'cell_type': claim.cell_type, 'direction': claim.direction,
                                           'case': case, 'control': control, 'condition_id': 'baseline', 'family': 'baseline', 'detail': 'paper method on all deposited cells',
                                           'state': 'untestable', 'verdict': 'untestable', 'reason': 'Registered as untestable: exact reference population unspecified or label unavailable.'}]))
            continue
        take = m[column].eq(label) & m.diagnosis.isin([case, control])
        if region:
            take = take & m.brain_region.eq(region)
        take = take.to_numpy()
        mm, xx = m.loc[take].copy(), x[take]
        masks = {'all': np.ones(len(mm), bool)}
        cond = [dict(condition_id='baseline', family='baseline', detail='paper method on all deposited cells', mask='all', fn='cell_edger', covariates='', min_cells=0, save_full=1)]
        for tag, mask in arm_masks.items():
            masks[tag] = mask[take]
            cond.append(dict(condition_id=tag, family='cells_retained', detail=tag.split(':')[1], mask=tag, fn='cell_edger', covariates='', min_cells=0, save_full=0))
        for pool in sorted(mm.donor_id.astype(str).unique()):
            masks['lopo:' + pool] = (mm.donor_id.astype(str) != pool).to_numpy()
            cond.append(dict(condition_id='lopo:' + pool, family='leave_one_out', detail=pool, mask='lopo:' + pool, fn='cell_edger', covariates='', min_cells=0, save_full=0))
        cond.append(dict(condition_id='unit:pool_pseudobulk_min20', family='replicate_unit', detail='pools as replicates, >=20 cells per pool', mask='all', fn='pool_edger', covariates='', min_cells=20, save_full=1))
        cond.append(dict(condition_id='unit:pool_pseudobulk_all', family='replicate_unit', detail='pools as replicates, >=1 cell per pool', mask='all', fn='pool_edger', covariates='', min_cells=1, save_full=0))
        results, status = L.run_r(out / f'contrast_{k:03d}', L.r_functions(mod) + L.POOL_EDGER, xx, mm, genes, masks, cond, report, case, control)
        rows.append(L.score(mod, c, results, status, common))
        units.append(L.unit_expression(xx, genes, mm, report).assign(paper=PAPER, study=STUDY, contrast=name))
        print(name, 'done', flush=True)
    rows = pd.concat(rows, ignore_index=True)
    checks = pd.concat([L.baseline_check(rows, L.PROD / 'original_grubman/grubman2019/verdicts.csv', 'baseline', 'original'),
                        L.baseline_check(rows, L.PROD / 'retained/grubman2019/verdicts.csv', 'cells:fable_nobig', 'retained_fable_nobig')])
    L.finish(out, rows, pd.concat(units, ignore_index=True), checks, {'paper': PAPER, 'study': STUDY, 'doc': __doc__, 'cells_retained_support': support},
             {'lock': str(lock_path), 'lock_sha256': L.sha(lock_path), 'frozen_code': str(L.FROZEN), 'paper_script_sha256': L.sha(L.FROZEN / 'papers' / f'{PAPER}.py'), 'this_script_sha256': L.sha(__file__)})


if __name__ == '__main__':
    main()
