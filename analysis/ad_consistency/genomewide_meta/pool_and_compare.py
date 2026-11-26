"""Genome-wide random-effects meta-analysis of the per-study fits, compared with the joint model.

Input: download/results from the genomewide_meta NEMO job (one limma-voom fit per study and broad
cell type). Each gene and cell type with at least two study estimates is pooled with the same
estimator as the claim panel (combined/meta.py: REML, modified Hartung-Knapp, t with k-1 df).
BH FDR is within cell type, as for the joint model in all_cell_types.
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'combined'))
from meta import estimate, bh


def pool(status, de_dir):
    rows = []
    for cell, st in status[status.state.eq('complete')].groupby('cell_type'):
        d = pd.concat([pd.read_csv(de_dir / f'{i:03d}.csv.gz')[['gene', 'logFC', 'SE']].assign(study=s)
                       for i, s in zip(st.id.astype(int), st.study)])
        for gene, z in d.groupby('gene'):
            if len(z) >= 2:
                r, _ = estimate(z.logFC, z.SE)
                rows.append(dict(cell_type=cell, gene=gene, studies=';'.join(sorted(z.study)), **r))
    out = pd.DataFrame(rows)
    out['FDR'] = out.groupby('cell_type').P.transform(lambda p: bh(p.to_numpy()))
    return out


def compare(meta, joint):
    j = joint.rename(columns={'logFC': 'joint_logFC', 'P.Value': 'joint_P', 'adj.P.Val': 'joint_FDR'})
    both = meta.merge(j[['cell_type', 'gene', 'joint_logFC', 'joint_P', 'joint_FDR']], on=['cell_type', 'gene'])
    both['meta_hit'], both['joint_hit'] = both.FDR < .05, both.joint_FDR < .05
    both['same_direction'] = np.sign(both.logFC) == np.sign(both.joint_logFC)
    summary = both.groupby('cell_type').agg(
        genes_in_both=('gene', 'size'), meta_FDR_hits=('meta_hit', 'sum'), joint_FDR_hits=('joint_hit', 'sum'),
        hits_in_both=('meta_hit', lambda s: int((s & both.loc[s.index, 'joint_hit']).sum())),
        meta_nominal=('P', lambda p: int((p < .05).sum())), joint_nominal=('joint_P', lambda p: int((p < .05).sum())),
        same_direction=('same_direction', 'mean')).reset_index()
    return both, summary


if __name__ == '__main__':
    res = HERE / 'download/results'
    meta = pool(pd.read_csv(res / 'status.csv'), res / 'de')
    joint = pd.read_csv(HERE.parent / 'all_cell_types/results/all_tested_genes.csv.gz')
    both, summary = compare(meta, joint)
    out = HERE / 'results'
    out.mkdir(exist_ok=True)
    meta.to_csv(out / 'meta_all_genes.csv.gz', index=False)
    both.to_csv(out / 'meta_vs_joint_all_genes.csv.gz', index=False)
    summary.to_csv(out / 'meta_vs_joint_hits.csv', index=False)
    print(summary.to_string(index=False))
