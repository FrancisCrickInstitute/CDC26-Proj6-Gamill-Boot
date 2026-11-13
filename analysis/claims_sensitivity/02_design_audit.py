"""Part B (design audit) and the cell-level half of Part D (pool and arm overlap).

Works only from the obs tables saved by 01_inventory.py. No expression values are read and no
claim is tested here.

Usage: python 02_design_audit.py <run_dir>
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from factors import (ARM, AUTHOR_LABEL, DONOR, FACTORS, KEEP, KEEP_EXCLUDE, LABEL, LABEL_FALLBACK, POOL, QC, SAMPLE,
                     STUDY, TAGS, clean, harmonise_label)

STUDIES = ['GSE263468', 'GSE243292', 'GSE303823', 'GSE284141', 'GSE327289', 'GSE138852', 'GSE287652']
CLAW_STUDY_LABEL = 'major_celltype'


def truthy(series):
    return series.astype(str).str.lower().isin(['true', '1', 'yes', 'keep'])


def load(run, tag):
    """One tidy cell table per object: shared key, study, donor, sample, labels, factors, QC."""
    wanted = {STUDY[tag], DONOR[tag], SAMPLE[tag], LABEL[tag]}
    wanted |= {c[tag] for *_, c in FACTORS if tag in c}
    wanted |= {c[tag] for c in QC.values() if tag in c}
    for extra in (AUTHOR_LABEL.get(tag), KEEP.get(tag), LABEL_FALLBACK.get(tag), KEEP_EXCLUDE.get(tag, (None,))[0]):
        if extra:
            wanted.add(extra)
    obs = pd.read_parquet(run / 'obs' / f'{tag}.parquet', columns=sorted(wanted))
    study = obs[STUDY[tag]].astype(str)
    index = pd.Series(obs.index.astype(str), index=obs.index)
    prefix_len = study.str.len() + 1
    has_prefix = np.array([i[:len(s)] == s and i[len(s):len(s) + 1] in ':|_' for i, s in zip(index, study)])
    barcode = np.where(has_prefix, [i[n:] for i, n in zip(index, prefix_len)], index)
    out = pd.DataFrame({'cell': study.to_numpy() + ':' + barcode, 'study': study.to_numpy(),
                        'donor': obs[DONOR[tag]].astype(str).to_numpy(), 'sample': obs[SAMPLE[tag]].astype(str).to_numpy(),
                        'label_raw': obs[LABEL[tag]].astype(str).to_numpy()})
    cache = {}
    out['label'] = [cache.setdefault(v, harmonise_label(v)) for v in out.label_raw]
    if tag in LABEL_FALLBACK:
        broad = np.array([cache.setdefault(v, harmonise_label(v)) for v in obs[LABEL_FALLBACK[tag]].astype(str)])
        out['label'] = np.where(out.label.eq('Other').to_numpy(), broad, out.label.to_numpy())
    out['author_label'] = pd.Series(obs[AUTHOR_LABEL[tag]].astype('string').to_numpy() if tag in AUTHOR_LABEL else pd.NA, index=out.index, dtype='string')
    out['keep'] = truthy(obs[KEEP[tag]]).to_numpy() if tag in KEEP else True
    if tag in KEEP_EXCLUDE:
        column, value = KEEP_EXCLUDE[tag]
        out['keep'] = obs[column].astype(str).ne(value).to_numpy()
    for factor, _, _, _, cols in FACTORS:
        if tag in cols:
            raw = obs[cols[tag]].astype('string').to_numpy()
            memo = {}
            out['f_' + factor] = [memo.setdefault(v, clean(None if pd.isna(v) else v)) for v in raw]
    for metric, cols in QC.items():
        if tag in cols:
            out['q_' + metric] = pd.to_numeric(obs[cols[tag]], errors='coerce').to_numpy()
    if out.cell.duplicated().any():
        raise ValueError(f'{tag}: duplicated shared cell keys')
    return out


def load_clawbio_full(run):
    """ClawBio's full pool exists only as per-study objects; return their kept cells and labels."""
    parts = []
    for study in STUDIES:
        path = run / 'obs' / f'clawbio_full_{study}.parquet'
        if not path.exists():
            continue
        obs = pd.read_parquet(path)
        label = obs[CLAW_STUDY_LABEL].astype(str) if CLAW_STUDY_LABEL in obs else pd.Series('nan', index=obs.index)
        keep = truthy(obs['keep_final']) if 'keep_final' in obs else pd.Series(True, index=obs.index)
        donor = obs['donor'].astype(str) if 'donor' in obs else 'nan'
        parts.append(pd.DataFrame({'cell': study + ':' + obs.index.astype(str), 'study': study, 'donor': np.asarray(donor),
                                   'label_raw': label.to_numpy(), 'label': [harmonise_label(v) for v in label], 'keep': keep.to_numpy()}))
    return pd.concat(parts, ignore_index=True) if parts else None


def donor_table(cells, tag):
    """Collapse to one row per study x donor; a factor that differs within a donor is MIXED."""
    def collapse(values):
        seen = sorted({str(v) for v in values if pd.notna(v)})
        return None if not seen else seen[0] if len(seen) == 1 else 'MIXED(' + '|'.join(seen) + ')'
    grouped = cells.groupby(['study', 'donor'], sort=False)
    table = grouped.agg(n_cells=('cell', 'size'), n_kept=('keep', 'sum'), n_samples=('sample', 'nunique')).reset_index()
    for col in [c for c in cells.columns if c.startswith('f_')]:
        table[col[2:]] = grouped[col].agg(collapse).to_numpy()
    for col in [c for c in cells.columns if c.startswith('q_')]:
        table['mean_' + col[2:]] = grouped[col].mean().to_numpy()
    table.insert(0, 'tag', tag)
    return table


def factor_matrix(donors, tag):
    rows = []
    families = {f: (fam, lvl, kind) for f, fam, lvl, kind, _ in FACTORS}
    for study, d in donors.groupby('study'):
        for factor, (family, level, kind) in families.items():
            base = {'tag': tag, 'arm': ARM[tag], 'pool': POOL[tag], 'study': study, 'factor': factor, 'family': family,
                    'recorded_level': level, 'n_donors': len(d)}
            if factor not in d:
                rows.append({**base, 'classification': 'not_recorded_by_arm'})
                continue
            values = d[factor]
            present = values.notna()
            mixed = values.fillna('').str.startswith('MIXED(')
            counts = values[present].value_counts()
            if kind == 'num' and present.any():
                numeric = pd.to_numeric(values[present & ~mixed], errors='coerce')
                summary = f'range {numeric.min():g}-{numeric.max():g}, median {numeric.median():g}' if numeric.notna().any() else 'non-numeric'
            else:
                summary = '; '.join(f'{k}={v}' for k, v in counts.items())[:400]
            n_levels = int(counts.size)
            cls = 'missing' if not present.any() else 'constant_within_study' if n_levels == 1 else 'varies_within_study'
            diag = d['diagnosis'] if 'diagnosis' in d else pd.Series(None, index=d.index)
            nested = ''
            cross = ''
            if cls == 'varies_within_study' and factor != 'diagnosis' and kind == 'cat':
                table = pd.crosstab(values[present], diag[present])
                nested = bool(((table > 0).sum(axis=1) <= 1).all())
                cross = ' | '.join(f'{lvl}: ' + ', '.join(f'{c}={n}' for c, n in row.items() if n) for lvl, row in table.iterrows())[:600]
            rows.append({**base, 'classification': cls, 'n_levels': n_levels, 'n_donors_missing': int((~present).sum()),
                         'n_donors_mixed_within_donor': int(mixed.sum()), 'levels_or_range': summary,
                         'each_level_in_one_diagnosis_only': nested, 'donors_by_level_and_diagnosis': cross})
    return pd.DataFrame(rows)


def between_study_aliasing(matrix, donors, tag):
    """For factors constant within every study, show the partition of studies each one induces."""
    rows = []
    studies = sorted(donors.study.unique())
    wide = {}
    for factor, d in matrix[matrix.tag.eq(tag)].groupby('factor'):
        cls = d.set_index('study').classification.reindex(studies)
        if cls.isin(['constant_within_study', 'missing']).all() and cls.eq('constant_within_study').sum() >= 2:
            value = {s: donors[donors.study.eq(s)][factor].dropna().iloc[0] if cls[s] == 'constant_within_study' else 'NA' for s in studies}
            wide[factor] = value
    partitions = {}
    for factor, value in wide.items():
        codes = pd.factorize(pd.Series(value))[0]
        partitions.setdefault(tuple(codes), []).append(factor)
    for factor, value in wide.items():
        codes = tuple(pd.factorize(pd.Series(value))[0])
        rows.append({'tag': tag, 'factor': factor, 'n_levels_across_studies': len(set(value.values())),
                     'separates_every_study': len(set(value.values())) == len(studies),
                     'factors_with_identical_study_partition': '; '.join(f for f in partitions[codes] if f != factor), **value})
    return pd.DataFrame(rows)


def discrepancies(a, b, tag_a, tag_b):
    """Cell-level join of two arms' harmonised metadata; report every value pairing per study."""
    shared = [c for c in a.columns if c.startswith('f_') and c in b.columns]
    joined = a[['cell', 'study', 'donor'] + shared].merge(b[['cell'] + shared], on='cell', suffixes=('_a', '_b'))
    rows = []
    for col in shared:
        va, vb = joined[col + '_a'].fillna('<missing>'), joined[col + '_b'].fillna('<missing>')
        pairs = joined.assign(value_a=va, value_b=vb).groupby(['study', 'value_a', 'value_b']).agg(n_cells=('cell', 'size'), n_donors=('donor', 'nunique')).reset_index()
        for study, p in pairs.groupby('study'):
            both = p[p.value_a.ne('<missing>') & p.value_b.ne('<missing>')]
            one_to_one = both.value_a.is_unique and both.value_b.is_unique
            for _, r in p.iterrows():
                same = r.value_a == r.value_b
                numeric = pd.notna(pd.to_numeric(pd.Series([r.value_a, r.value_b]), errors='coerce')).all()
                kind = ('identical' if same else 'missing_in_one_arm' if '<missing>' in (r.value_a, r.value_b)
                        else 'numeric_mismatch' if numeric else 'renamed_one_to_one' if one_to_one else 'conflicting_grouping')
                rows.append({'tag_a': tag_a, 'tag_b': tag_b, 'study': study, 'factor': col[2:], 'value_a': r.value_a, 'value_b': r.value_b,
                             'n_cells': int(r.n_cells), 'n_donors_in_a': int(r.n_donors), 'kind': kind})
    return pd.DataFrame(rows)


def overlap(a, b, tag_a, tag_b):
    rows, confusion = [], []
    ka, kb = a[a.keep], b[b.keep]
    for study in sorted(set(ka.study) | set(kb.study)):
        sa, sb = ka[ka.study.eq(study)], kb[kb.study.eq(study)]
        both = sa[['cell', 'label']].merge(sb[['cell', 'label']], on='cell', suffixes=('_a', '_b'))
        union = len(sa) + len(sb) - len(both)
        agree = float((both.label_a == both.label_b).mean()) if len(both) else np.nan
        rows.append({'tag_a': tag_a, 'tag_b': tag_b, 'study': study, 'n_a': len(sa), 'n_b': len(sb), 'n_both': len(both),
                     'only_a': len(sa) - len(both), 'only_b': len(sb) - len(both), 'jaccard': len(both) / union if union else np.nan,
                     'label_agreement_on_shared': agree})
        if len(both):
            table = both.groupby(['label_a', 'label_b']).size().reset_index(name='n_cells')
            table.insert(0, 'study', study)
            table.insert(0, 'tag_b', tag_b)
            table.insert(0, 'tag_a', tag_a)
            confusion.append(table)
    return pd.DataFrame(rows), (pd.concat(confusion) if confusion else pd.DataFrame())


def main():
    run = Path(sys.argv[1])
    out = run / 'design'
    out.mkdir(exist_ok=True)
    (run / 'retained_ids').mkdir(exist_ok=True)
    cells, donors, matrices, alias = {}, {}, [], []
    for tag in TAGS:
        cells[tag] = load(run, tag)
        donors[tag] = donor_table(cells[tag], tag)
        donors[tag].to_csv(out / f'donor_table_{tag}.csv', index=False)
        m = factor_matrix(donors[tag], tag)
        matrices.append(m)
        alias.append(between_study_aliasing(m, donors[tag], tag))
        keep_cols = ['cell', 'study', 'donor', 'sample', 'label', 'label_raw', 'author_label', 'keep']
        cells[tag][keep_cols + [c for c in cells[tag].columns if c.startswith('q_')]].to_parquet(run / 'retained_ids' / f'{tag}.parquet', index=False)
        comp = cells[tag][cells[tag].keep].groupby(['study', 'donor', 'label']).size().reset_index(name='n_cells')
        comp.insert(0, 'tag', tag)
        comp.to_csv(out / f'composition_{tag}.csv', index=False)
        print(tag, 'cells', len(cells[tag]), 'kept', int(cells[tag].keep.sum()), 'donors', len(donors[tag]), flush=True)
    claw_full = load_clawbio_full(run)
    if claw_full is not None:
        claw_full.to_parquet(run / 'retained_ids' / 'clawbio_full.parquet', index=False)
        cells['clawbio_full'] = claw_full
        print('clawbio_full cells', len(claw_full), 'kept', int(claw_full.keep.sum()), 'studies', sorted(claw_full.study.unique()), flush=True)
    pd.concat(matrices).to_csv(out / 'study_factor_matrix.csv', index=False)
    pd.concat(alias).to_csv(out / 'aliasing_between_study.csv', index=False)

    disc = [discrepancies(cells[a], cells[b], a, b) for a, b in itertools.combinations(TAGS, 2)]
    disc = pd.concat(disc)
    disc.to_csv(out / 'metadata_value_pairs_all.csv.gz', index=False)
    disc[~disc.kind.isin(['identical', 'renamed_one_to_one'])].to_csv(out / 'metadata_discrepancies.csv', index=False)
    summary = disc.groupby(['tag_a', 'tag_b', 'study', 'factor', 'kind']).agg(n_cells=('n_cells', 'sum'), n_pairs=('n_cells', 'size')).reset_index()
    summary.to_csv(out / 'metadata_discrepancy_summary.csv', index=False)

    tags = list(cells)
    ov, conf = [], []
    for a, b in itertools.combinations(tags, 2):
        o, c = overlap(cells[a], cells[b], a, b)
        ov.append(o)
        conf.append(c)
    pd.concat(ov).to_csv(out / 'pool_arm_cell_overlap.csv', index=False)
    pd.concat(conf).to_csv(out / 'pool_arm_label_confusion.csv.gz', index=False)

    counts = pd.concat([c[c.keep].groupby('study').agg(n_cells=('cell', 'size'), n_donors=('donor', 'nunique')).assign(tag=t).reset_index() for t, c in cells.items()])
    counts.to_csv(out / 'cells_and_donors_per_study.csv', index=False)
    (out / 'COMPLETE.json').write_text(json.dumps({'tags': tags, 'files': sorted(p.name for p in out.iterdir())}, indent=2))
    print(pd.concat(ov).to_string(index=False), flush=True)


if __name__ == '__main__':
    main()
