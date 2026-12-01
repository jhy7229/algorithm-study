"""2장: 연결 리스트, 스택, 큐, 트리, 우선순위 큐."""


# ============================================================
# 1. 단순 연결 리스트
# ============================================================

class SinglyNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """리스트 끝에 노드를 추가한다."""
        new_node = SinglyNode(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def delete(self, data):
        """처음 발견한 값을 삭제한다."""
        current = self.head
        previous = None

        while current is not None:
            if current.data == data:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True

            previous = current
            current = current.next

        return False

    def search(self, data):
        """값이 존재하면 True를 반환한다."""
        current = self.head

        while current is not None:
            if current.data == data:
                return True
            current = current.next

        return False

    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result


# ============================================================
# 2. 이중 연결 리스트
# ============================================================

class DoublyNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = DoublyNode(data)

        if self.tail is None:
            self.head = self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def delete(self, data):
        current = self.head

        while current is not None:
            if current.data == data:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                return True

            current = current.next

        return False

    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result

    def to_reversed_list(self):
        result = []
        current = self.tail

        while current is not None:
            result.append(current.data)
            current = current.prev

        return result


# ============================================================
# 3. 스택: LIFO
# ============================================================

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("스택이 비어 있습니다.")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("스택이 비어 있습니다.")
        return self.items[-1]


def check_brackets(text):
    """괄호의 짝과 중첩 순서가 올바른지 확인한다."""
    stack = Stack()
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in ")]}":
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False

    return stack.is_empty()


# ============================================================
# 4. 원형 큐: FIFO
# ============================================================

class CircularQueue:
    def __init__(self, capacity):
        """
        capacity: 저장 가능한 최대 원소 수.
        공백과 포화를 구별하기 위해 배열은 한 칸 더 크게 만든다.
        """
        if capacity < 1:
            raise ValueError("capacity는 1 이상이어야 합니다.")

        self.size = capacity + 1
        self.items = [None] * self.size
        self.front = 0
        self.rear = 0

    def is_empty(self):
        return self.front == self.rear

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, item):
        if self.is_full():
            raise OverflowError("큐가 가득 찼습니다.")

        self.items[self.rear] = item
        self.rear = (self.rear + 1) % self.size

    def dequeue(self):
        if self.is_empty():
            raise IndexError("큐가 비어 있습니다.")

        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.size
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("큐가 비어 있습니다.")

        return self.items[self.front]


# ============================================================
# 5. 이진 트리
# ============================================================

class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def preorder(node):
    """전위 순회: 루트 → 왼쪽 → 오른쪽."""
    if node is None:
        return []

    return [node.data] + preorder(node.left) + preorder(node.right)


def inorder(node):
    """중위 순회: 왼쪽 → 루트 → 오른쪽."""
    if node is None:
        return []

    return inorder(node.left) + [node.data] + inorder(node.right)


def postorder(node):
    """후위 순회: 왼쪽 → 오른쪽 → 루트."""
    if node is None:
        return []

    return postorder(node.left) + postorder(node.right) + [node.data]


# ============================================================
# 6. 최소 히프와 우선순위 큐
# ============================================================

class MinHeap:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, value):
        self.items.append(value)
        index = len(self.items) - 1

        # 부모보다 작으면 위로 이동한다.
        while index > 0:
            parent = (index - 1) // 2

            if self.items[parent] <= self.items[index]:
                break

            self.items[parent], self.items[index] = (
                self.items[index],
                self.items[parent],
            )
            index = parent

    def peek(self):
        if self.is_empty():
            raise IndexError("히프가 비어 있습니다.")
        return self.items[0]

    def pop(self):
        if self.is_empty():
            raise IndexError("히프가 비어 있습니다.")

        minimum = self.items[0]
        last = self.items.pop()

        if not self.is_empty():
            self.items[0] = last
            index = 0

            # 자식 중 더 작은 값과 비교하며 아래로 이동한다.
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smallest = index

                if left < len(self.items) and self.items[left] < self.items[smallest]:
                    smallest = left

                if right < len(self.items) and self.items[right] < self.items[smallest]:
                    smallest = right

                if smallest == index:
                    break

                self.items[index], self.items[smallest] = (
                    self.items[smallest],
                    self.items[index],
                )
                index = smallest

        return minimum


class PriorityQueue:
    """숫자가 작을수록 우선순위가 높은 큐."""

    def __init__(self):
        self.heap = MinHeap()

    def enqueue(self, priority):
        self.heap.push(priority)

    def dequeue(self):
        return self.heap.pop()

    def peek(self):
        return self.heap.peek()

    def is_empty(self):
        return self.heap.is_empty()