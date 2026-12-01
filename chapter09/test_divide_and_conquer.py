import random
import unittest

from divide_and_conquer import fibonacci, merge_sort, power, thue_morse


class TestDivideAndConquer(unittest.TestCase):
    def test_merge_sort(self):
        rng = random.Random(42)

        for size in range(50):
            values = [rng.randrange(-10, 11) for _ in range(size)]
            original = values[:]

            self.assertEqual(merge_sort(values), sorted(original))
            self.assertEqual(values, original)

    def test_power(self):
        for base in (-3, 0, 2, 5):
            for exponent in range(20):
                self.assertEqual(power(base, exponent), base ** exponent)

        with self.assertRaises(ValueError):
            power(2, -1)

    def test_fibonacci(self):
        a, b = 0, 1
        for n in range(100):
            self.assertEqual(fibonacci(n), a)
            a, b = b, a + b

        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_thue_morse(self):
        expected = "0"
        for _ in range(8):
            expected += "".join("1" if bit == "0" else "0" for bit in expected)

        actual = "".join(str(thue_morse(k)) for k in range(1, 257))
        self.assertEqual(actual, expected)

        with self.assertRaises(ValueError):
            thue_morse(0)


if __name__ == "__main__":
    unittest.main()