#!/usr/bin/env python3
"""Aggregate verified count chunks by sample and cell population; preserve donor metadata."""
import argparse
import datetime
import gzip
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from scipy import sparse, io
from inspect_h5ad import read_frame


META = ['study', 'sample', 'donor', 'brain_region', 'technology', 'sort_fraction',
        'diagnosis', 'disease_group', 'ad_subtype', 'pathology_stage', 'age', 'sex',
        'pmi_hours', 'rin', 'apoe_genotype', 'apoe4_carrier', 'trem2_genotype', 'seq_batch']


def validate_counts(data):
    if not (np.isfinite(data).all() and (data >= 0).all()
            and np.allclose(data, np.round(data), atol=1e-6, rtol=0)):
        raise ValueError('Count matrix contains nonfinite, negative or fractional values')


def sum_chunk(matrix, codes, n_groups):
    keep = codes >= 0
    assign = sparse.csr_matrix((np.ones(keep.sum(), dtype=np.int64),
                               (codes[keep], np.flatnonzero(keep))),
                              shape=(n_groups, matrix.shape[0]))
    return (assign @ matrix.astype(np.int64)).toarray()


def run(a):
    a.outdir.mkdir(parents=True, exist_ok=False)
    with h5py.File(a.input, 'r') as h:
        obs = read_frame(h['obs'])
        var = read_frame(h['var'])
        # Some upstream columns encode missing values as literal strings.
        for c in obs:
            if not pd.api.types.is_numeric_dtype(obs[c]):
                obs[c] = obs[c].astype(object).replace({'nan': None, 'None': None, '<NA>': None, '': None})
        required = ['study', 'sample', 'donor', 'coarse_label', 'brain_region']
        if obs[required].isna().any().any():
            raise ValueError('Missing population or biological replicate identifiers')
        sample_meta = obs[[c for c in META if c in obs]].drop_duplicates()
        if sample_meta['sample'].duplicated().any():
            raise ValueError('Conflicting metadata within sample; inspect before aggregation')
        sample_meta.to_csv(a.outdir / 'sample_metadata.csv', index=False)
        labels = {'coarse': obs['coarse_label'].copy()}
        if a.author_labels:
            author = pd.read_csv(a.author_labels, index_col='cell_id')
            if not author.index.is_unique:
                raise ValueError('Duplicate author cell identifiers')
            joined = author['author_annotation'].reindex(obs.index)
            labels['author_claim'] = joined.where(joined.isin([
                'Ex5:[RORB-CUX2-EYA4-LAMA3]', 'Ex2:[CUX2-RORB-GLIS3-LRRC2]',
                'Microglia-Reactive-CD163', 'Microglia-Homeostatic-CX3CR1']))
            pd.crosstab(joined, obs.fine_label).to_csv(a.outdir / 'author_agent_label_overlap.csv')
        group_codes, metadata, sums = {}, {}, {}
        for level, label in labels.items():
            valid = label.notna()
            keys = pd.MultiIndex.from_arrays([obs.loc[valid, 'sample'], label[valid]])
            codes, unique = pd.factorize(keys, sort=True)
            allcodes = np.full(len(obs), -1, dtype=np.int64)
            allcodes[valid.values] = codes
            group_codes[level] = allcodes
            meta = pd.DataFrame(unique.tolist(), columns=['sample', 'cell_type'])
            meta['n_cells'] = np.bincount(codes, minlength=len(unique))
            meta = meta.merge(sample_meta, on='sample', how='left', validate='many_to_one')
            meta.insert(0, 'pb_id', [f'{level}_{i}' for i in range(len(meta))])
            metadata[level] = meta
            sums[level] = np.zeros((len(meta), len(var)), dtype=np.int64)
        obj = h['layers/counts']
        if obj.attrs.get('encoding-type') != 'csr_matrix':
            raise ValueError('This streaming implementation requires CSR counts')
        pointers = obj['indptr'][:]
        total = 0
        for start in range(0, len(obs), a.chunk_cells):
            stop = min(start + a.chunk_cells, len(obs))
            lo, hi = int(pointers[start]), int(pointers[stop])
            data = obj['data'][lo:hi]
            validate_counts(data)
            mat = sparse.csr_matrix((data, obj['indices'][lo:hi],
                                     pointers[start:stop+1] - lo), shape=(stop-start, len(var)))
            total += int(data.astype(np.int64).sum())
            for level in labels:
                sums[level] += sum_chunk(mat, group_codes[level][start:stop], len(metadata[level]))
            (a.outdir / 'progress.json').write_text(json.dumps({'cells_processed': stop,
                'total_cells': len(obs), 'updated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}))
            print(f'Aggregated {stop}/{len(obs)} cells', flush=True)
        if int(sums['coarse'].sum()) != total:
            raise ValueError('Count conservation failed')
        var.to_csv(a.outdir / 'genes.csv', index_label='gene_id')
        for level in labels:
            metadata[level]['library_size'] = sums[level].sum(axis=1)
            metadata[level].to_csv(a.outdir / f'{level}_metadata.csv', index=False)
            with gzip.open(a.outdir / f'{level}_counts.mtx.gz', 'wb') as stream:
                io.mmwrite(stream, sparse.coo_matrix(sums[level].T), field='integer')
        (a.outdir / 'COMPLETE.json').write_text(json.dumps({'n_cells': len(obs),
            'n_genes': len(var), 'count_sum': total, 'count_source': str(a.input) + ':layers/counts',
            'validation': 'all stored count values checked; coarse counts conserved',
            'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--outdir', type=Path, required=True)
    p.add_argument('--author-labels', type=Path)
    p.add_argument('--chunk-cells', type=int, default=2000)
    run(p.parse_args())
