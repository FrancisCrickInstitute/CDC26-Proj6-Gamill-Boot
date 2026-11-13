import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import contract
import verify_receipts


class Receipts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.lock = self.root/'lock.json'
        lock = {'mode':'integrated', 'population':'study', 'source': {'sha256': 'fixture'}}
        self.lock.write_text(json.dumps(lock))
        with (contract.ROOT/'claims.csv').open() as handle:
            rows = list(csv.DictReader(handle))
        for paper in {r['paper'] for r in rows}:
            out = self.root/paper
            out.mkdir()
            (out/'frozen_lock.json').write_text(json.dumps(lock))
            selected = [r for r in rows if r['paper'] == paper]
            with (out/'verdicts.csv').open('w') as handle:
                writer = csv.DictWriter(handle, fieldnames=['claim_id', 'verdict'])
                writer.writeheader()
                writer.writerows({'claim_id': r['claim_id'], 'verdict': 'untestable'} for r in selected)
            receipt = dict(paper=paper, input_mode='integrated', population='study', lock_sha256=contract.sha(self.lock),
                           source=lock['source'], verdict_counts={'untestable': len(selected)},
                           outputs={p.name: contract.sha(p) for p in out.iterdir()})
            (out/'COMPLETE.json').write_text(json.dumps(receipt))
        # This fixture isolates receipt verification. Source locking has separate tests.
        self.guard = patch.object(verify_receipts, 'validate_lock', return_value=True)
        self.guard.start()
        self.addCleanup(self.guard.stop)

    def test_complete_receipts(self):
        self.assertEqual(verify_receipts.verify(self.lock, self.root), 59)

    def test_modified_verdict_is_rejected(self):
        path = self.root/'nguyen2020'/'verdicts.csv'
        path.write_text(path.read_text().replace('untestable', 'reproduced'))
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            verify_receipts.verify(self.lock, self.root)

    def test_missing_paper_is_rejected(self):
        (self.root/'chia2025'/'COMPLETE.json').unlink()
        with self.assertRaises(FileNotFoundError):
            verify_receipts.verify(self.lock, self.root)

    def test_failed_run_is_rejected(self):
        (self.root/'estrella2026'/'FAILED.txt').write_text('fixture failure')
        with self.assertRaisesRegex(ValueError, 'failure marker'):
            verify_receipts.verify(self.lock, self.root)
