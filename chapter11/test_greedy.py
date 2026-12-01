import unittest
from fractions import Fraction

from greedy import (
    fractional_knapsack,
    greedy_change,
    huffman_codes,
    knapsack_01,
)


class TestGreedy(unittest.TestCase):
    def test_greedy_change(self):
        self.assertEqual(
            greedy_change([500, 100, 50, 10], 800),
            {500: 1, 100: 3},
        )
        # 400 + 400이 가능하지만 탐욕 방식은 이 조합을 찾지 않는다.
        self.assertEqual(
            greedy_change([500, 400, 100, 50, 10], 800),
            {500: 1, 100: 3},
        )
        self.assertIsNone(greedy_change([4, 3], 6))  # 3 + 3은 가능
        self.assertEqual(greedy_change([], 0), {})

    def test_fractional_and_01_knapsack(self):
        items = [(10, 60), (20, 100), (30, 120)]

        # 분할 가능: 세 번째 물건의 2/3까지 담을 수 있다.
        self.assertEqual(
            fractional_knapsack(items, 50),
            (Fraction(240), [Fraction(1), Fraction(1), Fraction(2, 3)]),
        )
        # 0/1: 가치 밀도가 가장 높은 첫 번째 물건을 빼는 것이 최적이다.
        self.assertEqual(knapsack_01(items, 50), (220, [1, 2]))

    def test_huffman_codes(self):
        text = "aaabaacdd"
        codes = huffman_codes(text)

        self.assertEqual(set(codes), set(text))
        for a, code_a in codes.items():
            for b, code_b in codes.items():
                if a != b:
                    self.assertFalse(code_b.startswith(code_a))

        self.assertEqual(sum(len(codes[char]) for char in text), 15)
        self.assertEqual(huffman_codes(""), {})
        self.assertEqual(huffman_codes("aaaa"), {"a": "0"})


if __name__ == "__main__":
    unittest.main()