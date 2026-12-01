import random
import unittest

from sorting import (
    bubble_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)


ALGORITHMS = [
    selection_sort,
    bubble_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    heap_sort,
]


class TestSorting(unittest.TestCase):
    def test_examples(self):
        cases = [
            [],
            [1],
            [3, 2, 1],
            [1, 2, 3],
            [4, 2, 8, 7, 3, 3, 5, 1, 9],
            [5, 5, 5],
            [-3, 0, 2, -1],
        ]

        for sort in ALGORITHMS:
            for values in cases:
                with self.subTest(algorithm=sort.__name__, values=values):
                    original = values.copy()

                    self.assertEqual(sort(values), sorted(values))
                    self.assertEqual(values, original)  # 원본 변경 확인

    def test_random_values(self):
        rng = random.Random(42)

        for sort in ALGORITHMS:
            values = [rng.randint(-100, 100) for _ in range(50)]

            with self.subTest(algorithm=sort.__name__):
                self.assertEqual(sort(values), sorted(values))


if __name__ == "__main__":
    unittest.main()