"""Check metadata decoding, count-sample flags and output receipts."""
import json
import tempfile
import unittest
from pathlib import Path

import h5py
import numpy as np

from inspect_h5ad import inspect, read_frame


def fixture(path):
    with h5py.File(path, 'w') as h:
        obs = h.create_group('obs')
        obs.attrs['_index'] = '_index'
        obs.attrs['column-order'] = ['donor', 'age']
        obs.create_dataset('_index', data=['cell1', 'cell2', 'cell3'])
        donor = obs.create_group('donor')
        donor.create_dataset('categories', data=['d1', 'd2'])
        donor.create_dataset('codes', data=[0, 1, -1])
        age = obs.create_group('age')
        age.create_dataset('values', data=[50, 60, 0])
        age.create_dataset('mask', data=[False, False, True])
        var = h.create_group('var')
        var.attrs['_index'] = '_index'
        var.attrs['column-order'] = []
        var.create_dataset('_index', data=['g1', 'g2'])
        h.create_dataset('X', data=np.array([[0.5, 0], [1.2, 2.1], [0, 0]]))
        counts = h.create_group('layers/counts')
        counts.attrs['shape'] = [3, 2]
        counts.attrs['encoding-type'] = 'csr_matrix'
        counts.create_dataset('data', data=[1, 2, 3])
        counts.create_dataset('indices', data=[0, 0, 1])
        counts.create_dataset('indptr', data=[0, 1, 3, 3])


class InspectionTest(unittest.TestCase):
    def test_missing_categories_counts_and_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            path = root / 'input.h5ad'
            fixture(path)
            with h5py.File(path) as h:
                obs = read_frame(h['obs'])
                self.assertEqual(obs.donor.iloc[0], 'd1')
                self.assertTrue(obs.iloc[2].isna().all())
            inspect(path, root / 'out')
            report = json.loads((root / 'out/inventory.json').read_text())
            flags = {m['path']: m['sample_finite_nonnegative_integers']
                     for m in report['matrices']}
            self.assertFalse(flags['/X'])
            self.assertTrue(flags['/layers/counts'])
            receipt = json.loads((root / 'out/COMPLETE.json').read_text())
            self.assertEqual(receipt['n_cells'], 3)
            self.assertIn('obs.csv.gz', receipt['outputs'])
            with self.assertRaises(FileExistsError):
                inspect(path, root / 'out')

    def test_duplicate_cell_ids_fail(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / 'input.h5ad'
            fixture(path)
            with h5py.File(path, 'r+') as h:
                h['obs/_index'][1] = 'cell1'
            with h5py.File(path) as h:
                with self.assertRaisesRegex(ValueError, 'Duplicate'):
                    read_frame(h['obs'])


if __name__ == '__main__':
    unittest.main()
