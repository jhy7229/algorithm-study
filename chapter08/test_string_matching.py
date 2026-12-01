import random
import unittest

from string_matching import (
    boyer_moore_search,
    kmp_search,
    prefix_table,
)


def reference_search(text, pattern):
    """단순 비교로 모든 일치 위치를 찾는다."""
    if not pattern:
        return list(range(len(text) + 1))

    return [
        i
        for i in range(len(text) - len(pattern) + 1)
        if text[i:i + len(pattern)] == pattern
    ]


class TestStringMatching(unittest.TestCase):
    def test_prefix_table(self):
        self.assertEqual(prefix_table("BAABABAA"), [0, 0, 0, 1, 2, 1, 2, 3])
        self.assertEqual(prefix_table("AAAA"), [0, 1, 2, 3])
        self.assertEqual(prefix_table(""), [])

    def test_examples(self):
        cases = [
            ("BAABAABAB", "BAABAB", [3]),
            ("ABABA", "ABA", [0, 2]),
            ("AAAAA", "AA", [0, 1, 2, 3]),
            ("ABCDEFG", "XYZ", []),
            ("ABC", "ABCD", []),
            ("ABC", "", [0, 1, 2, 3]),
            ("", "", [0]),
            ("", "A", []),
            ("가나다가나다", "가나", [0, 3]),
        ]

        for text, pattern, expected in cases:
            for search in (kmp_search, boyer_moore_search):
                with self.subTest(search=search.__name__, text=text, pattern=pattern):
                    self.assertEqual(search(text, pattern), expected)

    def test_random_cases_against_reference(self):
        rng = random.Random(42)

        for _ in range(1000):
            text = "".join(rng.choice("ABC") for _ in range(rng.randrange(30)))
            pattern = "".join(rng.choice("ABC") for _ in range(rng.randrange(10)))
            expected = reference_search(text, pattern)

            self.assertEqual(kmp_search(text, pattern), expected)
            self.assertEqual(boyer_moore_search(text, pattern), expected)


if __name__ == "__main__":
    unittest.main()