import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import source_studies, STUDIES


class InputModes(unittest.TestCase):
    def test_paper_has_only_its_own_study(self):
        self.assertEqual(source_studies('paper', 'nguyen2020'), {'GSE243292'})
        self.assertEqual(source_studies('paper', 'chia2025'), {'GSE303823'})

    def test_integrated_allows_only_approved_source_studies(self):
        self.assertEqual(source_studies('integrated', population='study'), STUDIES)
        self.assertEqual(source_studies('integrated', population='pooled'), STUDIES)
        self.assertNotIn('GSE263468', STUDIES)

    def test_paper_cannot_claim_pooled_scope(self):
        with self.assertRaises(ValueError):
            source_studies('paper', 'nguyen2020', 'pooled')

    def test_unregistered_paper_is_rejected(self):
        with self.assertRaises(ValueError):
            source_studies('paper', 'dharshini2025')
