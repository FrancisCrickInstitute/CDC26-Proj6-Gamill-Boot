"""The robustness class of a claim follows one fixed rule; these cases pin it down."""
import importlib.util
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('summarise', HERE / '06_summarise.py')
summarise = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summarise)


def claim(claim_id, baseline, conditions):
    """conditions: (condition_id, family, logFC, verdict); logFC None means untestable."""
    rows = [{'claim_id': claim_id, 'condition_id': 'baseline', 'family': 'baseline', 'logFC': baseline[0], 'verdict': baseline[1]}]
    rows += [{'claim_id': claim_id, 'condition_id': c, 'family': f, 'logFC': l, 'verdict': v} for c, f, l, v in conditions]
    frame = pd.DataFrame(rows)
    frame['state'] = np.where(frame.verdict.eq('untestable'), 'untestable', 'complete')
    for col, value in {'paper': 'p', 'study': 's', 'gene': 'G', 'cell_type': 'c', 'contrast': 'x', 'direction': 'up', 'detail': 'd', 'padj': 0.01,
                       'n_case': 3, 'n_control': 3, 'SE': 0.1, 'reason': ''}.items():
        frame[col] = value
    return frame


def classes(frame, tmp):
    panel = tmp / 'panels' / 'p'
    panel.mkdir(parents=True)
    frame.to_csv(panel / 'sensitivity_rows.csv', index=False)
    return summarise.classify(summarise.paper_panels(tmp)).set_index('claim_id')


class Classification(unittest.TestCase):
    def test_rule(self):
        import tempfile
        frame = pd.concat([
            claim('robust', (2.0, 'reproduced'), [('cells:a', 'cells_retained', 1.9, 'reproduced'), ('lodo:1', 'leave_one_out', 2.2, 'reproduced')]),
            claim('one_unit', (2.0, 'reproduced'), [('lodo:1', 'leave_one_out', 1.2, 'direction_only'), ('lodo:2', 'leave_one_out', 2.1, 'reproduced')]),
            claim('collapse_same_verdict', (2.0, 'direction_only'), [('lodo:1', 'leave_one_out', 0.2, 'direction_only')]),
            claim('significance_only', (2.0, 'reproduced'), [('lodo:1', 'leave_one_out', 1.9, 'direction_only')]),
            claim('cells', (2.0, 'reproduced'), [('cells:a', 'cells_retained', 1.4, 'direction_only'), ('lodo:1', 'leave_one_out', 2.0, 'reproduced')]),
            claim('model', (2.0, 'reproduced'), [('model:x', 'adjust_quality', 1.4, 'direction_only')]),
            claim('sign', (2.0, 'reproduced'), [('model:x', 'model', -0.3, 'not_reproduced')]),
            claim('untestable', (None, 'untestable'), []),
            claim('strata_do_not_count', (2.0, 'reproduced'), [('stratum:a', 'stratum', -1.0, 'not_reproduced'), ('unit:x', 'replicate_unit', 1.5, 'direction_only')]),
        ], ignore_index=True)
        with tempfile.TemporaryDirectory() as tmp:
            out = classes(frame, Path(tmp))
        expected = {'robust': 'robust_within_study', 'one_unit': 'depends_on_single_unit', 'collapse_same_verdict': 'depends_on_single_unit',
                    'significance_only': 'significance_only_change', 'cells': 'sensitive_to_cell_filtering', 'model': 'sensitive_to_model_or_covariate',
                    'sign': 'direction_unstable', 'untestable': 'untestable', 'strata_do_not_count': 'robust_within_study'}
        self.assertEqual(out.robustness_class.to_dict(), expected)
        self.assertEqual(out.replicate_level_support['strata_do_not_count'], 'same_direction_not_significant')
        self.assertEqual(out.most_influential_unit['one_unit'], 'd')


if __name__ == '__main__':
    unittest.main()
