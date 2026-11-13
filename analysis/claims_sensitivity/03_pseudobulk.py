"""Sum raw counts per study x donor x sample x cell-type label for one arm x pool object.

One pass over `layers/counts` in row chunks. Two label sets are aggregated: the arm's own coarse
label on a shared vocabulary ("arm"), and the deposited author label where the arm kept it
("author"). Donor and sample identifiers are taken from the canonical Fable metadata through an
exact cell-ID join, so every arm is summarised on the same replicate units and differences
between arms reflect only which cells were kept and how they were labelled.

Usage: python 03_pseudobulk.py <run_dir> <tag> [<tag> ...]
"""
import json
import sys
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from scipy import sparse

try:
    from anndata.io import read_elem
except ImportError:  # older anndata
    from anndata.experimental import read_elem

sys.path.insert(0, str(Path(__file__).resolve().parent))
from factors import harmonise_label

RESULTS = Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results')
OBJECTS = {
    'fable_nobig': RESULTS / 'fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad',
    'fable_full': RESULTS / 'fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad',
    'custom_nobig': RESULTS / 'skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad',
    'custom_full': RESULTS / 'skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad',
}
STUDIES = ['GSE263468', 'GSE243292', 'GSE303823', 'GSE284141', 'GSE327289', 'GSE138852', 'GSE287652']
for _gse in STUDIES:
    OBJECTS[f'clawbio_full_{_gse}'] = RESULTS / f'clawbio_skill/TIER1_TIER2/data/{_gse}/07_final_annotated.h5ad'
    OBJECTS[f'clawbio_nobig_{_gse}'] = RESULTS / f'clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/{_gse}/07_annotated.h5ad'
CHUNK = 20000


def cell_table(run, tag):
    """Cells in object row order with shared key, study, arm sample, labels and keep flag."""
    if not tag.startswith('clawbio_'):
        return pd.read_parquet(run / 'retained_ids' / f'{tag}.parquet')
    study = tag.rsplit('_', 1)[1]
    obs = pd.read_parquet(run / 'obs' / f'{tag}.parquet')
    label = obs['major_celltype'] if 'major_celltype' in obs else obs['cell_type']
    keep = obs['keep_final'].astype(str).str.lower().isin(['true', '1']) if 'keep_final' in obs else pd.Series(True, index=obs.index)
    if tag.startswith('clawbio_nobig_'):  # the no-big run's final cell set is its combined atlas
        atlas = pd.read_parquet(run / 'retained_ids' / 'clawbio_nobig.parquet', columns=['cell', 'keep'])
        keep = keep & (study + ':' + pd.Series(obs.index.astype(str), index=obs.index)).isin(set(atlas.cell[atlas.keep]))
    qc = {'q_' + c: pd.to_numeric(obs[c], errors='coerce').to_numpy() for c in ['pct_counts_mt', 'pct_counts_ribo', 'total_counts', 'n_genes_by_counts'] if c in obs}
    return pd.DataFrame({'cell': study + ':' + obs.index.astype(str), 'study': study, 'sample': obs['sample'].astype(str).to_numpy(),
                         'label': [harmonise_label(v) for v in label.astype(str)], 'author_label': pd.Series(pd.NA, index=range(len(obs)), dtype='string'),
                         'keep': keep.to_numpy(), **qc})


def canonical_units(run, cells):
    """Attach the canonical donor and sample to every cell through its arm sample."""
    ref = pd.concat([pd.read_parquet(run / 'retained_ids' / 'fable_nobig.parquet', columns=['cell', 'study', 'donor', 'sample']),
                     pd.read_parquet(run / 'retained_ids' / 'fable_full.parquet', columns=['cell', 'study', 'donor', 'sample']).query("study == 'GSE263468'")])
    ref = ref.rename(columns={'donor': 'c_donor', 'sample': 'c_sample'})[['cell', 'c_donor', 'c_sample']]
    joined = cells[['cell', 'study', 'sample']].merge(ref, on='cell', how='left')
    hit = joined.dropna(subset=['c_sample'])
    votes = hit.groupby(['study', 'sample', 'c_donor', 'c_sample']).size().reset_index(name='n')
    total = votes.groupby(['study', 'sample']).n.transform('sum')
    votes['share'] = votes.n / total
    best = votes.sort_values('n', ascending=False).drop_duplicates(['study', 'sample'])
    n_cells = cells.groupby(['study', 'sample']).size().reset_index(name='n_cells_arm_sample')
    crosswalk = n_cells.merge(best, on=['study', 'sample'], how='left').rename(columns={'n': 'n_cells_joined', 'share': 'share_of_joined_in_best'})
    out = cells.merge(crosswalk[['study', 'sample', 'c_donor', 'c_sample']], on=['study', 'sample'], how='left')
    if not (out.cell.to_numpy() == cells.cell.to_numpy()).all():
        raise ValueError('Row order changed while attaching canonical units')
    return out, crosswalk


def main():
    run = Path(sys.argv[1])
    for tag in sys.argv[2:]:
        force = tag.endswith('!')  # recompute in place, e.g. after a registry fix
        tag = tag.rstrip('!')
        if (run / 'pseudobulk' / tag / 'COMPLETE.json').exists() and not force:
            print(tag, 'already complete', flush=True)
            continue
        aggregate(run, tag)


def aggregate(run, tag):
    out = run / 'pseudobulk' / tag
    out.mkdir(parents=True, exist_ok=True)
    cells = cell_table(run, tag)
    cells, crosswalk = canonical_units(run, cells)
    crosswalk.to_csv(out / 'crosswalk.csv', index=False)
    usable = cells.keep.to_numpy() & cells.c_sample.notna().to_numpy()

    def groups(label):
        key = cells.study + '|' + cells.c_donor.astype(str) + '|' + cells.c_sample.astype(str) + '|' + label.astype(str)
        ok = usable & label.notna().to_numpy()
        codes, names = pd.factorize(key.where(ok))
        return codes, names
    arm_codes, arm_names = groups(cells.label)
    author = cells.author_label.where(~cells.author_label.astype(str).str.strip().str.lower().isin(['', 'nan', 'na', 'none', '<na>']))
    auth_codes, auth_names = groups(author)
    n_arm, n_auth = len(arm_names), len(auth_names)

    with h5py.File(OBJECTS[tag], 'r') as h:
        obs_names = np.asarray(read_elem(h['obs'][h['obs'].attrs['_index']])).astype(str)
        barcodes = np.array([c.split(':', 1)[1] for c in cells.cell])
        if len(obs_names) != len(cells) or not all(str(o).endswith(b) for o, b in zip(obs_names[:5000], barcodes[:5000])) or not all(str(o).endswith(b) for o, b in zip(obs_names[-5000:], barcodes[-5000:])):
            raise ValueError('Cell table does not match object row order')
        var_index = np.asarray(read_elem(h['var'][h['var'].attrs['_index']])).astype(str)
        a = h['layers/counts']
        enc = a.attrs.get('encoding-type')
        if (enc.decode() if isinstance(enc, bytes) else enc) != 'csr_matrix':
            raise ValueError('layers/counts is not CSR')
        n_genes = len(var_index)
        ptr = a['indptr'][:]
        total = np.zeros((n_arm + n_auth, n_genes), dtype=np.float64)
        checked = 0
        for start in range(0, len(cells), CHUNK):
            end = min(start + CHUNK, len(cells))
            lo, hi = int(ptr[start]), int(ptr[end])
            values = a['data'][lo:hi]
            if not (np.isfinite(values).all() and (values >= 0).all() and (values == np.round(values)).all()):
                raise ValueError('Counts are not finite non-negative integers')
            x = sparse.csr_matrix((values, a['indices'][lo:hi], ptr[start:end + 1] - lo), shape=(end - start, n_genes))
            for codes, offset in ((arm_codes, 0), (auth_codes, n_arm)):
                local = codes[start:end]
                take = np.flatnonzero(local >= 0)
                if take.size:
                    g = sparse.csr_matrix((np.ones(take.size), (local[take] + offset, take)), shape=(n_arm + n_auth, end - start))
                    m = (g @ x).tocoo()  # canonical COO: each (profile, gene) pair appears once
                    m.sum_duplicates()
                    total[m.row, m.col] += m.data
            checked += values.size
    profiles = []
    for kind, names, codes, offset in (('arm', arm_names, arm_codes, 0), ('author', auth_names, auth_codes, n_arm)):
        if not len(names):
            continue
        parts = pd.Series(names).str.split('|', expand=True)
        frame = pd.DataFrame({'profile': np.arange(len(names)) + offset, 'label_kind': kind, 'study': parts[0], 'donor': parts[1], 'sample': parts[2], 'label': parts[3]})
        sel = codes >= 0
        stats = cells.loc[sel].assign(code=codes[sel]).groupby('code').agg(n_cells=('cell', 'size'), **{c[2:] + '_mean': (c, 'mean') for c in cells.columns if c.startswith('q_')})
        profiles.append(frame.join(stats, on=frame.profile - offset))
    profiles = pd.concat(profiles, ignore_index=True)
    profiles['total_counts_sum'] = total.sum(axis=1)[profiles.profile.to_numpy()]
    profiles.insert(0, 'tag', tag)
    profiles.to_csv(out / 'profiles.csv', index=False)
    pd.DataFrame({'gene': var_index}).to_csv(out / 'genes.csv', index=False)
    sparse.save_npz(out / 'counts.npz', sparse.csr_matrix(total))
    (out / 'COMPLETE.json').write_text(json.dumps({'tag': tag, 'object': str(OBJECTS[tag]), 'cells': int(len(cells)), 'cells_used': int(usable.sum()),
                                                   'profiles': int(len(profiles)), 'genes': int(n_genes), 'count_sum': float(total.sum()), 'values_checked': int(checked)}, indent=2))
    print(tag, 'profiles', len(profiles), 'cells used', int(usable.sum()), 'of', len(cells), 'count sum', total.sum(), flush=True)


if __name__ == '__main__':
    main()
