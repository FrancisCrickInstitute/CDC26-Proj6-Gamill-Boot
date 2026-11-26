import unittest
import numpy as np
from scipy import sparse
from aggregate_counts import sum_chunk, validate_counts


class AggregationTest(unittest.TestCase):
    def test_groups_across_chunks_conserve_counts(self):
        x = sparse.csr_matrix([[1, 0], [2, 5], [3, 0], [0, 7]])
        codes = np.array([0, 1, 0, 1])
        result = sum_chunk(x[:2], codes[:2], 2) + sum_chunk(x[2:], codes[2:], 2)
        np.testing.assert_array_equal(result, [[4, 0], [2, 12]])
        self.assertEqual(result.sum(), x.sum())

    def test_unmapped_population_is_excluded(self):
        x = sparse.csr_matrix([[1, 2], [3, 4]])
        np.testing.assert_array_equal(sum_chunk(x, np.array([-1, 0]), 1), [[3, 4]])

    def test_invalid_counts_fail(self):
        for x in [[1, 0.1], [1, -1], [1, float('nan')]]:
            with self.assertRaises(ValueError):
                validate_counts(np.array(x))
        validate_counts(np.array([0, 1, 4]))


if __name__ == '__main__':
    unittest.main()
