import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import contract
from papers import nguyen2020 as validate
from papers import chia2025, rodriguez2025


class Scoring(unittest.TestCase):
    def setUp(self):
        self.claim = dict(paper='nguyen2020', gene='GENE', cell_type='ARM',
                          alpha=.05, min_abs_logfc=.1, direction='up')

    def score(self, fc, p, nominal=None):
        module = {'chia2025': chia2025, 'rodriguez2025': rodriguez2025}.get(self.claim['paper'], validate)
        return module.verdict(self.claim, dict(logFC=fc, padj=p,
                                                pval=p if nominal is None else nominal))[0]

    def test_sign_and_significance(self):
        self.assertEqual(self.score(1, .001), 'reproduced')
        self.assertEqual(self.score(1, .2), 'direction_only')
        self.assertEqual(self.score(-1, .001), 'contradicted')
        self.assertEqual(self.score(-1, .2), 'not_reproduced')

    def test_downregulated_claim(self):
        self.claim['direction'] = 'down'
        self.assertEqual(self.score(-1, .001), 'reproduced')
        self.assertEqual(self.score(1, .001), 'contradicted')

    def test_boundaries_and_missing_estimates(self):
        self.assertEqual(self.score(.1, .001), 'direction_only')
        self.assertEqual(self.score(1, .05), 'direction_only')
        self.assertEqual(self.score(1, float('nan')), 'direction_only')
        self.assertEqual(self.score(float('nan'), .001), 'untestable')
        self.assertEqual(validate.verdict(self.claim, None)[0], 'untestable')

    def test_paper_specific_nominal_criteria(self):
        self.claim['paper'] = 'chia2025'
        self.assertEqual(self.score(.01, .8, .001), 'reproduced')
        self.claim.update(paper='rodriguez2025', gene='RELN', cell_type='Inhibitory neuron')
        self.assertEqual(self.score(1, .8, .001), 'reproduced')
        self.claim['gene'] = 'OTHER'
        self.assertEqual(self.score(1, .8, .001), 'direction_only')


class FreezeGuards(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.source = root/'source.h5ad'
        self.source.write_bytes(b'approved input fixture')
        self.schema = root/'schema.json'
        self.schema.write_text('{}')
        self.labels = root/'labels.csv'
        self.labels.write_text('cell_id\nc1\n')
        self.lock = dict(contract_version=2, mode="integrated", population="study", source_provenance="fixture", source=dict(path=str(self.source), sha256=contract.sha(self.source)),
                         studies=sorted(contract.STUDIES), code_sha256=contract.code_hashes(),
                         schema=dict(path=str(self.schema), sha256=contract.sha(self.schema)),
                         labels=dict(path=str(self.labels), sha256=contract.sha(self.labels)),
                         environment={'test': 'fixture'}, prepared_by='test', label_provenance='fixture')
        self.source_patch = patch.object(contract, 'SOURCE', self.source)
        self.source_patch.start()
        self.addCleanup(self.source_patch.stop)
        self.env_patch = patch.object(contract, 'environment', return_value={'test': 'fixture'})
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)

    def test_unchanged_inputs_pass(self):
        self.assertTrue(contract.validate_lock(self.lock))

    def test_excluded_study_is_rejected(self):
        self.lock['studies'].append('GSE263468')
        with self.assertRaisesRegex(ValueError, 'allowed studies'):
            contract.validate_lock(self.lock)

    def test_other_source_is_rejected(self):
        self.lock['source']['path'] = '/tmp/other.h5ad'
        with self.assertRaisesRegex(ValueError, 'canonical'):
            contract.validate_lock(self.lock)

    def test_source_tamper_is_rejected(self):
        self.source.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'Source object'):
            contract.validate_lock(self.lock)

    def test_label_tamper_is_rejected(self):
        self.labels.write_text('cell_id\nc2\n')
        with self.assertRaisesRegex(ValueError, 'labels changed'):
            contract.validate_lock(self.lock)

    def test_code_tamper_is_rejected(self):
        self.lock['code_sha256']['papers/nguyen2020.py'] = 'changed'
        with self.assertRaisesRegex(ValueError, 'Code, claims'):
            contract.validate_lock(self.lock)

    def test_environment_change_is_rejected(self):
        self.lock['environment'] = {}
        with self.assertRaisesRegex(ValueError, 'Software environment'):
            contract.validate_lock(self.lock)

    def test_missing_provenance_is_rejected(self):
        self.lock['label_provenance'] = ''
        with self.assertRaisesRegex(ValueError, 'provenance'):
            contract.validate_lock(self.lock)


class Registry(unittest.TestCase):
    def test_six_entrypoints_cover_unique_claims(self):
        with (contract.ROOT/'claims.csv').open() as f:
            claims = list(csv.DictReader(f))
        self.assertEqual(len(claims), 59)
        self.assertEqual(len({c['claim_id'] for c in claims}), 59)
        self.assertEqual({c['study'] for c in claims}, contract.STUDIES)
        papers = sorted((contract.ROOT/'papers').glob('*.json'))
        self.assertEqual(len(papers), 6)
        for p in papers:
            cfg = json.loads(p.read_text())
            self.assertTrue(p.with_suffix('.py').is_file())
            self.assertEqual(sum(c['paper'] == cfg['paper'] for c in claims), cfg['claim_count'])


class CountExtraction(unittest.TestCase):
    def test_exact_cell_join_and_duplicate_gene_sum(self):
        import h5py
        import numpy as np
        from scipy import sparse
        studies = sorted(contract.STUDIES)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root/'fixture.h5ad'
            with h5py.File(source, 'w') as h:
                for name, columns in {
                    'obs': {'_index': [f'c{i}' for i in range(6)], 'study': studies, 'donor_id': ['d1']*6},
                    'var': {'_index': ['id1', 'id2', 'id3'], 'symbol': ['A', 'A', 'B']}
                }.items():
                    g = h.create_group(name)
                    g.attrs['_index'] = '_index'
                    for col, values in columns.items():
                        g.create_dataset(col, data=values, dtype=h5py.string_dtype())
                x = sparse.csr_matrix(np.arange(18).reshape(6, 3))
                g = h.create_group('layers/counts')
                g.attrs['encoding-type'] = 'csr_matrix'
                for name in ['data', 'indices', 'indptr']:
                    g.create_dataset(name, data=getattr(x, name))
            schema = root/'schema.json'
            schema.write_text(json.dumps({'columns': {'study': 'study', 'donor_id':'donor_id'}, 'gene_col': 'symbol'}))
            labels = root/'labels.csv'
            labels.write_text('cell_id,author_cell_type\nc5,Other\nc1,Exact\n')
            lock = dict(source={'path':str(source)}, studies=studies, population='study', schema={'path': str(schema)}, labels={'path': str(labels)})
            with patch.object(validate, 'SOURCE', source):
                counts, meta, genes = validate.extract(lock, studies[1])
            self.assertEqual(list(meta.index), ['c1'])
            self.assertEqual(meta.loc['c1', 'author_cell_type'], 'Exact')
            self.assertEqual(list(genes), ['A', 'B'])
            np.testing.assert_array_equal(counts.toarray(), [[7, 5]])
            lock['population'] = 'pooled'
            pooled, pooled_meta, _ = validate.extract(lock, studies[1])
            self.assertEqual(pooled.shape, (6, 2))
            self.assertEqual(pooled_meta.donor_id.nunique(), 6)
            self.assertEqual(pooled_meta.loc['c1','donor_id'], studies[1]+':d1')
            schema.write_text(json.dumps({'columns':{'study':'study','donor_id':'donor_id'},'gene_col':'__index__'}))
            by_index, _, symbols = validate.extract(lock, studies[1])
            self.assertEqual(list(symbols), ['id1','id2','id3'])
            self.assertEqual(by_index.shape, (6,3))


if __name__ == '__main__':
    unittest.main()
