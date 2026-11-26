#!/usr/bin/env python3
"""Export H5AD metadata and matrix inventory on a compute node, without loading X."""
import argparse
import datetime
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd


def decode(value):
    if isinstance(value, bytes):
        return value.decode('utf-8')
    return value


def read_vector(obj):
    if isinstance(obj, h5py.Dataset):
        if h5py.check_string_dtype(obj.dtype):
            return obj.asstr()[:]
        return obj[:]
    if 'categories' in obj and 'codes' in obj:
        categories = read_vector(obj['categories'])
        codes = obj['codes'][:]
        result = np.full(len(codes), None, dtype=object)
        valid = codes >= 0
        result[valid] = categories[codes[valid]]
        return result
    if 'values' in obj and 'mask' in obj:
        values = read_vector(obj['values']).astype(object)
        values[obj['mask'][:].astype(bool)] = None
        return values
    raise ValueError(f'Unsupported metadata encoding at {obj.name}')


def read_frame(group):
    index_key = decode(group.attrs['_index'])
    columns = group.attrs.get('column-order', list(group.keys()))
    index = read_vector(group[index_key])
    frame = pd.DataFrame(index=pd.Index(index, name=index_key))
    for column in columns:
        column = decode(column)
        if column != index_key:
            frame[column] = read_vector(group[column])
    if not frame.index.is_unique:
        raise ValueError(f'Duplicate row identifiers in {group.name}')
    return frame


def matrix_inventory(obj):
    sparse = isinstance(obj, h5py.Group)
    values = obj['data'] if sparse else obj
    shape = list(obj.attrs['shape']) if sparse else list(obj.shape)
    # Check bounded samples across the stored values, not the full count matrix.
    if sparse:
        n = len(values)
        starts = np.linspace(0, max(0, n - 1024), min(10, n), dtype=int)
        samples = [values[int(i):int(i) + 1024] for i in starts]
    else:
        rows = np.linspace(0, max(0, shape[0] - 1), min(10, shape[0]), dtype=int)
        samples = [values[int(i), :min(1024, shape[1])].ravel() for i in rows]
    x = np.concatenate(samples) if samples else np.array([])
    return {
        'path': obj.name, 'shape': [int(v) for v in shape],
        'encoding': decode(obj.attrs.get('encoding-type', 'dense')),
        'dtype': str(values.dtype), 'sampled_values': int(x.size),
        'sample_finite_nonnegative_integers': bool(
            x.size and np.isfinite(x).all() and (x >= 0).all()
            and np.allclose(x, np.round(x), atol=1e-6, rtol=0)),
        'validation_scope': 'bounded sample only; raw-count provenance not established',
    }


def inspect(input_path, outdir):
    outdir.mkdir(parents=True, exist_ok=False)
    stat = input_path.stat()
    with h5py.File(input_path, 'r') as handle:
        obs = read_frame(handle['obs'])
        var = read_frame(handle['var'])
        obs.to_csv(outdir / 'obs.csv.gz')
        var.to_csv(outdir / 'var.csv.gz')
        if 'raw/var' in handle:
            read_frame(handle['raw/var']).to_csv(outdir / 'raw_var.csv.gz')
        paths = ['X', 'raw/X']
        if 'layers' in handle:
            paths += [f'layers/{key}' for key in handle['layers']]
        matrices = [matrix_inventory(handle[path]) for path in paths if path in handle]
        fields = []
        for column in obs:
            counts = obs[column].value_counts(dropna=False)
            fields.append({'field': column, 'dtype': str(obs[column].dtype),
                           'missing': int(obs[column].isna().sum()),
                           'unique_nonmissing': int(obs[column].nunique()),
                           'top_values': {str(k): int(v) for k, v in counts.head(25).items()}})
        report = {'input': str(input_path), 'input_bytes': stat.st_size,
                  'input_mtime_ns': stat.st_mtime_ns,
                  'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  'n_cells': len(obs), 'n_genes': len(var),
                  'matrices': matrices, 'fields': fields,
                  'embeddings': list(handle.get('obsm', {}).keys()),
                  'versions': {'h5py': h5py.__version__, 'numpy': np.__version__,
                               'pandas': pd.__version__}}
        (outdir / 'inventory.json').write_text(json.dumps(report, indent=2))
    # Write completion only after all exports have succeeded.
    (outdir / 'COMPLETE.json').write_text(json.dumps({
        'completed_utc': report['completed_utc'], 'n_cells': len(obs),
        'outputs': {p.name: p.stat().st_size for p in outdir.iterdir() if p.is_file()}
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    inspect(args.input, args.outdir)
