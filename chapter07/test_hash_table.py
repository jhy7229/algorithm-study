import unittest

from hash_table import ChainedHashTable, LinearProbingHashTable


class CollisionKey:
    """서로 다른 키가 같은 해시값을 갖도록 만드는 테스트용 키."""

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return isinstance(other, CollisionKey) and self.value == other.value


class TestHashTables(unittest.TestCase):
    def test_basic_operations(self):
        for table_type in (ChainedHashTable, LinearProbingHashTable):
            with self.subTest(table=table_type.__name__):
                table = table_type()

                table.set("a", 1)
                table.set("b", None)
                table.set("a", 2)

                self.assertEqual(len(table), 2)
                self.assertEqual(table.get("a"), 2)
                self.assertIsNone(table.get("b"))

                table.delete("a")
                self.assertEqual(len(table), 1)

                with self.assertRaises(KeyError):
                    table.get("a")

                with self.assertRaises(KeyError):
                    table.delete("a")

    def test_collisions_and_deletion(self):
        for table_type in (ChainedHashTable, LinearProbingHashTable):
            with self.subTest(table=table_type.__name__):
                table = table_type()
                keys = [CollisionKey(i) for i in range(4)]

                for i, key in enumerate(keys):
                    table.set(key, i)

                table.delete(keys[0])

                # 첫 항목을 삭제해도 충돌한 뒤쪽 항목을 찾을 수 있어야 한다.
                for i in range(1, 4):
                    self.assertEqual(table.get(keys[i]), i)

                table.set(CollisionKey(4), 4)
                self.assertEqual(table.get(CollisionKey(4)), 4)
                self.assertEqual(len(table), 4)

    def test_resize(self):
        for table_type in (ChainedHashTable, LinearProbingHashTable):
            with self.subTest(table=table_type.__name__):
                table = table_type(capacity=2)

                for i in range(100):
                    table.set(i, i * 10)

                for i in range(100):
                    self.assertEqual(table.get(i), i * 10)

                for i in range(0, 100, 2):
                    table.delete(i)

                self.assertEqual(len(table), 50)

                for i in range(1, 100, 2):
                    self.assertEqual(table.get(i), i * 10)

    def test_invalid_capacity(self):
        for table_type in (ChainedHashTable, LinearProbingHashTable):
            with self.subTest(table=table_type.__name__):
                with self.assertRaises(ValueError):
                    table_type(0)


if __name__ == "__main__":
    unittest.main()