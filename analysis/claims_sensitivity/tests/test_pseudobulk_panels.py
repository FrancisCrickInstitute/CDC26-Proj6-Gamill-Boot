"""Logic test for 05_pseudobulk_panels.py on synthetic pseudobulk; the R model is replaced by a stub."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse

HERE = Path(__file__).resolve().parents[1]
os.environ['SENS_CLAIMS'] = str(HERE.parent / 'claims_validation_nobig' / 'claims.csv')
spec = importlib.util.spec_from_file_location('pb', HERE / '05_pseudobulk_panels.py')
pb = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(HERE))
spec.loader.exec_module(pb)


def fake_r(cmd, **kwargs):
    for folder in Path(cmd[2]).read_text().split():
        folder = Path(folder)
        cond = pd.read_csv(folder / 'conditions.csv')
        units = pd.read_csv(folder / 'units.csv')
        genes = (folder / 'report_genes.txt').read_text().split()
        status, results = [], []
        for c in cond.itertuples():
            cols = c.columns.split(';')
            design = units.loc[units[c.mask] == 1, cols]
            assert np.isfinite(design.to_numpy()).all(), (folder, c.condition_id)
            if np.linalg.matrix_rank(np.c_[np.ones(len(design)), design]) < len(cols) + 1:
                status.append({'condition_id': c.condition_id, 'state': 'stopped', 'reason': 'Confounded design'})
                continue
            status.append({'condition_id': c.condition_id, 'state': 'complete', 'reason': '', 'n_genes_tested': 5, 'n_padj_lt_05': 0, 'resid_df': len(design) - len(cols) - 1})
            for coef in c.report.split(';'):
                results.append({'coef': coef, 'gene': genes[0], 'logFC': 1.0, 'ci_low': 0.5, 'ci_high': 1.5, 'pval': 0.01, 'padj': 0.2, 'condition_id': c.condition_id})
        pd.DataFrame(status).to_csv(folder / 'status.csv', index=False)
        pd.DataFrame(results, columns=['coef', 'gene', 'logFC', 'ci_low', 'ci_high', 'pval', 'padj', 'condition_id']).to_csv(folder / 'results.csv', index=False)


class PseudobulkPanels(unittest.TestCase):
    def build(self, run, study, tag, donors, samples_per_donor=1):
        rng = np.random.default_rng(1)
        rows = []
        for d in donors:
            for s in range(samples_per_donor):
                for label in pb.LABELS[:2]:
                    rows.append({'tag': tag, 'label_kind': 'arm', 'study': study, 'donor': d, 'sample': f'{d}_s{s}', 'label': label, 'n_cells': 50,
                                 'pct_counts_mt_mean': rng.random(), 'total_counts_mean': 1000 + 100 * rng.random()})
        prof = pd.DataFrame(rows)
        prof.insert(1, 'profile', np.arange(len(prof)))
        folder = run / 'pseudobulk' / tag
        folder.mkdir(parents=True)
        prof.to_csv(folder / 'profiles.csv', index=False)
        genes = ['MSR1', 'HSPA1A', 'APOE', 'G4', 'G5']
        pd.DataFrame({'gene': genes}).to_csv(folder / 'genes.csv', index=False)
        sparse.save_npz(folder / 'counts.npz', sparse.csr_matrix(rng.integers(0, 50, (len(prof), len(genes))).astype(float)))
        (folder / 'COMPLETE.json').write_text('{}')

    def test_disease_contrasts_and_support_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            donors = [f'D{i}' for i in range(8)]
            self.build(run, 'GSE303823', 'fable_nobig', donors)
            self.build(run, 'GSE303823', 'custom_nobig', donors[:5])  # five donors: below the six-unit rule
            (run / 'design').mkdir()
            pd.DataFrame({'study': 'GSE303823', 'donor': donors, 'diagnosis': ['AD'] * 4 + ['Control'] * 4, 'sex': ['F', 'M'] * 4,
                          'age': [None] * 8}).to_csv(run / 'design' / 'donor_table_fable_nobig.csv', index=False)
            real, subprocess.run = subprocess.run, fake_r
            try:
                sys.argv = ['x', str(run), 'GSE303823']
                pb.main()
            finally:
                subprocess.run = real
            status = pd.read_csv(run / 'pb_panels/GSE303823/pb_status.csv')
            results = pd.read_csv(run / 'pb_panels/GSE303823/pb_results.csv')
            ad = status[status.case.eq('AD') & status.label.eq('Microglia/PVM')]
            self.assertEqual(ad[ad.condition_id.str.endswith('arm:fable_nobig')].state.item(), 'complete')
            self.assertEqual(ad[ad.condition_id.str.endswith('arm:custom_nobig')].state.item(), 'untestable')
            self.assertTrue(ad.condition_id.str.contains('adj:sex_female').any())
            self.assertFalse(ad.condition_id.str.contains('adj:age').any())  # age missing: never silently used
            self.assertEqual(ad.condition_id.str.contains('lodo:').sum(), 8)
            self.assertTrue(status[status.case.eq('DLB')].state.eq('untestable').all())  # no DLB donors here
            self.assertTrue((results[results.state.eq('complete')].logFC == 1.0).all())
            self.assertEqual(json.loads((run / 'pb_panels/GSE303823/COMPLETE.json').read_text())['study'], 'GSE303823')

    def test_units_apply_minimum_cells(self):
        prof = pd.DataFrame({'profile': [0, 1, 2], 'label_kind': 'arm', 'label': 'Astrocyte', 'donor': ['a', 'a', 'b'], 'sample': ['a1', 'a2', 'b1'], 'n_cells': [15, 10, 5], 'q_mean': [1.0, 3.0, 2.0]})
        x, u = pb.units(sparse.csr_matrix(np.array([[1.0, 2], [3, 4], [5, 6]])), prof, 'arm', 'Astrocyte', 'donor')
        self.assertEqual(list(u.unit), ['a'])
        self.assertEqual(x.tolist(), [[4.0, 6.0]])
        self.assertAlmostEqual(u.q_mean.item(), (15 * 1 + 10 * 3) / 25)


if __name__ == '__main__':
    unittest.main()
