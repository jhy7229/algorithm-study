import unittest

from dynamic_programming import (
    PrefixSum2D,
    fibonacci,
    knapsack_01,
    lcs_length,
    matrix_chain_cost,
    min_coins,
    min_path_sum,
)


class TestDynamicProgramming(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)

    def test_min_path_sum(self):
        self.assertEqual(min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)
        self.assertEqual(min_path_sum([[2, 3, 4]]), 9)
        self.assertEqual(min_path_sum([[2], [3], [4]]), 9)

    def test_lcs_length(self):
        self.assertEqual(lcs_length("ABCBDAB", "BDCABA"), 4)
        self.assertEqual(lcs_length("ACE", "ABCDE"), 3)
        self.assertEqual(lcs_length("", "ABC"), 0)

    def test_matrix_chain_cost(self):
        self.assertEqual(matrix_chain_cost([10, 30, 5, 60]), 4500)
        self.assertEqual(matrix_chain_cost([10, 30]), 0)

    def test_prefix_sum_2d(self):
        prefix = PrefixSum2D([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        self.assertEqual(prefix.query(0, 0, 2, 2), 45)
        self.assertEqual(prefix.query(1, 1, 2, 2), 28)
        self.assertEqual(prefix.query(2, 0, 2, 0), 7)
        with self.assertRaises(ValueError):
            prefix.query(0, 0, 3, 2)

    def test_min_coins(self):
        self.assertEqual(min_coins([1, 3, 4], 6), 2)
        self.assertEqual(min_coins([2, 4], 3), -1)
        self.assertEqual(min_coins([], 0), 0)

    def test_knapsack_01(self):
        self.assertEqual(knapsack_01([(2, 3), (3, 4), (4, 5)], 5), 7)
        # 용량이 남아도 같은 물건을 다시 담을 수 없다.
        self.assertEqual(knapsack_01([(2, 3)], 4), 3)
        self.assertEqual(knapsack_01([(0, 5)], 0), 5)


if __name__ == "__main__":
    unittest.main()