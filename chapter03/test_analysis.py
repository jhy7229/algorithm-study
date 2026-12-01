import unittest

from analysis_examples import (
    distinct_pair_product_sum,
    factorial,
    pair_product_sum,
    recurrence_linear,
    recurrence_n_log_n,
    recurrence_quadratic,
    repeated_max_sum,
)


class TestAnalysisExamples(unittest.TestCase):
    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)

        with self.assertRaises(ValueError):
            factorial(-1)

    def test_pair_product_sum(self):
        self.assertEqual(pair_product_sum([1, 2, 3]), 36)
        self.assertEqual(pair_product_sum([]), 0)

    def test_distinct_pair_product_sum(self):
        self.assertEqual(distinct_pair_product_sum([1, 2, 3]), 11)
        self.assertEqual(distinct_pair_product_sum([1]), 0)

    def test_repeated_max_sum(self):
        self.assertEqual(repeated_max_sum([1, 2, 3]), 27)
        self.assertEqual(repeated_max_sum([]), 0)

    def test_linear_recurrence(self):
        self.assertEqual(recurrence_linear(1), 1)
        self.assertEqual(recurrence_linear(5, c=2), 9)

    def test_quadratic_recurrence(self):
        self.assertEqual(recurrence_quadratic(1), 1)
        self.assertEqual(recurrence_quadratic(4), 10)

    def test_n_log_n_recurrence(self):
        self.assertEqual(recurrence_n_log_n(1), 1)
        self.assertEqual(recurrence_n_log_n(8), 32)

        with self.assertRaises(ValueError):
            recurrence_n_log_n(3)


if __name__ == "__main__":
    unittest.main()