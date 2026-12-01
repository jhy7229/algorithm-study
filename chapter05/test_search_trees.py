import unittest

from search_trees import (
    AVLTree,
    BinarySearchTree,
    BLACK,
    RED,
    RedBlackTree,
)


class TestSearchTrees(unittest.TestCase):
    def test_bst_insert_search_delete(self):
        tree = BinarySearchTree()

        for value in [50, 30, 70, 20, 40, 60, 80]:
            tree.insert(value)

        tree.insert(30)  # 중복 키
        self.assertEqual(tree.inorder(), [20, 30, 40, 50, 60, 70, 80])
        self.assertTrue(tree.search(40))
        self.assertFalse(tree.search(99))

        tree.delete(20)  # 자식 없음
        tree.delete(30)  # 자식 하나
        tree.delete(50)  # 자식 둘

        self.assertEqual(tree.inorder(), [40, 60, 70, 80])

    def test_avl_insert_delete_and_balance(self):
        tree = AVLTree()

        for value in range(1, 21):
            tree.insert(value)

        for value in [3, 10, 15]:
            tree.delete(value)

        self.assertEqual(
            tree.inorder(),
            [value for value in range(1, 21) if value not in {3, 10, 15}],
        )
        self.assertTrue(tree.search(12))
        self.assertFalse(tree.search(10))

        def check_height(node):
            if node is None:
                return 0

            left = check_height(node.left)
            right = check_height(node.right)

            self.assertLessEqual(abs(left - right), 1)
            self.assertEqual(node.height, 1 + max(left, right))
            return node.height

        check_height(tree.root)

    def test_red_black_insert_and_properties(self):
        tree = RedBlackTree()
        values = [99, 88, 62, 67, 43, 55, 4, 7]

        def check_properties():
            self.assertEqual(tree.root.color, BLACK)

            def black_height(node):
                if node is None:
                    return 1

                if node.color == RED:
                    if node.left is not None:
                        self.assertEqual(node.left.color, BLACK)
                    if node.right is not None:
                        self.assertEqual(node.right.color, BLACK)

                if node.left is not None:
                    self.assertIs(node.left.parent, node)
                if node.right is not None:
                    self.assertIs(node.right.parent, node)

                left = black_height(node.left)
                right = black_height(node.right)
                self.assertEqual(left, right)

                return left + (1 if node.color == BLACK else 0)

            black_height(tree.root)

        for value in values:
            tree.insert(value)
            check_properties()

        tree.insert(67)  # 중복 키
        self.assertEqual(tree.inorder(), sorted(values))
        self.assertTrue(tree.search(55))
        self.assertFalse(tree.search(100))


if __name__ == "__main__":
    unittest.main()