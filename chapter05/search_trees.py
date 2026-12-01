"""5장: 이진 검색 트리, AVL 트리, 레드-블랙 트리.

중복 키는 추가하지 않는다.
"""


# ============================================================
# 1. 이진 검색 트리
# ============================================================

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def insert(self, key):
        def insert_node(node, key):
            if node is None:
                return BSTNode(key)

            if key < node.key:
                node.left = insert_node(node.left, key)
            elif key > node.key:
                node.right = insert_node(node.right, key)

            return node

        self.root = insert_node(self.root, key)

    def delete(self, key):
        def delete_node(node, key):
            if node is None:
                return None

            if key < node.key:
                node.left = delete_node(node.left, key)
            elif key > node.key:
                node.right = delete_node(node.right, key)
            else:
                # 자식이 없거나 하나인 경우
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left

                # 자식이 둘이면 오른쪽 서브트리의 최솟값으로 교체
                successor = node.right
                while successor.left is not None:
                    successor = successor.left

                node.key = successor.key
                node.right = delete_node(node.right, successor.key)

            return node

        self.root = delete_node(self.root, key)

    def inorder(self):
        """중위 순회 결과를 반환한다."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result


# ============================================================
# 2. AVL 트리
# ============================================================

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    @staticmethod
    def _height(node):
        return node.height if node is not None else 0

    def _update_height(self, node):
        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right),
        )

    def _balance(self, node):
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, root):
        new_root = root.left
        root.left = new_root.right
        new_root.right = root

        self._update_height(root)
        self._update_height(new_root)
        return new_root

    def _rotate_left(self, root):
        new_root = root.right
        root.right = new_root.left
        new_root.left = root

        self._update_height(root)
        self._update_height(new_root)
        return new_root

    def _rebalance(self, node):
        self._update_height(node)
        balance = self._balance(node)

        if balance > 1:
            if self._balance(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        if balance < -1:
            if self._balance(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def insert(self, key):
        def insert_node(node, key):
            if node is None:
                return AVLNode(key)

            if key < node.key:
                node.left = insert_node(node.left, key)
            elif key > node.key:
                node.right = insert_node(node.right, key)
            else:
                return node

            return self._rebalance(node)

        self.root = insert_node(self.root, key)

    def delete(self, key):
        def delete_node(node, key):
            if node is None:
                return None

            if key < node.key:
                node.left = delete_node(node.left, key)
            elif key > node.key:
                node.right = delete_node(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left

                successor = node.right
                while successor.left is not None:
                    successor = successor.left

                node.key = successor.key
                node.right = delete_node(node.right, successor.key)

            return self._rebalance(node)

        self.root = delete_node(self.root, key)

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self):
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result


# ============================================================
# 3. 레드-블랙 트리: 삽입과 검색
# ============================================================

RED = "red"
BLACK = "black"


class RBNode:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.parent = None
        self.left = None
        self.right = None


class RedBlackTree:
    def __init__(self):
        self.root = None

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def _rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left

        if new_root.left is not None:
            new_root.left.parent = node

        new_root.parent = node.parent

        if node.parent is None:
            self.root = new_root
        elif node is node.parent.left:
            node.parent.left = new_root
        else:
            node.parent.right = new_root

        new_root.left = node
        node.parent = new_root

    def _rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right

        if new_root.right is not None:
            new_root.right.parent = node

        new_root.parent = node.parent

        if node.parent is None:
            self.root = new_root
        elif node is node.parent.left:
            node.parent.left = new_root
        else:
            node.parent.right = new_root

        new_root.right = node
        node.parent = new_root

    def insert(self, key):
        parent = None
        current = self.root

        while current is not None:
            parent = current

            if key == current.key:
                return
            if key < current.key:
                current = current.left
            else:
                current = current.right

        node = RBNode(key)
        node.parent = parent

        if parent is None:
            self.root = node
        elif key < parent.key:
            parent.left = node
        else:
            parent.right = node

        self._fix_insert(node)

    def _fix_insert(self, node):
        while node.parent is not None and node.parent.color == RED:
            parent = node.parent
            grandparent = parent.parent

            if parent is grandparent.left:
                uncle = grandparent.right

                if uncle is not None and uncle.color == RED:
                    parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    node = grandparent
                else:
                    if node is parent.right:
                        node = parent
                        self._rotate_left(node)
                        parent = node.parent
                        grandparent = parent.parent

                    parent.color = BLACK
                    grandparent.color = RED
                    self._rotate_right(grandparent)
            else:
                uncle = grandparent.left

                if uncle is not None and uncle.color == RED:
                    parent.color = BLACK
                    uncle.color = BLACK
                    grandparent.color = RED
                    node = grandparent
                else:
                    if node is parent.left:
                        node = parent
                        self._rotate_right(node)
                        parent = node.parent
                        grandparent = parent.parent

                    parent.color = BLACK
                    grandparent.color = RED
                    self._rotate_left(grandparent)

        self.root.color = BLACK

    def inorder(self):
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result


if __name__ == "__main__":
    values = [99, 88, 62, 67, 43, 55, 4, 7]

    for tree_type in (BinarySearchTree, AVLTree, RedBlackTree):
        tree = tree_type()

        for value in values:
            tree.insert(value)

        print(f"{tree_type.__name__}: {tree.inorder()}")
        print("  67 검색:", tree.search(67))
        print("  100 검색:", tree.search(100))