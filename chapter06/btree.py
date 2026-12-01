"""6장: 최대 키 개수가 5인 B-트리.

중복 키는 추가하지 않는다.
키는 서로 비교할 수 있어야 한다.
"""

from bisect import bisect_left
from dataclasses import dataclass, field


MAX_KEYS = 5
MIN_KEYS = 2  # 루트를 제외한 노드의 최소 키 개수


@dataclass
class BTreeNode:
    keys: list = field(default_factory=list)
    children: list = field(default_factory=list)

    @property
    def is_leaf(self):
        return not self.children


class BTree:
    def __init__(self):
        self.root = BTreeNode()

    def search(self, key):
        """키가 존재하면 True를 반환한다."""
        node = self.root

        while True:
            index = bisect_left(node.keys, key)

            if index < len(node.keys) and node.keys[index] == key:
                return True

            if node.is_leaf:
                return False

            node = node.children[index]

    def insert(self, key):
        """키를 삽입한다. 중복 키는 무시한다."""
        if self.search(key):
            return

        split = self._insert(self.root, key)

        if split is not None:
            promoted, right = split
            self.root = BTreeNode(
                keys=[promoted],
                children=[self.root, right],
            )

    def _insert(self, node, key):
        index = bisect_left(node.keys, key)

        if node.is_leaf:
            node.keys.insert(index, key)
        else:
            split = self._insert(node.children[index], key)

            if split is not None:
                promoted, right = split
                node.keys.insert(index, promoted)
                node.children.insert(index + 1, right)

        if len(node.keys) <= MAX_KEYS:
            return None

        # 키가 6개가 되면 가운데 키 하나를 부모로 올린다.
        middle = len(node.keys) // 2
        promoted = node.keys[middle]

        right = BTreeNode(keys=node.keys[middle + 1:])
        node.keys = node.keys[:middle]

        if node.children:
            right.children = node.children[middle + 1:]
            node.children = node.children[:middle + 1]

        return promoted, right

    def delete(self, key):
        """키를 삭제한다. 키가 없으면 아무 작업도 하지 않는다."""
        self._delete(self.root, key)

        # 루트가 비고 자식이 남으면 자식을 새 루트로 만든다.
        if not self.root.keys and self.root.children:
            self.root = self.root.children[0]

    def _delete(self, node, key):
        index = bisect_left(node.keys, key)

        if index < len(node.keys) and node.keys[index] == key:
            if node.is_leaf:
                node.keys.pop(index)
                return

            # 내부 노드의 키를 오른쪽 서브트리의 최솟값으로 교체한다.
            successor_node = node.children[index + 1]
            while not successor_node.is_leaf:
                successor_node = successor_node.children[0]

            successor = successor_node.keys[0]
            node.keys[index] = successor
            self._delete(node.children[index + 1], successor)
            self._fix_underflow(node, index + 1)
            return

        if node.is_leaf:
            return

        self._delete(node.children[index], key)
        self._fix_underflow(node, index)

    def _fix_underflow(self, parent, index):
        """자식 노드의 키가 부족하면 재분배하거나 병합한다."""
        child = parent.children[index]

        if len(child.keys) >= MIN_KEYS:
            return

        # 왼쪽 형제에게 여분이 있으면 키를 빌린다.
        if index > 0:
            left = parent.children[index - 1]

            if len(left.keys) > MIN_KEYS:
                child.keys.insert(0, parent.keys[index - 1])
                parent.keys[index - 1] = left.keys.pop()

                if left.children:
                    child.children.insert(0, left.children.pop())
                return

        # 오른쪽 형제에게 여분이 있으면 키를 빌린다.
        if index + 1 < len(parent.children):
            right = parent.children[index + 1]

            if len(right.keys) > MIN_KEYS:
                child.keys.append(parent.keys[index])
                parent.keys[index] = right.keys.pop(0)

                if right.children:
                    child.children.append(right.children.pop(0))
                return

        # 여분이 없으면 부모 키를 내려 형제와 병합한다.
        if index > 0:
            left = parent.children[index - 1]
            left.keys.append(parent.keys.pop(index - 1))
            left.keys.extend(child.keys)
            left.children.extend(child.children)
            parent.children.pop(index)
        else:
            right = parent.children[1]
            child.keys.append(parent.keys.pop(0))
            child.keys.extend(right.keys)
            child.children.extend(right.children)
            parent.children.pop(1)

    def inorder(self):
        """모든 키를 오름차순 리스트로 반환한다."""
        result = []

        def visit(node):
            if node.is_leaf:
                result.extend(node.keys)
                return

            for index, key in enumerate(node.keys):
                visit(node.children[index])
                result.append(key)

            visit(node.children[-1])

        visit(self.root)
        return result


if __name__ == "__main__":
    tree = BTree()

    for value in [15, 4, 8, 1, 2, 3, 5, 6, 7, 9, 10, 20]:
        tree.insert(value)

    print("삽입 후:", tree.inorder())
    print("7 검색:", tree.search(7))
    print("100 검색:", tree.search(100))

    for value in [4, 7, 9, 15]:
        tree.delete(value)

    print("삭제 후:", tree.inorder())