import unittest

from data_structures import (
    CircularQueue,
    DoublyLinkedList,
    MinHeap,
    PriorityQueue,
    SinglyLinkedList,
    Stack,
    TreeNode,
    check_brackets,
    inorder,
    postorder,
    preorder,
)


class TestDataStructures(unittest.TestCase):
    def test_singly_linked_list(self):
        linked = SinglyLinkedList()
        for value in [10, 20, 30]:
            linked.append(value)

        self.assertTrue(linked.search(20))
        self.assertTrue(linked.delete(20))
        self.assertFalse(linked.delete(99))
        self.assertEqual(linked.to_list(), [10, 30])

    def test_doubly_linked_list(self):
        linked = DoublyLinkedList()
        for value in [10, 20, 30]:
            linked.append(value)

        self.assertTrue(linked.delete(20))
        self.assertEqual(linked.to_list(), [10, 30])
        self.assertEqual(linked.to_reversed_list(), [30, 10])

    def test_stack(self):
        stack = Stack()
        stack.push(10)
        stack.push(20)

        self.assertEqual(stack.peek(), 20)
        self.assertEqual(stack.pop(), 20)
        self.assertEqual(stack.pop(), 10)

        with self.assertRaises(IndexError):
            stack.pop()

    def test_brackets(self):
        self.assertTrue(check_brackets("{ A[(i+1)] = 0; }"))
        self.assertFalse(check_brackets("A[(i+1]) = 0;"))
        self.assertFalse(check_brackets("("))

    def test_circular_queue(self):
        queue = CircularQueue(2)
        queue.enqueue(10)
        queue.enqueue(20)

        self.assertTrue(queue.is_full())
        self.assertEqual(queue.dequeue(), 10)

        # 배열 끝에 도달한 뒤 다시 처음으로 돌아가는지 확인
        queue.enqueue(30)
        self.assertEqual(queue.dequeue(), 20)
        self.assertEqual(queue.dequeue(), 30)
        self.assertTrue(queue.is_empty())

    def test_binary_tree(self):
        root = TreeNode("A", TreeNode("B"), TreeNode("C"))

        self.assertEqual(preorder(root), ["A", "B", "C"])
        self.assertEqual(inorder(root), ["B", "A", "C"])
        self.assertEqual(postorder(root), ["B", "C", "A"])

    def test_min_heap(self):
        heap = MinHeap()
        for value in [7, 3, 9, 1]:
            heap.push(value)

        self.assertEqual([heap.pop() for _ in range(4)], [1, 3, 7, 9])

    def test_priority_queue(self):
        queue = PriorityQueue()
        for priority in [3, 1, 2]:
            queue.enqueue(priority)

        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.dequeue(), 2)
        self.assertEqual(queue.dequeue(), 3)


if __name__ == "__main__":
    unittest.main()