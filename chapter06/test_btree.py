import random
import unittest

from btree import BTree, MAX_KEYS, MIN_KEYS


class TestBTree(unittest.TestCase):
    def assert_valid_tree(self, tree):
        leaf_depths = set()

        def check(node, depth, lower=None, upper=None, is_root=False):
            keys = node.keys

            self.assertEqual(keys, sorted(keys))
            self.assertEqual(len(keys), len(set(keys)))
            self.assertLessEqual(len(keys), MAX_KEYS)

            if not is_root:
                self.assertGreaterEqual(len(keys), MIN_KEYS)
            elif node.children:
                self.assertGreaterEqual(len(keys), 1)

            for key in keys:
                if lower is not None:
                    self.assertGreater(key, lower)
                if upper is not None:
                    self.assertLess(key, upper)

            if node.is_leaf:
                leaf_depths.add(depth)
                return

            self.assertEqual(len(node.children), len(keys) + 1)

            for i, child in enumerate(node.children):
                child_lower = lower if i == 0 else keys[i - 1]
                child_upper = upper if i == len(keys) else keys[i]

                check(child, depth + 1, child_lower, child_upper)

        check(tree.root, depth=0, is_root=True)
        self.assertEqual(len(leaf_depths), 1)

    def test_insert_search_and_duplicates(self):
        tree = BTree()
        values = [15, 4, 8, 1, 2, 3, 5, 6, 7, 9, 10, 20]

        for value in values:
            tree.insert(value)
            self.assert_valid_tree(tree)

        tree.insert(7)
        self.assertEqual(tree.inorder(), sorted(values))
        self.assertTrue(tree.search(7))
        self.assertFalse(tree.search(100))
        self.assert_valid_tree(tree)

    def test_delete_all(self):
        tree = BTree()
        values = list(range(50))

        for value in values:
            tree.insert(value)

        rng = random.Random(42)
        rng.shuffle(values)
        remaining = set(values)

        for value in values:
            tree.delete(value)
            remaining.remove(value)

            self.assertEqual(tree.inorder(), sorted(remaining))
            self.assertFalse(tree.search(value))
            self.assert_valid_tree(tree)

        self.assertEqual(tree.inorder(), [])

        # 빈 트리와 없는 키에 대한 삭제
        tree.delete(999)
        self.assert_valid_tree(tree)

    def test_mixed_operations(self):
        tree = BTree()
        expected = set()
        rng = random.Random(123)

        for _ in range(500):
            value = rng.randrange(100)

            if rng.choice([True, False]):
                tree.insert(value)
                expected.add(value)
            else:
                tree.delete(value)
                expected.discard(value)

            self.assertEqual(tree.inorder(), sorted(expected))
            self.assertEqual(tree.search(value), value in expected)
            self.assert_valid_tree(tree)


if __name__ == "__main__":
    unittest.main()