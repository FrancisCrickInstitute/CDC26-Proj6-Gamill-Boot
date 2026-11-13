"""Part A: read-only inventory of every arm x pool object.

Reads only obs and var (never the count matrix) of each final annotated object, saves the
obs table for downstream audits, and records structure: shape, where raw counts live, cell ID
format and every obs column with its type, missingness and levels.

Usage: python 01_inventory.py <run_dir> [tag ...]
"""
import json
import sys
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

try:
    from anndata.io import read_elem
except ImportError:  # older anndata
    from anndata.experimental import read_elem

RESULTS = Path('/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results')
STUDIES_FULL = ['GSE263468', 'GSE243292', 'GSE303823', 'GSE284141', 'GSE327289', 'GSE138852', 'GSE287652']

OBJECTS = {
    'fable_nobig': RESULTS / 'fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad',
    'fable_full': RESULTS / 'fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad',
    'custom_nobig': RESULTS / 'skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad',
    'custom_full': RESULTS / 'skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad',
    'clawbio_nobig': RESULTS / 'clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad',
}
for gse in STUDIES_FULL:
    OBJECTS[f'clawbio_full_{gse}'] = RESULTS / f'clawbio_skill/TIER1_TIER2/data/{gse}/07_final_annotated.h5ad'
    if gse != 'GSE263468':
        OBJECTS[f'clawbio_nobig_{gse}'] = RESULTS / f'clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/{gse}/07_annotated.h5ad'


def matrix_info(node):
    """Describe a stored matrix without loading it; sample values to test for integer counts."""
    if node is None:
        return None
    enc = node.attrs.get('encoding-type', 'array')
    enc = enc.decode() if isinstance(enc, bytes) else str(enc)
    info = {'encoding': enc}
    data = node['data'] if isinstance(node, h5py.Group) else node
    info['dtype'] = str(data.dtype)
    n = data.shape[0]
    if isinstance(node, h5py.Group):
        take = np.concatenate([data[:200000], data[max(0, n // 2 - 100000):n // 2 + 100000], data[max(0, n - 200000):]])
        info['nnz'] = int(n)
    else:
        take = np.asarray(data[:2000]).ravel()
    take = take[np.isfinite(take)]
    info['sample_all_integer'] = bool((take == np.round(take)).all())
    info['sample_min'] = float(take.min()) if take.size else None
    info['sample_max'] = float(take.max()) if take.size else None
    return info


def describe_columns(obs):
    rows = []
    for col in obs.columns:
        s = obs[col]
        missing = s.isna() | s.astype(str).str.strip().isin(['', 'nan', 'NA', 'None', 'unknown', 'Unknown'])
        n_unique = int(s[~missing].nunique())
        levels = ''
        if n_unique <= 25:
            vc = s[~missing].astype(str).value_counts()
            levels = '; '.join(f'{k}={v}' for k, v in vc.items())
        rows.append({'column': col, 'dtype': str(s.dtype), 'n_missing': int(missing.sum()),
                     'frac_missing': float(missing.mean()), 'n_unique': n_unique, 'levels': levels})
    return pd.DataFrame(rows)


def main():
    run = Path(sys.argv[1])
    tags = sys.argv[2:] or list(OBJECTS)
    (run / 'inventory').mkdir(parents=True, exist_ok=True)
    (run / 'obs').mkdir(parents=True, exist_ok=True)
    for tag in tags:
        path = OBJECTS[tag]
        out = run / 'inventory' / f'{tag}.json'
        if not path.exists():
            out.write_text(json.dumps({'tag': tag, 'path': str(path), 'exists': False}, indent=2))
            print(tag, 'MISSING', path, flush=True)
            continue
        with h5py.File(path, 'r') as h:
            obs = read_elem(h['obs'])
            var = read_elem(h['var'])
            layers = {k: matrix_info(h['layers'][k]) for k in h['layers']} if 'layers' in h else {}
            info = {
                'tag': tag, 'path': str(path), 'exists': True, 'size_bytes': path.stat().st_size,
                'mtime': path.stat().st_mtime, 'n_obs': int(len(obs)), 'n_vars': int(len(var)),
                'X': matrix_info(h['X']) if 'X' in h else None, 'layers': layers,
                'has_raw': 'raw' in h,
                'raw_X': matrix_info(h['raw/X']) if 'raw' in h and 'X' in h['raw'] else None,
                'obsm': list(h['obsm'].keys()) if 'obsm' in h else [],
                'uns': list(h['uns'].keys()) if 'uns' in h else [],
                'var_columns': list(var.columns), 'var_index_head': [str(v) for v in var.index[:8]],
                'obs_columns': list(obs.columns),
            }
        study_col = next((c for c in ['study', 'dataset', 'gse', 'GSE', 'study_id', 'dataset_id', 'batch'] if c in obs.columns), None)
        info['study_col_guess'] = study_col
        if study_col:
            g = obs.groupby(study_col, observed=True)
            info['cells_per_study'] = {str(k): int(v) for k, v in g.size().items()}
            info['obs_index_examples'] = {str(k): [str(i) for i in v.index[:3]] for k, v in g}
        else:
            info['obs_index_examples'] = {'all': [str(i) for i in obs.index[:5]]}
        out.write_text(json.dumps(info, indent=2, default=str))
        describe_columns(obs).to_csv(run / 'inventory' / f'{tag}_columns.csv', index=False)
        obs.index.name = 'cell_id'
        slim = obs.copy()
        for col in slim.columns:  # parquet needs homogeneous object columns
            if slim[col].dtype == object:
                slim[col] = slim[col].astype('string')
        try:
            slim.to_parquet(run / 'obs' / f'{tag}.parquet')
            info['obs_dump'] = f'obs/{tag}.parquet'
        except Exception as error:  # no parquet engine: fall back to csv
            print(tag, 'parquet failed:', repr(error), flush=True)
            slim.to_csv(run / 'obs' / f'{tag}.csv.gz')
            info['obs_dump'] = f'obs/{tag}.csv.gz'
        out.write_text(json.dumps(info, indent=2, default=str))
        print(tag, info['n_obs'], info['n_vars'], 'layers', list(layers), 'X', info['X'], flush=True)
    (run / 'inventory' / 'COMPLETE.json').write_text(json.dumps({'tags': tags}, indent=2))


if __name__ == '__main__':
    main()
