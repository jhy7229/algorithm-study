"""7장: 체이닝과 선형 조사를 이용한 해시 테이블.

키는 해시 가능하고 동일성 비교가 가능해야 한다.
"""

_EMPTY = object()
_DELETED = object()


class ChainedHashTable:
    """체이닝 방식의 해시 테이블."""

    def __init__(self, capacity=8):
        if capacity < 1:
            raise ValueError("capacity는 1 이상이어야 합니다.")

        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def __len__(self):
        return self._size

    def _index(self, key):
        return hash(key) % len(self._buckets)

    def set(self, key, value):
        """키를 삽입하거나 기존 값을 갱신한다."""
        bucket = self._buckets[self._index(key)]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1

        if self._size / len(self._buckets) > 0.75:
            self._resize(len(self._buckets) * 2)

    def get(self, key):
        """키에 대응하는 값을 반환한다. 키가 없으면 KeyError."""
        bucket = self._buckets[self._index(key)]

        for existing_key, value in bucket:
            if existing_key == key:
                return value

        raise KeyError(key)

    def delete(self, key):
        """키와 값을 삭제한다. 키가 없으면 KeyError."""
        bucket = self._buckets[self._index(key)]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket.pop(i)
                self._size -= 1
                return

        raise KeyError(key)

    def _resize(self, capacity):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.set(key, value)


class LinearProbingHashTable:
    """선형 조사 방식의 해시 테이블."""

    def __init__(self, capacity=8):
        if capacity < 1:
            raise ValueError("capacity는 1 이상이어야 합니다.")

        self._slots = [_EMPTY] * capacity
        self._size = 0
        # 사용 중인 칸과 삭제 표시가 남은 칸의 합
        self._used = 0

    def __len__(self):
        return self._size

    def _find_slot(self, key):
        """키가 있는 위치 또는 삽입할 위치를 반환한다."""
        capacity = len(self._slots)
        start = hash(key) % capacity
        first_deleted = None

        for step in range(capacity):
            index = (start + step) % capacity
            entry = self._slots[index]

            if entry is _EMPTY:
                if first_deleted is not None:
                    return first_deleted, False
                return index, False

            if entry is _DELETED:
                if first_deleted is None:
                    first_deleted = index
                continue

            existing_key, _ = entry
            if existing_key == key:
                return index, True

        if first_deleted is not None:
            return first_deleted, False

        raise RuntimeError("해시 테이블에 빈 공간이 없습니다.")

    def set(self, key, value):
        """키를 삽입하거나 기존 값을 갱신한다."""
        index, found = self._find_slot(key)

        if found:
            self._slots[index] = (key, value)
            return

        # 빈 칸과 삭제 표시를 포함한 사용률이 높으면 확장한다.
        if (self._used + 1) / len(self._slots) > 0.7:
            self._resize(len(self._slots) * 2)
            index, _ = self._find_slot(key)

        if self._slots[index] is _EMPTY:
            self._used += 1

        self._slots[index] = (key, value)
        self._size += 1

    def get(self, key):
        """키에 대응하는 값을 반환한다. 키가 없으면 KeyError."""
        index, found = self._find_slot(key)

        if not found:
            raise KeyError(key)

        return self._slots[index][1]

    def delete(self, key):
        """항목을 삭제 표시로 바꾼다. 키가 없으면 KeyError."""
        index, found = self._find_slot(key)

        if not found:
            raise KeyError(key)

        self._slots[index] = _DELETED
        self._size -= 1

    def _resize(self, capacity):
        old_slots = self._slots
        self._slots = [_EMPTY] * capacity
        self._size = 0
        self._used = 0

        for entry in old_slots:
            if entry is not _EMPTY and entry is not _DELETED:
                key, value = entry
                self.set(key, value)


if __name__ == "__main__":
    for table_type in (ChainedHashTable, LinearProbingHashTable):
        table = table_type()

        table.set("apple", 3)
        table.set("banana", 5)
        table.set("apple", 10)

        print(table_type.__name__)
        print("apple:", table.get("apple"))
        print("항목 수:", len(table))

        table.delete("banana")
        print("삭제 후 항목 수:", len(table))